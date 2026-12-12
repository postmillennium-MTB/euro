"""Check that every country colour in PROVINCES holds >= 3:1 contrast against every surface
token (--bg, --bg-card, --bg-raised, --bg-hover) of all four colour schemes in index.html.

Usage: python3 -I tools/check_colors.py index.html
Prints the weakest pair per country and exits 1 if any falls below 3:1 (WCAG 1.4.11)."""
import re, sys
html = open(sys.argv[1], encoding='utf-8').read()

def lum(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)])
    return (lb + 0.05) / (la + 0.05)

blocks = {'boreal': re.search(r':root \{(.*?)\}', html, re.S).group(1)}
for t in ('granite', 'maple', 'alpine'):
    blocks[t] = re.search(r'body\[data-theme="%s"\] \{(.*?)\}' % t, html, re.S).group(1)
surfaces = {}
for t, css in blocks.items():
    for tok in ('bg', 'bg-card', 'bg-raised', 'bg-hover'):
        m = re.search(r'--%s:\s*(#[0-9A-Fa-f]{6})' % tok, css)
        surfaces[f'{t} --{tok}'] = m.group(1)

reg = re.search(r'const PROVINCES = \[(.*?)\n\];', html, re.S).group(1)
bad = False
for code, col in re.findall(r"code:'(\w+)'.*?color:'(#[0-9A-Fa-f]{6})'", reg, re.S):
    worst = min(surfaces.items(), key=lambda kv: ratio(col, kv[1]))
    r = ratio(col, worst[1])
    bad |= r < 3
    print(f'{code} {col}  weakest {r:.2f}:1 on {worst[0]}' + ('  FAIL' if r < 3 else ''))
sys.exit(1 if bad else 0)
