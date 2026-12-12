"""Build the road-trip highway network for the Europe guide (EU_ROADS), the counterpart of
NA_ROADS in the USA / Canada guides. Adapted from the Canada guide's
tools/build-road-network.py: only the source filter and the road names differ; the network
steps (noding, interchange collapse, gap closing, chain merge, simplification, encoding) and
the output format are unchanged, so rtBuildGraph reads it as is.

Source: Natural Earth 1:10m "Roads" (ne_10m_roads, public domain). Natural Earth leaves
sov_a3 empty for Europe, so the filter is geographic: continent = Europe, clipped to the box
lon -11..34, lat 35.5..71.5. Classes kept are set by CLASSES below (argument 6):
  M = "Major Highway" (motorways, expressways)
  S = "Secondary Highway"
  R = "Road" (the main secondary roads; most Alpine valleys and passes)
  F = "Ferry Route" and "Ferry, seasonal" (Norway's fjords, the Baltic, Corsica, ...)
"Unknown" (mostly the Kola peninsula) is never kept.
Names: the E-road number where Natural Earth has one ("E45"), otherwise the national number
it gives ("A7", "B31"), ferries "Ferry", else "". E-numbers carry across borders, which also
lets the same-road gap closing work where a national number would change at the border.

Steps: join lines where they cross or nearly touch (2 km), collapse interchange
clusters (~1.6 km) into one junction, close gaps in the source (a dead end
joins the same highway within ~50 km, or any road within ~6 km, but only when
the network doesn't already connect them), merge pass-through chains, drop
pieces under 40 km, simplify, round to 1/q deg and polyline-encode.

Output JSON: {"q": 250, "names": [...], "edges": "<edge> <edge> ..."}; each
edge is the encoded name index followed by its encoded lat/lng deltas.

Usage:  python3 -I build_road_network_eu.py ne_10m_roads OUT.json [simplify_deg cluster_units q classes [access.geojson]]
"""
import shapefile, sys, json, collections, math
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union, nearest_points
from shapely.strtree import STRtree
SRC, OUT = sys.argv[1], sys.argv[2]
SNAP, SIMP = 0.02, float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
Q = int(sys.argv[5]) if len(sys.argv) > 5 else 250
CLASSES = sys.argv[6] if len(sys.argv) > 6 else 'MSRF'
TYPES = {'Major Highway': 'M', 'Secondary Highway': 'S', 'Road': 'R',
         'Ferry Route': 'F', 'Ferry, seasonal': 'F'}
BOX = box(-11, 35.5, 34, 71.5)
r = shapefile.Reader(SRC)
src = []
kept = collections.Counter()
for sr in r.iterShapeRecords():
    d = sr.record.as_dict()
    if d['continent'] != 'Europe': continue
    cls = TYPES.get(d['type'])
    if cls is None or cls not in CLASSES: continue
    x0, y0, x1, y1 = sr.shape.bbox
    if x1 < -11 or x0 > 34 or y1 < 35.5 or y0 > 71.5: continue
    if cls == 'F': n = 'Ferry'
    else: n = (d['label'] or '').strip() or (d['label2'] or '').strip()
    pts = sr.shape.points
    for i, s in enumerate(sr.shape.parts):
        e = sr.shape.parts[i+1] if i+1 < len(sr.shape.parts) else len(pts)
        seg = pts[s:e]
        if len(seg) < 2: continue
        g = LineString(seg)
        if not BOX.contains(g):
            g = g.intersection(BOX)
            if g.is_empty: continue
        for part in (g.geoms if hasattr(g, 'geoms') else [g]):
            if part.geom_type == 'LineString' and len(part.coords) >= 2:
                src.append((part, n)); kept[cls] += 1
print('source lines by class', dict(kept))
# optional park access roads (a GeoJSON of LineStrings with properties.road), as in the Canada guide: the last
# stretch of road to resorts Natural Earth doesn't reach, (c) OpenStreetMap contributors, ODbL
ACCESS = sys.argv[7] if len(sys.argv) > 7 else None
if ACCESS:
    for f in json.load(open(ACCESS))['features']:
        src.append((LineString(f['geometry']['coordinates']), f['properties']['road']))
