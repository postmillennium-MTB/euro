# Europe guide map data: how to reproduce

All data: Natural Earth (public domain), from its GitHub repo (the GitHub copy is used because it is easy to script).
Scripts are in this `tools/` folder, downloads in `dl/`. Every build is deterministic (same bytes each run).

## 1. Download

```sh
mkdir -p dl && cd dl
B=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master
for f in ne_50m_admin_0_countries ne_50m_lakes ne_10m_lakes ne_10m_populated_places_simple; do
  curl -sSfL -o $f.geojson $B/geojson/$f.geojson
done
# roads as a shapefile, because the Canada guide's road script reads it with pyshp
for e in shp shx dbf prj; do curl -sSfL -o ne_10m_roads.$e $B/10m_cultural/ne_10m_roads.$e; done
```

## 2. Build

```sh
cd ..   # back to the repo root
python3 -I tools/build_land.py   dl EU_LAND_GEO.json 0.01 0.03 25
python3 -I tools/build_cities.py dl/ne_10m_populated_places_simple.geojson EU_CITIES.json 200
python3 -I tools/build_road_network_eu.py dl/ne_10m_roads EU_ROADS.json 0.005 4 250 MSRF
python3 -I tools/check_roads.py  EU_ROADS.json     # components + distance from test resorts to the network
```

Arguments:
- `build_land.py DL OUT fine coarse min_island_km2`: cut to lon -30..62 / lat 26..75 (`BOX` in the script = `LAND_BOUNDS` in index.html); simplification tolerance (degrees, in a
  cos(lat)-scaled space) for arcs touching a guide country / all other arcs; islands under
  `min_island_km2` dropped. Borders are simplified once per shared arc, so neighbours keep
  identical edges (checked: no overlaps, no gaps).
- `build_cities.py SRC OUT max_labels`: tiers and regions are documented in the script header.
- `build_road_network_eu.py SRC OUT simplify cluster q classes [access.geojson]`: the Canada
  guide's `tools/build-road-network.py` with only the source filter and naming replaced
  (continent = Europe, box lon -11..34 / lat 35.5..71.5; classes M = Major Highway,
  S = Secondary Highway, R = Road, F = ferries). The optional 7th argument takes park access
  roads as in the Canada guide (GeoJSON LineStrings with `properties.road`; OSM data needs the
  ODbL credit if used).

## Formats (same as the Canada page)

- `EU_LAND_GEO`: FeatureCollection; every geometry a MultiPolygon of [lng, lat] rounded to 0.01.
  Countries: `id` = ISO2 (Kosovo `XK`), `properties.k` = `"eu"` for CH DE PL FR AT IT SI NO AD FI CZ SK SE ES GB BG HU RO,
  `"other"` for the rest; guide countries first. Lakes: `id` = `"lake"`, `k` = `"lake"`, last.
  CSS class becomes `land-eu` (instead of `land-ca`) via `'land-' + f.properties.k`.
- `EU_CITIES`: `[[name, lat, lng, minZoom], ...]`, minZoom 4 to 7, UTF-8 names as Natural Earth's `name`.
- `EU_ROADS`: `{"q":250,"names":[...],"edges":"<edge> <edge> ..."}`, each edge = polyline-encoded
  name index then polyline-encoded lat/lng deltas in 1/q-degree units. Names: E-road number
  (`E45`), else the national number Natural Earth gives (`A7`, `B31`), ferries `Ferry`, else `""`.
