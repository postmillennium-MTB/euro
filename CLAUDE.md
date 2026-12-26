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
  Every vertical also carries `vertKind` (one of `VERT_KINDS`: trail, lift, area, tf, pub),
  shown under the figure; set it whenever you add or change a vertical.
  Optional `trailRunKm` and `liftBaseM`/`liftTopM` feed the Steepness fan and Altitude
  columns. Where the vertical isn't one trail's drop, `trailDropM` and `trailName` give a
  separate trail for the fan and the card keeps its vertical (Jon, December 2026). The icon grid,
  Ridgeline, columns and mosaic are in the shared Mountain block; only Steepness fan and Altitude
  columns are Europe's own, added through `MV.more`.
- **PMR site page:** postmillenniumrenaissance.com/euro/ (an iframe wrapper in
  `postmillennium-MTB/pmr-website`, folder `euro/`).
- **Links into the guide:** the PMR page forwards only the `#hash` to the iframe, so links
  carry their settings there: `#park=<slug>` opens a card, `#hungary` / `#hu` shows a country
  (`applyHash()`), `&lang=xx` picks the language. Park slugs and country English names are
  therefore public link targets: don't rename them without keeping the old one working.
  Favorites are stored by slug in localStorage (`pmr-eu-parks-favorites`).
- **Closed parks and the park list** (Jon, December 2026): never delete a park because it
  closed. Give it the `closed` badge and say in its note what closed it, when, and the source.
  After any change to park data, run `node tools/park-list.js` and commit `park-list.csv` with
  it, so the list in the repo matches the guide (README, "Park list").
- **Every closed park is on record in the README, and stays there** (Jon, December 2026). When a park
  closes, pauses, reopens or is renamed, update the tables under "Closed parks" in README.md in the same
  change, with the date, what closed and a source. Never delete a row or a closed park's card. Then run
  `python3 -I tools/check-closed-parks.py`; GitHub runs it too and fails if a park has gone missing.
  The script is the same file in all four guides, so change it in all four.
- **Set aside / Not yet checked:** the README keeps the parks that were considered and
  left out, with the reason. Check there before adding a park.
- **Languages:** English only for now, but built for more. Reader-facing text lives in
  `T` or in `{en: …}` fields, never hard-coded in HTML or logic; numbers go through
  `fmtNum()`, dates through `formatChecked()`, counts through `plural()`. `LANGS` lists
  the languages; the menu (`#lang-select`) stays hidden until it has two. Don't add a
  language until Jon says so. `node tools/check-langs.js xx` lists what a language lacks.
- **No season dates on the cards** (Jon, December 2026): exact dates change every year and
  are too hard to keep current, so the card has no Season line and readers follow the park's
  website. `season` stays in each park's data as research notes only; don't put it back on
  the card.
- **Icons:** Lucide first, then Tabler, then Material Symbols (see README, "Icons"), as
  inline SVG. Badge icons live in `BADGE_ICON` next to `BADGE_ORDER`; badge labels are plain
  text, no emoji. The only emoji kept are deliberate marks in the top bars (Canada's moose, NZ's kiwi).

- **Card text** (all four guides): new or rewritten park text follows "How park cards are written"
  in the README (Jon's standard, December 2026).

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
- the Mountain tab's icon grid and every style but Classic (`MOUNTAIN TAB STYLES (shared)`
  to `END MOUNTAIN TAB STYLES`; per-guide settings live in `var MV = {...}` just above it),
  and their CSS (`MOUNTAIN STYLE GRID CSS (shared)` to `END MOUNTAIN STYLE GRID CSS`);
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

**Same inclusion rule in all four guides ("What counts?", simplified December 2026 at Jon's
request):** chairlifts yes; gondolas yes; surface lifts (drag lifts: T-bars, platters) yes, with
the Surface Lift badge; funiculars yes; easyLOOPsystem yes (its own badge in Europe and Canada);
shuttles no. Pump tracks and skills parks are out. Funiculars were added to the stated rule in
December 2026 at Jon's request (they always counted in practice: Johnstown in the USA guide,
Pic du Jer, Góra Żar, Beatenberg and Magglingen in Europe). Change the wording in all four
pages, READMEs and CLAUDE.md files together.

## Tools and lessons from the sister guides (borrow before you build)

Before building something new, check whether a sister guide already has it, then copy the
approach (and say so in the commit). This list was checked against the repos in December 2026;
`ls tools/` in each repo is the current truth. Shared blocks (see above) are the exception: those
are changed in all four at once.

| Idea | Where it lives | Notes |
|---|---|---|
| Spike map, Summit crown, Ridgeline, columns, mosaic, Classic chart, icon grid | the shared Mountain blocks, all four | Europe adds Steepness fan and Altitude columns through `MV.more`; a guide that records trail length or lift station heights can do the same. Europe's **mini Mountain card** (previews of its eight styles fading in turn, beside the story bar) is a trial there; if Jon likes it, it moves into the shared block for all four |
| Road trips, cross-border snapshot, park sync | USA + Canada only (`tools/sync-other-parks.js`, `build-road-network.py`, `park-access.geojson`) | Europe has its own network builder (`tools/build_road_network_eu.py`, `check_roads.py`) adapted from Canada's |
| Colour checks | Canada/USA `tools/check-trip-colours.js`; Europe `tools/check_colors.py` | Same standard everywhere: numbers, not eyes |
| Baked-in hillshade (no tile server) | Europe and New Zealand `tools/build_relief.py` | Terrarium tiles; the USA and Canada maps use flat vector land only |
| Map land shapes from Natural Earth | Canada `CA_LAND_GEO`, Europe `tools/build_land.py`, NZ `tools/build_geo.py` | Public domain, baked into the file |
| Language framework (`T`, `LANGS`, `fmtNum`, `plural`, `tools/check-langs.js`) | Europe (built for many languages); Canada does EN/FR its own way | Use Europe's pattern if another guide gains a language |
| Card buttons: Favorites, share, copy | all four | Same three buttons; storage key per guide (`pmr-<guide>-parks-favorites`) |
| Bike park of the day, confidence tiering and "checked" dates on cards | Europe | Candidate for the others |
| Link previews, `#park=<slug>` links | all four | Slugs are public: never rename without keeping the old one |
| Two-layer page texture, print palette, contrast standard | all four (Canada's CLAUDE.md has the fullest write-up) | Keep the credit lines |

When a guide learns something that would help the others (a bug, a better chart, a faster check),
either put it in a shared block for all four, or add one line to this table so the next session
knows where to look.
