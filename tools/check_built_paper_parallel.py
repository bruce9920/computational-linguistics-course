"""Verify that generated source and translation pairs survive rendering as adjacent panes."""
from html.parser import HTMLParser
from pathlib import Path
import json

from render_paper_parallel import DATA, PAPERS, ROOT, render

SITE = ROOT / "site"


class Article(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.rows = {}
        self.level = 0
        self.current = None
        self.credits = []
        self.lessons = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        classes = attrs.get("class", "").split()
        if tag == "a":
            self.credits.append(attrs.get("href", ""))
        if tag == "h3":
            self.lessons.add(attrs.get("id"))
        if tag != "div":
            return
        if "cl-parallel-pair" in classes:
            assert not self.current and attrs["id"] not in self.rows
            self.current = attrs["id"]
            self.rows[self.current] = []
            self.level = 0
        if self.current:
            self.level += 1
            if "cl-parallel-pane" in classes:
                self.rows[self.current].append(attrs.get("lang"))

    def handle_endtag(self, tag):
        if tag == "div" and self.current:
            self.level -= 1
            if not self.level:
                self.current = None


for slug, meta in PAPERS.items():
    data = json.loads((DATA / (slug + ".json")).read_text())
    assert (ROOT / "docs/paper-parallel" / (slug + ".md")).read_text() == render(slug, data)
    p = Article(SITE / "paper-parallel" / slug / "index.html")
    assert meta["pdf"] in p.credits
    assert "https://creativecommons.org/licenses/by/4.0/" in p.credits
    expected = {f'{s["id"]}-pair-{n}': ["en", "zh-CN"] for s in data["sections"]
                for n in range(1, len(s["pairs"]) + 1)}
    assert p.rows == expected
    assert {f'{s["id"]}-lesson' for s in data["sections"]} <= p.lessons
    print(f"Verified {slug}: {len(p.rows)} side-by-side pairs and {len(data['sections'])} lessons.")
