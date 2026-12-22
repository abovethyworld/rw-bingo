#!/usr/bin/env python3
"""Path check: every local asset/data reference in the three pages and in
data/data.json must resolve to a real file in the repo.

Pages sit at the repo root (GitHub Pages serves from the root), so all
relative references resolve against the repo root. The absolute og:image
URL is checked by stripping the GitHub Pages prefix.

Run from the repo root:  python3 tools/check-paths.py
Exit 0 = every reference resolves. Exit 1 = missing targets, named.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "mine.html", "proof.html"]
PAGES_PREFIX = "https://abovethyworld.github.io/rw-bingo/"

missing = []
checked = 0


def check(ref, where):
    global checked
    ref = ref.split("?")[0].split("#")[0]
    if not ref or ref.startswith(("http://", "https://", "data:", "mailto:")):
        if ref.startswith(PAGES_PREFIX):
            ref = ref[len(PAGES_PREFIX):]
        else:
            return
    checked += 1
    if not (ROOT / ref).is_file():
        missing.append(f"{where}: {ref}")


for page in PAGES:
    text = (ROOT / page).read_text(encoding="utf-8")
    # src=/href= attributes (plain literals only; values built by JS
    # string concatenation contain a quote and are covered by the
    # data.json and literal-asset checks below)
    for ref in re.findall(r'(?:src|href)="([^"]+)"', text):
        if "'" not in ref:
            check(ref, page)
    # fetch("...") targets
    for ref in re.findall(r'fetch\("([^"]+)"', text):
        check(ref, page)
    # any other literal asset path in inline data/scripts
    for ref in re.findall(r'"(assets/[^"]+)"', text):
        check(ref, page)
    for ref in re.findall(r"'(assets/[^']+)'", text):
        check(ref, page)
    # behavior preservation: the move-away redirect must still be present
    if 'id="rw-moved"' not in text:
        missing.append(f"{page}: rw-moved redirect script missing")

data = json.loads((ROOT / "data" / "data.json").read_text(encoding="utf-8"))
for ref in set(re.findall(r'assets/[^"]+', json.dumps(data))):
    check(ref, "data/data.json")

print(f"Checked {checked} references.")
if missing:
    print("MISSING:")
    for m in sorted(set(missing)):
        print(" ", m)
    sys.exit(1)
print("All references resolve to real files.")
