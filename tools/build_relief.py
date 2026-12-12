"""Build the baked-in hillshade (EU_RELIEF) for the Europe guide.

Usage: python3 -I build_relief.py <tile_dir> <out.webp> [zoom] [width] [quality]
The guide's copy was built with: Z_EXAG=6 python3 -I build_relief.py tiles relief.webp 6 1500 50
Downloads nothing itself: fetch the Terrarium tiles listed by `--list` into <tile_dir> first, e.g.
  python3 -I build_relief.py --list 6 | while read z x y; do
    curl -sfo tiles/$z-$x-$y.png https://s3.amazonaws.com/elevation-tiles-prod/terrarium/$z/$x/$y.png; done

Source: Mapzen/Tilezen Terrain Tiles on AWS Open Data (Terrarium encoding: metres =
R*256 + G + B/256 - 32768), built from SRTM, GMTED2010, ETOPO1, EU-DEM and national data;
the guide's map credit says so.

Output: one grey channel in Web Mercator pixel space, covering exactly the box below (RELIEF_BOUNDS
in index.html), so a Leaflet imageOverlay lines up with the land. 128 is flat ground; darker is
shadow, lighter is sunlit slope. The guide draws it with CSS mix-blend-mode: hard-light, where 128
changes nothing, so the sea (set to 128) is untouched and one picture shades every theme.
Z_EXAG (environment variable) sets the vertical exaggeration.
"""
import sys, math, pathlib
import numpy as np
from PIL import Image

LON_W, LON_E, LAT_N, LAT_S = -6.0, 32.0, 70.5, 41.5   # RELIEF_BOUNDS in index.html
AZIMUTH, ALTITUDE = 315.0, 45.0                           # light from the north-west, 45 deg up
Z_EXAG = float(__import__("os").environ.get("Z_EXAG", "5"))   # vertical exaggeration; z6 pixels are ~1-2 km, so flat-looking without it
SHADE_GAIN, LIGHT_GAIN = 1.0, 0.55                        # max alpha of shadows / highlights

def tile_xy(lon, lat, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y

def tile_range(z):
    x0, y0 = tile_xy(LON_W, LAT_N, z); x1, y1 = tile_xy(LON_E, LAT_S, z)
    return int(x0), int(x1), int(y0), int(y1), (x0, y0, x1, y1)

if sys.argv[1] == '--list':
    z = int(sys.argv[2]); xa, xb, ya, yb, _ = tile_range(z)
    for x in range(xa, xb + 1):
        for y in range(ya, yb + 1): print(z, x, y)
    sys.exit()

tiles, out = pathlib.Path(sys.argv[1]), sys.argv[2]
z = int(sys.argv[3]) if len(sys.argv) > 3 else 7
width = int(sys.argv[4]) if len(sys.argv) > 4 else 700
xa, xb, ya, yb, (fx0, fy0, fx1, fy1) = tile_range(z)
mosaic = np.zeros(((yb - ya + 1) * 256, (xb - xa + 1) * 256), np.float32)
for x in range(xa, xb + 1):
    for y in range(ya, yb + 1):
        p = tiles / f'{z}-{x}-{y}.png'
        a = np.asarray(Image.open(p).convert('RGB'), np.float32)
        mosaic[(y - ya) * 256:(y - ya + 1) * 256, (x - xa) * 256:(x - xa + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
# crop to the exact box, in tile-pixel units
c0, r0 = int(round((fx0 - xa) * 256)), int(round((fy0 - ya) * 256))
c1, r1 = int(round((fx1 - xa) * 256)), int(round((fy1 - ya) * 256))
elev = mosaic[r0:r1, c0:c1]
# ground size of one pixel (metres) at each row, for the slope
lat_rows = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * ((np.arange(r0, r1) + 0.5) / 256 + ya) / 2 ** z))))
px_m = 40075016.686 * np.cos(np.radians(lat_rows)) / (256 * 2 ** z)
dzdy, dzdx = np.gradient(elev * Z_EXAG)
dzdx /= px_m[:, None]; dzdy /= px_m[:, None]
slope = np.arctan(np.hypot(dzdx, dzdy))
aspect = np.arctan2(-dzdx, dzdy)
az, alt = math.radians(360 - AZIMUTH + 90), math.radians(ALTITUDE)
shade = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
flat = math.sin(alt)
dark = np.clip((flat - shade) / flat, 0, 1) * SHADE_GAIN
light = np.clip((shade - flat) / (1 - flat), 0, 1) * LIGHT_GAIN
land = elev > 0
# One grey channel: 128 = flat ground (no change under CSS mix-blend-mode: hard-light), darker =
# shadow, lighter = highlight. Sea is 128, so it is untouched. A grey picture compresses far
# better than the NZ guide's black/white + alpha one, which matters at Europe's size.
grey = np.clip(128 + (light - dark) * 127, 0, 255)
grey = np.where(land, grey, 128).astype(np.uint8)
img = Image.fromarray(grey, 'L')
h = round(img.height * width / img.width)
q = int(sys.argv[5]) if len(sys.argv) > 5 else 55
img.resize((width, h), Image.LANCZOS).save(out, 'WEBP', quality=q, method=6)
print(out, width, h, pathlib.Path(out).stat().st_size, 'bytes')
