"""Validate source-reading and illustrated Chinese paper routes after MkDocs builds."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = Path("site")
GROUPS = {
    "statistics": ("shannon", "church-hanks", "brown"),
    "chinese-data": ("chinese-treebank", "emerson"),
    "neural": ("bengio", "mikolov", "vaswani", "bert"),
    "evaluation": ("bleu", "factscore"),
}

class Page(HTMLParser):
    def __init__(self, slug):
        super().__init__()
        self.slug = slug
        self.ids = set()
        self.links = []
        self.figures = []
        self.in_article = False
        self.order = []
        self.rows = {}
        self.pair = None
        self.depth = 0
        self.feed((SITE / slug / "index.html").read_text())
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.in_article = True
        if not self.in_article:
            return
        ident = attrs.get("id")
        if ident:
            assert ident not in self.ids, (self.slug, ident)
            self.ids.add(ident)
            self.order.append(ident)
        classes = attrs.get("class", "").split()
        if "cl-parallel-pair" in classes:
            assert ident and not self.pair, (self.slug, ident)
            self.pair = ident
            self.rows[ident] = []
        if self.pair:
            if tag == "div":
                self.depth += 1
            if "cl-parallel-pane" in classes:
                self.rows[self.pair].append([attrs["lang"], 0, 0])
            if tag == "math":
                pane = self.rows[self.pair][-1]
                pane[1] += 1
                pane[2] += int(attrs.get("display") == "block")
        if tag == "a" and attrs.get("href"):
            self.links.append(urljoin("/" + self.slug + "/", unquote(attrs["href"])))
        if tag in ("img", "svg") or (tag == "figure"):
            self.figures.append((tag, attrs))
    def handle_endtag(self, tag):
        if tag == "div" and self.pair:
            self.depth -= 1
            if self.depth == 0:
                self.pair = None
        if tag == "article":
            self.in_article = False

home = Page("paper-guides")
for track in ("paper-analysis", "paper-chinese"):
    assert f"/{track}/" in home.links
    index = Page(track)
    for group, anchors in GROUPS.items():
        section = Page(f"{track}/{group}")
        for a in anchors:
            assert a in section.ids and f"/{track}/{group}/#{a}" in index.links, (track, group, a)
            other = "paper-chinese" if track == "paper-analysis" else "paper-analysis"
            assert f"/{other}/{group}/#{a}" in section.links, (track, group, a)
            assert f"/{track}/{group}/#{a}" in Page(f"papers/{group}").links, (track, group, a)
        for tag, attrs in section.figures:
            if tag == "img":
                assert attrs.get("alt"), (track, group, attrs)
                local = urlsplit(urljoin("/"+section.slug+"/", unquote(attrs["src"])))
                if not local.netloc:
                    assert (SITE / local.path.lstrip("/")).is_file(), local.path
        if track == "paper-chinese":
            assert sum(tag == 'img' for tag, _ in section.figures) == len(anchors), group
for slug, end, original in (
    ("bert-translation", 6, "https://aclanthology.org/N19-1423.pdf"),
    ("factscore-translation", 3, "https://aclanthology.org/2023.emnlp-main.741.pdf"),
):
    url = f"paper-chinese/{slug}"
    translation = Page(url)
    assert {"abstract", *(f"sec-{i}" for i in range(1, end + 1))} <= translation.ids
    assert "https://creativecommons.org/licenses/by/4.0/" in translation.links
    assert original in translation.links
    assert f"/{url}/" in Page("paper-chinese").links
    assert any(tag == "img" and attrs.get("alt") for tag, attrs in translation.figures)
print("Verified 22 cross-linked paper tracks, 11 diagrams and two Chinese translation routes")


def check_readers():
    """The public index leads directly to readers, never to a format chooser."""
    home = Page("paper-library")
    routes = [link for link in home.links if link.startswith("/paper-parallel/")]
    assert routes == ["/paper-parallel/bert/", "/paper-parallel/factscore/"]
    assert "/paper-guides/" in home.links
    assert "/paper-classics/#source-guides" in home.links
    assert "source-guides" in Page("paper-classics").ids
    for guide in ("transformer", "gpt3"):
        assert f"/paper-classics/reading/{guide}/" in home.links
    for slug, count, figures, tables in (("bert", 66, 2, 8), ("factscore", 83, 3, 6)):
        data = json.loads(Path(f"tools/paper_parallel_data/{slug}.json").read_text(encoding="utf-8"))
        page = Page(f"paper-parallel/{slug}")
        assert data["source"] in page.links
        assert "https://creativecommons.org/licenses/by/4.0/" in page.links
        assert "/paper-library/" in page.links
        expected = [f'{s["id"]}-pair-{i}' for s in data["sections"] for i in range(1, len(s["pairs"]) + 1)]
        assert len(expected) == count and [k for k in page.rows if k.startswith(("sec-", "abstract-", "limitations-"))] == expected
        for key, panes in page.rows.items():
            assert [p[0] for p in panes] == ["en", "zh-CN"], (slug, key)
        assert {s["id"] + "-lesson" for s in data["sections"]} <= page.ids
        refs = {f"figure-{i}" for i in range(1, figures + 1)} | {f"table-{i}" for i in range(1, tables + 1)}
        assert set(data["originals"]) == refs
        images = set()
        for tag, attrs in page.figures:
            if tag != "img":
                continue
            assert attrs["alt"]
            url = urlsplit(urljoin(f"/paper-parallel/{slug}/", unquote(attrs["src"])))
            assert not url.netloc and (SITE / url.path.lstrip("/")).is_file()
            images.add(url.path)
        for ref, item in data["originals"].items():
            assert "original-" + ref in page.ids
            assert f'{data["source"]}#page={item["page"]}' in page.links
            assert f'/assets/images/paper-originals/{slug}/{item["file"]}' in images
        for section in data["sections"]:
            for i, pair in enumerate(section["pairs"], 1):
                key = f'{section["id"]}-pair-{i}'
                for ref in pair.get("originals", []):
                    assert page.order[page.order.index(key) + 1] == "original-" + ref
        if slug == "bert":
            image_tags = [attrs for tag, attrs in page.figures if tag == "img"]
            assert len(image_tags) == 11 and image_tags[0]["src"].endswith("/figure-1.png")
            assert image_tags[0].get("loading", "eager") == "eager"
            assert all(a.get("loading") == "lazy" for a in image_tags[1:])
            assert all(int(a["width"]) > 0 and int(a["height"]) > 0 for a in image_tags)
            for a in image_tags:
                original = next((i for i in data["originals"].values() if a["src"].endswith("/" + i["file"])), None)
                if original:
                    assert (int(a["width"]), int(a["height"])) == (original["width"], original["height"])
            assert page.order[page.order.index("sec-3-1-pair-4") + 1] == "mlm-80-10-10"
            assert page.order.index("original-table-8") < page.order.index("sec-3-1-pair-5")
            for anchor, minimum in (("footnote-3-pair", 3), ("sec-4-1-pair-2", 3),
                                    ("sec-4-2-pair-2", 5), ("sec-4-3-pair-2", 3)):
                assert all(p[1] >= minimum for p in page.rows[anchor]), anchor
        else:
            assert all(p[2] == 2 for p in page.rows["sec-3-1-pair-5"])
            assert page.order[page.order.index("sec-3-1-pair-5") + 1] == "sec-3-1-lesson"
        print(f"Verified {slug}: {count} paragraph pairs, {len(refs)} originals and native formulas")


check_readers()
