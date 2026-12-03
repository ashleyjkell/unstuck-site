"""Checks the site before it deploys.

Stops the deploy for:
- a link or image to a file that isn't in site/ (except your photo, which is optional)
- an em dash or en dash anywhere (house style: commas, colons, full stops or brackets)

Warns, but still deploys, for things to fill in before you send people to the page:
- highlighted [placeholders] in the privacy notice, terms and welcome page
- an empty Kit form URL or the example Cal.com link in the landing page's setup block

Usage: python scripts/check_site.py [site folder]
"""
import re
import sys
from pathlib import Path

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
OPTIONAL = {"ashley.jpg"}  # the page shows your initials until the photo is there
CI = bool(__import__("os").environ.get("GITHUB_ACTIONS"))

errors, warnings = [], []


def where(path: Path, text: str, pos: int) -> str:
    return f"{path.as_posix()}:{text.count(chr(10), 0, pos) + 1}"


for page in sorted(SITE.glob("*.html")):
    text = page.read_text(encoding="utf-8")

    for m in re.finditer(r'(?:href|src)="([^"]+)"', text):
        target = m.group(1).split("#")[0].split("?")[0]
        if not target or re.match(r"^[a-z]+:", target) or target.startswith("//"):
            continue
        if target in ("./", "/"):
            target = "index.html"
        if target in OPTIONAL:
            continue
        if not (SITE / target).exists():
            errors.append((where(page, text, m.start()), f"links to {target}, which isn't in {SITE}/"))

    for m in re.finditer("[–—]", text):
        errors.append((where(page, text, m.start()), "has an em or en dash (house style: use a comma, colon, full stop or brackets)"))

    for m in re.finditer(r"<mark>(\[[^<]*\])</mark>", text):
        warnings.append((where(page, text, m.start()), f"placeholder still to fill in: {m.group(1)}"))

index = SITE / "index.html"
if index.exists():
    text = index.read_text(encoding="utf-8")
    for m in re.finditer(r"kitFormAction: ''", text):
        warnings.append((where(index, text, m.start()), "a Kit form URL is empty, so that sign-up form says sign-ups aren't open yet"))
    for m in re.finditer(r"cal\.com/your-username", text):
        warnings.append((where(index, text, m.start()), "the Cal.com link is still the example one"))


def report(kind: str, items: list) -> None:
    for loc, msg in items:
        if CI:
            file, line = loc.rsplit(":", 1)
            print(f"::{kind} file={file},line={line}::{msg}")
        else:
            print(f"{kind.upper():8} {loc}  {msg}")


report("error", errors)
report("warning", warnings)
print(f"\n{len(errors)} problem(s) that stop the deploy, {len(warnings)} thing(s) still to fill in.")
sys.exit(1 if errors else 0)
