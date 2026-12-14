"""Checks for the optional two-head Transformer lab (no third-party packages)."""
import contextlib
import html
import io
import math
from pathlib import Path
import re
import runpy
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"
PAGE = DOCS / "transformer-forward.md"
SCRIPT = DOCS / "assets" / "labs" / "transformer-forward.py"
lab = runpy.run_path(str(SCRIPT))
forward, delta = lab["forward"], lab["delta"]


class TransformerForwardTests(unittest.TestCase):
    def test_editor_and_download_are_the_same_runnable_program(self):
        page = PAGE.read_text(encoding="utf-8")
        code, = re.findall(r'<textarea\b[^>]*data-text-code[^>]*>(.*?)</textarea>', page, re.S)
        code = html.unescape(code).strip()
        self.assertEqual(code, SCRIPT.read_text(encoding="utf-8").strip())
        self.assertLessEqual(len(code.encode("utf-16-le")) // 2, 15000)
        self.assertIn("(assets/labs/transformer-forward.py)", page)
        self.assertIn("(transformer-forward.md)", (DOCS / "18-transformer.md").read_text(encoding="utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(compile(code, str(PAGE), "exec"), {"__name__": "__main__"})
        self.assertIn("0.368644 0.631356 0.000000", out.getvalue())
        self.assertIn("改未来，有掩码 0.000000 0.000000 0.088311", out.getvalue())
        self.assertIn("改未来，无遮挡 0.018320 0.027048 0.088311", out.getvalue())

    def test_shapes_and_normalization_with_different_lengths(self):
        out = forward(source=("小王", "送"), target=("起点", "Wang", "gave", "Li", "a"))
        for block, n, m in (("enc", 2, 2), ("dec", 5, 5), ("cross", 5, 2)):
            for head in ("1", "2"):
                prefix = f"{block}.{head}."
                for key, expected in (("Q", (n, 2)), ("K", (m, 2)), ("V", (m, 2)),
                                      ("A", (n, m)), ("H", (n, 2))):
                    self.assertEqual(lab["shape"](out[prefix + key]), expected)
                for i, row in enumerate(out[prefix + "A"]):
                    self.assertAlmostEqual(sum(row), 1.0)
                    seen = i + 1 if block == "dec" else m
                    self.assertTrue(all(v > 0 for v in row[:seen]))
                    self.assertTrue(all(v == 0 for v in row[seen:]))
        self.assertEqual(lab["shape"](out["prob"]), (5, 7))
        for row in out["prob"]:
            self.assertAlmostEqual(sum(row), 1.0)
            self.assertTrue(all(0 < v < 1 for v in row))

    def test_hand_calculation_and_projection(self):
        out = forward()
        self.assertAlmostEqual(out["dec.1.A"][1][0], 0.368644, places=6)
        self.assertEqual(out["dec.concat"][1], out["dec.1.H"][1] + out["dec.2.H"][1])
        for value, expected in zip(out["dec.concat"][1], (0.830253, -1.050499, -0.493959, 1.172799)):
            self.assertAlmostEqual(value, expected, places=6)
        self.assertAlmostEqual(out["dec.out"][1][0], 0.054851, places=6)
        self.assertAlmostEqual(out["dec.sum"][1][0], 0.328515, places=6)
        self.assertAlmostEqual(out["prob"][1][1], 0.106851, places=6)

    def test_each_residual_and_normalization_is_rowwise(self):
        out = forward()
        for block, before in (("enc", "src"), ("enc_ff", "enc.norm"), ("dec", "tgt"),
                              ("cross", "dec.norm"), ("dec_ff", "cross.norm")):
            if block.endswith("_ff"):
                for hidden in out[block + ".relu"]:
                    self.assertEqual(len(hidden), 8)
                    self.assertGreaterEqual(min(hidden), 0)
            for i, x in enumerate(out[before]):
                row = [a + b for a, b in zip(x, out[block + ".out"][i])]
                self.assertEqual(out[block + ".sum"][i], row)
                mean = sum(row) / 4
                var = sum((v - mean) ** 2 for v in row) / 4
                for v, normalized in zip(row, out[block + ".norm"][i]):
                    self.assertAlmostEqual(normalized, (v - mean) / math.sqrt(var + 1e-5))

    def test_any_prefix_matches_truncation_and_replacement_through_output(self):
        target = ("起点", "Wang", "gave", "Li", "a")
        full = forward(target=target)
        for i in range(1, len(target)):
            prefix = target[:i]
            for other in (prefix, prefix + ("lent",) * (len(target) - i)):
                changed = forward(target=other)
                for key in ("dec.norm", "cross.norm", "dec_ff.norm", "logits", "prob"):
                    self.assertLess(max(delta(full[key][:i], changed[key][:i])), 1e-12)
        other = ("起点", "Li", "gave")
        changes = delta(forward()["prob"], forward(target=other)["prob"])
        self.assertEqual([round(d, 6) for d in changes], [0.0, 0.225415, 0.039886])

    def test_source_and_target_are_not_interchanged(self):
        a = forward()
        b = forward(source=("小王", "送", "小李", "花"))
        c = forward(target=("起点", "Li", "gave"))
        for h in (1, 2):
            key = f"cross.{h}."
            self.assertEqual(a[key + "Q"], b[key + "Q"])
            self.assertNotEqual(a[key + "Q"], c[key + "Q"])
            for name in ("K", "V"):
                self.assertNotEqual(a[key + name], b[key + name])
                self.assertEqual(a[key + name], c[key + name])
        self.assertGreater(max(delta(a["prob"], b["prob"])), 1e-6)

    def test_word_order_control_without_source_positions(self):
        swap = ("小李", "送", "小王", "书")
        a = forward(source_position=False)
        b = forward(source=swap, source_position=False)
        self.assertLess(max(delta(a["prob"], b["prob"])), 1e-12)
        self.assertGreater(max(delta(forward()["prob"], forward(source=swap)["prob"])), 1e-6)
        content_change = forward(source=("小王", "送", "小李", "花"), source_position=False)
        self.assertGreater(max(delta(a["prob"], content_change["prob"])), 1e-6)

    def test_empty_or_unknown_input_raises(self):
        for kwargs in ({"source": ()}, {"target": ()}, {"source": ("小张",)}):
            with self.assertRaises(ValueError):
                forward(**kwargs)


if __name__ == "__main__":
    unittest.main()
