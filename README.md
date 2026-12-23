# Fall Bingo Tracker

The original tracker site for a Fall Bingo event held in November 2026, now concluded: final team standings, tile progress, player stats, and proof screenshots.

The tracker has since moved to a newer build (the `rw-bingo-react` repo); these pages redirect visitors there unless opened with `?stay`. This repo is kept as the preserved record of the event and is served as-is via GitHub Pages from the repository root.

## Layout

- `index.html` — Tracker page (standings, tiles, drops, map)
- `mine.html` — Per-player tile view
- `proof.html` — Screenshot proof gallery
- `data/` — The event data (`data.json`: teams, tiles, players, drops, screenshots)
- `assets/` — `branding/`, `teams/`, `tiles/`, `items/`, `maps/`, and the screenshot collection in `shots/` (with `shots/thumb/`)
- `FEATURES.md` — A full index of what lives where
- `tools/` — The structure check and the path checker

## Checks

- `tools/check-structure.sh` — Fails, naming the file, if a tracked file has no home in `FEATURES.md`
- `python3 tools/check-paths.py` — Fails if a page or the data file points at a missing asset
