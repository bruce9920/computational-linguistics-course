"""Day 03 corpus lab tests."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.corpus.corpus_lab import read_corpus, stratified_sample, cohen_kappa, split_by_source

class Day03Tests(unittest.TestCase):
    def test_input_and_sampling(self):
        rows = read_corpus()
        self.assertEqual(len(rows), 12)
        sample = stratified_sample(rows, 2)
        self.assertEqual(len(sample), 6)
        self.assertEqual({g: sum(r["genre"] == g for r in sample)
                          for g in ("news","academic","social")},
                         {"news":2,"academic":2,"social":2})
        self.assertEqual(sample, stratified_sample(rows, 2))

    def test_kappa(self):
        rows = read_corpus()
        po, pe, k = cohen_kappa([r["annotator_a"] for r in rows],
                                [r["annotator_b"] for r in rows])
        self.assertAlmostEqual(po, 10/12)
        self.assertAlmostEqual(k, (po-pe)/(1-pe))
        self.assertEqual(cohen_kappa(["POS","NEG"], ["POS","NEG"])[2], 1)
        with self.assertRaises(ValueError):
            cohen_kappa(["POS"], ["POS"])

    def test_group_split(self):
        a,b = split_by_source(read_corpus())
        self.assertEqual(len(a)+len(b), 12)
        self.assertFalse({r["source_id"] for r in a} & {r["source_id"] for r in b})
