"""Check that the published paper library routes reach all eleven worked readings."""
import re
from urllib.parse import unquote, urlsplit

from check_practice_index import Page, SITE


GROUPS = {
    "statistics": ("shannon", "church-hanks", "brown"),
    "chinese-data": ("chinese-treebank", "emerson"),
    "neural": ("bengio", "mikolov", "vaswani", "bert"),
    "evaluation": ("bleu", "factscore"),
}
REF_DOMAINS = {
    "aclanthology.org", "arxiv.org", "www.jmlr.org",
    "people.math.harvard.edu", "faculty.washington.edu",
}


def check():
    docs = SITE / "paper-library/index.html"
    readers = Page(docs)
    index = Page(SITE / "paper-guides/index.html")
    if "../paper-guides/" not in readers.hrefs or "../paper-library/" not in index.hrefs:
        raise SystemExit("Paper reading index and previous guides must link to each other")
    for anchor in ("first-reading", "paths", "record", "reading-formats", "_2", "_3", "_4", "_5"):
        if index.ids[anchor] != 1 or readers.ids[anchor] != 1:
            raise SystemExit(f"Paper library: missing or duplicate entry anchor {anchor}")
    for entry in ["index.html", "learning-guide/index.html", "22-paper-reading/index.html"]:
        lead = Page(SITE / entry)
        url = "paper-library/" if entry == "index.html" else "../paper-library/"
        if url not in lead.hrefs:
            raise SystemExit(f"{entry}: missing paper library entry")
    if "../22-paper-reading/" not in index.hrefs:
        raise SystemExit("Paper library must link back to Lesson 22")
    total = 0
    for slug, anchors in GROUPS.items():
        file = SITE / f"papers/{slug}/index.html"
        page = Page(file)
        html = file.read_text(encoding="utf-8")
        article = re.search(r"<article\b[^>]*>(.*?)</article>", html, flags=re.S)
        if not article:
            raise SystemExit(f"{slug}: no rendered article")
        # Article headings keep their source PDF links and their fold-out solutions.
        sections = re.split(r'(<h2 id="[^"]+">)', article[1])
        for anchor in anchors:
            headline = f'<h2 id="{anchor}">'
            if f"../papers/{slug}/#{anchor}" not in index.hrefs or page.ids[anchor] != 1 or headline not in sections:
                raise SystemExit(f"{slug}: missing paper shortcut or heading {anchor}")
            section = sections[sections.index(headline) + 1]
            refs = [urlsplit(unquote(s)) for s in re.findall(r'href="(https://[^"]+)"', section)]
            if not any(ref.hostname in REF_DOMAINS and ref.fragment.startswith("page=") for ref in refs):
                raise SystemExit(f"{slug}#{anchor}: no located primary PDF")
            originals = {
                ref._replace(fragment="").geturl()
                for ref in refs if ref.hostname in REF_DOMAINS and ref.fragment.startswith("page=")
            }
            if not originals.intersection(index.hrefs):
                raise SystemExit(f"{slug}#{anchor}: no direct PDF link from the paper library index")
            if section.count("<details") < 2 or "迁移题核对" not in section:
                raise SystemExit(f"{slug}#{anchor}: missing the optional depth or worked transfer answer")
            total += 1
        if "../../paper-library/" not in page.hrefs:
            raise SystemExit(f"{slug}: missing way back to the reading index")
    print(f"Verified paper-library entries, located originals and worked answers for {total} readings")


if __name__ == "__main__":
    check()
