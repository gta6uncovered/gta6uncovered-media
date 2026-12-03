NAME = '032 Real Cost Part 1 GTA 6 fifty thousand garage'
SOURCE = 'Beebom GTA 6 garages (19 Nov 2026) · RLB Q4 2025 Miami parking'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST · PART 1'
# Hooks: 1 "GTA 6 sells a one-car garage in Ocean Beach for fifty grand." 2 "Is GTA 6's $50K garage a rip-off?" 3 "Guess what this garage costs in real Miami" 4 "$50,000 for ONE car" 5 "Rockstar priced this garage like a QS" -> kept 1 (in-game price = picturable object, number in 1 s)
LINES = [
    ("hook", "GTA 6 sells a one car garage in Ocean Beach for fifty grand."),
    ("rate", "Real Miami garages cost one twenty five to one ninety five a foot."),
    ("qty", "Three hundred feet, my assumption. Thirty eight to fifty nine grand."),
    ("ask", "Fair price... for the concrete. Part two: the land under it."),
]
SHOTS = {"hook": [("t1", 25.0, 1.9), ("t1", 22.0, 0.9)], "rate": [("t1", 27.0, 1.9), ("t1", 31.0, 1.9)], "qty": [("t3", 18.0, 1.9), ("t2", 126.0, 0.9)],
         "ask": [("t1", 33.0, 0.9), ("t2", 153.0, 2.5)]}
CARDS = {
    "hook": [dict(type='text', s='$50,000', y=430, size=220, col='y', pop=False), dict(type='text', s='ONE-CAR GARAGE (IN GAME)', y=600, size=80, delay=0.5)],
    "rate": [dict(type='bars', vmax=195, y=400, gap=0.6, items=[('LOW', 125, 'g', '$125/SF'), ('HIGH', 195, 'r', '$195/SF')])],
    "qty": [dict(type='formula', ql='SIZE (ASSUMED)', q='300 SF', rl='x RATE', r='$125-195', cl='= BUILD (EST.)', c='$38-59K', y=360, step=0.6)],
    "ask": [dict(type='stamp', l1='ROCKSTAR PRICE', l2='FAIR... FOR NOW', y=450), dict(type='text', s='PART 2: THE LAND', y=720, size=90, col='y', delay=1.2)],
}
IMPACTS = [("hook", 0.5), ("qty", 1.3)]
TICKS = []
DROP = "qty"
