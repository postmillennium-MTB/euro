"""Decode EU_ROADS the way the page's rtBuildGraph does and report its connected components,
and for a set of test towns across the guide countries the distance to the nearest road of
the largest component (so a resort region cut off from the main network shows up).

Usage: python3 -I check_roads.py EU_ROADS.json
"""
import sys, json, math, collections
d = json.load(open(sys.argv[1]))
q = d['q']

def dec(s, i):
    r = sh = 0
    while True:
        b = ord(s[i]) - 63; i += 1
        r |= (b & 0x1f) << sh; sh += 5
        if b < 0x20: break
    return (~(r >> 1) if r & 1 else r >> 1), i

def km(a, b):
    cl = math.cos((a[0] + b[0]) * math.pi / 360)
    return 111.32 * math.hypot((b[1] - a[1]) * cl, b[0] - a[0])

nodes = {}; edges = []
for s in d['edges'].split(' '):
    v, i = dec(s, 0); x = y = 0; xy = []
    while i < len(s):
        dy, i = dec(s, i); dx, i = dec(s, i); y += dy; x += dx; xy.append((x, y))
    pts = [(py / q, px / q) for px, py in xy]
    a = nodes.setdefault(xy[0], len(nodes)); b = nodes.setdefault(xy[-1], len(nodes))
    edges.append((a, b, pts, sum(km(p, r) for p, r in zip(pts, pts[1:])), d['names'][v]))
par = list(range(len(nodes)))
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for a, b, *_ in edges: par[f(a)] = f(b)
ck = collections.Counter(); cn = collections.Counter()
for a, b, pts, k, nm in edges: ck[f(a)] += k; cn[f(a)] += 1
comps = ck.most_common()
print('edges', len(edges), 'nodes', len(nodes), 'names', len(d['names']), 'bytes', len(json.dumps(d, separators=(',', ':'))))
print('total km', round(sum(ck.values())), 'ferry km', round(sum(e[3] for e in edges if e[4] == 'Ferry')))
print('components', len(comps))
main = comps[0][0]
for c, k in comps[:15]:
    # a representative point
    e = next(e for e in edges if f(e[0]) == c); p = e[2][0]
    print(f'  {round(k):>7} km  {cn[c]:>5} edges  near {p[0]:.2f},{p[1]:.2f}')
print('  components >= 300 km (usable as trip ends):', sum(1 for _, k in comps if k >= 300))
TEST = {  # town: (lat, lng)
    'Chamonix FR': (45.92, 6.87), 'Morzine FR': (46.18, 6.71), 'Les Deux Alpes FR': (45.01, 6.12),
    'Font-Romeu FR': (42.50, 2.04), 'Gerardmer FR (Vosges)': (48.07, 6.88), 'Ajaccio FR (Corsica)': (41.93, 8.74),
    'Andorra la Vella AD': (42.51, 1.52), 'Zermatt CH': (46.02, 7.75), 'Davos CH': (46.80, 9.84),
    'Lenzerheide CH': (46.73, 9.56), 'Leogang AT': (47.44, 12.76), 'Saalbach AT': (47.39, 12.64),
    'Innsbruck AT': (47.27, 11.39), 'Schladming AT': (47.39, 13.69), 'Livigno IT': (46.54, 10.14),
    'Val di Sole IT': (46.31, 10.85), 'Finale Ligure IT': (44.17, 8.34), 'Bolzano IT': (46.50, 11.35),
    'Kranjska Gora SI': (46.48, 13.79), 'Maribor SI': (46.55, 15.65), 'Winterberg DE': (51.19, 8.53),
    'Todtnau DE (Black Forest)': (47.83, 7.94), 'Geisskopf DE': (48.98, 13.08), 'Harz Braunlage DE': (51.73, 10.61),
    'Spindleruv Mlyn CZ': (50.73, 15.61), 'Rychlebske CZ': (50.27, 17.10), 'Jasna SK': (48.95, 19.59),
    'Szczyrk PL': (49.72, 19.03), 'Zakopane PL': (49.30, 19.95), 'Swieradow PL': (50.91, 15.34),
    'Hafjell NO': (61.23, 10.45), 'Trysil NO': (61.31, 12.26), 'Bergen NO': (60.39, 5.32),
    'Tromso NO': (69.65, 18.96), 'Ruka FI': (66.17, 29.15), 'Levi FI': (67.80, 24.81),
    'Helsinki FI': (60.17, 24.94), 'Copenhagen DK': (55.68, 12.57), 'Stockholm SE': (59.33, 18.07),
    'Are SE': (63.40, 13.08), 'Palermo IT (Sicily)': (38.12, 13.36), 'Cagliari IT (Sardinia)': (39.22, 9.12),
}
def nearest(p, comp=None):
    best = 1e9
    for a, b, pts, k, nm in edges:
        if comp is not None and f(a) != comp: continue
        for r in pts:
            dd = km(p, r)
            if dd < best: best = dd
    return best
print('test towns: km to nearest vertex of the main component (and of any component)')
for t, p in TEST.items():
    m, a = nearest(p, main), nearest(p)
    flag = '' if m < 30 else '   <-- not on main network' if a < 30 else '   <-- far from any road'
    print(f'  {t:<26} {m:6.1f}  {a:6.1f}{flag}')
