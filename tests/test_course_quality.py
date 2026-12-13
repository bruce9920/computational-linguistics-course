"""Tests for the Day 01/02 lessons and the course's published artifacts."""
import ast
import csv
import json
import re
import unittest
from pathlib import Path

from src.linguistics.genre_confounding import comparison, weighted_mean
from src.grammar.recursive_np import NOUNS, group_np, surface, rule_counts

ROOT = Path(__file__).resolve().parents[1]
LESSONS = [ROOT / "docs" / f"{n:02d}-{slug}.md" for n,slug in
           [(1,"introduction"),(2,"formalization"),(3,"corpus-design")]]

class ResearchDesignTests(unittest.TestCase):
    def test_confounded_and_matched_means(self):
        a, b = comparison("unmatched"), comparison("matched")
        self.assertAlmostEqual(a["museum_a"],14.4)
        self.assertAlmostEqual(a["museum_b"],23.6)
        self.assertAlmostEqual(a["difference"],9.2)
        self.assertAlmostEqual(b["museum_a"],18.0)
        self.assertAlmostEqual(b["museum_b"],20.0)
        self.assertAlmostEqual(b["difference"],2.0)
        with self.assertRaises(ValueError):
            weighted_mean("museum_a", {"exhibits": -1})

    def test_np_hierarchies(self):
        for size in range(2,6):
            words=NOUNS[:size]
            self.assertEqual(surface(words), "的".join(words))
            for direction in ("left","right"):
                structure=group_np(words,direction)
                self.assertEqual(structure.replace("[","").replace("]","").replace(" ",""),
                                 surface(words))
            self.assertEqual(rule_counts(words)["recursive_NP"],size-1)
            self.assertEqual(rule_counts(words)["NP_to_N"],size)
        self.assertNotEqual(group_np(NOUNS[:3],"left"),group_np(NOUNS[:3],"right"))
        with self.assertRaises(ValueError):
            group_np(NOUNS[:2],"middle")

class PublicationTests(unittest.TestCase):
    def test_all_figures_and_wired_widgets_exist(self):
        js=(ROOT/"docs/javascripts/course-interactions.js").read_text(encoding="utf-8")
        for page in LESSONS:
            text=page.read_text(encoding="utf-8")
            for image in re.findall(r"!\[[^\]]*\]\(([^)]+)\)",text):
                if not image.startswith(("http:","https:")):
                    self.assertTrue((page.parent/image).exists(),image)
            for key in re.findall(r'data-cl-widget="([^"]+)"',text):
                self.assertIn('data-cl-widget="'+key+'"',js,f"Unwired widget {key}")
            self.assertIn('data-cl-quiz',text)
            self.assertNotRegex(text,r":material-[\w-]+:")

    def test_math_fences_and_latex(self):
        for page in LESSONS:
            text=page.read_text(encoding="utf-8")
            self.assertEqual(len(re.findall(r"(?m)^\$\$$",text))%2,0,page.name)
        lesson=LESSONS[1].read_text(encoding="utf-8")
        self.assertIn(r"\text{的}",lesson)
        self.assertNotIn(r"\ 的\ NP",lesson)
        config=(ROOT/"mkdocs.yml").read_text(encoding="utf-8")
        self.assertIn("pymdownx.arithmatex",config)
        self.assertIn("hooks/render_math.py", config)
        self.assertNotIn("mathjax@", config)

    def test_published_notebooks_have_valid_code(self):
        for notebook in sorted((ROOT/"notebooks").glob("*.ipynb")):
            data=json.loads(notebook.read_text(encoding="utf-8"))
            self.assertEqual(data["nbformat"],4)
            for cell in data["cells"]:
                if cell["cell_type"]=="code":
                    ast.parse("".join(cell["source"]),filename=str(notebook))


    def test_desktop_ui_stylesheet_is_registered(self):
        config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        stylesheet = ROOT / "docs/stylesheets/desktop-ui.css"
        self.assertIn("stylesheets/desktop-ui.css", config)
        self.assertTrue(stylesheet.exists())
        css = stylesheet.read_text(encoding="utf-8")
        self.assertIn("@media screen and (min-width: 1280px)", css)
        self.assertIn("@media screen and (min-width: 1600px)", css)
        self.assertIn('[data-md-color-scheme="slate"]', css)
        self.assertIn("prefers-reduced-motion", css)

    def test_browser_demo_ids_match_csv(self):
        with (ROOT/"datasets/day03_demo.csv").open(encoding="utf-8",newline="") as f:
            ids={row["doc_id"] for row in csv.DictReader(f)}
        script=(ROOT/"docs/javascripts/course-interactions.js").read_text(encoding="utf-8")
        block=script.split("function initDay3Draw(root) {",1)[1].split("const countInput =",1)[0]
        browser_ids=set(re.findall(r'"([NAS]\d{2})"',block))
        self.assertEqual(browser_ids,ids)

if __name__=="__main__":
    unittest.main()
