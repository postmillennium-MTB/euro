"""Build EU_LAND_GEO: the Europe guide's counterpart of CA_LAND_GEO.

Source: Natural Earth (public domain) 1:50m admin-0 countries and lakes, plus a few
1:10m lakes in the guide countries (Garda, Como, Mjosa, ...) that 1:50m leaves out.

Same structure as CA_LAND_GEO: a FeatureCollection, every geometry a MultiPolygon in
[lng, lat] rounded to 0.01 deg; countries first (id = ISO2 code, properties.k = 'eu' for
the 18 guide countries, 'other' for everything else), then lakes (id 'lake', k 'lake').

Topology-aware simplification: every ring is cut into arcs at junction vertices (where
three or more borders meet), each shared arc is simplified once, so neighbouring
countries keep identical borders (no slivers of water between them). Arcs are simplified
in a locally equal-area space (x scaled by cos(lat)), so the far north isn't over-detailed.
Guide-country arcs get the fine tolerance, all other arcs the coarse one. Then clip to
the box, round, and drop islands under MIN_ISLAND km^2.

Usage: python3 -I build_land.py DL_DIR OUT.json [fine_deg coarse_deg min_island_km2]
"""
import sys, json, math, collections
from shapely.geometry import shape, box, Polygon, MultiPolygon, LineString, mapping
from shapely.ops import unary_union

DL, OUT = sys.argv[1], sys.argv[2]
FINE = float(sys.argv[3]) if len(sys.argv) > 3 else 0.02
COARSE = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
MIN_ISLAND = float(sys.argv[5]) if len(sys.argv) > 5 else 40.0   # km^2
BOX = box(-30, 26, 62, 75)   # LAND_BOUNDS in index.html; wide enough that the home view never shows the cut edge
GUIDE = {'CH', 'DE', 'PL', 'FR', 'AT', 'IT', 'SI', 'NO', 'AD', 'FI', 'CZ', 'SK', 'SE', 'ES', 'GB', 'BG', 'HU', 'RO'}
R = 2   # decimals, as CA_LAND_GEO

def km2(g):
    """approximate area in km^2 of a lon/lat geometry"""
    lat = g.centroid.y
    return g.area * 111.32 * 111.32 * math.cos(math.radians(lat))

# ---- countries intersecting the box --------------------------------------------------
cty = []
for f in json.load(open(DL + '/ne_50m_admin_0_countries.geojson'))['features']:
    g = shape(f['geometry'])
    if not g.intersects(BOX): continue
    p = f['properties']
    iso = p['ISO_A2_EH'] if p['ISO_A2_EH'] not in (None, '-99') else p['ISO_A2']
    if iso in (None, '-99'): iso = p['ADM0_A3']
    clipped = g.intersection(BOX)
    if km2(clipped) < 5: continue           # Vatican, Monaco: specks at 1:50m
    cty.append((iso, g))
print('countries', len(cty), sorted(i for i, _ in cty))

def polys(g):
    return list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]

# ---- rings, with tiny islands and enclave holes dropped before topology --------------
# rings[k] = (feature index, part index, ring index (0 = exterior), coords without closing pt)
rings = []
for fi, (iso, g) in enumerate(cty):
    for pi, p in enumerate(polys(g)):
        big = km2(p) >= MIN_ISLAND or len(polys(g)) == 1
        if not big: continue
        rings.append((fi, pi, 0, list(p.exterior.coords)[:-1]))
        for hi, h in enumerate(p.interiors):
            hp = Polygon(h)
            if km2(hp) < 5: continue        # hole left by a dropped speck (Vatican, Monaco)
            rings.append((fi, pi, hi + 1, list(h.coords)[:-1]))

# ---- junctions: vertex whose undirected neighbour set (over all rings) isn't exactly 2 --
nbr = collections.defaultdict(set)
for _, _, _, c in rings:
    n = len(c)
    for i in range(n):
        nbr[c[i]].add(c[i - 1]); nbr[c[i]].add(c[(i + 1) % n])
junction = {v for v, s in nbr.items() if len(s) != 2}
# vertex -> set of feature indexes, to decide fine vs coarse
owners = collections.defaultdict(set)
for fi, _, _, c in rings:
    for v in c: owners[v].add(fi)

def simplify_arc(pts, tol):
    if len(pts) < 3: return pts
    lat = sum(p[1] for p in pts) / len(pts)
    cl = math.cos(math.radians(lat))
    ls = LineString([(x * cl, y) for x, y in pts]).simplify(tol, preserve_topology=False)
    out = [(x / cl, y) for x, y in ls.coords]
    out[0], out[-1] = pts[0], pts[-1]
    return out

arc_cache = {}
def arc_simpl(pts):
    a, b = pts, pts[::-1]
    keyf, keyr = tuple(a), tuple(b)
    if keyf in arc_cache: return arc_cache[keyf]
    if keyr in arc_cache: return arc_cache[keyr][::-1]
    fis = set()
    for v in pts: fis |= owners[v]
    fine = any(cty[i][0] in GUIDE for i in fis)
    s = simplify_arc(pts, FINE if fine else COARSE)
    arc_cache[keyf] = s
    return s

