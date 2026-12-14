"""Verify native MathML in both legacy lessons and new math labs."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MATH = re.compile(r'<(?:span|div) class="arithmatex">')
RENDERED = re.compile(r'<(?:span|div) class="arithmatex"><math\b')
REQUIRED = set(range(5, 22)) | {2, 3, 23, 24}
total = 0
for source in sorted((ROOT / "docs").rglob("*.md")):
    content = source.read_text(encoding="utf-8")
    for line_number, line in enumerate(content.splitlines(), 1):
        if line.strip() == "$":
            raise SystemExit(f"{source}:{line_number}: use $$ for display math")
    rel = source.relative_to(ROOT / "docs")
    if source.name == "index.md":
        page = ROOT / "site" / rel.parent / "index.html"
    else:
        page = ROOT / "site" / rel.with_suffix("") / "index.html"
    if not page.is_file():
        raise SystemExit(f"Missing built page: {page}")
    html = page.read_text(encoding="utf-8")
    formulas, rendered = len(MATH.findall(html)), len(RENDERED.findall(html))
    number = re.match(r"^(\d\d)-", source.name)
    expected = (number and int(number[1]) in REQUIRED) or source.stem == "ngram-project"
    if formulas != rendered or (expected and not formulas):
        raise SystemExit(f"{rel}: {formulas} math markers, {rendered} rendered MathML")
    total += rendered
print(f"Verified {total} MathML expressions across the built site")
