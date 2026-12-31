// ── this episode's motion graphics: Gwalia, "rewind by the winder" ──
// THE WINDER on every chapter card: the winding engine's depth indicator, its dial marked in years instead of feet. Each card winds the cage
// further UP the shaft and further BACK in time (now → 2004 → 1981 → 1963 → 1898); the year window rolls backwards with it. The 1963 card
// OVERWINDS (the needle runs into the red, the cage hits the sheave, the glass cracks), as the ore cart did on 27 December 1963. The close lets
// the cage run back down to now. Also: the 2004 share certificate and the August calendar, gold sacks sold before they were dug (hedging),
// the creditors' queue of brass tags and the seven-judge bench, the tin cottages (the bulldozers stopped, the restoration rights auctioned),
// December 1963 on a calendar page, the town emptying on to a train (1 dot = 10 people), the Hoover Decline spiral, the last whistle,
// WA maps (Natural Earth), and the State Hotel's plate, which comes back in every era. All drawings illustrative. Spliced into index.html.
const GOLD = '#d9a441', GOLD2 = '#f0c35e', RED = '#a8321f', DIRT = '#7a3b22', DIRT2 = '#a4532d', TIN = '#8d918c', TIN2 = '#6b6f6b', ROPE = '#b9a77f';
function wrapLines(s, o, maxW) { const ws = s.split(' '), out = []; let cur = '';
  for (const w of ws) { const t = cur ? cur + ' ' + w : w; if (measure(t, o) > maxW && cur) { out.push(cur); cur = w; } else cur = t; } if (cur) out.push(cur); return out; }
function dustGround(t, k = 1) {   // coal ground with a faint red-dirt glow low in the frame
  ground(); const g = x.createRadialGradient(W * .5, H + 260, 60, W * .5, H + 260, 1100); g.addColorStop(0, `rgba(150,70,35,${.17 * k})`); g.addColorStop(1, 'rgba(150,70,35,0)');
  x.fillStyle = g; x.fillRect(0, 0, W, H); x.save(); x.globalAlpha = .05; x.fillStyle = GRAIN[Math.floor(t * 12) % 6]; x.fillRect(0, 0, W, H); x.restore(); }
const drawNote = (X, Y, a, b, al = 'left', ac = C.brass) => { txt(a, X, Y, { s: 24, f: 'Adv', ls: 3, c: ac, al, sh: 'rgba(0,0,0,.9)' }); if (b) txt(b, X, Y + 32, { s: 19, f: 'Mono', w: 600, ls: 1, c: C.dim, al, sh: 'rgba(0,0,0,.9)' }); };

// ── the winder: dial in years, cage on the rope ──
const DIALY = [1898, 1963, 1981, 2004, 2026], DIALA = [-128, -64, 0, 64, 128];
function yAng(y) { if (y <= DIALY[0]) return DIALA[0] - (DIALY[0] - y) * .9; for (let i = 0; i < 4; i++) if (y <= DIALY[i + 1]) return lerp(DIALA[i], DIALA[i + 1], (y - DIALY[i]) / (DIALY[i + 1] - DIALY[i])); return DIALA[4]; }
function cageY(y) { return lerp(250, 930, (yAng(y) - DIALA[0]) / (DIALA[4] - DIALA[0])); }
function sheave(X, Y, r, ang, a = 1) { x.save(); x.globalAlpha *= a; x.translate(X, Y); x.rotate(ang); x.strokeStyle = '#8b7d62'; x.lineWidth = 7; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke();
  x.lineWidth = 4; for (let i = 0; i < 6; i++) { const q = i * Math.PI / 3; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(q) * r, Math.sin(q) * r); x.stroke(); } x.fillStyle = '#8b7d62'; x.beginPath(); x.arc(0, 0, 10, 0, 7); x.fill(); x.restore(); }
function headframeBg(X, a) {   // faint timber incline headframe behind the rope
  x.save(); x.globalAlpha *= a; x.strokeStyle = '#3d362b'; x.lineWidth = 6; const T = 120, B = 1080;
  const L = [[X - 90, B, X - 10, T], [X + 140, B, X + 30, T], [X + 330, B, X + 40, T + 40]]; for (const [a1, b1, c1, d1] of L) { x.beginPath(); x.moveTo(a1, b1); x.lineTo(c1, d1); x.stroke(); }
  x.lineWidth = 3; for (let y = T + 80; y < B; y += 110) { const k = (y - T) / (B - T); x.beginPath(); x.moveTo(lerp(X - 10, X - 90, k), y); x.lineTo(lerp(X + 30, X + 140, k), y + 55); x.lineTo(lerp(X + 40, X + 330, k), y); x.stroke(); }
  x.restore(); }