lines = [l for l, _ in src]
tree = STRtree(lines)
connectors = []
for i, l in enumerate(lines):
    for pt in (Point(l.coords[0]), Point(l.coords[-1])):
        best = None
        for j in tree.query(pt.buffer(SNAP)):
            if j == i: continue
            dd = lines[j].distance(pt)
            if dd < 1e-9: best = None; break
            if dd <= SNAP and (best is None or dd < best[0]): best = (dd, j)
        if best:
            q = nearest_points(pt, lines[best[1]])[1]
            connectors.append(LineString([pt.coords[0], q.coords[0]]))
noded = unary_union(lines + connectors)
segs = list(noded.geoms)
print('noded segments', len(segs), 'connectors', len(connectors))
# name each noded segment from its source line
names = []; nidx = {}
def name_of(seg):
    m = seg.interpolate(0.5, normalized=True)
    best = None
    for j in tree.query(m.buffer(1e-6)):
        dd = lines[j].distance(m)
        if best is None or dd < best[0]: best = (dd, j)
    if best is None or best[0] > 1e-6: return ''
    return src[best[1]][1]
def key(c): return (round(c[0]*Q), round(c[1]*Q))
edges = []
for s in segs:
    nm = name_of(s)
    c = [key(p) for p in s.coords]
    if c[0] == c[-1] and len(set(c)) < 2: continue
    edges.append([nm, c])
# collapse interchange clusters: endpoints within CL quantised units become one node
CL = int(sys.argv[4]) if len(sys.argv) > 4 else 4
endpts = set()
for _, c in edges: endpts.add(c[0]); endpts.add(c[-1])
cpar = {p: p for p in endpts}
def cf(x):
    while cpar[x] != x: cpar[x] = cpar[cpar[x]]; x = cpar[x]
    return x
