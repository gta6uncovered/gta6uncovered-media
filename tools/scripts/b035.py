NAME = '035 Real Cost Part 2 the land under the GTA 6 garage'
SOURCE = 'Bisnow (Dec 2025) Brickell land record · Beebom · RLB Q4 2025'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST · PART 2'
# Hooks: 1 "The land under GTA 6's fifty grand garage: eight hundred forty grand." 2 "Rockstar forgot the land" 3 "Your $50K garage sits on $843K of dirt" 4 "Real price of a GTA 6 garage: ~$900K" 5 "The dirt costs 17x the garage" -> kept 1 (Part 2 payoff in 1 s)
LINES = [
    ("hook", "The land under GTA 6's fifty grand garage? Eight hundred forty grand."),
    ("rate", "Miami's record land deal: a hundred twenty two million an acre."),
    ("qty", "That's twenty eight hundred a foot, times three hundred feet."),
    ("ask", "Real price: about nine hundred grand. Rockstar's: fifty. Bargain?"),
]
SHOTS = {"hook": [("t1", 33.0, 0.9), ("t1", 22.0, 0.9)], "rate": [("t1", 37.0, 2.5)], "qty": [("t1", 31.0, 1.9), ("t3", 4.6, 1.4)],
         "ask": [("t2", 126.0, 0.9), ("t1", 25.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='$843,000', y=430, size=210, col='y', pop=False), dict(type='text', s='JUST THE LAND', y=600, size=96, delay=0.4)],
    "rate": [dict(type='stamp', l1='MIAMI RECORD LAND DEAL (BRICKELL)', l2='$122M PER ACRE', y=460)],
    "qty": [dict(type='formula', ql='GARAGE PLOT', q='300 SF', rl='x LAND (ASSUMED)', r='$2,809/SF', cl='= LAND (EST.)', c='$843K', y=360, step=0.6)],
    "ask": [dict(type='bars', vmax=900, y=380, gap=0.7, items=[('GTA 6 PRICE', 50, 'g', '$50K'), ('REAL (EST.)', 900, 'r', '~$900K')])],
}
IMPACTS = [("hook", 0.4), ("ask", 0.9)]
TICKS = []
DROP = "qty"
