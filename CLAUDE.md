# CLAUDE.md: Europe lift-served MTB parks guide

Notes for Claude working on this repo. The README is the human-facing description;
this file is the maintenance rules.

## Build standard

Single-file `index.html`: no build step, no runtime dependencies (Leaflet and
MarkerCluster are inlined, Google Fonts is the only outside request), deployed by GitHub
Pages from `main`. Jon edits through GitHub's web UI by replacing the whole file, so keep
everything in that one file, keep data in one contiguous block, and don't add files the
page needs at runtime.

## This guide

- **Park data:** `const PARKS = [...]`, grouped by country (the code calls countries
  provinces, inherited from the Canada guide). The land shapes are `EU_LAND_GEO`. Parks
  with an estimated vertical drop carry `vertEst` and show a "~" before the number.
- **PMR site page:** postmillenniumrenaissance.com/euro/ (an iframe wrapper in
  `postmillennium-MTB/pmr-website`, folder `euro/`).
- **Links into the guide:** the PMR page forwards only the `#hash` to the iframe, so links
  carry their settings there: `#park=<slug>` opens a card, `#hungary` / `#hu` shows a country
  (`applyHash()`), `&lang=xx` picks the language. Park slugs and country English names are
  therefore public link targets: don't rename them without keeping the old one working.
  Favorites are stored by slug in localStorage (`pmr-eu-parks-favorites`).
- **Set aside / Not yet checked:** the README keeps the parks that were considered and
  left out, with the reason. Check there before adding a park.
- **Languages:** English only for now, but built for more. Reader-facing text lives in
  `T` or in `{en: …}` fields, never hard-coded in HTML or logic; numbers go through
  `fmtNum()`, dates through `formatChecked()`, counts through `plural()`. `LANGS` lists
  the languages; the menu (`#lang-select`) stays hidden until it has two. Don't add a
  language until Jon says so. `node tools/check-langs.js xx` lists what a language lacks.

## Sister guides (four PMR park guides)

This is one of four PMR lift-served bike park guides by the same author:
- **USA, `postmillennium-MTB/USA-bike-parks`:** English only; park data is authored in
  the HTML as `.park-row` elements, not an array.
- **Canada, `postmillennium-MTB/Canada-mtb-parks`:** bilingual (EN/FR); park data is a JS
  array literal (`const PARKS = [...]`).
- **New Zealand, `postmillennium-MTB/kiwi`, and Europe, `postmillennium-MTB/euro`:** both
  started as copies of the Canada guide (English only, `const PARKS = [...]`, and the code
  still says "province" for region or country).

The USA and Canada guides also share a cross-border road-trip engine and data between
the two of them; this guide has no road trips.

They are separate single-file pages, so nothing is shared at runtime. A few blocks are
**copied byte-for-byte into all four** and must stay that way:
- the Mountain tab's Spike map and Summit crown (`MOUNTAIN TAB STYLES (shared)` to
  `END MOUNTAIN TAB STYLES`; per-guide settings live in `var MV = {...}` just above it);
- the Classic chart, `function renderPeakChart`;
- the "Other bike parks:" flag row (`SISTER GUIDES ROW STYLES (shared)` and
  `SISTER GUIDES ROW (shared)`; per-guide `--sg-*` colours and the line that hides the
  guide's own flag sit outside the blocks);
- `tools/check-shared.py`.

**Rule: change a shared block in all four guides or in none.** After a change, run
`python3 -I tools/check-shared.py` (with the other three repos cloned next to this one, or
with `--github`) and don't push until it prints OK for every block. A new feature that all
four guides should get goes in a shared block, with anything guide-specific kept in that
guide's settings outside it. A structural or dependency bug found in one guide should be checked in all four. The other repos aren't
attached to your session by default; use `add_repo` (or ask Jon) before assuming their
current state. The README's "Sister guides" section says the same for humans, including the
possible later move to one master copy plus a copy script (not done yet).

**Same inclusion rule in all four guides:** a lift (chairlift, gondola, cable car or
funicular) carries bikes up to dedicated downhill trails; drag lifts count with the Surface
Lift badge; shuttle-only riding, pump tracks and skills parks are out. Funiculars were
added to the stated rule in December 2026 at Jon's request (they always counted in
practice: Johnstown in the USA guide, Pic du Jer, Góra Żar, Beatenberg and Magglingen in
Europe). Change the wording in all four pages, READMEs and CLAUDE.md files together.
