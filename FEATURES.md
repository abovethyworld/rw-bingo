# Fall Bingo Tracker — Index

The map of this repo: the trunk, the branches (features), the shared
pieces they connect through, and the box. Every tracked file has exactly
one home here. `tools/check-structure.sh` enforces this map: a tracked
file with no home fails the check and is named.

This is a finished event site (Fall Bingo, November 2026, concluded). It
is preserved, not live development: the pages redirect visitors to the
successor site unless opened with `?stay`, and the final standings stand
as of the event close. Nothing here is deployed by hand; GitHub Pages
serves the repo as-is from the `main` root.

## Trunk

The frame everything hangs on. GitHub Pages serves this repo from the
root of `main`, so the three pages keep root homes.

Correction (2026-12-23): an earlier version of this index said the
organization pass would not move files because that "would change the
served site". That was wrong. The pass itself (commit `c7da9d8`) did
move files: `data.json` went into `data/`, and the art went into
`assets/teams/`, `assets/tiles/` and `assets/branding/`. The pages in
this repo were updated to the new paths, but the successor app in the
`rw-bingo-react` repo still loads the old paths, so its data fetch
broke. The old paths are restored as copies (see Published contract
below); the copies, not a move back, are the fix, so both path sets
work.

- `index.html` — the entry page and redirect (`rw-moved` script at the
  top of all three pages sends visitors to the successor site unless
  `?stay` is present).
- `data/data.json` — the event record the pages load: teams, tiles,
  players, drops, screenshots (`UPDATED`, `SHEET`, `DROPS`, `LEVELUPS`,
  `BOSSKC`, `TIMELINE`, `PEOPLE`, `FLAGS`, `TILESTATS`, `HIST`, `HEAT`,
  `SHOTS`, `GAPS`).
- `data.json` — a copy of `data/data.json` at the repo root. It is
  part of the published contract below, not a second home for the data:
  `data/data.json` stays the canonical copy, and the root copy must be
  refreshed whenever it changes.

## Published contract (do not move)

The compiled bundle served from the `rw-bingo-react` repo fetches from
this repo at fixed, old paths:

- `data.json` (repo root)
- `assets/cc-2b.png`, `assets/cc-buying.png`, `assets/cc-unpossible.png`
- `assets/team-2b.webp`, `assets/team-buying-gf.webp`,
  `assets/team-unpossible.webp`
- `assets/icon-*.png` (the 18 tile icons)
- `assets/tfa-logo.png`

Copies of the canonical files in `data/`, `assets/teams/`,
`assets/tiles/` and `assets/branding/` sit at those paths for that
reason. These root paths are a published contract for the react app.
They must not move again, and the copies must not be removed, without
updating the react app first and verifying its bundle no longer uses
them.
- `README.md` — what this is and how to run the checks.
- `FEATURES.md` — this index.
- `tools/` — the guards: `check-structure.sh` (this map, enforced) and
  `check-paths.py` (every reference in the pages and the data file
  resolves to a real file).

## Branches

### 1. Tracker — `index.html`
Standings, the tile board, drop log, player stats and the sailing map.
Loads `data/data.json`; falls back to a snapshot of the same data inlined
in the page when the fetch fails. Uses branding, team art, tile icons,
item icons, the map image and screenshots.

### 2. My Tiles — `mine.html`
Per-player view: pick a name, see your tiles and your logged drops.
Loads `data/data.json`, links back to the tracker.

### 3. Proof Gallery — `proof.html`
Every screenshot sent in, searchable by player and item. Drops count
here the moment a screenshot exists. Loads `data/data.json`, links back
to the tracker.

## Shared pieces

- `data/data.json` — all three pages read the same event record; the
  screenshot and item-icon paths inside it resolve from the site root.
- `assets/branding/` — `rw-banner.jpg` (page banner and social card),
  `rw-icon.png` (favicon and heading mark), `tfa-logo.png` (tile art for
  the raid tile).
- `assets/teams/` — team art: `team-2b.webp`, `team-buying-gf.webp`,
  `team-unpossible.webp` (team cards) and `cc-2b.png`, `cc-buying.png`,
  `cc-unpossible.png` (clan-chat icons).
- `assets/tiles/` — the 18 tile icons `icon-*.png` used by the board's
  tile-art table in `index.html`.
- `assets/items/` — 42 item icons, referenced by the drop records in
  `data/data.json` and the tracker's inlined fallback data.
- `assets/maps/` — `gielinor-sailing.jpg`, the map image the tracker's
  sailing overlay is pinned to.
- `assets/shots/` — the screenshot collection: 160 full screenshots plus
  156 thumbnails under `assets/shots/thumb/`, one home for the whole
  collection. Stored as files in this repo (about 161 MB) — that is how
  the event ran, and it is kept as the event record: some files are not
  referenced by the pages or the data file (shots never logged), and
  their URLs were shared while the event ran. Identical-content
  duplicates are the one exception: on 2026-12-23 an md5 scan found 110
  duplicate groups (222 files); in each group the referenced copy, or
  where none was referenced the plainest name, stayed here as the one
  canonical copy, and the 112 unreferenced duplicates were boxed (see
  The Box).

## The Box

Dead material is boxed, never deleted: branch
`archive/scrapped-2026-12`, files kept at their original paths with a
`BOX.md` explaining each one.

- `assets/items/pages.png` — item icon no page and no data entry ever
  referenced. Boxed 2026-12-22.
- 112 duplicate proof screenshots under `assets/shots/` and
  `assets/shots/thumb/` — identical-content copies (110 md5 groups) of a
  canonical screenshot that stays on `main`; each boxed file was checked
  by basename against every tracked text file and is referenced by none.
  Boxed 2026-12-23, listed individually in that branch's `BOX.md`.

## Checks

- `tools/check-structure.sh` — every tracked file has a home above, and
  boxed files stay off `main`.
- `python3 tools/check-paths.py` — every reference in the three pages
  and `data/data.json` resolves to a real file, and the redirect script
  is still on all three pages.
