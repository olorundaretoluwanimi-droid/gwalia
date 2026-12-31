#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 6, "This Australian Ghost Town's Name Went Bust for $800 Million" (Gwalia) → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code): "the winder's reel", E minor / G major, 4/4 at 92 BPM — a new key, metre and band for Works Town
(accordion, solo violin, vibraphone pulse, pizzicato bass, horn and strings; no piano, no guitar, no music box, no bells). ONE score on ONE
continuous bar grid from the first note to the credits; every bar's chord comes from one global timeline, and when a chapter changes, the old
colour fades over two bars while the new one fades in on the same chords: no stops, no silences, never two tunes at once.
  Cold open and Now: a light modern pulse (pizzicato bass, soft vibraphone eighths, violas). 2004: cool and sparse (vibraphone, low strings).
  1981: warmer (accordion chords, pizzicato cellos, the violin tune). 1963: the low point, slow strings only, the tune in minor on violin.
  1898: brighter (accordion bass-and-chord, violin tune in G major, horn). Close: runs forward again — the 1898 colour turns back into the pulse.
Sound marks (synthesised, the Works Town family, all kept low): the SAME short reversed string swell on every chapter card (the rewind),
  ONE low knock for the 1963 overwind, soft shutter on photos, paper for quote cards, soft stamps, the Works Town ident under the title.
  No engine, machine or mine hums; no noise beds or room tone.
Balance: every voice line levelled alike; score evened (−4/+6 dB) and ducked under speech; effects capped well under the voice."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(55); np.random.seed(55)
BPM = 92; BEAT = 60 / BPM; BAR = 4 * BEAT
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'Em': ('E2', ['B2', 'E3', 'G3']), 'C': ('C3', ['G3', 'C4', 'E4']), 'G': ('G2', ['D3', 'G3', 'B3']), 'D': ('D3', ['A3', 'D4', 'F#4']),
      'Am': ('A2', ['E3', 'A3', 'C4']), 'B': ('B2', ['F#3', 'B3', 'D#4']), 'Bm': ('B2', ['F#3', 'B3', 'D4'])}
PROG = {'pulse': ['Em', 'C', 'G', 'D'], 'cool': ['Em', 'Am', 'C', 'B'], 'warm': ['G', 'D', 'Em', 'C'], 'low': ['Em', 'Em', 'C', 'C', 'Am', 'Am', 'B', 'B'],
        'bright': ['G', 'D', 'Em', 'C']}
TUNE_MIN = [(0, 'B4', 2), (2, 'E5', 1), (3, 'G5', 1), (4, 'G5', 2), (6, 'E5', 1), (7, 'C5', 1), (8, 'D5', 3), (11, 'B4', 1), (12, 'A4', 2), (14, 'F#4', 2),
            (16, 'G4', 2), (18, 'B4', 1), (19, 'E5', 1), (20, 'E5', 2), (22, 'G5', 1), (23, 'E5', 1), (24, 'D5', 2), (26, 'B4', 1), (27, 'G4', 1), (28, 'A4', 2), (30, 'F#4', 1), (31, 'A4', 1)]   # over Em C G D ×2
TUNE_MAJ = [(0, 'D5', 2), (2, 'G5', 1), (3, 'B4', 1), (4, 'A4', 2), (6, 'D5', 1), (7, 'F#5', 1), (8, 'G5', 2), (10, 'E5', 1), (11, 'B4', 1), (12, 'C5', 3), (15, 'E5', 1),
            (16, 'D5', 2), (18, 'B4', 1), (19, 'G4', 1), (20, 'A4', 1), (21, 'B4', 1), (22, 'D5', 2), (24, 'E5', 2), (26, 'G5', 1), (27, 'E5', 1), (28, 'C5', 2), (30, 'D5', 2)]   # over G D Em C ×2
TUNE_LOW = [(0, 'B4', 4), (4, 'E5', 2), (6, 'D5', 2), (8, 'C5', 6), (14, 'B4', 2), (16, 'A4', 4), (20, 'C5', 2), (22, 'B4', 2), (24, 'B4', 8)]   # over the slow 'low' progression
title = next((s for s in SC if s['type'] == 'title'), None);   # None: no title card (30 Dec 2026), the hook flows into chapter 1
endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; VW = lambda i: VO[i]['t']
G0 = VW('h01') - BEAT          # the grid starts a beat before the first line and never moves
def bar_at(t): return int(np.floor((t - G0) / BAR + 1e-6))
def bt(i): return G0 + i * BAR
close_t = VO['z01']['t'] - 1.0
spans = [('hook', G0, (title['t0'] - .4) if title else tags[0]['t0'])] + [(s['chap'], tags[i]['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else close_t) for i, s in enumerate(tags)] + [('close', close_t, endcard['t0'] + 18)]
COL = {'hook': 'pulse', 'now': 'pulse', 'y04': 'cool', 'y81': 'warm', 'y63': 'low', 'y98': 'bright', 'close': 'bright'}
snap = lambda t: bar_at(t + BAR * .5)
SP = [(n, snap(a) if n != 'hook' else 0, snap(b)) for n, a, b in spans]
def chord(i):
    for n, b0, b1 in SP:
        if b0 <= i < b1:
            P_ = PROG[COL[n]]
            if n == 'close' and i >= b0 + 8: P_ = PROG['pulse']
            return P_[(i - b0) % len(P_)]
    return 'Em'
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, fade=1.0, **k):
    if fade > .01: ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v * (.55 + .45 * fade), pan=pan, gain=g * fade, **k))
