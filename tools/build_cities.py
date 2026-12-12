"""Build EU_CITIES: the Europe guide's counterpart of CA_CITIES.

Source: Natural Earth 1:10m populated places (simple), public domain.
Format (same as CA_CITIES): [[name, lat, lng, minZoom], ...], lat/lng rounded to 0.01,
name = Natural Earth's `name` field (UTF-8, e.g. "Zürich", as CA_CITIES has "Québec").

Zoom tiers, chosen by Natural Earth scalerank (lower = more important):
  4: capitals of the 12 guide countries, other capitals and cities with scalerank <= 2
  5: all national capitals, scalerank <= 3 in the heartland (below), guide-country
     cities scalerank <= 4
  6: scalerank <= 4 inside lon -5.5..25 / lat 41..71.5, or <= 6 in a guide country or a
     mountain region
  7: towns in the mountain regions (Alps, Pyrenees, Vosges/Jura, German uplands,
     Sudetes/Carpathians, Scandinavia) up to scalerank 10, guide countries up to 7;
     at this zoom towns go region by region (Alps, Pyrenees, Vosges/Jura, Sudetes/
     Carpathians, German uplands, Scandinavia), then other guide-country towns
Within each tier candidates go by (scalerank, -population); a label is kept only if its
estimated box doesn't overlap a label already shown at that zoom (Web Mercator pixels),
so the map never stacks names.

Usage: python3 -I build_cities.py ne_10m_populated_places_simple.geojson OUT.json [max_labels]
"""
import sys, json, math
SRC, OUT = sys.argv[1], sys.argv[2]
MAXN = int(sys.argv[3]) if len(sys.argv) > 3 else 200
LON0, LAT0, LON1, LAT1 = -11, 35.5, 34, 71.5
GUIDE3 = {'CHE', 'DEU', 'POL', 'FRA', 'AUT', 'ITA', 'SVN', 'NOR', 'AND', 'FIN', 'CZE', 'SVK'}
REGIONS = {   # lon0, lat0, lon1, lat1
    'Alps': (5.0, 43.6, 16.5, 48.1),
    'Pyrenees': (-2.0, 42.0, 3.3, 43.4),
    'Vosges/Jura': (5.5, 46.3, 7.9, 48.9),
    'German uplands': (6.5, 47.5, 14.5, 52.0),
    'Sudetes/Carpathians': (14.5, 48.8, 23.5, 51.2),
    'Scandinavia': (4.5, 58.0, 31.5, 71.5),
}
NORDIC = {'NOR', 'SWE', 'FIN', 'DNK'}
def region(p):
    for k, (a, b, c, d) in REGIONS.items():
        if k == 'Scandinavia' and p['adm0_a3'] not in NORDIC: continue
        if a <= p['longitude'] <= c and b <= p['latitude'] <= d: return k
    return None
# order of preference for the zoom-7 towns: the bike-park heartland first
RPRI = {k: i for i, k in enumerate(['Alps', 'Pyrenees', 'Vosges/Jura', 'Sudetes/Carpathians', 'German uplands', 'Scandinavia'])}

fs = [f['properties'] for f in json.load(open(SRC, encoding='utf-8'))['features']]
import re
def clean(n):   # NE has stray double spaces and invisible marks ("St.  Petersburg", "Granada\u200e")
    return re.sub(r'\s+', ' ', re.sub(r'[\u200b-\u200f\u202a-\u202e\ufeff]', '', n)).strip()
for p in fs: p['name'] = clean(p['name'])
fs = [p for p in fs if LON0 <= p['longitude'] <= LON1 and LAT0 <= p['latitude'] <= LAT1]
cap = lambda p: p['featurecla'] == 'Admin-0 capital'
guide = lambda p: p['adm0_a3'] in GUIDE3

def core(p):   # the guide's heartland: beyond it (Turkey, N. Africa, Russia...) only tiers 4-5
    return -5.5 <= p['longitude'] <= 25 and 41 <= p['latitude'] <= 71.5

def tier(p):
    sr, reg = p['scalerank'], region(p)
    if cap(p) and (guide(p) or sr <= 3) or sr <= 2: return 4
    if cap(p) or (sr <= 3 and core(p)) or (guide(p) and sr <= 4): return 5
    if (sr <= 4 and core(p)) or (sr <= 6 and (guide(p) or reg)): return 6
    if (reg and sr <= 10) or (guide(p) and sr <= 7): return 7
    return None

def px(p, z):
    s = 256 * 2 ** z
    x = (p['longitude'] + 180) / 360 * s
    la = math.radians(p['latitude'])
    y = (1 - math.log(math.tan(la) + 1 / math.cos(la)) / math.pi) / 2 * s
    return x, y

def box_of(p, z):
    # .map-city label: ~6.2 px per character at the guide's label size, 14 px tall, centred,
    # plus 4 px breathing room each side
    x, y = px(p, z)
    w = 6.2 * len(p['name']) + 8; h = 18
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)

def hit(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

kept = []   # (p, minZoom)
seen = set()
for z in (4, 5, 6, 7):
    cands = [p for p in fs if tier(p) is not None and tier(p) <= z and p['ne_id'] not in seen]
    # guide capitals first, then by importance
    cands.sort(key=lambda p: (not (cap(p) and guide(p)), RPRI.get(region(p), 9) if z == 7 else 0,
                              p['scalerank'], -p['pop_max']))
    for p in cands:
        if len(kept) >= MAXN: break
        b = box_of(p, z)
        if any(hit(b, box_of(q, z)) for q, _ in kept): continue
        kept.append((p, z)); seen.add(p['ne_id'])
out = [[p['name'], round(p['latitude'], 2), round(p['longitude'], 2), z] for p, z in kept]
js = json.dumps(out, separators=(',', ':'), ensure_ascii=False)
open(OUT, 'w', encoding='utf-8').write(js)
import collections
print('labels', len(out), 'by zoom', sorted(collections.Counter(c[3] for c in out).items()), 'bytes', len(js.encode()))
print('by region', collections.Counter(region(p) for p, _ in kept))
missing = [p['name'] for p in fs if cap(p) and guide(p) and p['ne_id'] not in seen]
print('guide capitals missing:', missing)
for zz in (4, 5, 6, 7): print(zz, ', '.join(c[0] for c in out if c[3] == zz))