new_rings = collections.defaultdict(list)   # (fi, pi) -> [exterior, holes...]
for fi, pi, ri, c in rings:
    n = len(c)
    js = [i for i in range(n) if c[i] in junction]
    if not js:
        # free ring (island or lone border loop): simplify as one closed line
        m = c.index(min(c))                 # canonical start, so an enclave and its hole match
        cc = c[m:] + c[:m]
        out = arc_simpl(cc + [cc[0]])
    else:
        start = js[0]
        cc = c[start:] + c[:start]
        jset = [i for i in range(n) if cc[i] in junction] + [n]
        cc = cc + [cc[0]]
        out = []
        for a, b in zip(jset, jset[1:]):
            seg = arc_simpl(cc[a:b + 1])
            out.extend(seg if not out else seg[1:])
    if len(out) < 4: continue
    new_rings[(fi, pi)].append((ri, out))

# ---- reassemble, clip, round ----------------------------------------------------------
def rnd(v): return round(v, R)

def to_mp(geom):
    """clip result -> rounded MultiPolygon coordinate list, dropping degenerate parts"""
    out = []
    for p in polys(geom) if geom.geom_type in ('Polygon', 'MultiPolygon') else \
            [x for x in getattr(geom, 'geoms', []) if x.geom_type == 'Polygon']:
        if p.is_empty: continue
        rs = []
        for k, ring in enumerate([p.exterior] + list(p.interiors)):
            c = []
            for x, y in ring.coords:
                q = [rnd(x), rnd(y)]
                if not c or c[-1] != q: c.append(q)
            if len(c) >= 4 and c[0] == c[-1]:
                rs.append(c)
            elif k == 0:
                rs = []; break
        if rs: out.append(rs)
    return out

feats = []
for fi, (iso, g) in enumerate(cty):
    ps = []
    for (f2, pi), rl in new_rings.items():
        if f2 != fi: continue
        rl.sort()
        if rl[0][0] != 0: continue
        ext = Polygon(rl[0][1])
        poly = Polygon(rl[0][1], [r for _, r in rl[1:]])
        if not poly.is_valid: poly = poly.buffer(0)
        ps.append(poly)
    if not ps: continue
    geom = unary_union(ps).intersection(BOX)
    if geom.is_empty: continue
    mp = to_mp(geom)
    if not mp: print('lost', iso); continue
    feats.append({'type': 'Feature', 'id': iso, 'properties': {'k': 'eu' if iso in GUIDE else 'other'},
                  'geometry': {'type': 'MultiPolygon', 'coordinates': mp}})

# guide countries first, then the rest (CA_LAND_GEO lists 'ca' before 'other'), each by id
feats.sort(key=lambda f: (f['properties']['k'] != 'eu', f['id']))

# ---- lakes ----------------------------------------------------------------------------
guide_union = unary_union([g for iso, g in cty if iso in GUIDE])
lakes = []
for f in json.load(open(DL + '/ne_50m_lakes.geojson'))['features']:
    g = shape(f['geometry'])
    if g.intersects(BOX) and g.area >= 0.02: lakes.append(g)
l50 = unary_union(lakes)
extra = []
for f in json.load(open(DL + '/ne_10m_lakes.geojson'))['features']:
    g = shape(f['geometry'])
    if not g.intersects(BOX) or g.area < 0.008: continue
    if g.intersects(l50) or not g.intersects(guide_union): continue
    extra.append((f['properties'].get('name'), round(g.area, 4))); lakes.append(g)
print('extra 10m lakes', extra)
nl = 0
for g in lakes:
    tol = FINE
    parts = []
    for p in polys(g if g.is_valid else g.buffer(0)):
        lat = p.centroid.y; cl = math.cos(math.radians(lat))
        # simplify in scaled space
        from shapely import affinity
        s = affinity.scale(p, xfact=cl, yfact=1, origin=(0, 0)).simplify(tol, preserve_topology=True)
        s = affinity.scale(s, xfact=1 / cl, yfact=1, origin=(0, 0))
        parts.append(s)
    geom = unary_union(parts).intersection(BOX)
    mp = to_mp(geom)
    if not mp: continue
    feats.append({'type': 'Feature', 'id': 'lake', 'properties': {'k': 'lake'},
                  'geometry': {'type': 'MultiPolygon', 'coordinates': mp}})
    nl += 1

js = json.dumps({'type': 'FeatureCollection', 'features': feats}, separators=(',', ':'), ensure_ascii=False)
open(OUT, 'w', encoding='utf-8').write(js)
print('features', len(feats), 'countries', len(feats) - nl, 'lakes', nl, 'bytes', len(js.encode()))
for f in feats[:len(feats) - nl]:
    print(' ', f['id'], f['properties']['k'], len(json.dumps(f['geometry'], separators=(',', ':'))))
