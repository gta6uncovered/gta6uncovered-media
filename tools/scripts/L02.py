# GTA 6: The Real Cost, Episode 2 - GTA 6 prices vs real life
NAME = 'L02 GTA 6 prices vs real life'
SPEED = 1.15
SRC_RLB = 'RLB Quarterly Cost Report Q4 2025 (Miami)'
SRC_BEE = 'Beebom, GTA 6 garages (19 Nov 2026)'
SRC_ELL = 'Elliman Report Q4 2025 (Miami Beach)'
SRC_BIS = 'Bisnow, Dec 2025 (Brickell land sale)'
SRC_COT = 'Cotality 2026 Hurricane Risk Report'
# Clean trailer windows (file, start, max seconds) - same library as L01; avoid t1 13-15, t2 144, t3 21-25
PALMS=('t1',18.6,0.6); SWAMP=('t1',19.0,1.9); FLAMINGO=('t1',21.0,0.9); BEACH=('t1',22.0,0.9)
PORT=('t1',23.0,1.9); NCAR=('t1',25.0,1.9); STREET=('t1',27.0,1.9); NCITY=('t1',31.0,1.9); OCEAN=('t1',33.0,0.9); ODRIVE=('t2',126.0,0.9)
CAUSE=('t1',36.0,0.9); ROOF=('t1',37.0,2.5); MARINA=('t3',4.6,1.4); YACHT=('t3',9.0,1.9); SEAPL=('t3',14.0,0.9); T3A=('t3',18.0,1.9)
T3B=('t3',45.0,1.9); T3C=('t3',48.0,1.9); PLANEB=('t3',55.0,0.9); NIGHT3=('t3',69.0,0.9); KEYS=('t2',7.0,1.4); STILT=('t2',8.6,1.9); HWY=('t2',34.6,2.3)
JETSKI=('t2',140.0,1.9); DUSK=('t2',153.0,2.5)
def c(*shots): return dict(kind='clip', shots=list(shots))
def card(bg, els, src='', est=True): return dict(kind='card', bg=bg, els=els, src=src, est=est)
def chap(n, title, bg): return dict(kind='chapter', n=n, title=title, bg=bg)
BG1 = ('t1', 31.5); BG2 = ('t2', 154.0); BG3 = ('t1', 27.5); BG4 = ('t3', 9.5); BG5 = ('t2', 8.0); BG6 = ('t1', 33.3); BG7 = ('t1', 37.5)
BEATS = [
 # ---------- HOOK ----------
 ("GTA 6 sells you a one car garage in Ocean Beach for fifty thousand dollars.", card(BG3, [dict(t='counter', to=50000, pre='$', y=430, size=240, dur=1.4), dict(t='sub', s='one-car garage, Ocean Beach (in game)', y=600)], src=SRC_BEE, est=False)),
 ("In real Miami, the land under that garage alone is worth about eight hundred and forty thousand.", card(BG3, [dict(t='counter', to=843000, pre='$', y=430, size=240, dur=1.8), dict(t='sub', s='just the land (estimate)', y=600)], src=SRC_BIS)),
 ("So today we play a game. Eight things you can see, buy or rob in GTA 6, priced with real Miami numbers.", c(NCITY, OCEAN)),
 ("A garage, a corner store, a motel room, an apartment, a mansion, a warehouse, a cruise terminal, and the bridge to Key West.", card(BG1, [dict(t='chips', items=['GARAGE', 'CORNER STORE', 'MOTEL ROOM', 'APARTMENT', 'MANSION', 'WAREHOUSE', 'CRUISE TERMINAL', 'KEY WEST BRIDGE'], y=420)], est=False)),
 ("For each one, guess the real price before we show it. Keep score.", card(BG1, [dict(t='title', s='GUESS FIRST', y=420, size=150, col='y'), dict(t='sub', s='then check our math', y=560)], est=False)),
 ("And stay for the last one. Florida is about to rebuild that bridge, and nobody knows the price yet.", c(CAUSE, KEYS)),
 # ---------- 1 RULES ----------
 ("Chapter one. The rules.", chap(1, 'THE RULES', ('t1', 18.7))),
 ("Every price is quantity, times rate, equals cost.", card(BG2, [dict(t='formula', q='QUANTITY', r='RATE', c='COST', y=420)], est=False)),
 ("Rates come from published Miami cost reports. Mostly Rider Levett Bucknall, late twenty twenty five.", card(('t3', 4.5), [dict(t='rule', n='1', s='REAL MIAMI RATES, LATE 2025', y=470)], src=SRC_RLB, est=False)),
 ("Sizes are our assumptions, because nobody can tape-measure a video game. Every assumption is on screen.", card(('t3', 4.5), [dict(t='rule', n='2', s='EVERY ASSUMPTION ON SCREEN', y=470)], est=False)),
 ("Build cost is not market price. Land comes separately.", card(('t3', 4.5), [dict(t='rule', n='3', s='BUILD COST, THEN LAND', y=470)], est=False)),
 ("And these are estimates, not quotes. Real projects move with markets and contractors.", card(('t3', 4.5), [dict(t='assume', s='QS-STYLE ESTIMATE, NOT A QUOTE', y=470)], est=False)),
 # ---------- 2 GARAGE ----------
 ("Chapter two. The fifty thousand dollar garage.", chap(2, 'THE $50,000 GARAGE', ('t1', 25.5))),
 ("GTA 6 has paid garages from four thousand dollars up to fifty thousand.", card(BG3, [dict(t='bars', items=[('MITCHELL AUTO', 4, 'g', '$4,000'), ('7TH AVENUE', 12, 'y', '$12,000'), ('BONITA COURT', 34, 'a', '$34,000'), ('ATLANTIC COURT', 50, 'r', '$50,000')], vmax=50, y=300)], src=SRC_BEE, est=False)),
 ("The top one, Atlantic Court in Ocean Beach, holds just one car.", c(NCAR, BEACH)),
 ("A real one-car garage with room to open the doors is about three hundred square feet. Our assumption.", card(BG3, [dict(t='assume', s='ONE-CAR GARAGE = 300 SQ FT', y=470)])),
 ("Miami above-ground parking costs one hundred twenty five to one hundred ninety five dollars a square foot to build.", card(BG3, [dict(t='range', lo=125, hi=195, lab='MIAMI PARKING (ABOVE GROUND) $/SQ FT', y=430)], src=SRC_RLB)),
 ("Three hundred feet times that rate is thirty eight to fifty nine thousand dollars.", card(BG3, [dict(t='formula', q='300 sq ft', r='$125-195', c='$38-59K', y=420)], src=SRC_RLB)),
 ("So Rockstar's fifty grand is a fair price. For the concrete.", c(STREET, NCAR)),
 ("Now the land. Miami's record land deal was five hundred twenty million dollars for four and a quarter acres in Brickell.", card(BG7, [dict(t='formula', q='$520M', op='÷', r='4.25 acres', c='$122M/acre', y=420)], src=SRC_BIS)),
 ("That's about two thousand eight hundred dollars for every square foot of dirt.", card(BG7, [dict(t='counter', to=2809, pre='$', y=440, size=240, dur=1.6), dict(t='sub', s='per sq ft of land (record deal)', y=600)], src=SRC_BIS)),
 ("Ocean Beach is not Brickell, so treat this as the top end. Our assumption.", card(BG7, [dict(t='assume', s='RECORD LAND RATE = TOP END', y=470)])),
 ("Three hundred square feet of that land is eight hundred and forty three thousand dollars.", card(BG7, [dict(t='formula', q='300 sq ft', r='$2,809', c='$843K', y=420)], src=SRC_BIS)),
 ("Land plus building: about nine hundred thousand dollars. Rockstar charges fifty.", card(BG3, [dict(t='bars', items=[('GTA 6 PRICE', 50, 'g', '$50K'), ('REAL (ESTIMATE)', 900, 'r', '~$900K')], vmax=900, y=360)], src=SRC_BEE + ' / ' + SRC_BIS)),
 ("Score one. The cheapest bargain in Vice City might be a parking space.", c(OCEAN, ODRIVE)),
 # ---------- 3 STORE ----------
 ("Chapter three. The store you rob.", chap(3, 'THE STORE YOU ROB', ('t3', 45.5))),
 ("Every GTA ever has a corner store with a nervous clerk. What does the building cost?", c(T3B, NIGHT3)),
 ("A typical corner store is about three thousand square feet. Our assumption.", card(BG6, [dict(t='assume', s='CORNER STORE = 3,000 SQ FT', y=470)])),
 ("Miami retail buildings cost two hundred ten to three hundred forty five dollars a square foot.", card(BG6, [dict(t='range', lo=210, hi=345, lab='MIAMI RETAIL $/SQ FT', y=430)], src=SRC_RLB)),
 ("That's six hundred thirty thousand to just over a million dollars, before the land.", card(BG6, [dict(t='formula', q='3,000 sq ft', r='$210-345', c='$0.63-1.04M', y=420)], src=SRC_RLB)),
 ("For scale, the average Miami home costs about three hundred and two thousand dollars to rebuild.", card(('t2', 7.5), [dict(t='counter', to=302000, pre='$', y=440, size=220, dur=1.6), dict(t='sub', s='average Miami home, rebuild cost', y=600)], src=SRC_COT)),
 ("So the store you rob costs as much as two or three family homes. For a till.", card(BG6, [dict(t='title', s='= 2-3 HOMES', y=430, size=160, col='y')])),
 ("Score two. Crime does not pay. Construction does.", c(STREET, NCITY)),
 # ---------- 4 MOTEL ----------
 ("Chapter four. The roadside motel.", chap(4, 'THE ROADSIDE MOTEL', ('t2', 35.5))),
 ("Leonida's highways are lined with cheap motels. Cheap to stay in. Not cheap to build.", c(HWY, SWAMP)),
 ("A motel room with its bathroom and share of corridor is about three hundred fifty square feet. Our assumption.", card(BG5, [dict(t='assume', s='MOTEL ROOM = 350 SQ FT', y=470)])),
 ("There's no motel rate in the cost report, so we use the three star hotel rate. Three twenty to four twenty a foot.", card(BG5, [dict(t='range', lo=320, hi=420, lab='MIAMI 3-STAR HOTEL $/SQ FT', y=430)], src=SRC_RLB)),
 ("One room: one hundred twelve to one hundred forty seven thousand dollars.", card(BG5, [dict(t='formula', q='350 sq ft', r='$320-420', c='$112-147K', y=420)], src=SRC_RLB)),
 ("A forty room motel is four and a half to almost six million dollars, before land, parking or the pool.", card(BG5, [dict(t='formula', q='40 rooms', r='$112-147K', c='$4.5-5.9M', y=420), dict(t='note', s='Assumption: 40 rooms', y=640)], src=SRC_RLB)),
 ("Score three. That ninety nine dollar night is paying off a very expensive box.", c(DUSK, HWY)),
 # ---------- 5 APARTMENT ----------
 ("Chapter five. The apartment. Build versus buy.", chap(5, 'APARTMENT: BUILD VS BUY', ('t1', 37.5))),
 ("Take a one thousand square foot apartment in a Vice City tower.", c(ROOF, NCITY)),
 ("Miami apartment buildings cost one eighty five to two eighty five a foot to build.", card(BG7, [dict(t='range', lo=185, hi=285, lab='MIAMI MULTIFAMILY $/SQ FT', y=430)], src=SRC_RLB)),
 ("So the apartment costs one eighty five to two eighty five thousand to build.", card(BG7, [dict(t='formula', q='1,000 sq ft', r='$185-285', c='$185-285K', y=420)], src=SRC_RLB)),
 ("Now buy it. Miami Beach condos sell for an average of one thousand and twenty seven dollars a foot.", card(BG7, [dict(t='counter', to=1027, pre='$', y=440, size=240, dur=1.6), dict(t='sub', s='average condo sale price per sq ft', y=600)], src=SRC_ELL, est=False)),
 ("That's about one point zero three million dollars.", card(BG7, [dict(t='bars', items=[('BUILD', 285, 'g', '$185-285K'), ('BUY', 1027, 'r', '$1.03M')], vmax=1027, y=360)], src=SRC_RLB + ' / ' + SRC_ELL)),
 ("Where does the gap go? Land, design fees, financing, sales costs, and the developer's profit.", card(BG7, [dict(t='chips', items=['LAND', 'DESIGN FEES', 'FINANCE', 'SALES', 'PROFIT'], y=430)])),
 ("Score four. In Vice City, like in real cities, the walls are the cheap part.", c(OCEAN, BEACH)),
 # ---------- 6 MANSION ----------
 ("Chapter six. The Vice Beach mansion.", chap(6, 'THE VICE BEACH MANSION', ('t2', 8.0))),
 ("Every GTA dream ends in a beach mansion. Let's make it four thousand square feet. Our assumption.", c(KEYS, STILT)),
 ("At the top of Miami's single family range, five hundred thirty dollars a foot, it costs two point one two million to build.", card(BG5, [dict(t='formula', q='4,000 sq ft', r='$530', c='$2.12M', y=420)], src=SRC_RLB)),
 ("Add twenty percent for design and fees, our assumption, and you're at about two and a half million.", card(BG5, [dict(t='formula', q='$2.12M', op='+', r='20%', c='$2.54M', y=420)])),
 ("Miami Beach single family homes sell for an average of sixteen hundred ninety three dollars a foot.", card(BG5, [dict(t='counter', to=1693, pre='$', y=440, size=240, dur=1.6), dict(t='sub', s='average single-family sale price per sq ft', y=600)], src=SRC_ELL, est=False)),
 ("So the same house sells for about six point eight million.", card(BG5, [dict(t='bars', items=[('BUILD + FEES', 2.54, 'g', '$2.54M'), ('SELL', 6.77, 'r', '$6.77M')], vmax=6.77, y=360)], src=SRC_RLB + ' / ' + SRC_ELL)),
 ("Four point two million dollars of that price is the address, the land and the profit. Not the house.", card(BG5, [dict(t='counter', to=4.2, pre='$', suf='M', fmt='d1', y=440, size=240, dur=1.4), dict(t='sub', s='land + address + profit', y=600)])),
 ("Score five. In Vice Beach you're not paying for bricks. You're paying for the view.", c(BEACH, OCEAN)),
 # ---------- 7 WAREHOUSE VS HOSPITAL ----------
 ("Chapter seven. The cheapest and the most expensive building per foot.", chap(7, 'CHEAPEST VS PRICIEST', ('t1', 23.5))),
 ("Every GTA shootout seems to end in a warehouse. It's also the cheapest building per foot in Miami.", c(PORT, T3A)),
 ("Industrial warehouses: eighty to one hundred fifty dollars a square foot.", card(BG3, [dict(t='range', lo=80, hi=150, lab='MIAMI INDUSTRIAL $/SQ FT', y=430)], src=SRC_RLB)),
 ("A fifty thousand foot warehouse, our assumption, is four to seven and a half million dollars.", card(BG3, [dict(t='formula', q='50,000 sq ft', r='$80-150', c='$4-7.5M', y=420)], src=SRC_RLB)),
 ("Now the opposite end. Where do you wake up after getting wasted? The hospital.", c(NCITY, NIGHT3)),
 ("Miami hospitals cost four ninety five to seven hundred dollars a foot. Nearly five times the warehouse.", card(BG3, [dict(t='bars', items=[('WAREHOUSE', 150, 'g', '$80-150'), ('HOSPITAL', 700, 'r', '$495-700')], vmax=700, y=360)], src=SRC_RLB)),
 ("At about twenty five hundred square feet per bed, our assumption, one bed is one point two to one point seven five million dollars.", card(BG3, [dict(t='formula', q='2,500 sq ft', r='$495-700', c='$1.24-1.75M', y=420)], src=SRC_RLB)),
 ("Why? Oxygen, power backup, sterile air, and equipment in every room. The services cost more than the structure.", card(BG3, [dict(t='chips', items=['MEDICAL GASES', 'BACKUP POWER', 'CLEAN AIR', 'EQUIPMENT'], y=430)])),
 ("Score six. Every time GTA respawns you at a hospital, someone in real life paid over a million for that bed.", c(STREET, NCAR)),
 # ---------- 8 PORT ----------
 ("Chapter eight. The cruise terminal.", chap(8, 'THE CRUISE TERMINAL', ('t3', 9.5))),
 ("Vice City's skyline is full of boats, yachts and cruise ships. Miami is the cruise capital of the world.", c(YACHT, MARINA)),
 ("Royal Caribbean's Terminal G at PortMiami cost three hundred forty five million dollars.", card(BG4, [dict(t='counter', to=345, pre='$', suf='M', y=440, size=240, dur=1.6), dict(t='sub', s='one cruise terminal (Terminal G)', y=600)], src='Caribbean Journal, Jan 2026', est=False)),
 ("That's four point three million copies of GTA 6, for one building.", card(BG4, [dict(t='formula', q='$345M', op='÷', r='$79.99', c='4.3M copies', y=420)])),
 ("And the port's whole capital programme is three point seven five billion.", card(BG4, [dict(t='counter', to=3.75, pre='$', suf='B', fmt='d2', y=440, size=240, dur=1.4), dict(t='sub', s='PortMiami capital program, all years', y=600)], src='Miami-Dade FY26-27 budget', est=False)),
 ("Score seven. In GTA you steal the boat for free. In real life the parking spot for it costs a third of a billion.", c(SEAPL, JETSKI)),
 # ---------- 9 KEY WEST ----------
 ("Chapter nine. The bridge to Key West.", chap(9, 'THE BRIDGE TO KEY WEST', ('t1', 36.5))),
 ("This week, Forbes reported that fans think they spotted part of Key West in the second trailer.", c(KEYS, CAUSE)),
 ("Bloomberg's Jason Schreier says Rockstar plans to add content to GTA 6 faster, instead of starting another eight year game.", card(BG2, [dict(t='title', s='"SIDEWAYS" EXPANSION?', y=420, size=120, col='y'), dict(t='sub', s='reported, not announced', y=560)], src='Forbes, 2 Dec 2026', est=False)),
 ("So if Rockstar ever adds Key West, how do you get there? In real life, over the Seven Mile Bridge.", c(CAUSE, KEYS)),
 ("It was built from nineteen seventy eight to nineteen eighty two. Four hundred and forty concrete spans, about six point eight miles long.", card(BG5, [dict(t='stats', items=[('440', 'SPANS'), ('6.8 mi', 'LONG'), ('1982', 'OPENED')], y=470)], src='Wikipedia: Seven Mile Bridge', est=False)),
 ("It cost forty five million dollars. That's about one hundred twenty seven million in twenty twenty five money.", card(BG5, [dict(t='bars', items=[('1982 COST', 45, 'g', '$45M'), ('IN 2025 DOLLARS', 127, 'y', '$127M')], vmax=127, y=360)], src='Wikipedia: Seven Mile Bridge', est=False)),
 ("Now Florida's transport department has recommended replacing the whole bridge.", c(HWY, CAUSE)),
 ("A new one would be built to last at least seventy five years. And officials say it's too early to know what it will cost.", card(BG5, [dict(t='title', s='NEW BRIDGE PRICE: ???', y=430, size=120, col='r'), dict(t='sub', s='study due winter 2026', y=570)], src='WUSF, May 2024', est=False)),
 ("Score eight is yours. Guess the new bridge's price in the comments. We'll check it when Florida publishes the number.", c(DUSK, KEYS)),
 # ---------- 10 GTA MONEY ----------
 ("Chapter ten. What GTA 6's own money could build.", chap(10, "WHAT GTA 6'S MONEY BUILDS", ('t1', 31.5))),
 ("Analysts at Alinea estimate GTA 6 has sold about fifty seven million copies.", card(BG1, [dict(t='counter', to=57, suf='M', y=440, size=260, dur=1.6), dict(t='sub', s='copies sold (Alinea Analytics estimate)', y=600)], src='Alinea Analytics via TweakTown, Dec 2026')),
 ("At seventy nine ninety nine each, that's about four point five six billion dollars, before the platforms take their cut.", card(BG1, [dict(t='formula', q='57M', r='$79.99', c='$4.56B', y=420), dict(t='note', s='Our math: gross, standard edition price', y=640)])),
 ("In Vice City concrete, that's two thousand one hundred fifty beach mansions.", card(BG1, [dict(t='formula', q='$4.56B', op='÷', r='$2.12M', c='2,150 mansions', y=420)], src=SRC_RLB)),
 ("Or forty condo towers, at our Part One price of one hundred fourteen million each.", card(BG1, [dict(t='formula', q='$4.56B', op='÷', r='$114M', c='40 towers', y=420)], src=SRC_RLB)),
 ("Or one hundred seventy seven miles of brand new six lane interstate.", card(BG1, [dict(t='formula', q='$4.56B', op='÷', r='$25.79M/mi', c='177 miles', y=420)], src='FDOT Cost Per Mile Models')),
 ("One video game, two weeks on sale, and it could pave a brand new highway from Miami all the way to Key West.", c(HWY, CAUSE)),
 # ---------- 11 SCOREBOARD ----------
 ("Chapter eleven. The scoreboard.", chap(11, 'THE SCOREBOARD', ('t1', 33.3))),
 ("Here's everything we priced today, in one place.", c(OCEAN, ODRIVE)),
 ("Garage, nine hundred thousand with land. Corner store, up to a million. Motel room, up to one forty seven thousand. Apartment, one point zero three million to buy.", card(BG6, [dict(t='table', rows=[('Garage (with land)', '~$900K'), ('Corner store', '$0.63-1.04M'), ('Motel room', '$112-147K'), ('Apartment (buy)', '$1.03M')], step=1.6, y=260)], src=SRC_RLB)),
 ("Mansion, six point eight million to buy. Warehouse, up to seven and a half. Hospital bed, up to one point seven five. Cruise terminal, three hundred forty five million.", card(BG6, [dict(t='table', rows=[('Mansion (sell)', '$6.77M'), ('Warehouse', '$4-7.5M'), ('Hospital bed', '$1.24-1.75M'), ('Cruise terminal', '$345M')], step=1.6, y=260)], src=SRC_RLB + ' / ' + SRC_ELL)),
 ("The pattern is the same every time. The building is the cheap part. The land, the address and the services are where the money goes.", c(NCITY, ROOF)),
 ("Rockstar prices Vice City like a game. Real Miami prices it like the most expensive coastline in America.", c(BEACH, DUSK)),
 ("How many did you guess right? Out of eight. Tell us in the comments.", card(BG1, [dict(t='title', s='YOUR SCORE: ? / 8', y=420, size=140, col='y'), dict(t='sub', s='tell us in the comments', y=560)], est=False)),
 ("Next episode, we price the rest of Leonida: the Keys, the swamps and Port Gellhorn.", c(SWAMP, FLAMINGO)),
 ("And if Rockstar adds Key West, we'll price the bridge again. Real numbers, every time.", c(CAUSE, KEYS)),
]
THUMB = dict(f='t1', s=25.5, l1='$50K GARAGE?', l2='$900K', tag='REAL COST')
