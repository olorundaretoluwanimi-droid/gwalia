#!/usr/bin/env python3
"""raw/ → assets/ for Works Town Ep. 6 (Gwalia). State Library of WA photos (raw/slwa/<b-number>_<n>.jpg, pre-1955, out of copyright) → assets/s_<b>_<n>.jpg.
NAA previews (raw/naa/n<ItemID>.png, captured at their native ~425–450 px): trim the black capture border, cut the
"National Archives of Australia · NAA: …" watermark strip off the bottom and the negative-sleeve notch off the left edge, auto-contrast.
Commons stills (raw/c_*): sRGB JPEG, long side ≤ 2400. Maps: Natural Earth land (public domain) → assets/map.json
(world at 110m for the voyage; the Adelaide plains at 10m, clipped to a box). Then assets/sizes.json and assets/clips.json.
Run with the library Python (Pillow, numpy)."""
import os, glob, json
import numpy as np
from PIL import Image, ImageOps
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); A = 'assets'; os.makedirs(A, exist_ok=True)

def save(im, name, maxs=2400, auto=False):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (234, 223, 198, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    if auto: im = ImageOps.autocontrast(im, cutoff=.4)
    if max(im.size) > maxs: im.thumbnail((maxs, maxs), Image.LANCZOS)
    im.save(f'{A}/{name}.jpg', quality=90)

for f in sorted(glob.glob('raw/slwa/*.jpg')):   # State Library of WA (pre-1955, out of copyright); trim white scan margins
    n = 's_' + os.path.splitext(os.path.basename(f))[0]
    if os.path.exists(f'{A}/{n}.jpg') and os.path.getmtime(f'{A}/{n}.jpg') > os.path.getmtime(f): continue
    im = Image.open(f).convert('RGB'); g = np.asarray(im.convert('L')).astype(float)
    rows = np.where(g.mean(1) < 236)[0]; cols = np.where(g.mean(0) < 236)[0]
    if len(rows) > 50 and len(cols) > 50: im = im.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))
    save(im, n, auto=True)
# Commons
for f in sorted(glob.glob('raw/c_*.*')):
    n = os.path.splitext(os.path.basename(f))[0]
    if os.path.exists(f'{A}/{n}.jpg') and os.path.getmtime(f'{A}/{n}.jpg') > os.path.getmtime(f): continue
    save(Image.open(f), n)

# ── maps ──
def clip(ring, x0, y0, x1, y1):   # Sutherland–Hodgman against a box
    def cl(P, inside, inter):
        out = []
        for i in range(len(P)):
            a, b = P[i - 1], P[i]
            if inside(b):
                if not inside(a): out.append(inter(a, b))
                out.append(b)
            elif inside(a): out.append(inter(a, b))
        return out
    def ix(xc): return lambda a, b: (xc, a[1] + (b[1] - a[1]) * (xc - a[0]) / (b[0] - a[0]))
    def iy(yc): return lambda a, b: (a[0] + (b[0] - a[0]) * (yc - a[1]) / (b[1] - a[1]), yc)
    P = ring
    for ins, it in [(lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)), (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))]:
        if not P: break
        P = cl(P, ins, it)
    return P
def rings(gj):
    for ft in gj['features']:
        g = ft['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for p in polys: yield p[0]
world = [[[round(x, 2), round(y, 2)] for x, y in r] for r in rings(json.load(open('raw/geo/ne_110m_land.geojson')))]
BOX = (112.5, -36.0, 125.5, -25.5)   # south-west WA: Perth, Albany, Kalgoorlie, Leonora, Gwalia
local = []
for r in rings(json.load(open('raw/geo/ne_10m_land.geojson'))):
    xs = [p[0] for p in r]; ys = [p[1] for p in r]
    if max(xs) < BOX[0] or min(xs) > BOX[2] or max(ys) < BOX[1] or min(ys) > BOX[3]: continue
    # no box clipping (it broke the fill east of the gulf): keep the whole ring, full detail near the box, every 40th point far away
    X0, Y0, X1, Y1 = BOX[0] - 1, BOX[1] - 1, BOX[2] + 1, BOX[3] + 1
    c = [p for i, p in enumerate(r) if (X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1) or i % 25 == 0]
    if len(c) > 2: local.append([[round(x, 3), round(y, 3)] for x, y in c])
json.dump(dict(world=world, local=local), open(f'{A}/map.json', 'w'), separators=(',', ':'))
print('map: world rings', len(world), 'local rings', len(local), sum(len(r) for r in local), 'pts')

sizes = {}
for f in glob.glob(f'{A}/*.jpg'):
    im = Image.open(f); sizes[os.path.splitext(os.path.basename(f))[0]] = im.size
json.dump(sizes, open(f'{A}/sizes.json', 'w'), indent=0); json.dump({}, open(f'{A}/clips.json', 'w'))
print(len(sizes), 'stills')