// the dial; o: year (needle), crack (0..1), red (overwind zone alpha), big
function winderDial(t, X, Y, R, yr, o = {}) {
  x.save(); x.translate(X, Y);
  x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 50; const rim = x.createRadialGradient(-R * .3, -R * .4, R * .2, 0, 0, R * 1.08);
  rim.addColorStop(0, '#d9ad62'); rim.addColorStop(.7, '#9c763b'); rim.addColorStop(1, '#5e4520'); x.fillStyle = rim; x.beginPath(); x.arc(0, 0, R + 26, 0, 7); x.fill(); x.shadowBlur = 0;
  x.fillStyle = C.paper; x.beginPath(); x.arc(0, 0, R, 0, 7); x.fill();
  x.save(); x.globalAlpha = .1; x.globalCompositeOperation = 'multiply'; x.beginPath(); x.arc(0, 0, R, 0, 7); x.clip(); x.fillStyle = GRAIN[Math.floor(t * 30) % 6]; x.fillRect(-R, -R, R * 2, R * 2); x.restore();
  const A = d => (d - 90) * Math.PI / 180;
  x.strokeStyle = RED; x.globalAlpha = .75 * (o.red ?? 1); x.lineWidth = R * .07; x.beginPath(); x.arc(0, 0, R * .9, A(-162), A(-136)); x.stroke(); x.globalAlpha = 1;
  txt('OVERWIND', Math.cos(A(-150)) * R * .74, Math.sin(A(-150)) * R * .74 + 6, { s: R * .045, f: 'Adv', ls: 2, c: RED, al: 'center', a: .9 * (o.red ?? 1) });
  x.strokeStyle = C.ink; for (let y = 1895; y <= 2026; y++) { const a = A(yAng(y)), big = DIALY.includes(y), mid = y % 10 === 0; if (!big && !mid && y % 5) continue;
    const r0 = big ? R * .8 : mid ? R * .85 : R * .88; x.lineWidth = big ? 5 : mid ? 2.5 : 1.5; x.beginPath(); x.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); x.lineTo(Math.cos(a) * R * .93, Math.sin(a) * R * .93); x.stroke(); }
  DIALY.forEach((y, i) => { const a = A(DIALA[i]); txt(i === 4 ? 'NOW' : String(y), Math.cos(a) * R * .66, Math.sin(a) * R * .66 + R * .03, { s: R * .085, f: 'Adv', ls: 1, c: C.ink, al: 'center' }); });
  txt('SONS OF GWALIA', 0, -R * .3, { s: R * .055, f: 'Adv', ls: 4, c: C.ink2, al: 'center' }); txt('DEPTH INDICATOR · READS IN YEARS', 0, -R * .22, { s: R * .032, f: 'Mono', w: 600, ls: 1, c: C.ink2, al: 'center' });
  // year window (rolls with the needle)
  const yy = Math.round(yr), ww = R * .5, wh = R * .17; x.fillStyle = '#1c1915'; x.fillRect(-ww / 2, R * .28, ww, wh); x.strokeStyle = '#9c763b'; x.lineWidth = 3; x.strokeRect(-ww / 2, R * .28, ww, wh);
  txt(o.label || String(yy), 0, R * .28 + wh * .78, { s: wh * .78, f: 'Adv', ls: 3, c: o.labelC || C.brass, al: 'center', id: 'wy' });
  const na = A(yAng(yr)) + (o.jit || 0); x.save(); x.rotate(na); x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 8; x.fillStyle = '#2a2118';
  x.beginPath(); x.moveTo(-R * .12, -9); x.lineTo(R * .86, -2.5); x.lineTo(R * .86, 2.5); x.lineTo(-R * .12, 9); x.closePath(); x.fill(); x.restore();
  x.fillStyle = '#9c763b'; x.beginPath(); x.arc(0, 0, R * .07, 0, 7); x.fill(); x.fillStyle = '#d9ad62'; x.beginPath(); x.arc(-R * .02, -R * .02, R * .03, 0, 7); x.fill();
  if (o.crack > 0) { const Rr = rnd(63); x.strokeStyle = 'rgba(40,30,20,.85)'; x.lineWidth = 2.2; const cx0 = Math.cos(A(-140)) * R * .55, cy0 = Math.sin(A(-140)) * R * .55;
    for (let i = 0; i < 9; i++) { let px = cx0, py = cy0, ang = Rr() * 7; x.beginPath(); x.moveTo(px, py); const n = Math.ceil(5 * o.crack);
      for (let j = 0; j < n; j++) { ang += (Rr() - .5) * .9; const L = R * (.08 + Rr() * .12); px += Math.cos(ang) * L; py += Math.sin(ang) * L; if (Math.hypot(px, py) > R * .97) break; x.lineTo(px, py); } x.stroke(); } }
  const gl = x.createLinearGradient(-R, -R, R, R); gl.addColorStop(0, 'rgba(255,255,255,.12)'); gl.addColorStop(.45, 'rgba(255,255,255,0)'); x.fillStyle = gl; x.beginPath(); x.arc(0, 0, R, 0, 7); x.fill();
  x.restore();
}
function ropeCage(t, X, yr, o = {}) {   // the rope from the sheave down to the cage; the cage's height reads the year
  const cy = cageY(yr), sy = 150; x.save(); x.strokeStyle = ROPE; x.lineWidth = 4; x.beginPath(); x.moveTo(X, sy); x.lineTo(X, cy - 34); x.stroke();
  x.fillStyle = '#2a251e'; x.strokeStyle = '#9c8a66'; x.lineWidth = 3; x.fillRect(X - 30, cy - 34, 60, 78); x.strokeRect(X - 30, cy - 34, 60, 78);
  x.beginPath(); x.moveTo(X - 30, cy + 5); x.lineTo(X + 30, cy + 5); x.stroke();
  for (const y of DIALY) { const ty = cageY(y); hair(X + 50, ty, X + 80, ty, '#5e574c', 2); txt(y === 2026 ? 'NOW' : String(y), X + 92, ty + 8, { s: 22, f: 'Adv', ls: 2, c: Math.abs(y - yr) < 1.5 ? C.brass : C.faint }); }
  x.restore(); sheave(X - 50, 118, 52, -(o.spin || 0), 1);
}
function winderAt(s, t) {   // needle year for a card / winder scene; overwind adds an overshoot
  const a = s.from, b = s.to, t0 = s.t0 + (s.wAt ?? .5), dur = s.wDur ?? 2.4, k = seg(t, t0, t0 + dur);
  if (!s.ov) return { yr: lerp(a, b, eio(k)), k };
  const k1 = seg(t, t0, t0 + dur * .55), over = 1894 - 8;   // runs past 1963 into the red, then is held there
  const yr = k1 < 1 ? lerp(a, over, eo(Math.pow(k1, 1.4))) : over; return { yr, k: k1, hit: t0 + dur * .55 };
}
function sTag(t, s) {   // chapter card, silent: the winder
  const l = t - s.t0, w = winderAt(s, t); let jx = 0, jy = 0, crack = 0, jit = 0;
  if (s.ov && t > w.hit) { const q = t - w.hit, e = Math.exp(-q * 5); jx = Math.sin(q * 61) * 16 * e; jy = Math.cos(q * 47) * 12 * e; crack = seg(q, 0, .25); jit = Math.sin(q * 40) * .03 * e; }
  dustGround(t, s.ov ? 1.2 : 1); x.save(); x.translate(jx, jy);
  headframeBg(80, .55); const k = eo(seg(l, 0, .7)); x.globalAlpha = k;
  ropeCage(t, 150, w.yr, { spin: (w.yr - s.from) * .15 }); winderDial(t, 700, 560, 330, w.yr, { crack, jit, red: s.ov ? 1 : .45, label: s.ov && t > w.hit ? String(s.to) : null, labelC: RED });
  if (s.ov && t > w.hit) { const q = t - w.hit; x.save(); x.globalAlpha = Math.max(0, .5 - q * 1.2); x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); x.restore(); }
  x.restore();
  const sp = s.sp ?? 1, t0 = s.t0 + .35 * sp; drop(s.kicker, 1100, 330, t, t0, { s: 30, ls: 5, c: C.brass, id: 'tk' });
  const tl = wrapLines(s.title, { s: 88, f: 'Adv' }, 720); tl.forEach((ln, i) => drop(ln, 1096, 450 + i * 100, t, t0 + (.35 + i * .15) * sp, { s: 88, c: C.cream, id: 'tt' + i }));
  drop(s.year, 1100, 450 + tl.length * 100 + 44, t, t0 + .8 * sp, { s: 64, ls: 4, c: C.brass, id: 'ty' });
  txt(s.place, 1102, 450 + tl.length * 100 + 104, { s: 24, f: 'Mono', w: 600, ls: 3, c: C.dim, a: seg(l, 1.4 * sp, 2.0 * sp), id: 'tp' });
  if (s.ov && t > w.hit) stamp('OVERWOUND', 1340, 900, t, w.hit + .25, { s: 64, c: RED, rot: -5, seed: 4, id: 'ow' });
  srcTag('DRAWING: ILLUSTRATIVE', 60, 1050, .6);
}
function sWinder(t, s) {   // the winder as a narrated scene: 'start' (cold open), 'down' (the close)
  const w = winderAt(s, t); dustGround(t, .8); headframeBg(80, .45);
  ropeCage(t, 150, w.yr, { spin: (w.yr - s.from) * .15 }); const z = lerp(1, 1.03, LK(t, s)); x.save(); x.translate(1060, 545); x.scale(z, z); winderDial(t, 0, 0, 400, w.yr, { red: .45 }); x.restore();
  if (s.notes) for (const [yr, a, b] of s.notes) { const on = Math.abs(w.yr - yr) < 6 && t > s.t0 + (s.wAt ?? .5); if (on) drawNote(1530, 250, a, b, 'left'); }
  srcTag('DRAWING: ILLUSTRATIVE', 60, 1050, .6); items(t, s, s.items);
}
function chip(t, s) {   // top right for the whole chapter
  if (!s.chip) return; const [a, b] = s.chip, k = s.chipIn ? seg(t, s.t0 + .3, s.t0 + .9) : 1, w = measure(a, { s: 18, f: 'Adv', ls: 3 }) + 120;
  x.save(); x.globalAlpha *= k * .92; shade(W - w - 40, 30, w, 50, .82); x.fillStyle = C.tagb; x.beginPath(); x.arc(W - w - 14, 55, 9, 0, 7); x.fill();
  txt(a, W - w, 62, { s: 18, f: 'Adv', ls: 3, c: C.cream }); txt(b, W - 58, 62, { s: 18, f: 'Adv', ls: 2, c: C.brass, al: 'right' }); x.restore();
}

