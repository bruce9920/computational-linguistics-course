"""Keep the browser editor and downloadable versions of the later labs in sync."""
from html import unescape
from pathlib import Path
import re
import subprocess
import sys
import unittest

DOCS = Path(__file__).resolve().parents[1] / "docs"
EDITOR = re.compile(r'<textarea\b[^>]*data-text-code[^>]*>(.*?)</textarea>', re.S)


class LaterCourseLabs(unittest.TestCase):
    def test_rendered_lesson_sources_and_offline_examples(self):
        expected = (
            "正类 F1 0.5", "0.6298", "0.2401", "0.6652", "1.8509",
            "1.25", "0.27", "1/5", "-3.2", "4.1283", "0.571",
        )
        for day, result in enumerate(expected, start=14):
            with self.subTest(day=day):
                lesson, = DOCS.glob(f"{day}-*.md")
                script = DOCS / "assets" / "labs" / (lesson.stem + ".py")
                text = lesson.read_text(encoding="utf-8")
                code, = EDITOR.findall(text)
                self.assertEqual(unescape(code).strip(), script.read_text(encoding="utf-8").strip())
                self.assertIn("data-cl-quiz", text)
                self.assertIn("??? note", text)
                run = subprocess.run(
                    [sys.executable, str(script)], check=True, capture_output=True,
                    text=True, encoding="utf-8", timeout=10,
                )
                self.assertIn(result, run.stdout)
