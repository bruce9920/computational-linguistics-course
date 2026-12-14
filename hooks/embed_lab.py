"""Embed an editable offline lab from its canonical downloadable source."""

import re
from html import escape
from pathlib import Path

MARKER = re.compile(r"^<!-- embed-lab -->[ \t]*$", re.MULTILINE)
SLUG = re.compile(r"[a-z][a-z0-9-]*")


def render_editor(slug, source):
    if not SLUG.fullmatch(slug):
        raise ValueError(f"Invalid lab slug: {slug}")
    if not source.strip() or len(source.encode("utf-16-le")) // 2 > 15000:
        raise ValueError(f"Lab {slug} must be nonempty and fit in the browser editor")
    return (
        '<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">\n'
        f'  <label for="{slug}-editor">可编辑的 Python 实验代码</label>\n'
        f'  <textarea id="{slug}-editor" class="cl-code-editor" data-text-code spellcheck="false">\n'
        f'{escape(source, quote=False)}</textarea>\n'
        '  <button type="button" class="cl-primary" data-text-run>运行 Python</button>\n'
        '  <pre class="cl-code-output" data-text-output aria-live="polite">'
        '首次运行需要联网加载 Python 环境。</pre>\n'
        '</div>'
    )


def on_page_markdown(markdown, *, page, config, files):
    markers = list(MARKER.finditer(markdown))
    if not markers:
        return markdown
    path = Path(page.file.src_uri)
    if len(markers) != 1 or path.parent != Path("."):
        raise ValueError(f"Expected one standalone lab marker in a root page: {path}")
    asset = Path(config["docs_dir"]) / "assets" / "labs" / path.with_suffix(".py")
    source = asset.read_text(encoding="utf-8")
    return MARKER.sub(lambda _: render_editor(path.stem, source), markdown)
