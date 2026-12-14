"""Numerical and pedagogical checks for the optional RNN/LSTM training lab."""
import math
from pathlib import Path
import runpy
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"
lab = runpy.run_path(str(DOCS / "assets" / "labs" / "recurrent-training.py"))
initial, forward, train = lab["initial"], lab["forward"], lab["train"]
objective, probabilities = lab["objective"], lab["probabilities"]
TRAIN, PROBE = lab["TRAIN"], lab["PROBE"]


class RecurrentTrainingTests(unittest.TestCase):
    def test_balanced_disjoint_prefixes_and_no_unknown_probe_tokens(self):
        self.assertIn("(assets/labs/recurrent-training.py)",
                      (DOCS / "recurrent-training.md").read_text(encoding="utf-8"))
        self.assertFalse({x for x, _ in TRAIN} & {x for x, _ in PROBE})
        for data in (TRAIN, PROBE):
            self.assertEqual(len(data), 4)
            self.assertEqual(sum(y for _, y in data), 2)
            self.assertEqual({w for words, _ in data for w in words}, set(lab["VOCAB"]))
            self.assertTrue(all(words[-1] == "请" for words, _ in data))

    def test_each_gate_depends_on_word_and_previous_hidden_state(self):
        p = initial("LSTM", 3)
        seq = ("名额", "已满", "请")
        _, history = forward("LSTM", p, seq)
        h = c = 0.0
        for w, old_h, old_c, f, i, o, g, new_c, new_h in history:
            self.assertAlmostEqual(old_h, h)
            self.assertAlmostEqual(old_c, c)
            for r, actual in zip("fiog", (f, i, o, g)):
                a = p[r + "." + w] + p[r + ".u"] * h + p[r + ".b"]
                expected = math.tanh(a) if r == "g" else 1 / (1 + math.exp(-a))
                self.assertAlmostEqual(actual, expected)
            c = f * c + i * g
            h = o * math.tanh(c)
            self.assertAlmostEqual(new_c, c)
            self.assertAlmostEqual(new_h, h)

    def test_bptt_against_independent_finite_differences_for_every_parameter(self):
        # Repeated tokens, unequal lengths and a first word at a later position
        # exercise accumulation, both recurrent paths and otherwise unused gates.
        data = TRAIN + [(("请", "名额", "请", "席位", "请"), 0), (("敬",), 1)]
        for kind in ("RNN", "LSTM"):
            for steps in (0, 11):
                p, _ = train(kind, initial(kind, 5), data, steps, 0.25)
                loss, grad = objective(kind, p, data)

                def reference(params):
                    total = 0
                    for words, label in data:
                        z, _ = forward(kind, params, words)
                        total += math.log1p(math.exp(z if label == 0 else -z))
                    return total / len(data)

                self.assertAlmostEqual(loss, reference(p))
                self.assertEqual(set(p), set(grad))
                self.assertLess(lab["check_grad"](kind, p, data), 1e-7)
                eps = 1e-5
                for key in p:
                    with self.subTest(kind=kind, steps=steps, parameter=key):
                        plus = {**p, key: p[key] + eps}
                        minus = {**p, key: p[key] - eps}
                        estimate = (reference(plus) - reference(minus)) / (2 * eps)
                        self.assertAlmostEqual(grad[key], estimate, delta=1e-8)

    def test_first_cell_forget_gradient_zero_but_previous_token_learns(self):
        p = initial("LSTM")
        _, grad = objective("LSTM", p, [(("名额", "已满", "请"), 1)])
        self.assertEqual(grad["f.名额"], 0.0)
        for key in ("g.名额", "f.已满", "f.u", "g.u", "i.u", "o.u"):
            self.assertGreater(abs(grad[key]), 1e-10)

    def test_real_updates_loss_and_new_combinations(self):
        for kind, n, expected in (("RNN", 10, 0.01688), ("LSTM", 34, 0.02379)):
            start = initial(kind)
            self.assertEqual(len(start), n)
            fitted, curve = train(kind, start, TRAIN, lab["STEPS"], lab["RATE"])
            self.assertEqual(start, initial(kind))
            self.assertNotEqual(start["g.u"], fitted["g.u"])
            self.assertLess(curve[-1][1], curve[0][1] / 10)
            self.assertAlmostEqual(objective(kind, fitted, PROBE, False)[0], expected, places=5)
            self.assertEqual([int(p > 0.5) for p in probabilities(kind, fitted, PROBE)], [1, 0, 1, 0])
            self.assertEqual((fitted, curve), train(kind, initial(kind), TRAIN, 160, 0.4))
        first, _ = train("RNN", initial("RNN"), TRAIN, 1, 0.4)
        self.assertAlmostEqual(first["g.u"], 0.5031322, places=7)

    def test_ablations_and_hand_example(self):
        for kind in ("RNN", "LSTM"):
            fit, _ = train(kind, initial(kind), TRAIN, 160, 0.4)
            zero_u = {k: 0.0 if k.endswith(".u") else v for k, v in fit.items()}
            q = probabilities(kind, zero_u, PROBE)
            if kind == "RNN":
                self.assertEqual(len(set(q)), 1)
            else:
                self.assertAlmostEqual(q[0] - q[1], 0.77057, delta=1e-5)
                _, trace = forward(kind, fit, ("名额", "已满", "请"))
                self.assertAlmostEqual(trace[-1][3], 0.90545, places=5)
                self.assertAlmostEqual(trace[-1][-1], 0.85648, places=5)
            self.assertNotAlmostEqual(probabilities(kind, fit, [(("请",), 0)])[0], 0.5)

    def test_invalid_inputs_and_numerical_extremes(self):
        p = initial("LSTM")
        for words in ((), ("未见词",)):
            with self.assertRaises(ValueError):
                forward("LSTM", p, words)
        for steps, rate in ((-1, 0.4), (2, -1), (1.5, 0.5), (1001, 0.4)):
            with self.assertRaises(ValueError):
                train("LSTM", p, TRAIN, steps, rate)
        for bias in (-1000, 1000):
            loss, grad = objective("LSTM", {**p, "d": bias}, TRAIN)
            self.assertTrue(math.isfinite(loss))
            self.assertTrue(all(math.isfinite(g) for g in grad.values()))


if __name__ == "__main__":
    unittest.main()
