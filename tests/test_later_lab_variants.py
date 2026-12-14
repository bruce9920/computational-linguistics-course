"""Regression tests for one intervention and one boundary in every Day 14–24 lab."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import unittest

LABS = Path(__file__).resolve().parents[1] / "docs" / "assets" / "labs"


def run_lab(day, edit=None):
    path, = LABS.glob(f"{day:02}-*.py")
    source = path.read_text(encoding="utf-8")
    if edit:
        source = edit(source)
    data, output = {}, StringIO()
    with redirect_stdout(output):
        exec(compile(source, str(path), "exec"), data)
    return data, output.getvalue()


def change(name, value):
    def edit(source):
        source, count = re.subn(rf"(?m)^{re.escape(name)} = .*?$",
                                lambda _: f"{name} = {value!r}", source)
        assert count == 1, name
        return source
    return edit


class LabVariants(unittest.TestCase):
    def test_14_negation_and_no_positive_predictions(self):
        d, out = run_lab(14, change("negation", True))
        self.assertIn("正类 F1 0.6667", out)
        self.assertEqual(d["features"]("不 暂停"), (0, 0))
        self.assertEqual(d["features"](""), (0, 0))
        self.assertIn("未定义", out)

    def test_15_training_step_and_zero_learning_rate(self):
        d, _ = run_lab(15)
        self.assertGreater(d["after"]["小说"], d["p"]["小说"])
        d, _ = run_lab(15, lambda s: s.replace("eta, target = 1.0,", "eta, target = 0.0,", 1))
        self.assertEqual(d["after"], d["p"])
        self.assertIsNone(d["cosine"]((0, 0), (1, 0)))

    def test_16_extra_tokens_and_gate_outside_interval(self):
        d, _ = run_lab(16, change("tail", ["请", "各位", "读者"]))
        self.assertAlmostEqual(d["full"] - d["openings"], 0.0608, places=4)
        with self.assertRaises(ValueError):
            run_lab(16, lambda s: s.replace("= 0.9, 0.2, 0.8, 0.5", "= 1.1, 0.2, 0.8, 0.5", 1))

    def test_17_one_masked_position_and_all_masked(self):
        d, _ = run_lab(17, change("visible", [True, False, True]))
        p, z = d["read"](d["Q"][0], d["K"], d["V"], d["visible"])
        self.assertEqual(p[1], 0)
        self.assertAlmostEqual(sum(p), 1.0)
        self.assertAlmostEqual(z[0], 0.7311, places=4)
        with self.assertRaises(ValueError):
            d["read"](d["Q"][0], d["K"], d["V"], [False] * 3)

    def test_18_causal_prefix_and_empty_input(self):
        d, _ = run_lab(18, change("replacement", -3))
        with redirect_stdout(StringIO()):
            f = d["self_attention"]
            self.assertEqual(f([1, 0, 2], True)[:2], f([1, 0, -3], True)[:2])
            self.assertNotEqual(f([1, 0, 2], False)[:2], f([1, 0, -3], False)[:2])
            with self.assertRaises(ValueError):
                f([], True)

    def test_19_shift_and_invalid_probability(self):
        d, out = run_lab(19, change("causal", {2: .5, 3: .5, 4: .5, 5: .5}))
        self.assertIn("平均比特 1.0", out)
        with self.assertRaises(ValueError):
            d["evaluate"]("MLM", {3: 0})
        with self.assertRaises(ValueError):
            d["evaluate"]("CLM", {1: .5})

    def test_20_top_p_threshold_and_zero_temperature(self):
        d, _ = run_lab(20)
        self.assertEqual(d["nucleus"](d["distribution"](.5), .75), {"开放": 1})
        self.assertEqual(d["nucleus"](d["distribution"](1), .6), {"开放": 1})
        changed, out = run_lab(20, lambda s: s.replace("[0.40, 0.35, 0.25]", "[0.42, 0.50, 0.08]", 1))
        self.assertEqual(changed["greedy"], ("开放", "至"))
        self.assertIn("开放至 0.3", out)
        with self.assertRaises(ValueError):
            d["distribution"](0)

    def test_21_corrected_citation_and_no_citations(self):
        _, improved = run_lab(21, lambda s: s.replace('("Q2", "S", {"B"}, "A")', '("Q2", "S", {"B"}, "B")', 1))
        self.assertIn("有效引用覆盖率 2/5", improved)
        _, absent = run_lab(21, lambda s: s.replace("labels = Counter()", "rows = [(q, tag, evid, None) for q, tag, evid, _ in rows]\nlabels = Counter()", 1))
        self.assertIn("引文精确率 未定义", absent)
        self.assertIn("有效引用覆盖率 0/5", absent)

    def test_22_table_comparison_flip_and_tie(self):
        def edit(s):
            pos = s.index("for direction")
            return s[:pos] + 'rows = {"核对": ((1., 2., 3.), (1., 1., 4.))}\n' + s[pos:]
        _, out = run_lab(22, edit)
        self.assertIn("+0.0", out)
        self.assertIn("-1.0", out)
        self.assertIn("+1.0", out)

    def test_23_held_out_text_and_empty_sentence(self):
        d, _ = run_lab(23)
        self.assertEqual(d["encode"]("体育馆 周六 闭馆"), d["encode"]("体育馆 周三 闭馆"))
        self.assertNotIn(d["encode"]("阅览室 下午 闭馆"), d["seen"])
        self.assertEqual(d["events"]([""]), [(d["start"], d["end"])])
        self.assertAlmostEqual(d["ppl"](d["te"], d["best"]), 4.1283, places=4)

    def test_24_remove_exception_and_no_positive_class(self):
        _, out = run_lab(24, change("exceptions", ()))
        reports = [line.split(":",1)[1] for line in out.splitlines() if "TP FP FN TN:" in line]
        self.assertEqual(len(reports), 2)
        self.assertEqual(*reports)
        def edit(source):
            start = source.index("rows = [")
            sep = source.index("exceptions =")
            return source[:start] + 'rows = [("可直接到场。", 0)]\n' + source[sep:]
        _, out = run_lab(24, edit)
        self.assertEqual(out.count("F1 未定义"), 2)

        def labels(source, value):
            start = source.index("rows = [") + len("rows = [")
            return source[:start] + f'("结果待查。",{value!r}),' + source[start:]
        _, out = run_lab(24, lambda source: labels(source, None))
        self.assertIn("评分条数 8 排除条数 1", out)
        with self.assertRaises(ValueError):
            run_lab(24, lambda source: labels(source, "1"))


if __name__ == "__main__":
    unittest.main()
