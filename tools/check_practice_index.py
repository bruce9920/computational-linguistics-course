"""Verify that the published experiment index lands on working controls."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.hrefs = set()
        self.editors = set()
        self.labels = set()
        self.has_run = False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "a" and "href" in attrs:
            self.hrefs.add(attrs["href"])
        if tag == "textarea" and "data-text-code" in attrs:
            self.editors.add(attrs.get("id"))
        if tag == "label" and "for" in attrs:
            self.labels.add(attrs["for"])
        if tag == "button" and "data-text-run" in attrs:
            self.has_run = True


def check():
    directory = Page(SITE / "notebooks/index.html")
    aliases = {"_1", "notebook", "_2", "1424", "_3", "_4"}
    starts = {"interactive", "browser-python", "downloads", "python-04-09", "python-10-13"}
    diagrams = {
        "01-introduction": {"genre-experiment"},
        "02-formalization": {"np-recursion"},
        "03-corpus-design": {"sampling-demo"},
        "model-visual-lab": {"mlp", "cnn"},
        "attention-visual-lab": {"map"},
    }
    for anchor in aliases | starts:
        if directory.ids[anchor] != 1:
            raise SystemExit(f"Missing or duplicate experiment index anchor: {anchor}")

    count = 0
    for n in range(4, 25):
        lesson, = (ROOT / "docs").glob(f"{n:02d}-*.md")
        editor = f"day{n}-editor"
        href = f"../{lesson.stem}/#{editor}"
        page = Page(SITE / lesson.stem / "index.html")
        if (href not in directory.hrefs or page.ids[editor] != 1
                or editor not in page.editors or editor not in page.labels or not page.has_run):
            raise SystemExit(f"Missing editor link, editor label, or run control: {href}")
        count += 1

    for slug, anchors in diagrams.items():
        page = Page(SITE / slug / "index.html")
        for anchor in anchors:
            if f"../{slug}/#{anchor}" not in directory.hrefs or page.ids[anchor] != 1:
                raise SystemExit(f"Missing diagram entry: {slug}#{anchor}")

    prefix = "/bruce9920/computational-linguistics-course/blob/main/"
    paths = set()
    for href in directory.hrefs:
        url = urlsplit(href)
        if url.hostname != "github.com" or not url.path.startswith(prefix):
            continue
        relative = url.path.removeprefix(prefix)
        if re.match(r"^(notebooks/.+\.ipynb|src/.+\.py)$", relative):
            if not (ROOT / relative).is_file():
                raise SystemExit(f"Missing repository source or notebook: {relative}")
            paths.add(relative)
    expected = {
        "src/linguistics/ambiguity_demo.py",
        "src/linguistics/genre_confounding.py",
        "notebooks/02-formal-grammar.ipynb",
        "notebooks/02-recursive-np.ipynb",
        "notebooks/03-corpus-lab.ipynb",
        "notebooks/04-text-computing.ipynb",
    }
    if missing := expected - paths:
        raise SystemExit(f"Missing original notebook or source links: {sorted(missing)}")
    print(f"Verified {count} Python editor routes, {sum(map(len, diagrams.values()))} diagrams, "
          f"{len(paths)} files and {len(aliases)} historical anchors")


if __name__ == "__main__":
    check()