grid = collections.defaultdict(list)
for p in endpts: grid[(p[0]//CL, p[1]//CL)].append(p)
for p in endpts:
    gx, gy = p[0]//CL, p[1]//CL
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for o in grid.get((gx+dx, gy+dy), ()):
                if o != p and abs(o[0]-p[0]) <= CL and abs(o[1]-p[1]) <= CL: cpar[cf(o)] = cf(p)
members = collections.defaultdict(list)
for p in endpts: members[cf(p)].append(p)
rep = {}
for root, ms in members.items():
    cx = round(sum(m[0] for m in ms)/len(ms)); cy = round(sum(m[1] for m in ms)/len(ms))
    for m in ms: rep[m] = (cx, cy)
ne = []
seen = set()
for nm, c in edges:
    a, b = rep[c[0]], rep[c[-1]]
    if a == b: continue                      # edge internal to one interchange
    c = [a] + c[1:-1] + [b]
    sig = (min(a, b), max(a, b), len(c) < 4)
    if len(c) < 4 and sig in seen: continue  # duplicate short link between same two nodes
    seen.add(sig); ne.append([nm, c])
edges = ne
print('after collapse', len(edges))
# close data gaps: a dead end joins the nearest node of the SAME road within SAME_GAP (the
# highway resumes after a gap in the source), else any road's node within ANY_GAP; skipped
# when the network already links the two within 3x the straight-line distance
SAME_GAP, ANY_GAP = 0.45*Q, 0.06*Q
deg = collections.Counter(); nodename = collections.defaultdict(set)
for nm, c in edges:
    deg[c[0]] += 1; deg[c[-1]] += 1; nodename[c[0]].add(nm); nodename[c[-1]].add(nm)
dead = [p for p, k in deg.items() if k == 1]
allnodes = list(deg)
def dq(a, b):
    return math.hypot((a[0]-b[0])*math.cos(math.radians(a[1]/Q)), a[1]-b[1])
import heapq
adjn = collections.defaultdict(list)
def addadj(nm, c):
    L = sum(dq(p, q) for p, q in zip(c, c[1:]))
    adjn[c[0]].append((c[-1], L)); adjn[c[-1]].append((c[0], L))
for nm, c in edges: addadj(nm, c)
def netdist(a, b, cap):
    best = {a: 0}; h = [(0, a)]
    while h:
        d, n = heapq.heappop(h)
        if n == b: return d
        if d > best.get(n, 1e18) or d > cap: continue
        for o, L in adjn[n]:
            if d + L < best.get(o, 1e18): best[o] = d + L; heapq.heappush(h, (d + L, o))
    return 1e18
added = 0; gaps = []; left = 0
for a in dead:
    nm_a = nodename[a] - {''}
    best = None
    for b in allnodes:
        if b == a: continue
        d = dq(a, b)
        lim = SAME_GAP if (nm_a & nodename[b]) else ANY_GAP
        if d <= lim and (best is None or d < best[0]): best = (d, b)
    if best is None: left += 1; continue
    d, b = best
    if netdist(a, b, 3*d) <= 3*d: left += 1; continue
    nm = sorted(nm_a & nodename[b])[0] if (nm_a & nodename[b]) else ''
    edges.append([nm, [a, b]]); addadj(nm, [a, b]); added += 1; gaps.append(d/Q*111)
print('gap links', added, 'same-road gaps km max', round(max(gaps) if gaps else 0), 'dead ends left', left)
# merge chains through pass-through (degree-2) nodes; adjacency rebuilt from scratch each pass
while True:
    adj = collections.defaultdict(list)
    for k, (nm, c) in enumerate(edges):
        adj[c[0]].append(k); adj[c[-1]].append(k)
    done = set(); merged = 0; alive = [True]*len(edges)
    for node, ks in adj.items():
        if len(ks) != 2: continue
        a, b = ks
        if a == b or a in done or b in done: continue
        ca, cb = edges[a][1], edges[b][1]
        if ca[-1] != node: ca = ca[::-1]
        if cb[0] != node: cb = cb[::-1]
        if ca[0] == cb[-1]: continue
        nm = edges[b][0] if len(cb) > len(ca) else edges[a][0]
        edges[a] = [nm, ca + cb[1:]]; alive[b] = False
        done.add(a); done.add(b); merged += 1
    edges = [e for k, e in enumerate(edges) if alive[k]]
    if not merged: break
# components; drop tiny ones (< 40 km total)
par = {}
def f(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for _, c in edges: par[f(c[0])] = f(c[-1])
def km(c):
    t = 0
    for (x1, y1), (x2, y2) in zip(c, c[1:]):
        dx = (x2-x1)/Q*math.cos(math.radians((y1+y2)/2/Q)); dy = (y2-y1)/Q
        t += 111.32*math.hypot(dx, dy)
    return t
compkm = collections.Counter()
for _, c in edges: compkm[f(c[0])] += km(c)
print('components', len(compkm), 'top km', [round(v) for _, v in compkm.most_common(6)])
edges = [e for e in edges if compkm[f(e[1][0])] >= 40]
# simplify interior (endpoints fixed)
def simplify(c):
    if len(c) < 3: return c
    ls = LineString(c).simplify(SIMP*Q, preserve_topology=False)
    out = [tuple(map(int, map(round, p))) for p in ls.coords]
    out[0], out[-1] = c[0], c[-1]
    return out
def enc_num(v):
    v = ~(v << 1) if v < 0 else (v << 1); s = ''
    while v >= 0x20: s += chr((0x20 | (v & 0x1f)) + 63); v >>= 5
    return s + chr(v + 63)
def encode(c):
    s = ''; px = py = 0
    for x, y in c: s += enc_num(y-py) + enc_num(x-px); px, py = x, y
    return s
out = []
for nm, c in edges:
    c = simplify(c)
    if nm not in nidx: nidx[nm] = len(names); names.append(nm)
    out.append(enc_num(nidx[nm]) + encode(c))
js = json.dumps({'q': Q, 'names': names, 'edges': ' '.join(out)}, separators=(',', ':'))
open(OUT, 'w').write(js)
print('edges', len(out), 'names', len(names), 'bytes', len(js), 'total km', round(sum(compkm[k] for k in compkm if compkm[k]>=40)))
