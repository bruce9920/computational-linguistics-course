"""Check browser editor source and downloads after a strict MkDocs build."""

from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LabPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_editor = False
        self.editors = []
        self.run_buttons = 0

    def handle_starttag(self, tag, attrs):
        names = dict(attrs)
        if tag == "textarea" and "data-text-code" in names:
            self.editors.append("")
            self.in_editor = True
        if tag == "button" and "data-text-run" in names:
            self.run_buttons += 1

    def handle_endtag(self, tag):
        if tag == "textarea":
            self.in_editor = False

    def handle_data(self, data):
        if self.in_editor:
            self.editors[-1] += data


def main():
    count = 0
    for source in sorted((ROOT / "docs").glob("*.md")):
        if "<!-- embed-lab -->" not in source.read_text(encoding="utf-8").splitlines():
            continue
        slug = source.stem
        reader = LabPage()
        reader.feed((ROOT / "site" / slug / "index.html").read_text(encoding="utf-8"))
        reader.close()
        asset = Path("assets", "labs", slug + ".py")
        expected = (ROOT / "docs" / asset).read_text(encoding="utf-8")
        downloadable = (ROOT / "site" / asset).read_text(encoding="utf-8")
        if (
            reader.run_buttons != 1
            or [editor.removeprefix("\n") for editor in reader.editors] != [expected]
            or downloadable != expected
        ):
            raise SystemExit(f"{slug}: browser editor and download must match the Python asset")
        count += 1
    if count < 4:
        raise SystemExit(f"Expected at least four editable labs, checked {count}")
    print(f"Verified downloadable source and editor contents for {count} web labs")


if __name__ == "__main__":
    main()