// ── the share certificate and August 2004 ──
function sCert(t, s) {
  dustGround(t, .5); const l = t - s.t0, z = lerp(1, 1.04, LK(t, s)), k = eo(seg(l, 0, .6));
  x.save(); x.translate(W / 2, 500); x.scale(z, z); x.rotate(-1.3 * Math.PI / 180); x.globalAlpha = k; x.translate(0, (1 - k) * 40);
  const w = 1320, h = 760, X = -w / 2, Y = -h / 2; x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 50; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  x.strokeStyle = '#8a6a33'; x.lineWidth = 6; x.strokeRect(X + 30, Y + 30, w - 60, h - 60); x.lineWidth = 2; x.strokeRect(X + 44, Y + 44, w - 88, h - 88);
  x.save(); x.strokeStyle = 'rgba(138,106,51,.35)'; x.lineWidth = 1.2; for (let i = 0; i < 46; i++) { const q = i / 46 * Math.PI * 2; x.beginPath(); x.ellipse(X + w - 190, Y + h - 190, 110, 40, q, 0, 7); x.stroke(); } x.restore();
  txt('SHARE CERTIFICATE', 0, Y + 118, { s: 26, f: 'Adv', ls: 10, c: C.ink2, al: 'center' });
  txt('SONS OF GWALIA LTD', 0, Y + 200, { s: 70, f: 'Adv', ls: 4, c: C.ink, al: 'center', id: 'cn' });
  hair(X + 160, Y + 236, X + w - 160, Y + 236, '#b9ab8e', 2);
  const F = [['THIS IS TO CERTIFY THAT', 'LUCA MARGARETIC', .15], ['IS THE HOLDER OF', '20,000 SHARES', .45], ['BOUGHT', '18 AUGUST 2004', .75]];
  F.forEach(([a, b, f], i) => { const a0 = s.t0 + (s.fAt || .4) + f * (s.fDur || 3); const kk = seg(t, a0, a0 + .9); if (kk <= 0) return;
    txt(a, X + 120, Y + 320 + i * 120, { s: 20, f: 'Mono', w: 600, ls: 3, c: C.ink2 }); txt(b.slice(0, Math.round(b.length * kk)), X + 120, Y + 370 + i * 120, { s: 44, f: 'Adv', ls: 2, c: C.ink, id: 'cf' + i }); });
  x.restore(); srcTag('DRAWING: ILLUSTRATIVE · FACTS FROM SONS OF GWALIA LTD v MARGARETIC [2007] HCA 1', 60, 1050, .7); items(t, s, s.items);
}
function sAug(t, s) {   // August 2004: day boxes from the 18th, crossed off; the 29th stamped
  dustGround(t, .5); const l = t - s.t0, D0 = 18, D1 = 31, bw = 120, gap = 14, n = D1 - D0 + 1, X0 = (W - (n * bw + (n - 1) * gap)) / 2, Y0 = 380;
  txt('AUGUST 2004', W / 2, 300, { s: 44, f: 'Adv', ls: 10, c: C.cream, al: 'center', a: seg(l, 0, .5), id: 'au' });
  const a0 = AT(s, s.go ?? .3), per = s.per ?? .22;
  for (let i = 0; i < n; i++) { const d = D0 + i, X = X0 + i * (bw + gap), kk = seg(l, i * .03, i * .03 + .3); x.save(); x.globalAlpha = kk;
    x.fillStyle = d === 29 ? '#3a1d16' : '#26221c'; x.fillRect(X, Y0, bw, 150); x.strokeStyle = d === 18 ? C.brass : '#4a4134'; x.lineWidth = d === 18 ? 4 : 2; x.strokeRect(X, Y0, bw, 150);
    txt(String(d), X + bw / 2, Y0 + 98, { s: 64, f: 'Adv', c: d === 18 ? C.brass : C.cream, al: 'center' });
    const xk = seg(t, a0 + (i - 1) * per, a0 + (i - 1) * per + .15); if (i > 0 && d < 29 && xk > 0) { x.strokeStyle = '#a89e8a'; x.lineWidth = 6; x.globalAlpha = kk * .85; x.beginPath(); x.moveTo(X + 20, Y0 + 20); x.lineTo(X + 20 + (bw - 40) * xk, Y0 + 20 + 110 * xk); x.stroke(); }
    x.restore(); }
  txt('SHARES BOUGHT', X0 + bw / 2, Y0 + 200, { s: 22, f: 'Adv', ls: 3, c: C.brass, al: 'center', a: seg(l, .3, .8) });
  const t29 = a0 + 10 * per + .1; const X29 = X0 + 11 * (bw + gap) + bw / 2;
  if (t > t29) { stamp('ADMINISTRATORS', X29, Y0 + 260, t, t29, { s: 46, c: RED, rot: -4, seed: 2, id: 'ad' }); }
  srcTag('DRAWING: ILLUSTRATIVE · DATES FROM [2007] HCA 1', 60, 1050, .7); items(t, s, s.items);
}

