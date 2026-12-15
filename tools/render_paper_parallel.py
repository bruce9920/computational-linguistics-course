"""Render the peer-reviewed bilingual source data to static MkDocs pages."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DATA = ROOT / "tools" / "paper_parallel_data"

PAPERS = {
    "bert": {
        "authors": "Jacob Devlin、Ming-Wei Chang、Kenton Lee、Kristina Toutanova",
        "publication": "NAACL-HLT 2019，4171–4186",
        "year": 2019,
        "url": "https://aclanthology.org/N19-1423/",
        "pdf": "https://aclanthology.org/N19-1423.pdf",
        "reading": "../paper-analysis/neural.md#bert",
        "translation": "../paper-chinese/bert-translation.md",
        "alt": "三个阶段：选定计分位置、替换输入词、预测该位置原词。",
    },
    "factscore": {
        "authors": "Sewon Min、Kalpesh Krishna、Xinxi Lyu、Mike Lewis、Wen-tau Yih、Pang Wei Koh、Mohit Iyyer、Luke Zettlemoyer、Hannaneh Hajishirzi",
        "publication": "EMNLP 2023，12076–12100",
        "year": 2023,
        "url": "https://aclanthology.org/2023.emnlp-main.741/",
        "pdf": "https://aclanthology.org/2023.emnlp-main.741.pdf",
        "reading": "../paper-analysis/evaluation.md#factscore",
        "translation": "../paper-chinese/factscore-translation.md",
        "alt": "对比两种回答的有据程度和覆盖程度，区分两个不同分母。",
    },
}


def inline_markdown(s: str) -> str:
    """Preserve author text while letting the math and Markdown extensions render it."""
    return html.escape(s.strip(), quote=False)


def figure_markup(name: str, alt: str) -> list[str]:
    if not re.fullmatch(r"[a-z0-9-]+\.svg", name):
        raise ValueError("Unexpected diagram name")
    if not (DOCS / "assets/paper-chinese" / name).is_file():
        raise ValueError(f"Missing diagram: {name}")
    return [
        '<figure markdown="span">',
        f"![{alt}](../assets/paper-chinese/{name})",
        "<figcaption>课程自绘，用于理解论文；不是原论文图。</figcaption>",
        "</figure>",
        "",
    ]


def render(slug: str, data: dict) -> str:
    meta = PAPERS[slug]
    if data["source"].rstrip("/") not in {meta["pdf"], meta["url"].rstrip("/")}:
        raise ValueError(f"{slug}: inconsistent source edition")
    lines = [
        "---", "search:", "  boost: 0.25", "---", "",
        "# " + data["title"], "",
        "**材料范围：**" + data["scope"], "",
        f'**原作：** {meta["authors"]}，{meta["publication"]}。'
        f'[正式论文与 DOI]({meta["url"]}) · [原文 PDF]({meta["pdf"]})。'
        f'原文 © {meta["year"]} Association for Computational Linguistics；'
        "英文节选及非官方中译按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。"
        "本课重新对齐段落、排版和翻译，未收入部分见上方；授权材料不适用仓库根 MIT 许可。"
        "教学讲解与自绘图另行标出。",
        "",
        "[返回中英对读目录](index.md) · "
        f'[原文精读]({meta["reading"]}) · [只读中文译稿]({meta["translation"]})',
        "",
        "电脑左英文、右中文；手机逐段上下排列。节后的「图文讲解」是课程内容，不是论文译文。",
        "",
    ]
    seen = set()
    for sec in data["sections"]:
        sid = sec["id"]
        if not re.fullmatch(r"[a-z0-9-]+", sid) or sid in seen or not sec["pairs"]:
            raise ValueError(f"{slug}: invalid or empty section {sid}")
        seen.add(sid)
        lines += [f'## {sec["title"]} {{ #{sid} }}', ""]
        for num, pair in enumerate(sec["pairs"], start=1):
            pair_id = f"{sid}-pair-{num}"
            en, zh = pair["en"], pair["zh"]
            if not re.search(r"[a-zA-Z]", en) or not re.search(r"[\u3400-\u9fff]", zh):
                raise ValueError(f"{slug}: pair must be bilingual: {pair_id}")
            lines += [
                f'<div class="cl-parallel-pair" id="{pair_id}" markdown="block">', "",
                '<div class="cl-parallel-pane" lang="en" markdown="block">', "",
                f'<p class="cl-parallel-label" lang="zh-CN"><a href="#{pair_id}">段 {num}</a> · 英文原文</p>',
                "", inline_markdown(en), "", "</div>", "",
                '<div class="cl-parallel-pane" lang="zh-CN" markdown="block">', "",
                '<p class="cl-parallel-label">中文译文</p>', "",
                inline_markdown(zh), "", "</div>", "", "</div>", "",
            ]
        lesson = sec["lesson"].strip()
        if len(lesson) < 70:
            raise ValueError(f"{slug}: lesson too short: {sid}")
        lines += [f"### 图文讲解 {{ #{sid}-lesson }}", "", '<div class="cl-parallel-page" markdown="block">', ""]
        if sec.get("figure"):
            lines += figure_markup(sec["figure"], sec.get("figure_alt") or meta["alt"])
        lines += [lesson, "", "</div>", ""]
    lines += ["[返回中英对读目录](index.md)", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for slug in PAPERS:
        source = DATA / (slug + ".json")
        dest = DOCS / "paper-parallel" / (slug + ".md")
        rendered = render(slug, json.loads(source.read_text()))
        if args.check:
            if not dest.is_file() or dest.read_text() != rendered:
                raise SystemExit(f"{dest}: generated documentation does not match its data")
        else:
            dest.write_text(rendered)


if __name__ == "__main__":
    main()
