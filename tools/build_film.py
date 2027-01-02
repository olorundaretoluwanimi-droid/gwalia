#!/usr/bin/env python3
"""lines.json + cleaned narration durations + word timings + the shot list below → film.json (scenes, voice starts, captions, credits) and audio/cues.json.
Works Town Ep. 6, Gwalia: cold open (the 2004 share purchase, the collapse, the court, the ghost town that gave the company its name),
the Works Town title ("This is Works Town." starts 1.2 s into the clip, as the tag lands), then five chapters told backwards.
Chapter cards are SILENT: each holds CARD_HOLD s (music only) and shows THE WINDER: the depth indicator (reading in years) winds the cage
further up the shaft and back in time; the 1963 card overwinds. Quote cards: the card comes up and the narrator reads the words with who said
them, VQ_LEAD s later. Captions start on the word they begin with (faster_whisper word timings in audio/vo/words.json).
Shot values: a dict (one scene for the line), a list [(fraction, shot), …] (several scenes in one line, so no still holds too long),
or cont(...) to keep the previous scene and add items. 'at': seconds after the scene starts, or a negative fraction of the line."""
import json, os, copy, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
WORDS = json.load(open(os.path.join(D, 'audio/vo/words.json'))) if os.path.exists(os.path.join(D, 'audio/vo/words.json')) else {}
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 18.0, 1.2
VQ_LEAD, VQ_TAIL = 1.1, 1.6
# chapter cards are NARRATED OVER (handoff 31 Dec 2026): (card length, voice starts, wind starts, wind length, text speed)
CARD_FIRST, CARD_LATER, CARD_OV = (2.0, .8, .1, 1.4, .55), (3.0, 1.6, .2, 2.0, .8), (3.5, 2.2, .2, 2.2, .8)
QUIET = {'h04', 'h07', 'a10', 'b07', 'b16', 'b17', 'c13', 'd06', 'd09', 'd13', 'd14', 'e16', 'z04', 'z05', 'z06'}
PAUSE = {'h04': .3, 'a10': .3, 'd06': .4, 'd09': .6, 'd13': .9, 'e16': .6, 'z04': .4}

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
RED = '#a8321f'
def ST(text, at=.3, x=1540, y=200, s=60, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=120, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def PUB(yr, text, at=.3): return I('pub', yr=yr, text=text, at=at)
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, box=FULL, **k)
FULL = [0, 0, 1920, 1080]
def SL(img, who='PHOTOGRAPHER UNKNOWN'):
    b = img[2:].split('_')[0].upper(); return f'{who} · STATE LIBRARY OF WESTERN AUSTRALIA {b} (OUT OF COPYRIGHT)'
WHO = {'b7400567': 'LOU HENRY HOOVER', 'b7400568': 'LOU HENRY HOOVER', 'b7400569': 'LOU HENRY HOOVER', 'b7400570': 'LOU HENRY HOOVER', 'b7400677': 'LOU HENRY HOOVER',
       'b1920136': 'ROY MILLAR', 'b1965030': 'ROY MILLAR', 'b2239949': 'ROY MILLAR', 'b2239950': 'ROY MILLAR', 'b4393858': 'W. E. ELSEY', 'b7359664': 'A. W. McEWAN', 'b7359665': 'A. W. McEWAN', 'b7359666': 'A. W. McEWAN'}
def tagof(img):
    if img.startswith('s_'): return SL(img, WHO.get(img[2:].split('_')[0], 'PHOTOGRAPHER UNKNOWN'))
    if img in ('c_openpit', 'c_hf1', 'c_hf2', 'c_winder'): return 'PHOTO: GEOMARTIN (CC BY-SA 4.0)'
    if img == 'c_piano': return 'PHOTO: LARRY W. LO (CC BY-SA 2.0)'
    if img == 'c_mine1921': return 'ROY MILLAR, c.1921 · WIKIMEDIA COMMONS (PUBLIC DOMAIN)'
    if img == 'c_leonora1899': return 'PHOTOGRAPHER UNKNOWN, 1899 · WIKIMEDIA COMMONS (PUBLIC DOMAIN)'
    return 'PHOTO: BAHNFREND (CC BY-SA 4.0)'