// ── gold sacks sold before they were dug (hedging) ──
function sack(X, Y, sc, o = {}) {   // a gold sack; o.ghost: dashed outline only; o.a alpha
  x.save(); x.translate(X, Y); x.scale(sc, sc); x.globalAlpha *= o.a ?? 1;
  x.beginPath(); x.moveTo(-46, 60); x.quadraticCurveTo(-62, 0, -34, -38); x.lineTo(-18, -52); x.lineTo(18, -52); x.lineTo(34, -38); x.quadraticCurveTo(62, 0, 46, 60); x.closePath();
  if (o.ghost) { x.setLineDash([8, 7]); x.strokeStyle = C.dim; x.lineWidth = 3; x.stroke(); x.setLineDash([]); }
  else { const g = x.createLinearGradient(-50, -50, 50, 60); g.addColorStop(0, '#c9a86a'); g.addColorStop(1, '#8a6a3c'); x.fillStyle = g; x.fill(); x.strokeStyle = '#5e4520'; x.lineWidth = 2; x.stroke();
    x.fillStyle = '#5e4520'; x.fillRect(-22, -58, 44, 9); txt('AU', 0, 22, { s: 30, f: 'Adv', c: '#4a3516', al: 'center' }); }
  if (o.tag) { x.strokeStyle = C.dim; x.lineWidth = 1.5; x.beginPath(); x.moveTo(20, -52); x.lineTo(44, -78); x.stroke(); x.fillStyle = o.tagC || C.paper; x.fillRect(34, -100, 70, 30); txt(o.tag, 69, -79, { s: 17, f: 'Adv', c: C.ink, al: 'center' }); }
  x.restore(); }
function sSacks(t, s) {
  dustGround(t, .6); const l = t - s.t0, m = s.mode, ph = f => seg(t, AT(s, f), AT(s, f) + .6);
  if (m === 'one' || m === 'sell') {
    const k = eo(seg(l, .1, .6)); sack(W / 2, 520, 2.6 * k + .01, { ghost: 1, a: k }); txt('NOT DUG UP YET', W / 2, 800, { s: 30, f: 'Adv', ls: 6, c: C.dim, al: 'center', a: seg(l, .6, 1.1) });
    if (m === 'sell') { const k1 = ph(.12); x.save(); x.globalAlpha = k1; x.fillStyle = C.paper; x.translate(W / 2 + 170, 300); x.rotate(.08); x.fillRect(0, 0, 330, 120); txt('SOLD', 22, 50, { s: 40, f: 'Adv', ls: 4, c: C.ink }); txt("AT TODAY'S PRICE", 22, 92, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.ink2 }); x.restore();
      const k2 = ph(.32); txt('DELIVER: YEARS FROM NOW →', W / 2 + 180, 500, { s: 26, f: 'Adv', ls: 3, c: C.brass, a: k2 });
      const k3 = ph(.62); if (k3 > 0) { const X = 220, Y = 300, w = 420, h = 230; x.save(); x.globalAlpha = k3; x.strokeStyle = '#4a4134'; x.lineWidth = 2; x.strokeRect(X, Y, w, h);
        hair(X, Y + 110, X + w, Y + 110, C.brass, 3); txt('YOUR PRICE', X + 10, Y + 100, { s: 18, f: 'Mono', w: 600, c: C.brass });
        x.strokeStyle = C.cream; x.lineWidth = 4; x.beginPath(); for (let i = 0; i <= 40; i++) { const u = i / 40 * k3, px = X + u * w, py = Y + 110 + u * 90 + Math.sin(u * 17) * 8; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke();
        txt('MARKET PRICE FALLS · YOU ARE COVERED', X, Y + h + 34, { s: 18, f: 'Mono', w: 600, ls: 1, c: C.dim }); x.restore(); } }
  } else {   // many / both: promised row on top, the gold in the ground below
    const N = 12, sx = 140, gap = 136; txt('SOLD · TO BE DELIVERED', 120, 210, { s: 26, f: 'Adv', ls: 4, c: C.brass }); txt('IN THE GROUND', 120, 640, { s: 26, f: 'Adv', ls: 4, c: C.cream });
    hair(80, 560, W - 80, 560, '#4a4134', 2);
    for (let i = 0; i < N; i++) { const a0 = s.t0 + .2 + i * .12; sack(sx + i * gap, 380, .95 * eo(seg(t, a0, a0 + .3)) + .01, { tag: '$', a: seg(t, a0, a0 + .3) }); }
    const shrink = m === 'both' ? 1 : ph(s.res ?? .35), keep = Math.round(lerp(N, 7, shrink));
    for (let i = 0; i < N; i++) { const a0 = s.t0 + .5 + i * .08, base = seg(t, a0, a0 + .3); const gone = i >= keep; sack(sx + i * gap, 790, .95, { a: base * (gone ? lerp(1, .12, m === 'both' ? 1 : seg(shrink * N - (N - 1 - i), 0, 1) || shrink) : 1), ghost: gone }); }
    const kg = m === 'both' ? seg(l, .3, .9) : ph(.85); if (kg > 0) { const X = sx + keep * gap - 70, X2 = sx + (N - 1) * gap + 70; x.save(); x.globalAlpha = kg; x.strokeStyle = RED; x.lineWidth = 4;
      x.beginPath(); x.moveTo(X, 900); x.lineTo(X, 920); x.lineTo(X2, 920); x.lineTo(X2, 900); x.stroke(); txt('SHORT', (X + X2) / 2, 965, { s: 34, f: 'Adv', ls: 6, c: RED, al: 'center', id: 'sh' }); x.restore(); }
    const kp = m === 'both' ? 1 : ph(s.pr ?? .6); if (kp > 0) { const X = 1340, Y = 120, w = 480, h = 150; x.save(); x.globalAlpha = Math.min(1, kp * 1.5); shade(X - 10, Y - 40, w + 20, h + 70, .7);
      hair(X, Y + 90, X + w, Y + 90, C.brass, 3); txt('PRICE YOU SOLD AT', X + 6, Y + 120, { s: 16, f: 'Mono', w: 600, c: C.brass }); txt('MARKET PRICE', X + w, Y - 10, { s: 16, f: 'Mono', w: 600, c: C.cream, al: 'right' });
      x.strokeStyle = C.cream; x.lineWidth = 4; x.beginPath(); for (let i = 0; i <= 40; i++) { const u = i / 40 * kp, px = X + u * w, py = Y + 90 - u * 80 + Math.sin(u * 15) * 7; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); x.restore(); }
  }
  srcTag('DRAWING: ILLUSTRATIVE · HEDGING, SIMPLIFIED', 60, 1050, .7); items(t, s, s.items);
}