XF = 2
def clamp01(v): return max(0.0, min(1.0, v))
def fader(i, b0, b1, first, last):
    fi = 1.0 if first else clamp01((i - (b0 - XF) + .5) / (2 * XF)); fo = 1.0 if last else clamp01(((b1 + XF) - i - .5) / (2 * XF)); return min(fi, fo)
def tune(i0, inst, T, v=.42, g=.12, pan=0, tr=0, fade=1.0):
    for b, p, n in T: q = oc(p, tr) if tr else p; E(bt(i0) + b * BEAT, inst, q, n * BEAT * .95, v, pan, g, fade)
def lo(bb): return bb if bb[-1] == '2' else oc(bb, -1)
def mid(bb): return bb if bb[-1] != '2' else oc(bb, 1)
def pulse(t, bb, cc, f, vib=.2):   # pizzicato bass on 1 and 3, soft vibraphone eighths
    E(t, 'contrabass_pizz', lo(bb), BEAT, .5, 0, .1, f); E(t + 2 * BEAT, 'contrabass_pizz', lo(bb), BEAT, .42, 0, .085, f)
    for j in range(8): E(t + j * BEAT / 2, 'vibraphone', oc(cc[j % 3], 1), BEAT * .45, vib * (1.1 if j % 2 == 0 else .8), .25, .03, f)
def accordion_oompah(t, bb, cc, f):
    for j in range(4): E(t + j * BEAT, 'accordion', mid(bb) if j % 2 == 0 else cc[1], BEAT * .6, .34 if j % 2 == 0 else .26, -.15, .11 if j % 2 == 0 else .08, f)
