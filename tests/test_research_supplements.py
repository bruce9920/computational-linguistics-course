"""Regression checks for the two research-method supplements."""
import io
import re
import runpy
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from html import unescape
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
LABS = DOCS / "assets" / "labs"
BPE = runpy.run_path(str(LABS / "bpe-reimplementation.py"))
GROUP = runpy.run_path(str(LABS / "group-sensitivity.py"))


class ResearchPages(unittest.TestCase):
    def test_editor_matches_download_and_stdout(self):
        for name, expected in (
            ("bpe-reimplementation", ["01  e + s → es  计数 9", "lowest → low / est</w>",
                                     "图 1 给定规则 lower → low / er</w>"]),
            ("group-sensitivity", ["全样本 4/4 (3, 2, 1, 2) 0.600 0.571 -0.029",
                                   "去乙 4/2 (3, 0, 1, 2) 0.750 0.571 -0.179",
                                   "去丁 3/4 (3, 2, 0, 2) 0.500 0.667 0.167"]),
        ):
            with self.subTest(name=name):
                page = (DOCS / f"{name}.md").read_text(encoding="utf-8")
                editor, = re.findall(r'<textarea\b[^>]*data-text-code[^>]*>(.*?)</textarea>', page, re.S)
                path = LABS / f"{name}.py"
                self.assertEqual(unescape(editor).strip(), path.read_text(encoding="utf-8").strip())
                self.assertIn(f"(assets/labs/{name}.py)", page)
                self.assertIn("data-text-run", page)
                output = subprocess.check_output([sys.executable, str(path)], timeout=10, encoding="utf-8")
                for fragment in expected:
                    self.assertIn(fragment, output)


class BPEChecks(unittest.TestCase):
    def test_algorithm_and_figure_use_different_examples(self):
        train = BPE["TRAIN"]
        self.assertEqual(train, [("low", 5), ("lower", 2), ("newest", 6), ("widest", 3)])
        history = BPE["learn"](train, 10)
        self.assertEqual([("".join(pair), n) for pair, n in history], [
            ("es", 9), ("est", 9), ("est</w>", 9), ("lo", 7), ("low", 7),
            ("ne", 6), ("new", 6), ("newest</w>", 6), ("low</w>", 5), ("wi", 3)])
        rules = [pair for pair, count in history]
        self.assertEqual(BPE["encode"]("lowest", rules), ("low", "est</w>"))
        self.assertEqual(BPE["encode"]("lower", rules), ("low", "e", "r", "</w>"))
        self.assertEqual(BPE["encode"]("lower", BPE["FIGURE_RULES"]), ("low", "er</w>"))
        for word in ("lower", "lowest", "widest", "low", "读书", "aaa"):
            self.assertEqual("".join(BPE["encode"](word, rules)), word + BPE["END"])

    def test_weighting_order_overlap_and_early_stop(self):
        learn = BPE["learn"]
        self.assertEqual(learn([("ab", 1), ("cd", 1)], 1), [(("a", "b"), 1)])
        self.assertEqual(learn([("cd", 1), ("ab", 1)], 1), [(("c", "d"), 1)])
        self.assertEqual(learn([("aaa", 3)], 1), [(("a", "a"), 6)])
        self.assertEqual(BPE["merge"](("a", "a", "a"), ("a", "a")), ("aa", "a"))
        self.assertEqual(learn([("a", 2)], 20), [(("a", "</w>"), 2)])
        self.assertEqual(learn([("a", 2)], 0), [])

    def test_invalid_data_fail_before_learning(self):
        for rows, n in (([], 1), ([("", 1)], 2), ([("a b", 1)], 1),
                        ([("a", 0)], 1), ([("a", 1)], -1), ([("a", 1)], 1.2)):
            with self.subTest(rows=rows, n=n), self.assertRaises(ValueError):
                BPE["learn"](rows, n)


class PairedDeletionChecks(unittest.TestCase):
    def test_frozen_predictions_match_lesson(self):
        with redirect_stdout(io.StringIO()):
            lesson = runpy.run_path(str(LABS / "24-independent-research.py"), run_name="__main__")
        actual = [(r[0], r[2], r[3], r[4]) for r in GROUP["ROWS"]]
        self.assertEqual(actual, [(f"{i:02}", *numbers) for i, numbers in
                                  enumerate(zip(lesson["y"], lesson["a"], lesson["b"]), 1)])

    def test_no_cumulative_deletion_and_paired_counts(self):
        rows = GROUP["prepare"](GROUP["ROWS"])
        self.assertEqual(GROUP["paired"](rows), (3, 2, 1, 2))
        sets = dict(GROUP["deletions"](rows))
        self.assertEqual(len(sets), 6)
        self.assertEqual([r[0] for r in sets["去乙"]], ["01", "03", "05", "06", "07", "08"])
        self.assertEqual([r[0] for r in sets["去丁"]], ["01", "02", "03", "04", "05", "07", "08"])
        for key, expected in (("全样本", -1/35), ("去甲", -1/3), ("去乙", -5/28),
                              ("去丙", 0), ("去丁", 1/6), ("去戊", 0)):
            sample = sets[key]
            self.assertEqual(sum(GROUP["paired"](sample)), len(sample))
            self.assertAlmostEqual(GROUP["f1"](sample, 4) - GROUP["f1"](sample, 3), expected)

    def test_unknown_invalid_and_no_positive_support(self):
        valid = GROUP["ROWS"]
        self.assertEqual(GROUP["prepare"](valid + [("09", "己", None, 0, 1)]), valid)
        for illegal in (("01", "甲", 1, 1, 1), ("09", "", 1, 1, 0),
                        ("09", "甲", True, 1, 1), ("09", "甲", 2, 1, 1), ("09", "甲", 1, "1", 1)):
            with self.subTest(illegal=illegal), self.assertRaises(ValueError):
                GROUP["prepare"](valid + [illegal])
        with self.assertRaises(ValueError):
            GROUP["prepare"](valid[:1])
        self.assertIsNone(GROUP["f1"]([("01", "甲", 0, 0, 0)], 3))
        out = io.StringIO()
        with redirect_stdout(out):
            GROUP["report"]([("01", "甲", 0, 0, 0), ("02", "乙", 1, 1, 1)])
        self.assertIn("未定义", out.getvalue())
        self.assertIn("无正例", out.getvalue())


if __name__ == "__main__":
    unittest.main()
