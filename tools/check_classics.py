"""Check the twenty-paper syllabus extension without assuming every paper is licensed alike."""
from html.parser import HTMLParser
import re
from pathlib import Path
from urllib.parse import urlsplit, urljoin, unquote

SITE = Path("site")
SLUGS = (
    "shannon", "harris", "chomsky", "church", "penn-treebank", "ibm-mt",
    "maxent", "crf", "bleu", "wordnet", "lda", "word2vec", "glove",
    "lstm", "seq2seq", "bahdanau", "transformer", "gpt3", "instructgpt",
)

# Existing on-page links must not regress to a summary or a bare PDF.
MIN_PAIRED_ROWS = {"church": 45, "bleu": 70, "ibm-mt": 32, "maxent": 40, "glove": 80, "penn-treebank": 85}



class Article(HTMLParser):
    def __init__(self, route):
        super().__init__(convert_charrefs=True)
        self.route = route
        self.in_article = False
        self.hrefs = []
        self.images = []
        self.pairs = 0
        self.h1 = 0
        self.math = 0
        self.edit = False
        self.rights_notice = False
        self.guide_record = False
        self.feed((SITE / route / "index.html").read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article":
            self.in_article = True
        if not self.in_article:
            return
        if tag == "h1":
            self.h1 += 1
        if tag == "math":
            self.math += 1
        if "cl-parallel-pair" in (a.get("class") or "").split():
            self.pairs += 1
        if "md-content__button" in (a.get("class") or "").split():
            self.edit = True
        if tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        if tag == "aside" and "paper-rights-notice" in (a.get("class") or "").split():
            self.rights_notice = True
        if tag == "div" and "paper-guide-record" in (a.get("class") or "").split():
            self.guide_record = True
        if tag == "img":
            self.images.append(a)

    def handle_endtag(self, tag):
        if tag == "article":
            self.in_article = False

    def normalized(self, href):
        url = urljoin("https://course.test/" + self.route + "/", href)
        return urlsplit(url)


def main():
    home = Article("paper-library")
    assert "/paper-classics/" in [home.normalized(h).path for h in home.hrefs]
    assert home.rights_notice
    index = Article("paper-classics")
    entries = [index.normalized(h).path for h in index.hrefs]
    assert index.rights_notice
    expected = [f"/paper-classics/reading/{slug}/" for slug in SLUGS]
    assert sorted(p for p in entries if p.startswith("/paper-classics/reading/")) == sorted(expected)
    assert entries.count("/paper-parallel/bert/") == 1
    assert "/paper-parallel/factscore/" in entries and "/paper-library/" in entries
    pairs, math, originals = 0, 0, 0
    for slug in SLUGS:
        page = Article(f"paper-classics/reading/{slug}")
        assert page.rights_notice and any("issues/new?title=" in h for h in page.hrefs), slug
        assert page.h1 == 1 and not page.edit, (slug, "missing/duplicate title or edit control")
        urls = [page.normalized(h) for h in page.hrefs]
        assert any(u.scheme == "https" and u.netloc not in {
            "course.test", "creativecommons.org", "github.com",
        } for u in urls), (slug, "no original external source")
        assert "/paper-classics/" in [u.path for u in urls], (slug, "no index return")
        assert page.guide_record == (slug not in MIN_PAIRED_ROWS), (slug, "guide source record")
        if page.guide_record:
            assert page.pairs <= 2, (slug, "guide uses more than brief original excerpts")
        for img in page.images:
            u = page.normalized(img["src"])
            if u.netloc == "course.test":
                assert (SITE / unquote(u.path).lstrip("/")).is_file(), (slug, u.path)
                if "/paper-originals/" in u.path or "/classics/glove/" in u.path:
                    assert not page.guide_record, (slug, "original image embedded in a guide")
                    originals += 1
            assert img.get("alt"), (slug, img)
        assert page.pairs >= MIN_PAIRED_ROWS.get(slug, 0), (slug, page.pairs)
        pairs += page.pairs
        math += page.math
    assert pairs >= 81 and math >= 272 and originals == 42
    print(f"Verified 20 syllabus titles, 19 study pages; {pairs} parallel blocks, {math} MathML, {originals} original graphics.")


if __name__ == "__main__":
    main()
