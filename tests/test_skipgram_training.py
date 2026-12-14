"""Full-softmax Skip-gram: pair boundaries, old-parameter gradients and training."""
from copy import deepcopy
from math import log
from pathlib import Path
import runpy
import subprocess
import sys
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"
SCRIPT = DOCS / "assets/labs/skipgram-training.py"
LAB = runpy.run_path(str(SCRIPT))


class SkipGramTraining(unittest.TestCase):
    def test_directed_pairs_respect_sentences_and_positions(self):
        examples = LAB["examples"]
        rows = ["读者 借阅 小说", "看 看"]
        a = examples(rows, 1)
        self.assertEqual(a, [("读者", "借阅"), ("借阅", "读者"), ("借阅", "小说"),
                             ("小说", "借阅"), ("看", "看"), ("看", "看")])
        self.assertCountEqual(examples(rows, 2), a + [("读者", "小说"), ("小说", "读者")])
        self.assertEqual(len(examples(LAB["CORPUS"], 1)), 32)
        self.assertEqual(len(examples(LAB["CORPUS"], 2)), 48)

    def test_softmax_normalizes_whole_vocabulary_and_stays_finite(self):
        pred = LAB["prediction"]
        p, loss = pred([1, 0], {"甲": [0, 0], "乙": [log(2), 1], "丙": [0, 1]}, "乙")
        self.assertEqual(p, {"甲": 0.25, "乙": 0.5, "丙": 0.25})
        self.assertAlmostEqual(loss, log(2))
        p, loss = pred([1], {"甲": [1000], "乙": [-1000]}, "乙")
        self.assertAlmostEqual(sum(p.values()), 1)
        self.assertAlmostEqual(loss, 2000)

    def test_hand_example_updates_both_tables_from_old_rows(self):
        E = {"甲": [1., 0.], "乙": [3., 4.]}
        U = {"甲": [0., 1.], "乙": [0., -1.]}
        LAB["step"](E, U, "甲", "乙", 0.2)
        self.assertEqual(E, {"甲": [1., -0.2], "乙": [3., 4.]})
        self.assertEqual(U, {"甲": [-0.1, 1.], "乙": [0.1, -1.]})

    def test_all_parameters_against_centered_finite_differences(self):
        E = {"甲": [0.3, -0.4], "乙": [0.7, 0.3], "丙": [0.1, 0.9]}
        U = {"甲": [-0.2, 0.7], "乙": [0.6, -0.8], "丙": [-0.5, 0.1]}
        new_E, new_U = deepcopy(E), deepcopy(U)
        rate, eps = 0.25, 1e-6
        LAB["step"](new_E, new_U, "甲", "乙", rate)

        def loss():
            return LAB["prediction"](E["甲"], U, "乙")[1]

        for old, new in ((E, new_E), (U, new_U)):
            for w, row in old.items():
                for j, x in enumerate(row):
                    row[j] = x + eps
                    plus = loss()
                    row[j] = x - eps
                    minus = loss()
                    row[j] = x
                    self.assertAlmostEqual((plus - minus) / (2 * eps),
                                           (x - new[w][j]) / rate, places=7)

    def test_default_repeatability_and_equal_budget_contrast(self):
        train, corpus = LAB["train"], LAB["CORPUS"]
        res = train(corpus, 1, 30, 0.15, 7, 4)
        self.assertEqual(res, train(corpus, 1, 30, 0.15, 7, 4))
        pairs, before, after, losses = res
        self.assertAlmostEqual(losses[0], 2.4796, places=4)
        self.assertAlmostEqual(losses[30], 0.9136, places=4)
        self.assertLess(losses[30], losses[0])
        for x, y in zip(before, after):
            self.assertNotEqual(x, y)
        self.assertAlmostEqual(LAB["cosine"](after[0]["停运"], after[0]["复运"]),
                               0.9998, places=4)
        other, init, _, history = train(corpus, 2, 20, 0.15, 7, 4)
        self.assertEqual(len(pairs) * 30, len(other) * 20)
        self.assertEqual(init, before)
        self.assertAlmostEqual(history[20], 1.3664, places=4)

    def test_no_op_zero_learning_rate_or_no_epochs(self):
        for epochs, eta in [(3, 0), (0, 0.15)]:
            _, initial, final, losses = LAB["train"](LAB["CORPUS"], 1, epochs, eta, 7, 4)
            self.assertEqual(initial, final)
            self.assertEqual(len(set(losses.values())), 1)
        self.assertIsNone(LAB["cosine"]([0, 0], [1, 1]))

    def test_invalid_controls(self):
        for radius, epochs, eta, dim in [(0, 2, 0.2, 4), (1, -1, 0.2, 4),
                                         (2, 2, float("nan"), 4), (1, 2, -1, 4),
                                         (1, 2, 0.2, 0)]:
            with self.assertRaises(ValueError):
                LAB["train"](LAB["CORPUS"], radius, epochs, eta, 7, dim)
        with self.assertRaises(ValueError):
            LAB["examples"](["甲", "乙"], 1)

    def test_website_entry_and_offline_output(self):
        page = (DOCS / "skipgram-training.md").read_text(encoding="utf-8")
        self.assertEqual(page.splitlines().count("<!-- embed-lab -->"), 1)
        self.assertIn("assets/labs/skipgram-training.py", page)
        self.assertLess(len(SCRIPT.read_text(encoding="utf-8").encode("utf-16-le")) // 2, 14500)
        out = subprocess.check_output([sys.executable, str(SCRIPT)], timeout=10, encoding="utf-8")
        for result in ("总更新 960", "平均训练损失 0.9136", "输入余弦 停运 复运 0.9998"):
            self.assertIn(result, out)
