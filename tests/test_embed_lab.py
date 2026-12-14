"""Make sure the published editor uses the downloadable Python verbatim."""

from html.parser import HTMLParser
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest

from hooks.embed_lab import on_page_markdown, render_editor


class Textarea(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_editor = False
        self.code = ""

    def handle_starttag(self, tag, attrs):
        self.in_editor = self.in_editor or (tag == "textarea" and "data-text-code" in dict(attrs))

    def handle_endtag(self, tag):
        if tag == "textarea":
            self.in_editor = False

    def handle_data(self, data):
        if self.in_editor:
            self.code += data


class EmbedLabTests(unittest.TestCase):
    def test_preserve_code_without_interpreting_it_as_html(self):
        code = 'print("中文 < >& </textarea> &lt;")\n'
        reader = Textarea()
        markup = render_editor("test-lab", code)
        reader.feed(markup)
        # HTML browsers discard the first newline immediately inside a textarea.
        self.assertEqual(reader.code.removeprefix("\n"), code)
        self.assertEqual(markup.count("</textarea>"), 1)

    def test_marker_uses_matching_asset_and_rejects_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp, "assets", "labs")
            directory.mkdir(parents=True)
            (directory / "test-lab.py").write_text("print(42)\n", encoding="utf-8")
            kwargs = dict(
                page=SimpleNamespace(file=SimpleNamespace(src_uri="test-lab.md")),
                config={"docs_dir": tmp},
                files=None,
            )
            marker = "<!-- embed-lab -->"
            self.assertIn("print(42)", on_page_markdown(marker, **kwargs))
            with self.assertRaises(ValueError):
                on_page_markdown(f"{marker}\n{marker}", **kwargs)

    def test_rejects_text_longer_than_the_browser_accepts(self):
        with self.assertRaises(ValueError):
            render_editor("test-lab", "🦊" * 7501)
