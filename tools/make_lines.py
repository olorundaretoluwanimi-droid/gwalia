#!/usr/bin/env python3
"""Works Town Episode 6 — Gwalia. Script from the Episode 6 plan, checked against FACTS.md.
Shape: REWIND BY THE WINDER. The film starts in 2004, then winds back up the mine: every chapter card is the winding engine's depth
indicator, and each one raises the cage further up the shaft and further back in time (now → 2004 → 1981 → 1963 → 1898). The 1963 card
OVERWINDS into the headframe, as the real ore cart did on 27 December 1963. The close lets the cage run back down to the present.
Chapter cards are SILENT (build_film.py gives each its own hold). Quote cards (Q) carry real people's exact published words; the narrator
reads them, saying who said them. Output: audio/lines.json and script.md."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian)
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs), V))
def Q(ch, i, spoken, *subs, **card): C.append((ch, i, spoken, list(subs), V)); CARDS[i] = card

# ── cold open: a share purchase ──
L('hook', 'h01', "On the eighteenth of August, two thousand and four, a man named Luca Margaretic bought twenty thousand shares in an Australian gold miner.",
  "On 18 August 2004, a man named Luca Margaretic", "bought twenty thousand shares", "in an Australian gold miner.")
L('hook', 'h02', "They cost him twenty-six thousand, two hundred dollars.",
  "They cost him $26,200.")
L('hook', 'h03', "Before the month was out, administrators had taken over the company. It owed more than eight hundred million dollars.",
  "Before the month was out,", "administrators had taken over the company.", "It owed more than $800 million.")
L('hook', 'h04', "Years later, the High Court of Australia looked back at that August, and said it plainly. At the time, the shares were worthless.",
  "Years later, the High Court of Australia", "looked back at that August, and said it plainly.", "At the time, the shares were worthless.")
L('hook', 'h05', "He took his case all the way to that court. And he won a ruling that changed what shareholders can claim when a company goes under.",
  "He took his case all the way to that court.", "And he won a ruling that changed what shareholders can claim", "when a company goes under.")
L('hook', 'h06', "The company was called Sons of Gwalia. It took that name from a gold mine in the outback of Western Australia.",
  "The company was called Sons of Gwalia.", "It took that name from a gold mine", "in the outback of Western Australia.")
L('hook', 'h07', "A town grew up around that mine, and took the name as well. By two thousand and four, the town had been empty for forty years.",
  "A town grew up around that mine, and took the name as well.", "By 2004, the town had been empty for forty years.")
L('hook', 'h08', "But the mine never stopped going down. And somewhere in that hole is the answer to a strange question: how does a ghost town's name end up owing eight hundred million dollars?",
  "But the mine never stopped going down.", "And somewhere in that hole is the answer to a strange question:", "how does a ghost town's name", "end up owing $800 million?")
L('hook', 'h09', "To find it, we start at the bottom, and wind our way back up.",
  "To find it, we start at the bottom,", "and wind our way back up.")
L('hook', 'h10', "This is Works Town.", "This is Works Town.")

# ── 1 · Now · The deepest hole ──
L('now', 'a01', "Gwalia is four kilometres south of Leonora, in the northern goldfields of Western Australia. We acknowledge the Traditional Owners of the Leonora district, whose Country this is.",
  "Gwalia is four kilometres south of Leonora,", "in the northern goldfields of Western Australia.", "We acknowledge the Traditional Owners of the Leonora district,", "whose Country this is.")
L('now', 'a02', "Today it's a ghost town you can walk through. Tin cottages on red dirt. A tall timber headframe. A grand two-storey pub.",
  "Today it's a ghost town you can walk through.", "Tin cottages on red dirt.", "A tall timber headframe.", "A grand two-storey pub.")
L('now', 'a03', "And right beside it, a hole. The open pit is so wide that the old town sits at its edge like a model.",
  "And right beside it, a hole.", "The open pit is so wide", "that the old town sits at its edge like a model.")
L('now', 'a04', "Under the pit, the Gwalia mine is still working. In twenty nineteen, it reached sixteen hundred and sixty metres below the surface, the deepest trucking mine in the world.",
  "Under the pit, the Gwalia mine is still working.", "In 2019, it reached 1,660 metres below the surface,", "the deepest trucking mine in the world.")
L('now', 'a05', "By the end of twenty twenty-six, the ABC was putting it at two kilometres down.",
  "By the end of 2026, the ABC was putting it at two kilometres down.")
L('now', 'a06', "There's no lift for the ore. Trucks carry it up a spiral road called the Hoover Decline, nearly twelve kilometres long. At the speed limit, a loaded truck takes just under two hours to reach the light.",
  "There's no lift for the ore.", "Trucks carry it up a spiral road called the Hoover Decline,", "nearly twelve kilometres long.", "At the speed limit, a loaded truck takes", "just under two hours to reach the light.")
L('now', 'a07', "At the bottom, it's close to thirty degrees, and as humid as the tropics.",
  "At the bottom, it's close to thirty degrees,", "and as humid as the tropics.")
L('now', 'a08', "Since twenty twenty-three, the mine has belonged to Genesis Minerals. When Genesis bought it, it was producing more than a hundred thousand ounces of gold a year.",
  "Since 2023, the mine has belonged to Genesis Minerals.", "When Genesis bought it, it was producing", "more than a hundred thousand ounces of gold a year.")
L('now', 'a09', "Up on the hill, the old mine manager's house looks out over it all. It's a bed and breakfast now. It's named after the young American who planned it. We'll get to him.",
  "Up on the hill, the old mine manager's house", "looks out over it all.", "It's a bed and breakfast now.", "It's named after the young American who planned it.", "We'll get to him.")
L('now', 'a10', "So the gold never ran out. The mine never closed for good. Which leaves the question from the start. If the hole kept paying, who went broke?",
  "So the gold never ran out.", "The mine never closed for good.", "Which leaves the question from the start.", "If the hole kept paying, who went broke?")

# ── 2 · 2004 · Gold sold before it was dug ──
L('y04', 'b01', "Sons of Gwalia, the company, grew from almost nothing. At its peak, it was Australia's third-largest gold producer.",
  "Sons of Gwalia, the company, grew from almost nothing.", "At its peak, it was Australia's third-largest gold producer.")
L('y04', 'b02', "It also dug tantalum, a rare metal that ends up in phones and electronics. It controlled more than half the world's production.",
  "It also dug tantalum, a rare metal", "that ends up in phones and electronics.", "It controlled more than half the world's production.")
L('y04', 'b03', "The company had been run for most of its life by two brothers, Peter and Chris Lalor. In early twenty-oh-four, they stepped back.",
  "The company had been run for most of its life", "by two brothers, Peter and Chris Lalor.", "In early 2004, they stepped back.")
L('y04', 'b04', "To understand what happened next, picture a sack of gold you haven't dug up yet.",
  "To understand what happened next,", "picture a sack of gold you haven't dug up yet.")
L('y04', 'b05', "You sell it today, at today's price, and promise to hand it over years from now. Miners call that hedging. It protects you if the price falls.",
  "You sell it today, at today's price,", "and promise to hand it over years from now.", "Miners call that hedging.", "It protects you if the price falls.")
L('y04', 'b06', "But sell too many sacks, and two things can sink you. The gold in the ground turns out to be less than you thought. Or the price climbs, and you're stuck with your old one.",
  "But sell too many sacks, and two things can sink you.", "The gold in the ground turns out to be less than you thought.", "Or the price climbs, and you're stuck with your old one.")
L('y04', 'b07', "In twenty-oh-four, Sons of Gwalia was caught by both.",
  "In 2004, Sons of Gwalia was caught by both.")
L('y04', 'b08', "Its gold reserves were falling, and the hedges were losing money. Mr Margaretic would later argue that the company never told the stock exchange its reserves were too small to fill its gold delivery contracts.",
  "Its gold reserves were falling, and the hedges were losing money.", "Mr Margaretic would later argue that the company", "never told the stock exchange its reserves were too small", "to fill its gold delivery contracts.")
L('y04', 'b09', "That was the August he bought his shares. On the twenty-ninth, administrators were appointed. The debts ran past eight hundred million dollars.",
  "That was the August he bought his shares.", "On the 29th, administrators were appointed.", "The debts ran past $800 million.")
L('y04', 'b10', "When a company fails, there's a queue. The people it owes money to are paid first. Shareholders own the company, so they stand at the back, and usually get nothing.",
  "When a company fails, there's a queue.", "The people it owes money to are paid first.", "Shareholders own the company, so they stand at the back,", "and usually get nothing.")
L('y04', 'b11', "Mr Margaretic said he wasn't just an owner. He'd been misled into buying. So his claim, he argued, belonged in the queue with everyone else's.",
  "Mr Margaretic said he wasn't just an owner.", "He'd been misled into buying.", "So his claim, he argued, belonged in the queue", "with everyone else's.")
L('y04', 'b12', "On the thirty-first of January, twenty-oh-seven, the High Court agreed, six judges to one.",
  "On 31 January 2007, the High Court agreed,", "six judges to one.")
Q('y04', 'b13', "The one who disagreed, Justice Ian Callinan, opened his judgment like this: Mr Margaretic is not the first person, and will certainly not be the last, to suffer the misfortune of buying shares in a terminally ailing gold mining company.",
  "The one who disagreed, Justice Ian Callinan,", "opened his judgment like this:", "“Mr Margaretic is not the first person,", "and will certainly not be the last,", "to suffer the misfortune of buying shares", "in a terminally ailing gold mining company.”",
  q=['“Mr Margaretic is not the first person,', 'and will certainly not be the last to', 'suffer the misfortune of buying shares in a', 'terminally ailing gold mining company.”'],
  who='Justice Ian Callinan', role='HIGH COURT OF AUSTRALIA · DISSENTING', src='Sons of Gwalia Ltd v Margaretic [2007] HCA 1')
L('y04', 'b14', "In Australian law, it's still known by those two names: Sons of Gwalia versus Margaretic.",
  "In Australian law, it's still known by those two names:", "Sons of Gwalia v Margaretic.")
L('y04', 'b15', "The company never came back. Its gold mines, Gwalia among them, were sold to St Barbara in March twenty-oh-five, for thirty-eight million dollars. In twenty-oh-nine, its old auditors, Ernst and Young, agreed to pay a hundred and twenty-five million dollars to settle a claim over their role.",
  "The company never came back.", "Its gold mines, Gwalia among them, were sold to St Barbara", "in March 2005, for $38 million.", "In 2009, its old auditors, Ernst & Young,", "agreed to pay $125 million to settle a claim over their role.")
L('y04', 'b16', "This channel goes digging under a different company town every time. If that's your kind of story, subscribe, and come down with us.",
  "This channel goes digging under", "a different company town every time.", "If that's your kind of story, subscribe, and come down with us.")
L('y04', 'b17', "Because we still haven't answered the strangest part. Why did a big gold company of the nineteen eighties name itself after a ghost town?",
  "Because we still haven't answered the strangest part.", "Why did a big gold company of the 1980s", "name itself after a ghost town?")

# ── 3 · 1981 · The name comes back ──
L('y81', 'c01', "In August nineteen eighty-one, the Lalor brothers set up a new gold company. They called it Sons of Gwalia, after the old mine.",
  "In August 1981, the Lalor brothers set up a new gold company.", "They called it Sons of Gwalia, after the old mine.")
L('y81', 'c02', "In nineteen eighty-three, it raised two and a half million dollars on the Perth Stock Exchange, and began digging an open pit, right into the old workings.",
  "In 1983, it raised $2.5 million on the Perth Stock Exchange,", "and began digging an open pit,", "right into the old workings.")
L('y81', 'c03', "The pit grew so big that the old timber headframe and its winder were in the way. In nineteen eighty-seven, they were moved to where they stand now.",
  "The pit grew so big that the old timber headframe and its winder", "were in the way.", "In 1987, they were moved to where they stand now.")
L('y81', 'c04', "It's the only large timber incline headframe left standing in Australia.",
  "It's the only large timber incline headframe", "left standing in Australia.")
L('y81', 'c05', "When the pit was finished, in nineteen ninety-nine, the mining went back underground.",
  "When the pit was finished, in 1999,", "the mining went back underground.")
L('y81', 'c06', "But here's the thing. When the Lalor brothers arrived, there almost wasn't a town left to borrow a name from.",
  "But here's the thing.", "When the Lalor brothers arrived,", "there almost wasn't a town left to borrow a name from.")
L('y81', 'c07', "In nineteen seventy, a geologist named Don Reid and his wife Donna came to Gwalia for nickel exploration. They moved into the empty manager's house on the hill.",
  "In 1970, a geologist named Don Reid and his wife Donna", "came to Gwalia for nickel exploration.", "They moved into the empty manager's house on the hill.")
L('y81', 'c08', "Then officials arrived to knock down the tin cottages and clear the site. Donna Reid went to the local council, and talked them out of it.",
  "Then officials arrived to knock down the tin cottages", "and clear the site.", "Donna Reid went to the local council,", "and talked them out of it.")
Q('y81', 'c09', "She told the ABC: we got here just at the right time to stop the bulldozers.",
  "She told the ABC:", "“We got here just at the right time to stop the bulldozers.”",
  q=['“We got here just at the right', 'time to stop the bulldozers.”'], who='Donna Reid', role='CO-FOUNDER, GWALIA MUSEUM', src='ABC News, 20 November 2018')
L('y81', 'c10', "In nineteen seventy-two, the Reids opened a museum in the old mine office. They bought the empty State Hotel for fifteen hundred dollars.",
  "In 1972, the Reids opened a museum in the old mine office.", "They bought the empty State Hotel for $1,500.")
L('y81', 'c11', "Volunteers from Leonora kept the doors open. In the nineties, the rights to restore the miners' cottages were auctioned off, for bids of twenty dollars up to a thousand.",
  "Volunteers from Leonora kept the doors open.", "In the nineties, the rights to restore the miners' cottages", "were auctioned off,", "for bids of $20 up to a thousand.")
L('y81', 'c12', "The State Hotel was restored too. For years, a mining company ran its regional office out of the old pub.",
  "The State Hotel was restored too.", "For years, a mining company", "ran its regional office out of the old pub.")
L('y81', 'c13', "So the name the Lalors borrowed belonged to a town that had been saved by a handful of people. Which raises the next question. Why did it need saving?",
  "So the name the Lalors borrowed belonged to a town", "that had been saved by a handful of people.", "Which raises the next question.", "Why did it need saving?")

# ── 4 · 1963 · Three weeks ──
L('y63', 'd01', "In nineteen sixty-three, Gwalia was a working town of around twelve hundred people, built around one mine.",
  "In 1963, Gwalia was a working town", "of around twelve hundred people, built around one mine.")
L('y63', 'd02', "On the sixth of December, the directors met, and heard the ore that was left was poor. There was no option but to close.",
  "On 6 December, the directors met,", "and heard the ore that was left was poor.", "There was no option but to close.")
L('y63', 'd03', "On the thirteenth, the town was told. The mine would shut on New Year's Eve.",
  "On the 13th, the town was told.", "The mine would shut on New Year's Eve.")
L('y63', 'd04', "It didn't last that long. On the twenty-seventh, a cart loaded with ore was hauled too far up the shaft. It crashed into the headframe, and the southern shaft was out of action.",
  "It didn't last that long.", "On the 27th, a cart loaded with ore", "was hauled too far up the shaft.", "It crashed into the headframe,", "and the southern shaft was out of action.")
L('y63', 'd05', "The next day, the twenty-eighth of December, the whistle blew for the end of the final shift.",
  "The next day, 28 December,", "the whistle blew for the end of the final shift.")
L('y63', 'd06', "The apprentice who blew it was Terry Demasson. He kept that whistle.",
  "The apprentice who blew it was Terry Demasson.", "He kept that whistle.")
L('y63', 'd07', "Trains were sent up from Kalgoorlie. People took what they could carry, and left the rest.",
  "Trains were sent up from Kalgoorlie.", "People took what they could carry, and left the rest.")
Q('y63', 'd08', "Terry Demasson remembered it for the ABC: they'd all gone. Got on the train and just left overnight.",
  "Terry Demasson remembered it for the ABC:", "“They'd all gone.", "Got on the train and just left overnight.”",
  q=['“They\'d all gone. Got on the', 'train and just left overnight.”'], who='Terry Demasson', role='APPRENTICE FITTER, SONS OF GWALIA, 1963', src='ABC News, 20 November 2018')
L('y63', 'd09', "Tables were left laid with crockery, for meals that were never served.",
  "Tables were left laid with crockery,", "for meals that were never served.")
L('y63', 'd10', "At the Mazza family's general store, it had been one of the busiest Christmas runs they'd ever had. The store closed soon after.",
  "At the Mazza family's general store,", "it had been one of the busiest Christmas runs they'd ever had.", "The store closed soon after.")
L('y63', 'd11', "The miners mostly went to the mines of Kalgoorlie and Boulder. Some families went much further.",
  "The miners mostly went to the mines of Kalgoorlie and Boulder.", "Some families went much further.")
L('y63', 'd12', "The State Hotel served its last drinks in nineteen sixty-four.",
  "The State Hotel served its last drinks in 1964.")
L('y63', 'd13', "In just under three weeks, Gwalia went from about twelve hundred people to forty.",
  "In just under three weeks,", "Gwalia went from about twelve hundred people to forty.")
L('y63', 'd14', "Which brings us to the top of the shaft. Why were twelve hundred people living out here in the first place?",
  "Which brings us to the top of the shaft.", "Why were twelve hundred people living out here", "in the first place?")

# ── 5 · 1898 · Enormous potential ──
L('y98', 'e01', "In eighteen ninety-six, prospectors found gold here, near Mount Leonora. The lease was registered to Thomas Tobias, a storekeeper with Welsh roots.",
  "In 1896, prospectors found gold here, near Mount Leonora.", "The lease was registered to Thomas Tobias,", "a storekeeper with Welsh roots.")
L('y98', 'e02', "Gwalia is an old name for Wales. So the claim became Sons of Gwalia.",
  "Gwalia is an old name for Wales.", "So the claim became Sons of Gwalia.")
L('y98', 'e03', "In eighteen ninety-seven, a London mining firm, Bewick, Moreing and Company, sent out a young engineer to look at it.",
  "In 1897, a London mining firm, Bewick, Moreing and Company,", "sent out a young engineer to look at it.")
L('y98', 'e04', "The firm had wanted a man of at least thirty-five. He was twenty-two.",
  "The firm had wanted a man of at least thirty-five.", "He was twenty-two.")
Q('y98', 'e05', "He wrote that Sons of Gwalia was a mine of enormous potential, well worth securing control of.",
  "He wrote that Sons of Gwalia was a mine", "of “enormous potential”,", "“well worth securing control of.”",
  q=['“…enormous potential…', '…well worth securing', 'control of.”'], who='Herbert Hoover', role='INSPECTION REPORT, 1897', src='Quoted in Stanford Magazine, March 2000')
L('y98', 'e06', "His name was Herbert Hoover. In November eighteen ninety-seven, the firm bought control of the mine, and on the first of May, eighteen ninety-eight, he took charge of it.",
  "His name was Herbert Hoover.", "In November 1897, the firm bought control of the mine,", "and on 1 May 1898, he took charge of it.")
L('y98', 'e07', "He cut costs hard, and brought in contract labour, much of it from Italy. He planned the manager's house on the hill.",
  "He cut costs hard, and brought in contract labour,", "much of it from Italy.", "He planned the manager's house on the hill.")
L('y98', 'e08', "Before it was even finished, at the end of eighteen ninety-eight, he was sent to China. Thirty years later, he was elected President of the United States.",
  "Before it was even finished, at the end of 1898,", "he was sent to China.", "Thirty years later,", "he was elected President of the United States.")
L('y98', 'e09', "The town he left behind kept growing. Tin cottages for the miners' families. A tramway to Leonora. Shops, sports clubs, a school.",
  "The town he left behind kept growing.", "Tin cottages for the miners' families.", "A tramway to Leonora.", "Shops, sports clubs, a school.")
L('y98', 'e10', "In nineteen-oh-three, the government built the pub itself. Gwalia's State Hotel was the first government-owned hotel in Western Australia.",
  "In 1903, the government built the pub itself.", "Gwalia's State Hotel was the first", "government-owned hotel in Western Australia.")
L('y98', 'e11', "Fifty miners refused to drink there in nineteen nineteen, until their conditions were met. It's remembered as the state's first beer strike.",
  "Fifty miners refused to drink there in 1919,", "until their conditions were met.", "It's remembered as the state's first beer strike.")
L('y98', 'e12', "By then, Sons of Gwalia was the deepest mine in Western Australia. In nineteen twenty-one, a fire destroyed half of it. It was two years before the mine reopened.",
  "By then, Sons of Gwalia was the deepest mine in Western Australia.", "In 1921, a fire destroyed half of it.", "It was two years before the mine reopened.")
L('y98', 'e13', "When it did, new families came, from Italy, from Greece, and from Yugoslavia. Most of the miners, right up to the end, were Italian or Yugoslav.",
  "When it did, new families came,", "from Italy, from Greece, and from Yugoslavia.", "Most of the miners, right up to the end,", "were Italian or Yugoslav.")
L('y98', 'e14', "Men worked with hand tools and rock drills, a long way down. By the time it closed, the old mine went about a kilometre below the surface.",
  "Men worked with hand tools and rock drills, a long way down.", "By the time it closed,", "the old mine went about a kilometre below the surface.")
L('y98', 'e15', "In sixty-five years, it brought up more than two million ounces of gold.",
  "In sixty-five years,", "it brought up more than two million ounces of gold.")
L('y98', 'e16', "Enormous potential, the young engineer said. He had no way of knowing how right he was.",
  "“Enormous potential,” the young engineer said.", "He had no way of knowing how right he was.")

# ── close: the cage runs back down ──
L('close', 'z01', "So let the cage back down. Past the boom, and the fire, and the beer strike. Past the whistle, and the trains. Past the Reids, and the bulldozers. Past the company, and the court.",
  "So let the cage back down.", "Past the boom, and the fire, and the beer strike.", "Past the whistle, and the trains.", "Past the Reids, and the bulldozers.", "Past the company, and the court.")
L('close', 'z02', "To now. Two kilometres down, under a ghost town. And late in twenty twenty-six, the miners drilled back up into the old levels, where digging stopped in the nineteen-sixties. They found new gold there.",
  "To now. Two kilometres down,", "under a ghost town.", "And late in 2026, the miners drilled back up into the old levels,", "where digging stopped in the 1960s.", "They found new gold there.")
L('close', 'z03', "In twenty twenty-five, a storm tore the roof off one of the old miner's cottages. The shire had it marked for demolition. Vanessa Williams and her father offered two thousand dollars, for a ninety-nine-year lease, to save it.",
  "In 2025, a storm tore the roof off", "one of the old miner's cottages.", "The shire had it marked for demolition.", "Vanessa Williams and her father offered $2,000,", "for a 99-year lease, to save it.")
Q('close', 'z04', "As she put it: once it's gone, it's gone.",
  "As she put it:", "“Once it's gone, it's gone.”",
  q=['“Once it\'s gone,', 'it\'s gone.”'], who='Vanessa Williams', role='GWALIA RESIDENT', src='ABC News, 5 July 2025')
L('close', 'z05', "The company that borrowed Gwalia's name is gone. The town that gave it is still here, because people kept saying no to the bulldozers.",
  "The company that borrowed Gwalia's name is gone.", "The town that gave it is still here,", "because people kept saying no to the bulldozers.")
L('close', 'z06', "If someone in your family caught one of those trains in December nineteen sixty-three, where did they end up? We'd love to know.",
  "If someone in your family caught one of those trains", "in December 1963, where did they end up?", "We'd love to know.")
L('close', 'z07', "Our next company town is on the other side of the continent, in the Blue Mountains: Lithgow, New South Wales.",
  "Our next company town is on the other side of the continent,", "in the Blue Mountains: Lithgow, New South Wales.")

# spoken-text respellings for the voice (captions keep the real spelling). Order matters: longer names first.
SAY = {'Margaretic': 'Marga-rettik', 'Gwalia': 'Gwaw-lia', 'Leonora': 'Lee-o-nora', 'Lalor': 'Lawler', 'Moreing': 'Moring', 'Bewick': 'Bew-ick',
       'Mazza': 'Matza', 'Callinan': 'Callinan', 'Tobias': 'Toe-buy-us', 'Lithgow': 'Lith-go'}
SAY_LINE = {}
def say(s, i=None):
    for a, b in SAY.items(): s = s.replace(a, b)
    for a, b in SAY_LINE.get(i, []): s = s.replace(a, b)
    return s
if __name__ == '__main__':
    os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
    json.dump([dict(id=i, chapter=ch, voice=v, text=say(sp, i), subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su, v in C],
              open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    names = {'hook': 'Cold open · Twenty thousand shares', 'now': 'Now · The deepest hole', 'y04': '2004 · Gold sold before it was dug',
             'y81': '1981 · The name comes back', 'y63': '1963 · Three weeks', 'y98': '1898 · Enormous potential', 'close': 'Close · Back down to now'}
    out, last = ["# This Australian Ghost Town's Name Went Bust for $800 Million — script", '',
                 'Works Town, Episode 6 (Gwalia). Rewind by the winder: each silent chapter card raises the cage further up the shaft and further back in time; the 1963 card overwinds into the headframe; the close lets the cage run back down. Quote cards carry real people\'s published words, read by the narrator with who said them.', ''], None
    for ch, i, sp, su, v in C:
        if ch != last: out += ['', f'## {names[ch]}', '', '*[chapter card, silent: the winder]*' if ch not in ('hook', 'close') else '']; last = ch
        tag = ' *[quote card]*' if i in CARDS else ''
        out.append(f'**{i}**{tag} ' + ' '.join(su))
    open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    w = sum(len(sp.split()) for _, _, sp, _, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _, _ in C))
    long = [(i, s) for _, i, _, su, _ in C for s in su if len(s) > 66]; print('long caption lines:', long)