// ── the queue when a company fails; the High Court bench ──
function sQueue(t, s) {
  dustGround(t, .5); const l = t - s.t0, m = s.mode; hair(100, 300, W - 100, 300, '#4a4134', 4);
  if (m !== 'court') {
    txt('PAID FIRST', 140, 230, { s: 30, f: 'Adv', ls: 6, c: C.brass, a: seg(l, .2, .7) }); txt('PAID LAST, IF AT ALL', W - 140, 230, { s: 30, f: 'Adv', ls: 6, c: C.dim, al: 'right', a: seg(l, AT(s, s.back ?? .45) - s.t0, AT(s, s.back ?? .45) - s.t0 + .5) });
    for (let i = 0; i < 8; i++) { const X = 180 + i * 108; if (hangTag(X, 300, 46, '', t, s.t0 + .2 + i * .09, { sw: 6 })) {} }
    txt('THE PEOPLE IT OWES', 180 + 3.5 * 108, 470, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'center', a: seg(l, .9, 1.4) });
    const tb = AT(s, s.back ?? .45), mv = m === 'move' ? seg(t, AT(s, s.mvAt ?? .4), AT(s, s.mvAt ?? .4) + 1.6) : 0;
    for (let i = 0; i < 6; i++) { const X = 1180 + i * 108; if (i === 2 && m === 'move') continue; hangTag(X, 300, 46, '', t, tb + i * .08, { sw: 6, dim: 1 }); }
    txt('SHAREHOLDERS', 1180 + 2.5 * 108, 470, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.dim, al: 'center', a: seg(t, tb + .4, tb + .9) });
    if (m === 'move') { const e = eio(mv), X = lerp(1180 + 2 * 108, 180 + 8 * 108, e), Y = 300 - Math.sin(e * Math.PI) * 120;
      nailAt(X, Y, 4); const im = tagImg(46, 'LM', { dim: e < .5 ? 1 : 0 }); x.save(); x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 10; x.drawImage(im, X - im.width / 2, Y + 46 - im.height / 2 + 12); x.restore();
      txt('MR MARGARETIC: “I WAS MISLED”', X, Y + 170, { s: 22, f: 'Adv', ls: 2, c: C.brass, al: 'center', a: seg(mv, 0, .2) }); }
  } else {   // the bench: seven judges, one dissent
    const J = ['GLEESON CJ', 'GUMMOW J', 'KIRBY J', 'HAYNE J', 'CALLINAN J', 'HEYDON J', 'CRENNAN J'];
    txt('HIGH COURT OF AUSTRALIA · 31 JANUARY 2007', W / 2, 200, { s: 30, f: 'Adv', ls: 6, c: C.cream, al: 'center', a: seg(l, .1, .6), id: 'hc' });
    J.forEach((j, i) => { const X = 300 + i * 220, dis = i === 4, a0 = s.t0 + .5 + i * .22; hangTag(X, 300, 70, dis ? 'NO' : 'YES', t, a0, { dim: dis ? 1 : 0, sw: 7 });
      txt(j, X, 520, { s: 20, f: 'Mono', w: 600, ls: 1, c: dis ? C.dim : C.cream, al: 'center', a: seg(t, a0 + .2, a0 + .6) }); });
    const kk = seg(t, s.t0 + 2.4, s.t0 + 2.9); txt('6 – 1', W / 2, 760, { s: 150, f: 'Adv', ls: 6, c: C.brass, al: 'center', a: kk, sh: 'rgba(0,0,0,.9)', id: 'v61' });
    txt('MISLED SHAREHOLDERS CAN CLAIM ALONGSIDE CREDITORS', W / 2, 850, { s: 26, f: 'Adv', ls: 3, c: C.cream, al: 'center', a: seg(t, s.t0 + 3, s.t0 + 3.6) });
  }
  srcTag('DRAWING: ILLUSTRATIVE · [2007] HCA 1', 60, 1050, .7); items(t, s, s.items);
}

// ── tin cottages ──
function cottage(X, Y, w, h, seed, glow = 0, a = 1) {
  const R = rnd(seed); x.save(); x.globalAlpha *= a; x.translate(X, Y);
  const base = R() < .5 ? TIN : TIN2; x.fillStyle = base; x.fillRect(0, -h, w, h); x.strokeStyle = 'rgba(0,0,0,.25)'; x.lineWidth = 2; for (let i = 6; i < w; i += 9) hair(i, -h, i, 0, 'rgba(0,0,0,.18)', 2);
  x.fillStyle = '#5a5d59'; x.beginPath(); x.moveTo(-14, -h); x.lineTo(w / 2, -h - h * .48); x.lineTo(w + 14, -h); x.closePath(); x.fill();
  x.fillStyle = '#3d2d22'; x.fillRect(w * .1, -h * .62, w * .22, h * .62);
  const wy = -h * .7, wx = w * .55, ww = w * .3, wh = h * .32; x.fillStyle = glow ? `rgba(240,190,100,${.25 + .7 * glow})` : '#1d1b18'; x.fillRect(wx, wy, ww, wh); x.strokeStyle = '#2a2520'; x.lineWidth = 3; x.strokeRect(wx, wy, ww, wh);
  if (glow) { const g = x.createRadialGradient(wx + ww / 2, wy + wh / 2, 4, wx + ww / 2, wy + wh / 2, 120); g.addColorStop(0, `rgba(240,190,100,${.35 * glow})`); g.addColorStop(1, 'rgba(240,190,100,0)'); x.fillStyle = g; x.fillRect(wx - 120, wy - 120, ww + 240, wh + 240); }
  x.restore(); }
