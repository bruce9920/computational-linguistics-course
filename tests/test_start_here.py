"""Ensure the core first lesson remains discoverable without a standalone teaser."""
import re
import unittest
from pathlib import Path

from src.linguistics.genre_confounding import comparison


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


class IntroEntry(unittest.TestCase):
    def test_start_page_removed_from_public_routes(self):
        self.assertFalse((DOCS / "start-here.md").exists())
        for d in [ROOT / "mkdocs.yml", ROOT / "README.md", *DOCS.rglob("*.md")]:
            self.assertNotIn("start-here", d.read_text(), d)

    def test_lesson_one_is_primary(self):
        home = (DOCS / "index.md").read_text()
        primary_targets = re.findall(r"\[[^\]\n]+\]\(([^)]+)\)\{ \.md-button \.md-button--primary \}", home)
        self.assertEqual(primary_targets, ["01-introduction.md"])

    def test_sample_lands_in_the_full_lesson(self):
        home = (DOCS / "index.md").read_text()
        lesson = (DOCS / "01-introduction.md").read_text()
        self.assertIn("(01-introduction.md#try-ambiguity)", home)
        self.assertIn('id="try-ambiguity"', lesson)
        self.assertIn('data-cl-widget="ambiguity"', lesson)

    def test_preserved_classroom_widget(self):
        lesson = (DOCS / "01-introduction.md").read_text()
        self.assertIn('id="genre-experiment"', lesson)
        self.assertIn("01-introduction.md#genre-experiment", (DOCS / "notebooks.md").read_text())
        widget, = re.findall(r'<div class="cl-widget" data-cl-widget="day1-design">.*?\n</div>', lesson, re.S)
        for mode in ("unmatched", "matched"):
            self.assertIn(f'data-cl-design="{mode}"', widget)
        self.assertIn(f'>+{comparison("unmatched")["difference"]:g}</strong>', widget)
        self.assertAlmostEqual(comparison("matched")["difference"], 2.0)
