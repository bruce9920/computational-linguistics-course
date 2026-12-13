"""Sanity tests for the course's runnable Python demos."""

import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(relative_path, module_name):
    spec = importlib.util.spec_from_file_location(module_name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


day1 = load_module("src/linguistics/ambiguity_demo.py", "ambiguity_demo")
fsa = load_module("src/automata/finite_state_lexicon.py", "finite_state_lexicon")
cfg = load_module("src/grammar/cfg_generator.py", "cfg_generator")


class CourseDemoTests(unittest.TestCase):
    def test_day1_ambiguity(self):
        for item in day1.INTERPRETATIONS.values():
            self.assertEqual(day1.analyze(item["context"]), item)
            self.assertEqual("".join(item["tokens"]), day1.AMBIGUOUS_TEXT)

    def test_fsa_acceptance_and_rejection(self):
        for word in ["cat", "cats", "dog", "dogs", "book", "books"]:
            self.assertTrue(fsa.recognize(word)[0], word)
        for word in ["", "dogss", "cars", "catx", "booksx"]:
            self.assertFalse(fsa.recognize(word)[0], word)

    def test_cfg_generated_output(self):
        import random
        rng = random.Random(42)
        for _ in range(50):
            sentence = cfg.generate("S", cfg.GRAMMAR, rng)
            self.assertIsInstance(sentence, str)
            self.assertTrue(sentence)
            self.assertIn("阅读", sentence) if "阅读" in sentence else self.assertIn("研究", sentence)


if __name__ == "__main__":
    unittest.main()
