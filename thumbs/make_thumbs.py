"""Thumbnails A/B/C for Works Town Ep. 6 (Gwalia) in the locked style (wt_style.py; fonts from klaude/workstown-title/fonts), per the thumbnail plan.
The title already says "ghost town" and "$800 million", so no money and no Hoover on any thumbnail.
A (lead): EMPTY IN / 3 WEEKS. over a rusted Gwalia tin cottage on red dirt (photo Bahnfrend, 2018, CC BY-SA 4.0), sky pulled to ink; tag 1963.
B: STILL / DIGGING. over the Gwalia pit (photo Bahnfrend, 2018, CC BY-SA 4.0; it is Gwalia, not the Super Pit); tag 2 KM.
C (reserve): SAVED FROM / BULLDOZERS. over a restored Gwalia cottage (photo Bahnfrend, 2018, CC BY-SA 4.0); tag 1972."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); TG.STAMP = S.STAMP
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
os.makedirs('out', exist_ok=True)
CAP = 'GWALIA, WA · 1896–TODAY'
def fit(name, fx=.5, fy=.5, z=1.0):
    im = Image.open(f'../assets/{name}.jpg').convert('RGB'); r = S.W / S.H
    w, h = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
    w, h = round(w / z), round(h / z); x0, y0 = round((im.width - w) * fx), round((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((S.W, S.H), Image.LANCZOS)
def sharpen(im): return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
def grade(im, mode):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True)
    if mode == 'cool': a = g * np.array([.86, .95, 1.08]) * 1.0
    elif mode == 'warm': a = a * np.array([1.06, 1.0, .9])
    else: a = .06 + a * .94   # neutral, lifted shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def tagged(c, text, x=48, y=478, d=150):
    t = TG.tag(d, text, seed=3, size=.42 if len(text) <= 2 else .3, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); mk = t.split()[3].filter(ImageFilter.GaussianBlur(12)); sh.paste((0, 0, 0, 170), (x + 14, y + 22), mk); c.alpha_composite(sh); c.alpha_composite(t, (x, y))
    return c.convert('RGB')
def pit(im, start=.62):   # the bottom third sinks into black, as if eaten from below
    a = np.asarray(im).astype(np.float32) / 255; h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    k = np.clip((y - start) / (1 - start), 0, 1) ** 1.3; return Image.fromarray((np.clip(a * (1 - .94 * k), 0, 1) * 255).astype(np.uint8))
def warm_roof(im, amt=1.12):
    a = np.asarray(im).astype(np.float32) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]; m = np.clip((r - b - .12) * 4, 0, 1)[..., None]
    a = a * (1 - m) + np.clip(a * np.array([amt, 1.0, .9]), 0, 1) * m; return Image.fromarray((a * 255).astype(np.uint8))
def ink_sky(im, amt=.55, cut=.5):   # pull the sky down: darken bright low-saturation pixels in the top part
    a = np.asarray(im).astype(np.float32) / 255; h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    w = np.clip((cut - y) / cut, 0, 1) ** .8; L = a.mean(2, keepdims=True); m = np.clip((L - .45) * 2.5, 0, 1)
    a = a * (1 - amt * w * m) ; a = a * np.array([.92, .96, 1.04]) ** (w * m); return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def sepia(im, k=.5):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True); s_ = g * np.array([1.07, .98, .84]); a = a * (1 - k) + s_ * k
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
# A — EMPTY IN 3 WEEKS.
a = sharpen(S.pop(fit('c_ghost9', .3, .6, 1.1), color=.95, contrast=1.1)); a = warm_roof(ink_sky(a, .7, .55), 1.1); a = S.grad(a, top=330, tmax=170, left=720, lmax=200, bottom=200, bmax=120)
a, _ = S.words(a, [[('EMPTY IN', S.WHITE)], [('3 WEEKS.', S.BRASS)]], 48, 60, 560, start=170); a = tagged(a, '1963', x=47, y=478); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — STILL DIGGING.
b = sharpen(S.pop(fit('c_mine1', .55, .7, 1.08), color=1.0, contrast=1.08)); b = ink_sky(b, .75, .45); b = S.grad(b, top=300, tmax=160, left=700, lmax=200, bottom=200, bmax=120)
b, _ = S.words(b, [[('STILL', S.WHITE)], [('DIGGING.', S.BRASS)]], 48, 60, 560, start=180); b = tagged(b, '2 KM', x=47, y=478); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — SAVED FROM BULLDOZERS.
c = sharpen(S.pop(fit('c_ghost10', .6, .5, 1.05), color=1.0, contrast=1.08)); c = ink_sky(c, .6, .5); c = S.grad(c, top=320, tmax=170, left=780, lmax=210, bottom=220, bmax=150)
c, _ = S.words(c, [[('SAVED FROM', S.WHITE)], [('BULLDOZERS.', S.BRASS)]], 48, 60, 620, start=150); c = tagged(c, '1972', x=47, y=478); S.finish(c, CAP, 'out/thumb_C.jpg')
for k in 'ABC': Image.open(f'out/thumb_{k}.jpg').resize((360, 203), Image.LANCZOS).save(f'out/phone_{k}.png')
print('thumbs A B C')