function sTin(t, s) {
  const l = t - s.t0, m = s.mode; ground(); const sky = x.createLinearGradient(0, 0, 0, 700); sky.addColorStop(0, '#1b1713'); sky.addColorStop(1, '#4a2c1e'); x.fillStyle = sky; x.fillRect(0, 0, W, 760);
  x.fillStyle = DIRT; x.fillRect(0, 740, W, H - 740); const dg = x.createLinearGradient(0, 740, 0, H); dg.addColorStop(0, 'rgba(164,83,45,.6)'); dg.addColorStop(1, 'rgba(0,0,0,.4)'); x.fillStyle = dg; x.fillRect(0, 740, W, H - 740);
  let push = 0; if (m === 'raze') { const kin = seg(t, AT(s, s.dz ?? .15), AT(s, s.dz ?? .15) + 2.4), kst = seg(t, AT(s, s.stop ?? .55), AT(s, s.stop ?? .55) + 1.6); push = eo(kin) * 520 - eio(kst) * 700; }
  const N = 7, cw = 190; for (let i = 0; i < N; i++) { const X = 120 + i * 250, h = 200 + (i * 37 % 40), a0 = s.t0 + i * .1;
    const g = m === 'lit' ? seg(t, AT(s, s.litAt ?? .2) + i * .4, AT(s, s.litAt ?? .2) + i * .4 + .5) : 0;
    cottage(X, 760, cw, h, 11 + i * 7, g, seg(t, a0, a0 + .4));
    if (m === 'auction') { const a1 = AT(s, s.tagAt ?? .2) + i * .35; hangTag(X + cw / 2, 760 - h - h * .48 - 10, 40, i === 0 ? '$20' : i === N - 1 ? '$1,000' : '', t, a1, { sw: 7 }); } }
  if (m === 'raze') { const bx = W + 80 - push; x.save(); x.fillStyle = '#c89a2c'; x.fillRect(bx, 640, 260, 120); x.fillStyle = '#2a251e'; x.fillRect(bx + 30, 760, 200, 40); x.fillStyle = '#9c7a22'; x.fillRect(bx - 50, 620, 40, 170);
    x.fillStyle = '#1d1b18'; x.fillRect(bx + 120, 590, 110, 60); x.restore(); txt('DRAWING: A BULLDOZER, ILLUSTRATIVE', W - 60, 1050, { s: 15, f: 'Mono', w: 600, c: C.faint, al: 'right' }); }
  srcTag('DRAWING: ILLUSTRATIVE · GWALIA\'S TIN COTTAGES', 60, 58, .7); items(t, s, s.items);
}

// ── December 1963 ──
function sCal(t, s) {
  dustGround(t, .7); const l = t - s.t0, k = eo(seg(l, 0, .6)), w = 980, h = 820, X = (W - w) / 2, Y = 120;
  x.save(); x.globalAlpha = k; x.translate(W / 2, Y + h / 2); x.rotate(-.9 * Math.PI / 180); x.translate(-W / 2, -(Y + h / 2)); x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 40; paperCard(X, Y, w, h, t); x.shadowBlur = 0;
  txt('DECEMBER', X + 60, Y + 100, { s: 64, f: 'Adv', ls: 8, c: C.ink }); txt('1963', X + w - 60, Y + 100, { s: 64, f: 'Adv', ls: 4, c: RED, al: 'right' });
  const DN = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'], cw = (w - 120) / 7, ch = 120; DN.forEach((d, i) => txt(d, X + 60 + i * cw + cw / 2, Y + 160, { s: 18, f: 'Mono', w: 600, ls: 2, c: C.ink2, al: 'center' }));
  const cell = d => { const i = d - 1; return [X + 60 + (i % 7) * cw, Y + 180 + Math.floor(i / 7) * ch]; };   // 1 Dec 1963 was a Sunday
  for (let d = 1; d <= 31; d++) { const [cx, cy] = cell(d); hair(cx + 6, cy, cx + cw - 6, cy, '#d3c7ad', 1); txt(String(d), cx + 14, cy + 44, { s: 34, f: 'Adv', c: d > 28 ? '#a89878' : C.ink }); }
  for (const [d, a, lab, col] of s.marks || []) { const a0 = AT(s, a); if (t < a0) continue; const [cx, cy] = cell(d), kk = seg(t, a0, a0 + .5);
    x.strokeStyle = col || RED; x.lineWidth = 5; x.beginPath(); x.ellipse(cx + cw / 2, cy + ch / 2 - 6, cw * .46, ch * .4, -.1, -1.4, -1.4 + 6.4 * kk); x.stroke();
    if (lab) txt(lab, cx + cw / 2, cy + ch - 14, { s: 13, f: 'Mono', w: 600, c: col || RED, al: 'center', a: seg(t, a0 + .3, a0 + .7) }); }
  x.restore(); srcTag('DATES: SHIRE OF LEONORA · GWALIA MUSEUM', 60, 1050, .7); items(t, s, s.items);
}
function sLeave(t, s) {   // 1 dot = 10 people; they walk to the train, and it goes
  dustGround(t, .7); const l = t - s.t0, N = 120, keep = 4, go = AT(s, s.go ?? .15), R = rnd(9);
  hair(1280, 820, W, 820, '#5e574c', 4); hair(1280, 834, W, 834, '#5e574c', 4); for (let i = 1290; i < W; i += 36) hair(i, 816, i + 8, 840, '#3a352d', 4);
  const tl = seg(t, AT(s, s.trainAt ?? .7), AT(s, s.trainAt ?? .7) + 3.5), tx = 1330 + eio(tl) * 900;
  x.save(); x.fillStyle = '#2b2722'; x.strokeStyle = '#6e685c'; x.lineWidth = 2; for (let c = 0; c < 4; c++) { const cx = tx + c * 150; x.fillRect(cx, 720, 136, 90); x.strokeRect(cx, 720, 136, 90); for (let wdw = 0; wdw < 4; wdw++) { x.fillStyle = 'rgba(240,190,100,.35)'; x.fillRect(cx + 10 + wdw * 31, 738, 22, 22); x.fillStyle = '#2b2722'; } }
  x.fillStyle = '#1d1b18'; x.fillRect(tx - 130, 700, 120, 110); x.fillRect(tx - 120, 660, 30, 40); x.restore();
  let left = 0; for (let i = 0; i < N; i++) { const hx = 120 + (i % 12) * 86 + (R() - .5) * 30, hy = 260 + Math.floor(i / 12) * 64 + (R() - .5) * 20, stay = i % 30 === 7;
    const d0 = go + (i / N) * (s.spread ?? 2.2), k = stay ? 0 : eio(seg(t, d0, d0 + 1.2)), px = lerp(hx, tx + 60 + (i % 4) * 150, k), py = lerp(hy, 770, k);
    if (k >= 1) { left++; continue; } x.fillStyle = stay ? C.brass : C.cream; x.beginPath(); x.arc(px, py, 9, 0, 7); x.fill(); }
  const pop = Math.max(40, Math.round(1200 - left * 10)); txt(num(pop), W - 120, 210, { s: 130, f: 'Adv', c: C.brass, al: 'right', sh: 'rgba(0,0,0,.9)', id: 'pp' });
  txt('PEOPLE IN GWALIA', W - 120, 262, { s: 26, f: 'Adv', ls: 4, c: C.cream, al: 'right' }); txt('● = 10 PEOPLE', 120, 200, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.dim });
  srcTag('DRAWING: ILLUSTRATIVE · NUMBERS: SHIRE OF LEONORA', 60, 1050, .7); items(t, s, s.items);
}

