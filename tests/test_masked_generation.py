"""Exercise the 19–20 supplement without downloading a model or Python packages."""
from collections import Counter
import math
from pathlib import Path
import runpy
import subprocess
import sys
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"
LABS = DOCS / "assets" / "labs"
SCRIPT = LABS / "masked-generation.py"
lab = runpy.run_path(str(SCRIPT))
bpe = runpy.run_path(str(LABS / "bpe-reimplementation.py"))
TinyLM, generate = lab["TinyLM"], lab["generate"]
BOS, MASK, EOS, END = (lab[k] for k in ("BOS", "MASK", "EOS", "END"))
TRAIN, PROMPT = lab["TRAIN"], lab["PROMPT"]


class MaskedGenerationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = TinyLM()
        cls.a, cls.b = (cls.m.prefix(text) + (EOS,) for text, n in TRAIN[:2])

    def test_page_and_browser_budget_and_offline_run(self):
        page = (DOCS / "masked-generation.md").read_text(encoding="utf-8")
        self.assertEqual(page.splitlines().count("<!-- embed-lab -->"), 1)
        self.assertIn("(assets/labs/masked-generation.py)", page)
        src = SCRIPT.read_text(encoding="utf-8")
        self.assertLessEqual(len(src.encode("utf-16-le")) // 2, 14500)
        stdout = subprocess.check_output(
            [sys.executable, str(SCRIPT)], encoding="utf-8", timeout=10)
        for fragment in ("合并轮数 21 输出词表大小 22", "CLM 两次分布的最大绝对差 0.0",
                         "MLM 两次分布的最大绝对差 0.34948", "p=0.2348 q=0.3017",
                         "续写 开放至晚上。 停止原因 EOS", "续写 闭馆。 停止原因 EOS"):
            self.assertIn(fragment, stdout)

    def test_tokenizer_matches_independent_course_lab(self):
        counts = Counter()
        for text, freq in TRAIN:
            for word in text.split():
                counts[word] += freq
        rules = [pair for pair, count in bpe["learn"](counts.items(), 21)]
        self.assertEqual(rules, self.m.rules)
        for text, _ in TRAIN:
            expected = tuple(s for w in text.split() for s in bpe["encode"](w, rules))
            self.assertEqual(self.m.prefix(text), (BOS,) + expected)
            self.assertEqual("".join(expected).replace(END, ""), text.replace(" ", ""))
        self.assertEqual(self.m.prefix("闭馆 晚上"), (BOS, "闭", "馆"+END, "晚", "上"+END))
        self.assertIn(EOS, self.m.vocab)
        self.assertNotIn(BOS, self.m.vocab)
        self.assertNotIn(MASK, self.m.vocab)

    def test_first_gradient_step_by_hand(self):
        # Three training targets: MLM(甲), CLM(甲), CLM(EOS). All p initially 1/2.
        small = TinyLM((("甲", 1),), merges=1, epochs=1)
        ch = "甲" + END
        self.assertAlmostEqual(small.weights["右", EOS][ch], 10 * 0.5 * 0.5 / 3)
        self.assertAlmostEqual(small.weights["左", ch][EOS], 10 * (2/3) * 0.5 / 3)
        zero = TinyLM(epochs=0)
        self.assertEqual(set(zero.predict(self.a, 3, "MLM").values()), {1/22})

    def test_weight_normalization_and_target_does_not_leak(self):
        other = self.a[:3] + (self.b[3],) + self.a[4:]
        for mode, nums in (("MLM", (2, 4, 8, 0, 8, 4, 2, 1)), ("CLM", (1, 2, 4))):
            visible, alpha = lab["context"](self.a, 3, mode)
            expected = self.a[:3] + ((MASK,) + self.a[4:] if mode == "MLM" else ())
            self.assertEqual(visible, expected)
            self.assertEqual(alpha, tuple(n / sum(nums) for n in nums))
            p = self.m.predict(self.a, 3, mode)
            self.assertEqual(p, self.m.predict(other, 3, mode))
            self.assertNotEqual(p[self.a[3]], p[other[3]])
            self.assertAlmostEqual(sum(p.values()), 1.0)

    def test_right_context_changes_mlm_only_and_gold_changes_loss(self):
        a, b = (self.m.predict(seq, 3, "MLM") for seq in (self.a, self.b))
        self.assertEqual([round(p[w], 4) for p in (a, b) for w in (self.a[3], self.b[3])],
                         [0.4705, 0.1223, 0.1210, 0.4589])
        p = self.m.predict(self.a, 3, "CLM")
        self.assertEqual(p, self.m.predict(self.b, 3, "CLM"))
        self.assertEqual([round(-math.log2(p[seq[3]]), 4) for seq in (self.a, self.b)],
                         [1.2172, 1.2096])
        for i in range(1, len(self.a)):
            self.assertEqual(self.m.predict(self.a, i, "CLM"),
                             self.m.predict(self.a[:i], i, "CLM"))

    def test_each_draw_uses_the_generated_prefix_and_eos_is_not_a_period(self):
        first, second = [], []
        for strategy, pieces in (
            ("greedy", ["开放"+END, "至"+END, "晚", "上"+END, "。"+END, EOS]),
            ("sample", ["闭", "馆"+END, "。"+END, EOS]),
        ):
            trace, stop = generate(self.m, PROMPT, strategy)
            self.assertEqual(stop, "EOS")
            self.assertEqual([step[3] for step in trace], pieces)
            first.append(trace[0][1])
            second.append(trace[1][1])
            prefix = self.m.prefix(PROMPT)
            for seen, p, q, token in trace:
                self.assertEqual(seen, prefix)
                self.assertEqual(p, self.m.predict(prefix, len(prefix), "CLM"))
                self.assertAlmostEqual(sum(p.values()), 1)
                self.assertAlmostEqual(sum(q.values()), 1)
                self.assertGreater(q[token], 0)
                if strategy == "greedy":
                    self.assertEqual(q, {max(p, key=p.get): 1.0})
                prefix += (token,)
        self.assertEqual(first[0], first[1])
        self.assertNotEqual(second[0], second[1])

    def test_seed_limit_and_joint_probabilities(self):
        trace, stop = generate(self.m, PROMPT, "sample", seed=26)
        self.assertEqual((trace, stop), generate(self.m, PROMPT, "sample", seed=26))
        other, _ = generate(self.m, PROMPT, "sample", seed=3)
        self.assertEqual(other[0][1], trace[0][1])
        self.assertNotEqual(other[0][-1], trace[0][-1])
        self.assertEqual([s[-1] for s in other],
                         [s[-1] for s in generate(self.m, PROMPT, "greedy")[0]])
        self.assertEqual(generate(self.m, PROMPT, "sample", limit=2), (trace[:2], "长度上限"))
        self.assertEqual(generate(self.m, PROMPT, "sample", limit=3), (trace[:3], "长度上限"))
        self.assertEqual(generate(self.m, PROMPT, "sample", limit=4), (trace, "EOS"))
        self.assertEqual(generate(self.m, PROMPT, "greedy", limit=0), ([], "长度上限"))
        self.assertEqual(round(math.prod(p[w] for _, p, q, w in trace[:2]), 4), 0.1233)
        self.assertEqual(round(math.prod(q[w] for _, p, q, w in trace[:2]), 4), 0.2042)

    def test_temperature_then_nucleus_truncation(self):
        self.assertEqual(lab["nucleus"]({"a": .5, "b": .3, "c": .2}, .5), {"a": 1})
        for temp, threshold in ((0.5, 0.75), (1.2, 0.9), (1, 1)):
            trace, _ = generate(self.m, PROMPT, "sample", temperature=temp, top_p=threshold)
            for _, p, q, _ in trace:
                scaled = {k: v ** (1 / temp) for k, v in p.items()}
                selected = []
                for w in sorted(scaled, key=scaled.get, reverse=True):
                    selected.append(w)
                    if sum(scaled[x] for x in selected) >= threshold * sum(scaled.values()):
                        break
                self.assertEqual(list(q), selected)
                for w in q:
                    self.assertAlmostEqual(q[w], scaled[w] / sum(scaled[x] for x in selected))

    def test_reject_invalid_requests(self):
        for prompt in ("", "未收录", "[EOS]", "银行 [MASK]"):
            with self.subTest(prompt=prompt), self.assertRaises(ValueError):
                generate(self.m, prompt, "greedy")
        for kwargs in ({"temperature": 0}, {"temperature": math.inf}, {"top_p": 1.1},
                       {"top_p": 0}, {"seed": False}, {"limit": -1}, {"limit": 2.5}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                generate(self.m, PROMPT, "sample", **kwargs)
        for i, mode in ((0, "MLM"), (len(self.a), "MLM"), (3, "wrong")):
            with self.assertRaises(ValueError):
                self.m.predict(self.a, i, mode)


if __name__ == "__main__":
    unittest.main()
