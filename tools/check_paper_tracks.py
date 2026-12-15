"""Validate source-reading and illustrated Chinese paper routes after MkDocs builds."""
from html.parser import HTMLParser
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
        if tag == "a" and attrs.get("href"):
            self.links.append(urljoin("/" + self.slug + "/", unquote(attrs["href"])))
        if tag in ("img", "svg") or (tag == "figure"):
            self.figures.append((tag, attrs))
    def handle_endtag(self, tag):
        if tag == "article": self.in_article = False

home = Page("paper-library")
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