P = lambda img, cap, **k: pr(img, tagof(img), cap, **k)
H = lambda img, cap=None, **k: hero(img, tagof(img), cap, **k)
TY = lambda lines, img=None, tag=None, **k: dict(type='type', lines=lines, img=img, tag=tag or (tagof(img) if img else None), s=k.pop('s', 90), step=k.pop('step', .5), **k)
WN = lambda a, b, **k: dict(type='winder', **{'from': a, 'to': b}, **k)
VCARD_IMG = {'b13': 'c_mine3', 'c09': 'c_ghost1', 'd08': 's_b7359670_3', 'e05': 's_b2239949_1', 'z04': 'c_ghost3'}
# chapter → (kicker, title, year, place line, winder from, to, overwind)
CH = {'now': ('AT THE BOTTOM · 1 OF 5', 'The deepest hole', 'NOW', 'GWALIA · THE MINE TODAY', 2004, 2026, 0),
      'y04': ('WINDING BACK · 2 OF 5', 'Gold sold before it was dug', '2004', 'THE COMPANY · THE COURT', 2026, 2004, 0),
      'y81': ('WINDING BACK · 3 OF 5', 'The name comes back', '1981', 'THE OPEN PIT · THE MUSEUM', 2004, 1981, 0),
      'y63': ('WINDING BACK · 4 OF 5', 'Three weeks', '1963', 'THE CLOSURE', 1981, 1963, 1),
      'y98': ('WINDING BACK · 5 OF 5', 'Enormous potential', '1898', 'THE FIRST MANAGER', 1963, 1898, 0)}
