"""Render the approved paper readings into the normal, fully static course pages.

One record is one English paragraph or list item, its translation and optional
in-place notes. The Markdown/MathML pipeline runs after this hook. There is no
client-side fetch, reordering, PDF viewer or JS dependency for the reader.
"""
from html import escape
import json
from pathlib import Path
import re
from xml.etree import ElementTree

from mkdocs.utils import get_relative_url

DATA = Path(__file__).resolve().parents[1] / "tools" / "paper_parallel_data"
MARKER = "<!-- paper-reader -->"
DRAWINGS = DATA.parents[1] / "docs" / "assets" / "paper-chinese"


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
    # Keep BERT's first source figure eager, including when arriving by chapter anchor.
    loading = ' loading="lazy" decoding="async"' if slug == "bert" and key != "figure-1" else ""
    return f'''<figure class="paper-original{wide}" id="original-{key}" aria-labelledby="caption-{key}">
<div class="source-label"><strong>论文原件 · {title}</strong><a href="{paper['source']}#page={page}">PDF 第 {page} 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="{title}原件，宽图表可横向滑动">
<img src="{url}" width="{item['width']}" height="{item['height']}" alt="{title}和英文原注。{note}"{loading}>
</div>
<figcaption id="caption-{key}"><b>中文阅读提示：</b>{note}</figcaption>
</figure>'''


def note(key, text, figure=None, check=None, *, lazy_figure=False):
    body = [f'<div class="paper-lesson" id="{key}" markdown="block">',
            '<div class="lesson-label">课程讲解</div>', text]
    if figure:
        img_attrs = ""
        if lazy_figure:
            svg = ElementTree.parse(DRAWINGS / figure["figure"]).getroot()
            width, height = int(svg.attrib["width"]), int(svg.attrib["height"])
            img_attrs = f'{{ loading="lazy" decoding="async" width="{width}" height="{height}" }}'
        body.append(f'''<figure class="course-drawing" markdown="span">
![{figure["figure_alt"]}](../assets/paper-chinese/{figure["figure"]}){img_attrs}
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
                                  section if section.get("figure") else None, pair.get("check"),
                                  lazy_figure=(slug == "bert")))
    if sorted(emitted) != sorted(paper["originals"]):
        raise ValueError(f"{slug}: original illustrations must each appear once")
    return "\n\n".join(parts)


READING_NOTICE = """<aside class="paper-rights-notice" markdown="block">

**学习交流与权利反馈。** 本栏仅为非商业学习交流整理。原文、图表和译文按各页标注的许可提供，本说明不额外限制原许可允许的使用。如发现内容涉嫌侵权，请通过[项目权利反馈](https://github.com/bruce9920/computational-linguistics-course/issues/new?title=%E8%AE%BA%E6%96%87%E5%86%85%E5%AE%B9%E6%9D%83%E5%88%A9%E5%8F%8D%E9%A6%88)联系维护者，附上页面链接及涉及的内容；核实后立即移除相关内容。反馈帖公开可见，请勿填写个人信息。

</aside>"""


def guide_record(data):
    links = [f'[原始发布记录]({data["source"]})']
    for doi in data.get("doi", ()):
        links.append(f'出版 DOI：[`{doi}`](https://doi.org/{doi})')
    if doi := data.get("preprint"):
        links.append(f'arXiv 预印本 DOI：[`{doi}`](https://doi.org/{doi})')
    return (
        '<div class="paper-guide-record" markdown="block">\n\n'
        f'**英文题名：** {data["title"]}（{data["year"]}）\n\n'
        + " · ".join(links) + "\n\n</div>"
    )


def on_page_markdown(markdown, *, page, config, files):
    path = Path(page.file.src_uri)
    if path.parent == Path("paper-classics/reading"):
        guides = json.loads((DATA / "guide-sources.json").read_text(encoding="utf-8"))
        if entry := guides.get(path.stem):
            header = re.search(r"^# .+$", markdown, flags=re.M)
            if not header:
                raise ValueError(f"No title in paper guide: {path}")
            i = header.end()
            markdown = markdown[:i] + "\n\n" + guide_record(entry) + markdown[i:]
    if MARKER in markdown:
        if path.parent != Path("paper-parallel") or markdown.count(MARKER) != 1:
            raise ValueError(f"Unexpected paper marker in {path}")
        markdown = markdown.replace(MARKER, reading(path.stem, page.url))
    if path.name in {"paper-library.md", "paper-guides.md"} or path.parts[0] in {
        "paper-classics", "paper-parallel"
    }:
        markdown = markdown.rstrip() + "\n\n" + READING_NOTICE + "\n"
    return markdown