// ── the Hoover Decline ──
function sDecline(t, s) {
  dustGround(t, .6); const l = t - s.t0, m = s.mode, cx = 1120, top = 200, Hh = 760, turns = 9, Rx = 300, Ry = 62;
  const depthNow = m !== 'depth' ? 2000 : s.ext == null ? 1660 : lerp(1660, 2000, eio(seg(t, AT(s, s.ext), AT(s, s.ext) + 1.5))), kd = m === 'depth' && s.ext == null ? eio(seg(l, .1, 2.2)) : 1, yOf = d => top + d / 2000 * Hh;
  const pt = u => { const q = u * turns * Math.PI * 2; return [cx + Math.cos(q) * Rx * (1 - u * .25), yOf(u * 2000) + Math.sin(q) * Ry * (1 - u * .25)]; };
  const uMax = depthNow / 2000 * kd; x.save(); x.lineWidth = 7; for (let i = 0; i < 900; i++) { const u0 = i / 900, u1 = (i + 1) / 900; if (u1 > uMax) break;
    const q = u0 * turns * Math.PI * 2, front = Math.sin(q) > 0; x.strokeStyle = front ? '#8a6a44' : '#3f3326'; const a = pt(u0), b = pt(u1); x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(b[0], b[1]); x.stroke(); } x.restore();
  hair(420, top, 420, yOf(2000), '#4a4134', 3); for (const [d, lab] of [[0, 'SURFACE'], [1000, '1 KM'], [1660, '1,660 M · 2019'], [2000, '≈ 2 KM · 2026']]) { if (d > depthNow + 1) continue; const y = yOf(d);
    hair(400, y, 440, y, C.brass, 3); txt(lab, 380, y + 8, { s: 22, f: 'Adv', ls: 2, c: d >= 1660 ? C.brass : C.cream, al: 'right', a: seg(l, .3, .8) }); }
  if (m === 'truck') { const k = seg(t, AT(s, .1), AT(s, .1) + (s.vd || 6) * .85), u = (1 - k) * .995, [px, py] = pt(u); x.fillStyle = GOLD2; x.beginPath(); x.arc(px, py, 13, 0, 7); x.fill();
    const mins = Math.round(k * 115); txt(`${Math.floor(mins / 60)}:${String(mins % 60).padStart(2, '0')}`, W - 120, 220, { s: 120, f: 'Adv', c: C.brass, al: 'right', sh: 'rgba(0,0,0,.9)', id: 'tm' });
    txt('HOURS : MINUTES, LOADED, UP THE DECLINE', W - 120, 270, { s: 20, f: 'Mono', w: 600, ls: 1, c: C.dim, al: 'right' }); txt('THE HOOVER DECLINE · NEARLY 12 KM', W - 120, 320, { s: 24, f: 'Adv', ls: 3, c: C.cream, al: 'right' }); }
  if (m === 'heat') { const g = x.createRadialGradient(cx, yOf(2000), 20, cx, yOf(2000), 420); const k = seg(l, .2, 1.4); g.addColorStop(0, `rgba(230,120,60,${.5 * k})`); g.addColorStop(1, 'rgba(230,120,60,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    txt('≈ 30 °C', W - 140, 760, { s: 110, f: 'Adv', c: '#f0a060', al: 'right', a: k, sh: 'rgba(0,0,0,.9)', id: 'deg' }); }
  srcTag('DRAWING: ILLUSTRATIVE · DEPTHS: ABC NEWS (2019, 2026)', 60, 1050, .7); items(t, s, s.items);
}

// ── the last whistle ──
function sWhistle(t, s) {
  dustGround(t, .7); const l = t - s.t0, cx = 760, cy = 560, blow = seg(t, AT(s, s.blow ?? .25), AT(s, s.blow ?? .25) + .2) * (1 - seg(t, AT(s, s.blow ?? .25) + 2.6, AT(s, s.blow ?? .25) + 3.4));
  x.save(); x.fillStyle = '#4a453c'; x.fillRect(cx - 18, cy + 120, 36, 420); const g = x.createLinearGradient(cx - 70, 0, cx + 70, 0); g.addColorStop(0, '#8a6630'); g.addColorStop(.45, '#e3b653'); g.addColorStop(1, '#7a5a28');
  x.fillStyle = g; x.beginPath(); x.moveTo(cx - 60, cy + 120); x.lineTo(cx - 60, cy - 160); x.quadraticCurveTo(cx, cy - 230, cx + 60, cy - 160); x.lineTo(cx + 60, cy + 120); x.closePath(); x.fill();
  x.fillStyle = '#1d1b18'; x.fillRect(cx - 62, cy + 20, 124, 26); x.fillStyle = '#8a6630'; x.fillRect(cx - 80, cy + 110, 160, 26); x.fillRect(cx + 60, cy + 60, 140, 14); x.restore();
  if (blow > 0) { const R = rnd(Math.floor(t * 20)); for (let i = 0; i < 26; i++) { const q = (t * 1.3 + i / 26) % 1, px = cx + (R() - .5) * 60 + q * 160, py = cy + 30 - q * 420, r = 20 + q * 90;
    x.fillStyle = `rgba(235,230,220,${.22 * (1 - q) * blow})`; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); } }
  srcTag('DRAWING: ILLUSTRATIVE', 60, 1050, .6); items(t, s, s.items);
}

// ── maps: Western Australia (Natural Earth, public domain) ──
function proj(v) { return ([lo, la]) => [lerp(v[4], v[6], (lo - v[0]) / (v[2] - v[0])), lerp(v[7], v[5], (la - v[1]) / (v[3] - v[1]))]; }
function landPath(rings, P) { x.beginPath(); for (const r of rings) { r.forEach((p, i) => { const [a, b] = P(p); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath(); } }
function pathLen(Q) { const L = [0]; for (let i = 1; i < Q.length; i++) L.push(L[i - 1] + Math.hypot(Q[i][0] - Q[i - 1][0], Q[i][1] - Q[i - 1][1])); return L; }
function partial(Q, L, k) { const tot = L[L.length - 1] * k; x.beginPath(); x.moveTo(Q[0][0], Q[0][1]); let end = Q[0];
  for (let i = 1; i < Q.length; i++) { if (L[i] <= tot) { x.lineTo(Q[i][0], Q[i][1]); end = Q[i]; } else { const f = (tot - L[i - 1]) / (L[i] - L[i - 1]); end = [lerp(Q[i - 1][0], Q[i][0], f), lerp(Q[i - 1][1], Q[i][1], f)]; x.lineTo(end[0], end[1]); break; } } return end; }
function dot(a, b, k, hl, nm, o = {}) { if (k <= 0) return; x.save(); x.globalAlpha = k; x.fillStyle = hl ? C.brass : C.cream; x.beginPath(); x.arc(a, b, hl ? 11 : 7, 0, 7); x.fill();
  if (hl) { x.strokeStyle = C.brass; x.lineWidth = 2; x.beginPath(); x.arc(a, b, 20, 0, 7); x.stroke(); }
  if (nm) txt(nm, a + (o.dx ?? 22), b + (o.dy ?? 9), { s: o.s || 26, f: 'Adv', ls: 3, c: hl ? C.brass : C.cream, al: o.al || 'left', sh: 'rgba(0,0,0,.9)', id: 'pl' + nm }); x.restore(); }
function fitView(b) { const cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2, k = Math.cos(cy * Math.PI / 180), sx = 1920 / ((b[2] - b[0]) * k), sy = 1080 / (b[3] - b[1]), s = Math.min(sx, sy) * .92;
  const hw = 960 / (s * k), hh = 540 / s; return [cx - hw, cy - hh, cx + hw, cy + hh, 0, 0, 1920, 1080]; }
const PL = { gw: [121.33, -28.92], le: [121.33, -28.88], kg: [121.47, -30.75], pe: [115.86, -31.95], al: [117.88, -35.02], li: [150.15, -33.48], cg: [121.17, -30.95] };
const RAIL = [[121.47, -30.75], [121.42, -30.35], [121.3, -29.95], [121.22, -29.55], [121.28, -29.2], [121.33, -28.92]];
const NEXT = [[121.33, -28.92], [126, -30.2], [132, -31.4], [138, -32.4], [144, -33.2], [150.15, -33.48]];
const VIEWS = { wa: [113.4, -35.4, 125.6, -26.6], aus: [111, -44.5, 156, -9.5] };
function sMap(t, s) {
  const l = t - s.t0, v = fitView(VIEWS[s.view] || VIEWS.wa), P = proj(v), z = lerp(1, 1.05, eio(LK(t, s)));
  x.save(); x.fillStyle = C.sea; x.fillRect(0, 0, W, H); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2, -H / 2);
  landPath(s.view === 'aus' ? MAP.world : MAP.local, P); x.fillStyle = C.land; x.fill(); x.strokeStyle = '#4a4134'; x.lineWidth = 2; x.stroke();
  const on = AT(s, s.on ?? .3), go = k => seg(l, on - s.t0 + k, on - s.t0 + k + (s.dur || 3.2));
  const Dt = (k, nm, a, hl, o) => { const [px, py] = P(PL[k]); dot(px, py, a, hl, nm, o); return [px, py]; };
  if (s.mode === 'place') { Dt('pe', 'PERTH', seg(l, .2, .6), 0, { al: 'right', dx: -22 }); Dt('kg', 'KALGOORLIE', seg(l, .5, .9), 0); Dt('le', 'LEONORA', seg(l, 1.0, 1.4), 0, { dy: -14 }); Dt('gw', 'GWALIA', seg(l, 1.3, 1.7), 1, { dy: 34 });
    const [a, b] = P(PL.gw); txt('4 KM SOUTH OF LEONORA', a + 22, b + 70, { s: 20, f: 'Mono', w: 600, ls: 2, c: C.dim, a: seg(l, 1.8, 2.3) }); }
  if (s.mode === 'train') { x.save(); x.strokeStyle = '#6e685c'; x.lineWidth = 5; x.setLineDash([14, 8]); const Q0 = RAIL.map(P); partial(Q0, pathLen(Q0), 1); x.stroke(); x.restore();
    Dt('kg', 'KALGOORLIE', 1, 0); Dt('gw', 'GWALIA', 1, 1, { dy: 34 }); const Q = RAIL.map(P), L = pathLen(Q), k = go(0), kk = k < .5 ? eio(k * 2) : eio(2 - k * 2);
    x.save(); const e = partial(Q, L, Math.max(.001, kk)); x.restore(); if (k > 0 && k < 1) { x.fillStyle = C.brass; x.fillRect(e[0] - 12, e[1] - 12, 24, 24); }
    txt(k < .5 ? 'TRAINS SENT UP' : 'AND BACK DOWN, FULL', 120, 900, { s: 40, f: 'Adv', ls: 4, c: C.brass, al: 'left', a: k > 0 ? 1 : 0, sh: 'rgba(0,0,0,.9)' }); }
  if (s.mode === 'albany') { Dt('al', 'ALBANY · MAY 1897', seg(l, .2, .6), 0, { al: 'right', dx: -22 }); Dt('cg', 'COOLGARDIE', seg(l, .8, 1.2), 0, { al: 'right', dx: -22 }); Dt('gw', 'GWALIA', seg(l, 1.2, 1.6), 1, { dy: 34 }); }
  if (s.mode === 'next') { const Q = NEXT.map(P), L = pathLen(Q), k = eio(go(0)); x.save(); x.strokeStyle = C.brass; x.lineWidth = 4; x.setLineDash([12, 9]); const e = partial(Q, L, k); x.stroke(); x.restore();
    Dt('gw', 'GWALIA', 1, 0, { al: 'right', dx: -26 }); Dt('li', 'LITHGOW', seg(l, on - s.t0 + (s.dur || 3.2) - .3, on - s.t0 + (s.dur || 3.2)), 1, { dy: 38, al: 'right', dx: -10 });
    if (k > 0 && k < 1) { x.fillStyle = C.cream; x.beginPath(); x.arc(e[0], e[1], 8, 0, 7); x.fill(); } }
  x.restore(); srcTag('MAP: NATURAL EARTH (PUBLIC DOMAIN) · ROUTES APPROXIMATE', 60, 1050, .8); items(t, s, s.items);
}

// ── the State Hotel's plate: it comes back in every era ──
const _baseItems = items;
items = function (t, s, list) { _baseItems(t, s, list);
  for (const it of list || []) if (it.k === 'pub') { const a0 = AT(s, it.at), k = seg(t, a0, a0 + .5); if (t < a0) continue;
    x.save(); x.globalAlpha *= k; shade(70, 860, 640, 130, .8); hangTag(140, 872, 50, it.yr, t, a0, { sw: 6 });
    txt('THE STATE HOTEL', 210, 915, { s: 26, f: 'Adv', ls: 4, c: C.brass }); txt(it.text, 210, 954, { s: 20, f: 'Mono', w: 600, ls: 1, c: C.cream }); x.restore(); } };

function sVCard(t, s) {
  const l = t - s.t0; if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.06, 1.12, LK(t, s)), grade: s.grade || 'b', fx: s.fx, fy: s.fy }); shade(0, 0, W, H, .74); }
  const lines = s.q, fs = 54, lh = 72, w = Math.max(...lines.map(q => measure(q, { s: fs, it: 1 })), 620) + 170, h = 150 + lines.length * lh + 150, X = (W - w) / 2, Y = (H - h) / 2 - 30;
  quoteCard({ q: lines, fs, who: s.who, role: s.role, src: s.src }, X, Y, w, seg(l, .2, .9), t);
}
