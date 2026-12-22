# Fall Bingo Tracker

Static archive site for the Fall Bingo event (November 2026, now
concluded): final team standings, tile progress, player stats and proof
screenshots.

The tracker has moved to a new site; these pages redirect visitors
there unless opened with `?stay`. This repo is kept as the preserved
record of the event and is served as-is via GitHub Pages from the
repository root.

## Layout

- `index.html` — tracker page (standings, tiles, drops, map)
- `mine.html` — per-player tile view
- `proof.html` — screenshot proof gallery
- `data/` — the event data (`data.json`: teams, tiles, players, drops,
  screenshots)
- `assets/` — `branding/`, `teams/`, `tiles/`, `items/`, `maps/` and
  the screenshot collection in `shots/` (with `shots/thumb/`)
- `FEATURES.md` — the full map of what lives where, including the box
- `tools/` — the structure guard and the path checker

## Checks

- `tools/check-structure.sh` — fails, naming the file, if a tracked
  file has no home in `FEATURES.md`
- `python3 tools/check-paths.py` — fails if a page or the data file
  points at a missing asset
