"""课程项目 03：分组、模型、计分与网页/离线一致性。"""
from contextlib import redirect_stdout
import csv
from html import unescape
from io import StringIO
from pathlib import Path
import re
import subprocess
import sys
import unittest

from projects import classification_project as lab

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "projects/classification_project.py"
ROWS = list(lab.corpus(lab.DATA))
PARTS = lab.split_data(ROWS)


class ClassificationProject(unittest.TestCase):
    def test_csv_is_exact_generated_corpus(self):
        with (ROOT / "datasets/campus_notices.csv").open(encoding="utf-8", newline="") as f:
            table = csv.reader(f)
            self.assertEqual(next(table), list(lab.Notice._fields))
            self.assertEqual(list(table), [list(map(str, row)) for row in ROWS])
        for key, size, positives in (("train", 72, 28), ("dev", 24, 12), ("test", 24, 12)):
            rows = PARTS[key]
            self.assertEqual((len(rows), sum(r.label for r in rows)), (size, positives))
            self.assertEqual(len({r.event for r in rows}), size // 2)
            self.assertEqual(len({r.template for r in rows}), size // 2)

    def test_invalid_or_leaking_rows_are_rejected(self):
        row = ROWS[0]
        for fields in ({"event": "E191"}, {"template": "T25A"},
                       {"text": ROWS[-1].text.replace(" ", "")},
                       {"label": 2}, {"split": "other"}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                lab.split_data([row._replace(**fields)] + ROWS[1:])
        with self.assertRaisesRegex(ValueError, "同一模板"):
            list(lab.corpus(lab.DATA.replace("@ 本周 照常 开放", "@ 照常 开放")))

    def test_training_features_and_minimal_pair(self):
        vocab = lab.vocabulary(PARTS["train"], True)
        self.assertEqual(len(vocab), 47)
        self.assertNotIn(("取消",), vocab)
        a = lab.vector("补卡 不 暂停", vocab, True)
        b = lab.vector("补卡 不 会 暂停", vocab, True)
        self.assertEqual([f for f, i, j in zip(vocab, a, b) if i != j], [("不", "暂停")])
        with redirect_stdout(StringIO()):
            systems = lab.select(PARTS["train"], PARTS["dev"])
        for text, expected in (("补卡 不 暂停", [0, 0, 0]), ("补卡 不 会 暂停", [0, 1, 0])):
            self.assertEqual([f(text) for f in systems.values()], expected)

    def test_learned_sign_and_tie(self):
        for fit in (lab.fit_bayes, lab.fit_logistic):
            model = fit([[0], [1]], [1, 0])
            self.assertEqual((model([0]), model([1])), (1, 0))
            self.assertEqual(fit([[0], [0]], [1, 0])([0]), 0)

    def test_per_class_scores_and_undefined_denominators(self):
        matrix, scores, macro = lab.evaluate([0, 0, 1], [0, 0, 0])
        self.assertEqual(matrix, [[2, 0], [1, 0]])
        self.assertEqual(scores, [(2/3, 1, 4/5), (None, 0, 0)])
        self.assertEqual(macro, 0.4)
        _, scores, macro = lab.evaluate([0], [0])
        self.assertEqual(scores[1], (None, None, None))
        self.assertIsNone(macro)
        for gold, pred in (([], []), ([0, 1], [0]), ([0], [2])):
            with self.assertRaises(ValueError):
                lab.evaluate(gold, pred)

    def test_editor_cli_and_explicit_test_switch(self):
        md = (ROOT / "docs/classification-project.md").read_text(encoding="utf-8")
        code, = re.findall(r'<textarea\b[^>]*data-text-code[^>]*>(.*?)</textarea>', md, re.S)
        src = unescape(code).strip()
        self.assertEqual(src, SCRIPT.read_text(encoding="utf-8").strip())
        self.assertLessEqual(len(src.encode("utf-16-le")) // 2, 15000)
        for testing in (False, True):
            args = ["--test"] if testing else []
            out = subprocess.check_output([sys.executable, str(SCRIPT), *args],
                                          encoding="utf-8", timeout=10)
            self.assertIn("贝叶斯 词+相邻词对 维数 47 开发集宏 F1 0.7483", out)
            self.assertIn("逻辑回归·词 准确率", out)
            if testing:
                self.assertIn("本轮明细 test 24 条", out)
                self.assertIn("[[6, 6], [2, 10]]", out)
                self.assertIn("[[8, 4], [6, 6]]", out)
                self.assertIn("误报 E291 T29A 取消 暂停 复印 的 安排", out)
                self.assertIn("漏报 E261 T26B", out)
            else:
                self.assertIn("本轮明细 dev 24 条", out)
                self.assertNotIn("E291", out)
                self.assertNotIn("本轮明细 test", out)
            stream = StringIO()
            with redirect_stdout(stream):
                exec(src.replace("RUN_TEST = False", f"RUN_TEST = {testing}"), {"__name__": "__main__"})
            self.assertEqual(stream.getvalue(), out)

    def test_day14_per_class_edge(self):
        path = ROOT / "docs/assets/labs/14-text-classification.py"
        out = subprocess.check_output([sys.executable, str(path)], encoding="utf-8", timeout=10)
        self.assertIn("正类精确率 未定义 正类召回率 0.0 正类 F1 0.0", out)
        self.assertIn("正类精确率 0.5 正类召回率 0.5 正类 F1 0.5", out)