for k, (name, b0, b1) in enumerate(SP):
    first, last = k == 0, k == len(SP) - 1
    lo_i, hi = (b0 if first else b0 - XF), (b1 if last else b1 + XF)
    if name == 'hook' and title: hi = bar_at(title['t0'] - .4) + 1
    if name == 'hook' and not title: hi = b1 + 2 * XF   # no title: the cold-open colour carries on under the first card while chapter 1 comes in
    for i in range(lo_i, hi):
        t = bt(i)
        if t < G0 - .01 or t > DUR - 2: continue
        f = fader(i, b0, b1, first, last)
        if name == 'hook' and not title: f = clamp01(((b1 + 2 * XF) - i - .5) / (2 * XF))
        if name == 'hook' and title and t + BAR > title['t0']: f *= clamp01((title['t0'] - .3 - t) / BAR)   # breathes out into the ident (no hard stop)
        bb, cc = CH[chord(i)]
        if name in ('hook', 'now'):
            pulse(t, bb, cc, f, .2 if name == 'hook' else .22); E(t, 'violas', cc[1], BAR + .3, .16, .2, .045 if name == 'hook' else .03, f, attack=1.4)
            if name == 'hook': E(t, 'cellos', mid(bb), BAR + .3, .18, -.2, .04, f, attack=1.2)
            if name == 'now': E(t, 'cellos', mid(bb), BAR + .3, .2, -.2, .045, f, attack=1.2)
        elif name == 'y04':   # cool and sparse
            for j in (0, 3, 6): E(t + j * BEAT / 2, 'vibraphone', oc(cc[(j // 3) % 3], 1), BEAT * 1.2, .2, .25, .03, f)
            E(t, 'cellos', mid(bb), BAR + .3, .2, -.2, .05, f, attack=1.2); E(t, 'contrabass', lo(bb), BAR + .3, .22, 0, .06, f, attack=1.0)
        elif name == 'y81':   # warmer: accordion chords, pizzicato cellos
            for p in cc: E(t, 'accordion', p, BAR * .96, .24, -.1, .045, f, attack=.4)
            E(t, 'cellos_pizz', mid(bb), BEAT, .42, -.25, .09, f); E(t + 2 * BEAT, 'cellos_pizz', cc[0], BEAT, .34, -.25, .07, f)
            E(t, 'violas', cc[2], BAR + .3, .14, .25, .025, f, attack=1.4)
        elif name == 'y63':   # the low point: slow strings only
            E(t, 'contrabass', lo(bb), BAR + .4, .22, 0, .07, f, attack=1.4); E(t, 'cellos', mid(bb), BAR + .4, .22, -.2, .06, f, attack=1.6)
            E(t, 'violas', cc[1], BAR + .4, .17, .15, .04, f, attack=1.8); E(t, 'violins', oc(cc[2], 1), BAR + .4, .12, .3, .022, f, attack=2.0)
        elif name in ('y98', 'close'):   # brighter: accordion oom-pah; the close turns back into the pulse
            fwd = 0.0 if name == 'y98' else clamp01((i - b0 - 6) / 4)
            accordion_oompah(t, bb, cc, f * (1 - fwd)); E(t, 'violas', cc[2], BAR + .3, .16, .25, .05, f * (1 - fwd), attack=1.4); E(t, 'cellos', mid(bb), BAR + .3, .18, -.2, .045, f * (1 - fwd), attack=1.2)
            if fwd > 0: pulse(t, bb, cc, f * fwd, .2); E(t, 'cellos', mid(bb), BAR + .3, .2, -.2, .045, f * fwd, attack=1.2)
    # each colour's tune on the card downbeat (the card has no voice), once more later in long chapters
    if name == 'hook': pass
    elif name == 'now': tune(b0, 'horn', TUNE_MIN, v=.34, g=.08, tr=-1)
    elif name == 'y04': tune(b0, 'clarinet', TUNE_MIN, v=.3, g=.06, tr=-1)
    elif name == 'y81': tune(b0, 'violin', TUNE_MAJ, v=.38, g=.09); tune(b0 + 16, 'accordion', TUNE_MAJ, v=.3, g=.05)
    elif name == 'y63': tune(b0, 'violin', TUNE_LOW, v=.34, g=.08); tune(b0 + 16, 'violin', TUNE_LOW, v=.3, g=.07, tr=-1)
    elif name == 'y98': tune(b0, 'violin', TUNE_MAJ, v=.4, g=.1); tune(b0 + 8, 'horn', TUNE_MAJ, v=.3, g=.06, tr=-1); tune(b0 + 16, 'accordion', TUNE_MAJ, v=.3, g=.05)
    elif name == 'close':
        tune(b0, 'violin', TUNE_MAJ, v=.36, g=.09); te = bar_at(endcard['t0']) + 1; tune(te, 'horn', TUNE_MIN, v=.32, g=.08, tr=-1)
        [E(bt(te + 8), 'violas', p, 6, .2, .1, .05, attack=1.0) for p in ('E3', 'B3', 'G4')]; E(bt(te + 8), 'contrabass', 'E2', 6, .2, 0, .06, attack=1.0)
ev = [e for e in ev if e['t'] < DUR - 1]
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.6, mix=.22)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (6 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
if title: i0, i1 = int((title['t0'] - .6) * SR), int((title['t0'] + 7.0) * SR); ff = int(.6 * SR)   # under the ident the ident is the only music: a short fade, never a cut
if title: mus[i0:i0 + ff] *= np.linspace(1, 0, ff)[:, None]; mus[i0 + ff:i1] = 0
if title: fi = int(1.4 * SR); mus[i1:i1 + fi] *= np.linspace(0, 1, fi)[:, None]
# ── sound marks (kept low) ──
fx = np.zeros((N, 2), np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def card_thump(v=1.0): return (thump(.6, 70) * v).astype(np.float32)
def verdict(v=1.0):   # the 1963 overwind: one low knock with a short dull metal edge (no ring)
    k = thump(.35, 62) * 1.0; s = bp(noise(.12), 600, 2400) * env_exp(.12, .025); n = len(k); s = np.pad(s, (0, max(0, n - len(s))))[:n]
    return (norm(k + s * .35) * v).astype(np.float32)
_sw = S.render([dict(t=.05, inst='violins', pitch='B4', dur=1.4, vel=.4, pan=0, gain=.3, attack=.05), dict(t=.05, inst='violas', pitch='E4', dur=1.4, vel=.4, pan=0, gain=.3, attack=.05)], dur=2.0, master=False)
SWELL = (_sw[::-1] / (np.abs(_sw).max() + 1e-9)).astype(np.float32)   # the rewind: the same reversed string swell on every card
for c in CU['cues']:
    if c['k'] == 'card': add(fx, card_thump(.22), c['t'] + .05, .08, 0); add(fx, SWELL[:, 0], c['t'] + c.get('pk', 2.4) - len(SWELL) / SR, .055, -.15); add(fx, SWELL[:, 1], c['t'] + c.get('pk', 2.4) - len(SWELL) / SR, .055, .15)
    elif c['k'] == 'verdict': add(fx, verdict(.5), c['t'], .12, 0)
    elif c['k'] == 'shutter': add(fx, shutter(.3), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.45), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.2, 140), c['t'], .035, .2)
if title: I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
if title: I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
if title: add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
if title: h8 = VO['h10']; i0, i1 = int(h8['t'] * SR), int((h8['t'] + h8['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
MG = float(os.environ.get('MG', 12.0))
out = mus * MG + fx * .7 + voc
if os.environ.get('STEM'): sf.write(os.path.join(D, 'out/stem_bed.wav'), (mus * MG + fx * .7).astype(np.float32), SR)
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * MG)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * MG + fx * .7)[vm]), 1), 'music alone', round(db((mus * MG)[~vm]), 1))
# loudest effect peaks vs the voice (effects must never jump out)
fpk = np.abs(fx).max(1); w = int(.05 * SR); pk = [float(fpk[i:i + w].max()) for i in range(0, N - w, w)]
print('fx peak', round(20 * np.log10(max(pk) * .7 + 1e-9), 1), 'dBFS (voice peak', round(20 * np.log10(np.abs(voc).max() + 1e-9), 1), ')')