CHIP = {'now': ('NOW · THE DEEPEST HOLE', ''), 'y04': ('THE COMPANY', '2004'), 'y81': ('THE NAME COMES BACK', '1981'), 'y63': ('THREE WEEKS', '1963'), 'y98': ('ENORMOUS POTENTIAL', '1898')}
GW = 'Gwalia · photo 2018'
S = {
 # ── cold open ──
 'h00': [(0, H('c_ghost1', 'A tin cottage, Gwalia · photo 2018', z=[1.0, 1.1])), (.55, H('c_ghost3', GW, z=[1.04, 1.12]))],
 'h00b': [(0, dict(type='leave', go=.1, trainAt=-.3, spread=1.6)), (.62, dict(type='cert', fAt=.1, fDur=2.0))],
 'h01': [(0, H('c_mine4', 'The Gwalia pit · photo 2018', z=[1.0, 1.12], items=[ST('18 AUGUST 2004', at=.3, x=1500, y=190, s=56)])),
         (.48, dict(type='cert', fAt=.1, fDur=2.4))],
 'h02': cont(items=[ST('$26,200', at=.1, x=1530, y=860, s=84, rot=-4)]),
 'h03': dict(type='aug', go=.25, per=.16, items=[CT(800000000, 'OWED', at=-.62, x=960, y=880, s=110, pre='$', post='+')]),
 'h04': dict(type='cert', fAt=0, fDur=.01, items=[ST('WORTHLESS', at=-.72, x=960, y=520, s=130, rot=-12, c=RED, seed=3)]),
 'h05': TY(['SONS OF GWALIA', 'v MARGARETIC'], img='c_mine3', tag='HIGH COURT OF AUSTRALIA · [2007] HCA 1', hl=1, at=.2, step=.6),
 'h06': [(0, H('c_museum5', 'The Sons of Gwalia headframe, Gwalia Museum · photo 2018', z=[1.0, 1.1], fy=.3)), (.5, P('s_b1920136_1', 'Sons of Gwalia Gold Mine · 1901'))],
 'h07': H('c_hf1', 'The Sons of Gwalia timber headframe · photo', z=[1.0, 1.1], fy=.25, items=[ST('EMPTY SINCE 1963', at=-.5, x=1480, y=190, s=56)]),
 'h08': [(0, H('c_mine1', 'The Gwalia pit beside the old town · photo 2018', z=[1.0, 1.1])), (.5, H('c_openpit', 'The Gwalia open pit', z=[1.0, 1.1], items=[ST('$800 MILLION?', at=-.55, x=1500, y=190, s=64)]))],
 'h09': WN(2026, 2004, wAt=1.0, wDur=3.0),
 'h10': cont(),   # "This is Works Town." said over the winder; no title clip (handoff, 31 Dec 2026)
 # ── now ──
 'a01': dict(type='map', view='wa', mode='place'),
 'a02': [(0, H('c_ghost4', GW, z=[1.0, 1.08])), (.32, H('c_hf1', 'The timber headframe · photo', z=[1.0, 1.08], fy=.25)), (.64, H('c_hotel1', 'The State Hotel, Gwalia · photo 2018', z=[1.0, 1.06], items=[PUB('NOW', 'STANDING, RESTORED', .2)]))],
 'a03': [(0, H('c_mine1', 'The pit and the old town · photo 2018', z=[1.0, 1.12], fx=.6)), (.5, H('c_mine3', 'The Gwalia open pit · photo 2018', z=[1.0, 1.1]))],
 'a04': dict(type='decline', mode='depth', items=[ST('DEEPEST TRUCKING MINE · 2019', at=-.6, x=1480, y=900, s=44)]),
 'a05': dict(type='decline', mode='depth', ext=.15),
 'a06': dict(type='decline', mode='truck'),
 'a07': dict(type='decline', mode='heat'),
 'a08': [(0, H('c_stb2', 'The mine office at Gwalia · photo 2018', z=[1.0, 1.08], items=[ST('GENESIS MINERALS · 2023', at=.2, x=1460, y=190, s=52)])),
         (.48, H('c_mine2', 'The Gwalia pit · photo 2018', z=[1.0, 1.08], fy=.6, items=[CT(100000, 'OUNCES A YEAR', at=.1, x=1460, y=860, post='+')]))],
 'a09': [(0, H('c_hoover2', "The old mine manager's house · photo 2018", z=[1.0, 1.08])), (.5, H('c_hoover9', "The mine manager's house, now a B&B · photo 2018", z=[1.0, 1.08]))],
 'a10': [(0, H('c_mine4', 'The Gwalia pit · photo 2018', z=[1.06, 1.14])), (.5, H('c_ghost6', GW, z=[1.0, 1.08], items=[ST('WHO WENT BROKE?', at=-.45, x=1480, y=190, s=60)]))],
 # ── 2004 ──
 'b01': [(0, H('c_stb1', 'The mine office at Gwalia · photo 2018', z=[1.0, 1.08])), (.45, H('c_mine3', 'The Gwalia open pit, dug from 1983 · photo 2018', z=[1.0, 1.1], items=[ST('3RD-LARGEST GOLD PRODUCER', at=.1, x=1440, y=190, s=50)]))],
 'b02': TY(['TANTALUM', "OVER HALF THE WORLD'S", 'PRODUCTION'], img='c_mine2', tag='SONS OF GWALIA · WIKIPEDIA', hl=0, s=80, at=.3),
 'b03': TY(['PETER LALOR', 'CHRIS LALOR'], img='c_stb1', tag='FOUNDERS, SONS OF GWALIA NL', hl=-1, at=.6, step=.5, items=[ST('EARLY 2004 · STEPPED BACK', at=-.5, x=960, y=860, s=48, rot=-2)]),
 'b04': dict(type='sacks', mode='one'),
 'b05': dict(type='sacks', mode='sell'),
 'b06': dict(type='sacks', mode='many', res=.32, pr=.68),
 'b07': dict(type='sacks', mode='both'),
 'b08': [(0, dict(type='sacks', mode='both')), (.45, TY(['RESERVES TOO SMALL', 'FOR ITS GOLD', 'DELIVERY CONTRACTS'], img='c_mine3', tag='ALLEGED BY MR MARGARETIC · [2007] HCA 1', hl=0, s=80, at=.1, step=.4))],
 'b09': dict(type='aug', go=.1, per=.1, items=[CT(800000000, 'IN DEBTS', at=-.55, x=960, y=880, s=110, pre='$', post='+')]),
 'b10': dict(type='queue', mode='line', back=-.55),
 'b11': dict(type='queue', mode='move', back=0, mvAt=-.3),
 'b12': dict(type='queue', mode='court'),
 'b14': TY(['SONS OF GWALIA', 'v MARGARETIC'], img='c_mine1', tag='[2007] HCA 1', hl=1, at=.2, step=.5),
 'b15': [(0, H('c_ghost7', GW, z=[1.0, 1.08])), (.22, H('c_stb3', "St Barbara's Leonora Operations, Gwalia · photo 2018", z=[1.0, 1.08], items=[ST('MARCH 2005 · $38 MILLION', at=.2, x=1440, y=190, s=52)])),
         (.52, TY(['2009', 'ERNST & YOUNG', '$125 MILLION'], img='c_stb1', tag='SETTLEMENT, 4 SEPTEMBER 2009', hl=2, s=86, at=.1, step=.45))],
 'b16': [(0, H('c_ghost8', 'An old piano in a Gwalia cottage · photo 2018', z=[1.0, 1.1])), (.5, H('c_ghost9', GW, z=[1.0, 1.08]))],
 'b17': [(0, H('c_ghost2', GW, z=[1.0, 1.1])), (.5, H('c_museum1', 'The headframe and the museum · photo 2018', z=[1.0, 1.08], items=[ST('WHY THE NAME?', at=-.45, x=1480, y=190, s=60)]))],
 # ── 1981 ──
 'c01': TY(['AUGUST 1981', 'SONS OF GWALIA NL'], img='c_mine3', tag='INCORPORATED 28 AUGUST 1981', hl=1, at=.3, step=.6),
 'c02': [(0, H('c_openpit', 'The Gwalia open pit', z=[1.0, 1.1], items=[ST('1983 · $2.5 MILLION', at=.1, x=1480, y=190, s=56)])), (.5, H('c_mine2', 'Into the old workings · photo 2018', z=[1.0, 1.08], fy=.7))],
 'c03': [(0, H('c_hf2', 'The headframe, in its new place · photo', z=[1.0, 1.08], fy=.3, items=[ST('MOVED · 1987', at=-.45, x=1480, y=190, s=60)])), (.62, H('c_winder', 'The steam winder · photo', z=[1.0, 1.08]))],
 'c04': H('c_museum5', 'The Sons of Gwalia headframe · photo 2018', z=[1.04, 1.12], fy=.25, items=[ST('LAST OF ITS KIND', at=-.4, x=1480, y=190, s=60)]),
 'c05': H('c_mine4', 'The Gwalia pit · photo 2018', z=[1.0, 1.08], items=[ST('1999 · BACK UNDERGROUND', at=-.5, x=1460, y=190, s=52)]),
 'c06': H('c_ghost7', GW, z=[1.0, 1.1]),
 'c07': [(0, H('c_hoover3', "The mine manager's house on the hill · photo 2018", z=[1.0, 1.08], items=[ST('1970', at=.2, x=1600, y=190, s=80)])), (.55, H('c_ghost1', GW, z=[1.0, 1.08]))],
 'c08': dict(type='tin', mode='raze', dz=.05, stop=-.62, items=[ST('STOPPED', at=-.75, x=1460, y=200, s=80, rot=-6, c=RED)]),
 'c10': [(0, H('c_museum10', 'The old mine office, now the Gwalia Museum · photo 2018', z=[1.0, 1.08], items=[ST('1972 · A MUSEUM', at=.2, x=1480, y=190, s=56)])),
         (.5, H('c_hotel3', 'The State Hotel · photo 2018', z=[1.0, 1.06], items=[PUB('1970s', 'BOUGHT FOR $1,500', .2)]))],
 'c11': [(0, H('c_ghost10', 'A restored cottage, Gwalia · photo 2018', z=[1.0, 1.08])), (.42, dict(type='tin', mode='auction', tagAt=.1, items=[ST('BIDS FROM $20 TO $1,000', at=-.45, x=960, y=190, s=52)]))],
 'c12': [(0, H('c_hotel10', 'Inside the State Hotel · photo 2018', z=[1.0, 1.08], items=[PUB('LATER', 'RESTORED · A MINE OFFICE', .3)])), (.5, H('c_hotel5', 'From the State Hotel balcony · photo 2018', z=[1.0, 1.08]))],
 'c13': [(0, H('c_ghost3', GW, z=[1.06, 1.14], fx=.3)), (.5, H('c_ghost4', GW, z=[1.0, 1.1], items=[ST('WHY?', at=-.4, x=1600, y=190, s=80)]))],
 # ── 1963 ──
 'd01': [(0, P('s_b7359664_3', 'Sons of Gwalia Mine · c.1950')), (.5, P('s_b7359669_3', 'Sons of Gwalia Mine · c.1950', items=[CT(1200, 'PEOPLE IN GWALIA, 1963', at=.1, x=1500, y=880)]))],
 'd02': dict(type='cal', marks=[[6, -.25, 'DIRECTORS MEET']]),
 'd03': dict(type='cal', marks=[[6, -.0001, 'DIRECTORS MEET'], [13, .1, 'TOWN TOLD'], [31, -.6, 'TO CLOSE', '#5d5040']]),
 'd04': [(0, H('c_hf1', 'The Sons of Gwalia timber headframe · photo', z=[1.0, 1.12], fy=.2, items=[ST('27 DECEMBER 1963', at=.1, x=1460, y=190, s=56), ST('OVERWOUND', at=-.55, x=1460, y=300, s=64, c=RED, rot=4, seed=2)])),
         (.6, P('s_b2213393_2', 'Sons of Gwalia mine · c.1910–1920'))],
 'd05': dict(type='whistle', blow=-.45, items=[ST('28 DECEMBER 1963', at=.2, x=1440, y=200, s=56), ST('THE FINAL SHIFT', at=-.6, x=1440, y=310, s=50, seed=2, rot=2)]),
 'd06': cont(items=[ST('TERRY DEMASSON · APPRENTICE', at=.1, x=1440, y=760, s=44, rot=-2), ST('HE KEPT IT', at=-.5, x=1440, y=870, s=64, seed=3)]),
 'd07': dict(type='map', view='wa', mode='train', on=.1, dur=5.0),
 'd09': [(0, H('c_ghost6', 'A Gwalia cottage, as it was left · photo 2018', z=[1.0, 1.08])), (.5, P('s_b4543882_2', "A miner's kitchen, Gwalia · c.1945"))],
 'd10': TY(["MAZZA'S STORE", 'EST. 1910'], img='c_ghost2', tag='ABC NEWS, 25 MARCH 2023', hl=1, at=.2, step=.5, items=[ST('CLOSED SOON AFTER', at=-.5, x=960, y=860, s=52, rot=-2)]),
 'd11': [(0, P('s_b7359670_3', 'Gwalia, viewed from the railway · c.1930')), (.5, H('c_station1', 'The railway at Gwalia · photo 2018', z=[1.0, 1.08]))],
 'd12': H('c_hotel4', 'The State Hotel · photo 2018', z=[1.0, 1.08], items=[PUB('1964', 'CLOSED', .3)]),
 'd13': dict(type='leave', go=.6, trainAt=-.5, spread=2.6),
 'd14': [(0, H('c_hf2', 'The headframe · photo', z=[1.06, 1.14], fy=.15)), (.5, P('s_b1986116_1', "The four o'clock shift, Sons of Gwalia · 1901"))],
 # ── 1898 ──
 'e01': [(0, P('s_b1920136_1', 'Sons of Gwalia Gold Mine · 1901')), (.5, P('c_leonora1899', 'Leonora · 1899', items=[ST('1896', at=.1, x=1600, y=170, s=80)]))],
 'e02': TY(['GWALIA', 'AN OLD NAME FOR WALES'], img='s_b2239949_1', hl=0, at=.1, step=.5, s=96),
 'e03': dict(type='map', view='wa', mode='albany'),
 'e04': TY(['WANTED: AT LEAST 35', 'SENT: 22'], img='s_b4540252_1', tag='STANFORD MAGAZINE, MARCH 2000', hl=1, at=.2, step=1.6),
 'e06': [(0, TY(['HERBERT HOOVER'], img='s_b7400567_1', at=.1, s=110)), (.3, P('s_b7400567_1', 'Sons of Gwalia mine · October 1903', items=[ST('NOV 1897 · CONTROL', at=.1, x=1520, y=170, s=52)])), (.64, P('s_b7400569_1', 'Sons of Gwalia Mine staff · October 1903', items=[ST('1 MAY 1898', at=.1, x=1520, y=170, s=60, seed=2)]))],
 'e07': [(0, P('s_b1965030_1', "Peter Fullwood's shift, Sons of Gwalia · October 1901")), (.55, P('s_b7400568_1', "The manager's house · October 1903"))],
 'e08': [(0, P('s_b7400570_1', 'Moving a building by horses, Gwalia · 1903', items=[ST('END OF 1898 · CHINA', at=.2, x=1500, y=170, s=52)])),
         (.5, P('s_b7400677_1', 'Horses pulling railway carts, Sons of Gwalia · 1903', items=[ST('1928 · PRESIDENT', at=-.4, x=1520, y=170, s=60)]))],
 'e09': [(0, P('s_b6578174_2', 'The Leonora–Gwalia electric tram · c.1908')), (.32, P('s_b7356812_1', 'A house in Manning Street, Gwalia · 1931')), (.64, P('s_b7359658_2', 'Gwalia State School · c.1948'))],
 'e10': [(0, P('s_b2358323_1', 'The State Hotel, Gwalia · early 1900s', items=[PUB('1903', 'A GOVERNMENT PUB', .4)])), (.5, H('c_hotel11', 'The State Hotel staircase · photo 2018', z=[1.0, 1.08], fy=.4))],
 'e11': [(0, H('c_hotel2', 'The State Hotel · photo 2018', z=[1.0, 1.08], items=[PUB('1919', 'THE BEER STRIKE', .2)])), (.52, P('s_b7359645_1', 'At a Gwalia and Leonora football match · 1930'))],
 'e12': [(0, P('s_b2213393_1', 'Sons of Gwalia mine · c.1910–1920', items=[ST('DEEPEST IN WA · 1919', at=.1, x=1500, y=170, s=52)])), (.45, P('s_b4393858_1', 'Sons of Gwalia gold mine · 1927', items=[ST('FIRE · 1921', at=.1, x=1560, y=170, s=60, c=RED)]))],
 'e13': [(0, P('s_b1924396_1', 'Jack Cosstick and Tony Betteni, rock drilling · c.1931')), (.5, P('s_b2073992_1', 'Gwalia Soccer Club · 1950'))],
 'e14': [(0, P('s_b2239950_1', 'Rock drillers at the 600-foot level · c.1900')), (.5, P('s_b4543815_5', 'Underground at Sons of Gwalia · c.1930', items=[ST('ABOUT 1 KM DOWN', at=-.4, x=1520, y=170, s=56)]))],
 'e15': [(0, P('s_b7400567_2', 'Sons of Gwalia mine · 1903')), (.45, P('c_mine1921', 'Sons of Gwalia mine · c.1921', items=[CT(2000000, 'OUNCES OF GOLD', at=.1, x=1480, y=880, post='+')]))],
 'e16': [(0, P('s_b7400567_3', 'Sons of Gwalia mine · October 1903')), (.5, H('c_mine4', 'The same ground, now · photo 2018', z=[1.0, 1.1]))],
 # ── close ──
 'z01': WN(1898, 2026, wAt=.3, wDur=-.92, notes=[[1903, 'THE STATE HOTEL', '1903'], [1919, 'THE BEER STRIKE', '1919'], [1963, 'THE WHISTLE · THE TRAINS', 'DECEMBER 1963'], [1972, 'THE REIDS · THE BULLDOZERS', '1970s'], [2004, 'THE COMPANY · THE COURT', '2004–2007']]),
 'z02': [(0, H('c_ghost5', GW, z=[1.0, 1.08])), (.33, H('c_mine1', 'The pit beside the old town · photo 2018', z=[1.0, 1.08])), (.66, H('c_mine3', 'The Gwalia pit · photo 2018', z=[1.06, 1.14], items=[ST('NEW GOLD IN THE OLD LEVELS', at=-.45, x=1440, y=190, s=48)]))],
 'z03': [(0, H('c_ghost1', 'A tin cottage, Gwalia · photo 2018', z=[1.0, 1.08], items=[ST('2025 · THE STORM', at=.2, x=1500, y=190, s=56)])), (.36, H('c_ghost10', GW, z=[1.0, 1.08], items=[ST('$2,000 · 99 YEARS', at=-.3, x=1500, y=190, s=60)])), (.7, H('c_ghost4', GW, z=[1.0, 1.08]))],
 'z05': dict(type='tin', mode='lit', litAt=.15),
 'z06': [(0, H('c_station2', 'The old railway at Gwalia · photo 2018', z=[1.0, 1.08], fy=.6)), (.5, P('s_b7359670_3', 'Gwalia, viewed from the railway · c.1930'))],
 'z07': dict(type='map', view='aus', mode='next', on=.25, dur=3.6, items=[ST('NEXT · LITHGOW, NSW', at=-.4, x=1500, y=190, s=56)]),
}
# ── timeline ──
scenes, subs, voice, cues = [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(max(.05, vt - t0 + (v if v >= 0 else -v * d)), 3)
def norm(w): return re.sub(r"[^a-z0-9]", '', w.lower())
def caption_times(lid, caps, vt, d):
    """start of each caption line = the start of the word it begins with (whisper timings); fallback: share of characters"""
    W = WORDS.get(lid) or []; tot = sum(len(s) for s in caps)
    if not W: a = vt; out = []
    else:
        cum = []; acc = 0; tw = sum(len(norm(w['w'])) or 1 for w in W)
        for w in W: cum.append(acc / tw); acc += len(norm(w['w'])) or 1
    out = []; c = 0
    for s in caps:
        f = c / tot; c += len(s)
        if W: j = min(range(len(W)), key=lambda i: abs(cum[i] - f)); out.append(vt + W[j]['a'] if out or j else vt + W[0]['a'])
        else: out.append(vt + d * f)
    end = vt + (W[-1]['b'] + .35 if W else d)
    return [(round(out[i], 3), round(out[i + 1] if i + 1 < len(out) else min(end, vt + d + .4), 3)) for i in range(len(out))]
t = 0.4; prev_ch = None; title_t = None
for l in L:
    lid, ch = l['id'], l['chapter']; d = DUR[lid]
    card_end = None
    if ch != prev_ch and ch in CH:   # the winder card; the chapter's first line starts during it
        kicker, title, yr, place, wa, wb, ov = CH[ch]; first = not any(x['type'] == 'tag' for x in scenes)
        cl, lead, wat, wdur, sp = CARD_FIRST if first else (CARD_OV if ov else CARD_LATER)
        add(dict(type='tag', kicker=kicker, title=title, year=yr, place=place, chap=ch, ov=ov, wAt=wat, wDur=wdur, sp=sp, nofade=1 if first else 0, **{'from': wa, 'to': wb}), t)
        cues.append(dict(k='card', t=round(t, 3), pk=round(wat + wdur, 3)))
        if ov: cues.append(dict(k='verdict', t=round(t + wat + wdur * .55, 3)))
        card_end = t + cl; t += lead
    prev_ch = ch
    if l.get('card'):   # a quote card, read aloud
        c = l['card']; add(dict(type='vcard', q=c['q'], who=c['who'], role=c['role'], src=c['src'], img=VCARD_IMG.get(lid), va=VQ_LEAD, vd=d, line=lid), t)
        cues.append(dict(k='paper', t=round(t, 3))); voice.append(dict(id=lid, t=round(t + VQ_LEAD, 3), d=d, q=1)); t += VQ_LEAD + d + VQ_TAIL; continue
    vt = t
    if lid == 'h10': continue   # no "This is Works Town." at all (user, 1 Jan 2027: Hershey v4 opening): the cold open ends on its own hook line, then the 2-s chapter 1 card
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    shots = sh if isinstance(sh, list) else [(0, sh)]
    for fi, (fr, one) in enumerate(shots):
        if one.get('cont'):
            last = scenes[-1]
            for it in one.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
            continue
        sc = copy.deepcopy(one); sc['line'] = lid; st0 = max(0.0, vt - .25) if fi == 0 else vt + fr * d
        if card_end: st0 = max(st0, card_end + (1.2 if fi else 0))
        sc['vd'] = d - (st0 - vt) if fi else d
        if ch in CHIP: sc['chip'] = CHIP[ch]
        if scenes and scenes[-1]['type'] == 'tag': sc['chipIn'] = 1
        for key in ('nowAt',):
            if key in sc and sc[key] < 0: sc[key] = rel(sc[key], vt, st0, d)
        if 'q' in sc: sc['q'] = [rel(v, vt, st0, d) for v in sc['q']]
        for it in sc.get('items', []):
            if it.get('at', .4) < 0: it['at'] = rel(it['at'], vt, st0, d) if fi == 0 else round(-it['at'] * sc['vd'], 3)
        if sc['type'] == 'winder' and sc.get('wDur', 1) < 0: sc['wDur'] = round(-sc['wDur'] * sc['vd'], 3)
        for key in ('back', 'mvAt', 'stop', 'blow', 'trainAt', 'go'):
            if key in sc and sc[key] < 0: sc[key] = rel(sc[key], vt, st0, d) if fi == 0 else round(-sc[key] * sc['vd'], 3)
        if sc['type'] == 'cal': sc['marks'] = [[m[0], rel(m[1], vt, st0, d) if m[1] < 0 else m[1]] + m[2:] for m in sc['marks']]
        if sc['type'] == 'map' and sc.get('on', .3) < 0: sc['on'] = rel(sc['on'], vt, st0, d)
        last = add(sc, st0)
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        for (a, b), s in zip(caption_times(lid, l['subs'], vt, d), l['subs']): subs.append(dict(t0=a, t1=b, text=s))
    t = vt + d + (QGAP if lid in QUIET else GAP) + PAUSE.get(lid, 0)
end = add(dict(type='end', img='c_hotel1', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
for i in range(len(subs) - 1): subs[i]['t1'] = min(subs[i]['t1'], subs[i + 1]['t0'])
CREDITS = ["This Australian Ghost Town's Name Went Bust for $800 Million",
           'PHOTOGRAPHS · STATE LIBRARY OF WESTERN AUSTRALIA (OUT OF COPYRIGHT): LOU HENRY HOOVER, ROY MILLAR, W. E. ELSEY, A. W. McEWAN AND OTHERS',
           'BAHNFREND · GEOMARTIN · LARRY W. LO · WIKIMEDIA COMMONS (CC BY-SA / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAPS · NATURAL EARTH (PUBLIC DOMAIN) · DRAWINGS AND DIAGRAMS: ILLUSTRATIVE',
           'SOURCES · HIGH COURT OF AUSTRALIA, SONS OF GWALIA LTD v MARGARETIC [2007] HCA 1 · SHIRE OF LEONORA · GWALIA MUSEUM',
           'ABC NEWS (2018, 2019, 2022, 2023, 2025, 2026) · STANFORD MAGAZINE (2000) · AUSTRALIAN GEOGRAPHIC (2023) · HERITAGE COUNCIL WA',
           'WE ACKNOWLEDGE THE TRADITIONAL OWNERS OF THE LEONORA DISTRICT, WHOSE COUNTRY THIS FILM IS SET ON,',
           'AND PAY OUR RESPECTS TO THEIR ELDERS, PAST AND PRESENT.']
film = dict(need=[], dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'ledger' and s.get('now'): cues.append(dict(k='verdict', t=round(s['t0'] + s['nowAt'], 3)))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line'), chapter=s.get('chap')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
long = [(s.get('line'), s['type'], round(s['t1'] - s['t0'], 1)) for s in scenes if s['type'] in ('hero', 'print') and s['t1'] - s['t0'] > 7.5]
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, no title clip')
print('stills over 7.5 s:', long)
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['kicker']} · {s['title']} · {s['year']}")
