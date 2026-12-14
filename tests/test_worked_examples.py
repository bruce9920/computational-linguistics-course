"""Recompute worked values, compare gradients, and check entry links."""
from itertools import product
from math import exp, isclose, log
from pathlib import Path
import re
import runpy
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"


def lab(name):
    return runpy.run_path(str(DOCS / "assets/labs" / (name + "-bridge.py")))


class WorkedExamples(unittest.TestCase):
    def test_sampling_units_and_transfer(self):
        s = lab("statistics")
        values = [s["estimate"](3*m, 5*m) for m in (1, 4, 20)]
        self.assertEqual([round(v[-1], 4) for v in values], [0.2191, 0.1095, 0.049])
        for p, var_x, var_mean, se in values:
            self.assertAlmostEqual(p, 0.6)
            self.assertAlmostEqual(var_x, 0.24)
            self.assertAlmostEqual(se**2, var_mean)
        with self.assertRaises(ValueError):
            s["estimate"](3, 2)
        with self.assertRaises(ValueError):
            s["compare"](3, 5, 0)

    def test_neural_update_and_feature_collision(self):
        n = lab("neural-training")
        params, x = n["PARAMS"], n["X"]
        self.assertEqual(n["gradient"](params, x, 1), (-.25, -.25, -.25, -.25, -.5))
        new = n["update"](params, x, 1, .2)
        self.assertEqual(new, (1.05, -.95, .05, 2.05, -.9))
        self.assertEqual(n["update"](params, x, 1, 0), params)
        pos, neg = (n["forward"](new, x, y) for y in (1, 0))
        self.assertEqual(pos[:-1], neg[:-1])
        self.assertAlmostEqual(pos[-1], .597360, places=6)
        self.assertAlmostEqual(neg[-1], .799091, places=6)
        self.assertLess(pos[-1], log(2))
        self.assertGreater((pos[-1] + neg[-1])/2, log(2))
        flipped = n["update"](params, x, 0, .2)
        self.assertAlmostEqual(n["forward"](flipped, x, 0)[3], .450664, places=6)

    def test_centered_differences_and_stable_loss(self):
        n = lab("neural-training")
        for x1, x2, y in product((0, 1), repeat=3):
            args = ((.7, -.2, .3, -1.1, .8), (x1, x2), y)
            for g, numeric in zip(n["gradient"](*args), n["differences"](*args)):
                self.assertAlmostEqual(g, numeric, places=8)
        for output_bias, gold in [(-1000, 1), (1000, 0)]:
            self.assertEqual(n["forward"]((0, 0, 0, 0, output_bias), (1, 1), gold)[-1], 1000)

    def test_matrix_rows_and_masks(self):
        a = lab("attention")
        q, k, v = a["Q"], a["K"], a["V"]
        dots, scores, weights, out = a["read"](q, k, v, [[True]*3]*2)
        self.assertEqual(dots, [[2, -2, 0], [0, 0, 2]])
        self.assertEqual(scores, [[1, -1, 0], [0, 0, 1]])
        self.assertAlmostEqual(out[1][1], 1.1522, places=4)
        masks = [row for row in product((False, True), repeat=3) if any(row)]
        for visible in product(masks, repeat=2):
            _, _, rows, outputs = a["read"](q, k, v, visible)
            for row, mask, values, output in zip(rows, visible, scores, outputs):
                mass = sum(exp(x) for x, keep in zip(values, mask) if keep)
                for x, keep, prob in zip(values, mask, row):
                    self.assertAlmostEqual(prob, exp(x)/mass if keep else 0)
                self.assertEqual(output, [row[0], 2*row[2]])
        with self.assertRaises(ValueError):
            a["read"](q, k, v, [[False]*3, [True]*3])
        with self.assertRaises(ValueError):
            a["multiply"](q, k)

    def test_decoding_does_not_change_model(self):
        decode = lab("attention")["decode"]
        z = [log(6), log(3), 0]
        p, _, q = decode(z, 1, .75)
        self.assertAlmostEqual(p[1], .3)
        self.assertAlmostEqual(q[1], 1/3)
        base, _, colder = decode(z, .5, .75)
        self.assertEqual(p, base)
        self.assertEqual(colder, [1, 0, 0])
        self.assertEqual(decode(z, 1, .6)[2], [1, 0, 0])
        self.assertTrue(all(isclose(x, y) for x, y in zip(decode(z, 1, .95)[2], p)))
        self.assertEqual(decode([1000, -1000], 1, .75)[2], [1, 0])
        with self.assertRaises(ValueError):
            decode(z, 0, .75)

    def test_contextual_links_resolve(self):
        for n in [*range(5, 10), *range(14, 25)]:
            page, = DOCS.glob(f"{n:02d}-*.md")
            links = re.findall(r"\(([a-z-]+-bridge\.md)#([a-z-]+)\)", page.read_text(encoding="utf-8"))
            self.assertTrue(links, page)
            for filename, anchor in links:
                self.assertIn("{ #" + anchor + " }", (DOCS / filename).read_text(encoding="utf-8"))
