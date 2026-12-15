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
        self.assertIn("[进入第一讲](01-introduction.md){ .md-button .md-button--primary }",
                      (DOCS / "index.md").read_text())

    def test_preserved_classroom_widget(self):
        lesson = (DOCS / "01-introduction.md").read_text()
        self.assertIn('id="genre-experiment"', lesson)
        self.assertIn("01-introduction.md#genre-experiment", (DOCS / "notebooks.md").read_text())
        widget, = re.findall(r'<div class="cl-widget" data-cl-widget="day1-design">.*?\n</div>', lesson, re.S)
        for mode in ("unmatched", "matched"):
            self.assertIn(f'data-cl-design="{mode}"', widget)
        self.assertIn(f'>+{comparison("unmatched")["difference"]:g}</strong>', widget)
        self.assertAlmostEqual(comparison("matched")["difference"], 2.0)
