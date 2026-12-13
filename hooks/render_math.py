"""Publish native MathML in each page, including on the first visit."""
from html import unescape
import re

from latex2mathml.converter import convert

FORMULA = re.compile(
    r'<(?P<tag>span|div) class="arithmatex">(?P<body>.*?)</(?P=tag)>',
    re.DOTALL,
)


def on_page_content(html, *, page, config, files):
    def render(match):
        body = unescape(match["body"]).strip()
        display = match["tag"] == "div"
        opening, closing = (r"\[", r"\]") if display else (r"\(", r"\)")
        if not (body.startswith(opening) and body.endswith(closing)):
            raise ValueError(f"Unexpected formula delimiters in {page.file.src_uri}")
        mathml = convert(body[2:-2].strip(), display="block" if display else "inline")
        return f'<{match["tag"]} class="arithmatex">{mathml}</{match["tag"]}>'

    return FORMULA.sub(render, html)
