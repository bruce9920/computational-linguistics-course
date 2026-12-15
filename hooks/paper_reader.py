"""Render the approved paper readings into the normal, fully static course pages.

One record is one English paragraph or list item, its translation and optional
in-place notes. The Markdown/MathML pipeline runs after this hook. There is no
client-side fetch, reordering, PDF viewer or JS dependency for the reader.
"""
from html import escape
import json
from pathlib import Path
import re

from mkdocs.utils import get_relative_url

DATA = Path(__file__).resolve().parents[1] / "tools" / "paper_parallel_data"
MARKER = "<!-- paper-reader -->"


def source(text):
    """Protect prompt placeholders, numbered items and literal dollar amounts."""
    text = escape(text.strip(), quote=False)
    text = re.sub(r"^(\d+)\. ", r"\1\. ", text)
    return text.replace(r"\$", "&#36;")


def row(key, en, zh, label):
    if not re.search("[a-zA-Z]", en) or not re.search("[\u3400-\u9fff]", zh):
        raise ValueError(f"Missing bilingual text at {key}")
    return f'''<div class="cl-parallel-pair" id="{key}" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#{key}">{label}</a> · 英文原文</p>

{source(en)}

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

{source(zh)}

</div>

</div>'''


def original(slug, paper, key, page_url):
    item = paper["originals"][key]
    url = get_relative_url(f'assets/images/paper-originals/{slug}/{item["file"]}', page_url)
    title = escape(item["name"])
    page = item["page"]
    wide = " wide-source" if item["wide"] else ""
    note = escape(item["note"])
    return f'''<figure class="paper-original{wide}" id="original-{key}" aria-labelledby="caption-{key}">
<div class="source-label"><strong>论文原件 · {title}</strong><a href="{paper['source']}#page={page}">PDF 第 {page} 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="{title}原件，宽图表可横向滑动">
<img src="{url}" width="{item['width']}" height="{item['height']}" alt="{title}和英文原注。{note}">
</div>
<figcaption id="caption-{key}"><b>中文阅读提示：</b>{note}</figcaption>
</figure>'''


def note(key, text, figure=None, check=None):
    body = [f'<div class="paper-lesson" id="{key}" markdown="block">',
            '<div class="lesson-label">课程讲解</div>', text]
    if figure:
        body.append(f'''<figure class="course-drawing" markdown="span">
![{figure["figure_alt"]}](../assets/paper-chinese/{figure["figure"]})
<figcaption>课程自绘示意图</figcaption>
</figure>''')
    if check:
        question, solution = map(escape, check)
        body.append(f'<details><summary>{question}</summary><p>{solution}</p></details>')
    body.append("</div>")
    return "\n\n".join(body)


def reading(slug, page_url):
    paper = json.loads((DATA / f"{slug}.json").read_text(encoding="utf-8"))
    seen, emitted, parts = set(), [], []
    for section in paper["sections"]:
        sid, pairs = section["id"], section["pairs"]
        if not re.fullmatch(r"[a-z0-9-]+", sid) or sid in seen or not pairs:
            raise ValueError(f"{slug}: missing or duplicate section {sid}")
        seen.add(sid)
        parts.append(f'## {section["title"]} {{ #{sid} }}')
        after = section.get("lessonAfter", len(pairs))
        if not 1 <= after <= len(pairs):
            raise ValueError(f"{slug}: misplaced lesson in {sid}")
        for n, pair in enumerate(pairs, 1):
            key = f"{sid}-pair-{n}"
            parts.append(row(key, pair["en"], pair["zh"], f"段 {n}"))
            if foot := pair.get("footnote"):
                num = foot["number"]
                parts.extend([
                    f'<div class="paper-footnote" id="original-footnote-{num}" markdown="block">',
                    f"**论文脚注 {num} · {foot['title']}**",
                    row(f"footnote-{num}-pair", foot["en"], foot["zh"], f"脚注 {num}"),
                    f"[对照 PDF 第 {foot['page']} 页]({paper['source']}#page={foot['page']})",
                    "</div>",
                ])
            for ref in pair.get("originals", []):
                emitted.append(ref)
                parts.append(original(slug, paper, ref, page_url))
            if pair.get("example") == "bert-mlm":
                example = (DATA / "bert-mlm.html").read_text(encoding="utf-8")
                emitted.append("table-8")
                parts.append(example.replace("<!-- original:table-8 -->",
                                             original(slug, paper, "table-8", page_url)))
            if text := pair.get("aside"):
                parts.append(note(f"{key}-note", text))
            if n == after:
                parts.append(note(f"{sid}-lesson", section["lesson"],
                                  section if section.get("figure") else None, pair.get("check")))
    if sorted(emitted) != sorted(paper["originals"]):
        raise ValueError(f"{slug}: original illustrations must each appear once")
    return "\n\n".join(parts)


def on_page_markdown(markdown, *, page, config, files):
    if MARKER not in markdown:
        return markdown
    path = Path(page.file.src_uri)
    if path.parent != Path("paper-parallel") or markdown.count(MARKER) != 1:
        raise ValueError(f"Unexpected paper marker in {path}")
    return markdown.replace(MARKER, reading(path.stem, page.url))
