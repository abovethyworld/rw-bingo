#!/usr/bin/env bash
# Structure guard: every tracked file must have a home in FEATURES.md.
# Fails, naming each offending file, when a file lands with no decided home.
# Run from the repo root:  tools/check-structure.sh
set -u
cd "$(dirname "$0")/.."

fail=0
while IFS= read -r f; do
  case "$f" in
    # Root pages and docs (GitHub Pages serves this repo from the root,
    # so the three pages keep their root homes — see FEATURES.md)
    index.html|mine.html|proof.html|README.md|FEATURES.md|.gitignore) ;;
    tools/check-structure.sh|tools/check-paths.py) ;;
    data/data.json) ;;
    # Published-contract copies for the rw-bingo-react bundle
    # (see FEATURES.md, "Published contract"): root data.json and the
    # old team/tile icon paths directly under assets/.
    data.json) ;;
    assets/cc-*.png|assets/team-*.webp|assets/icon-*.png|assets/tfa-logo.png) ;;
    assets/branding/*|assets/teams/*|assets/tiles/*|assets/maps/*) ;;
    assets/items/*) ;;
    assets/shots/*) ;;  # includes assets/shots/thumb/
    *)
      echo "NO HOME: $f"
      fail=1
      ;;
  esac
done < <(git ls-files)

# Boxed material must not reappear on main (it lives on
# archive/scrapped-2026-12 — see FEATURES.md, "The Box")
if git ls-files --error-unmatch assets/items/pages.png >/dev/null 2>&1; then
  echo "BOXED FILE ON MAIN: assets/items/pages.png (restore it on purpose, with a FEATURES.md update, or leave it in the box)"
  fail=1
fi

if [ "$fail" -eq 0 ]; then
  echo "Structure OK: every tracked file has a home in FEATURES.md."
fi
exit "$fail"
