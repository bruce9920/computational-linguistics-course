"""Regression checks for the five-minute entry and the original classroom control."""
import re
import unittest
from pathlib import Path

from src.linguistics.genre_confounding import comparison, weighted_mean

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
START = (DOCS / "start-here.md").read_text(encoding="utf-8")


class FirstExperiment(unittest.TestCase):
    def test_interactive_entry_points(self):
        url = "https://bruce9920.github.io/computational-linguistics-course/"
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        homepage = (DOCS / "index.md").read_text(encoding="utf-8")
        self.assertIn("[5 分钟做第一个汉语实验](start-here.md)", homepage)
        for slug in ("start-here", "01-introduction", "course-outline",
                     "notebooks", "exercises", "projects"):
            self.assertIn(f"]({url}{slug}/)", readme)
            self.assertTrue((DOCS / (slug + ".md")).is_file())

    def test_design_widget_matches_lesson_one(self):
        def widget(md):
            match, = re.findall(r'<div class="cl-widget" data-cl-widget="day1-design">.*?\n</div>', md, re.S)
            return match

        original = (DOCS / "01-introduction.md").read_text(encoding="utf-8")
        self.assertEqual(widget(START), widget(original))
        for mode in ("unmatched", "matched"):
            self.assertIn(f'data-cl-design="{mode}"', widget(START))
            row = comparison(mode)
            self.assertIn(f'{row["museum_b"]:g} − {row["museum_a"]:g} = {row["difference"]:g}', START)

    def test_transfer_and_repair_routes(self):
        weights = {"exhibits": 8, "visitor_info": 2}
        a, b = [weighted_mean(k, weights) for k in ("museum_a", "museum_b")]
        self.assertAlmostEqual(b - a, 2)
        self.assertIn(f"乙馆 {b:g} 字，甲馆 {a:g} 字", START)
        self.assertEqual(re.findall('data-correct="(.)"', START), ["B", "A", "B"])
        targets = re.findall(r'<a class="cl-repair" href="#([^"]+)">', START)
        self.assertEqual(len(set(targets)), 3)
        for target in targets:
            self.assertIn("{ #" + target + " }", START)
        self.assertIn("纸笔核对", START)
