NAME = '034 Real Cost the store you rob in GTA 6'
SOURCE = 'RLB Q4 2025 Miami retail · Cotality 2026 (home rebuild cost)'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "Guess what the store you rob in GTA 6 costs to build." 2 "You rob a $1M building for pocket change" 3 "The most robbed building in Vice City" 4 "GTA 6 store: $1 million" 5 "Why robbing stores is a terrible deal" -> kept 1 (guess-first test, PSYCHOLOGY rule 7)
LINES = [
    ("hook", "Guess what the corner store you rob in GTA 6 costs to build."),
    ("rate", "Miami retail: two ten to three forty five a foot."),
    ("qty", "Three thousand square feet, my assumption."),
    ("cost", "Six hundred thirty grand to a million dollars."),
    ("why", "That's two to three average Miami homes, rebuilt. Still robbing it?"),
]
SHOTS = {"hook": [("t1", 27.0, 1.9), ("t1", 25.0, 1.9)], "rate": [("t2", 140.0, 1.9)], "qty": [("t1", 31.0, 1.9)],
         "cost": [("t3", 45.0, 1.9)], "why": [("t3", 69.0, 0.9), ("t2", 153.0, 2.5)]}
CARDS = {
    "hook": [dict(type='text', s='GUESS THE PRICE', y=420, size=130, col='y', pop=False), dict(type='text', s='THE STORE YOU ROB', y=580, size=96, pop=False)],
    "rate": [dict(type='bars', vmax=345, y=400, gap=0.6, items=[('LOW', 210, 'g', '$210/SF'), ('HIGH', 345, 'r', '$345/SF')])],
    "qty": [dict(type='text', s='3,000 SF', y=430, size=200, col='y'), dict(type='text', s='STORE SIZE (ASSUMED)', y=600, size=80, delay=0.5)],
    "why": [dict(type='text', s='= 2-3 HOMES', y=430, size=190, col='y'), dict(type='text', s='AVG MIAMI HOME REBUILD $302K', y=600, size=70, delay=0.5)],
    "cost": [dict(type='counter', to=1035000, pre='$', y=430, size=170, dur=1.4), dict(type='text', s='TO BUILD (EST.)', y=590, size=90, delay=1.0)],
}
IMPACTS = [("cost", 1.4)]
TICKS = [("cost", 0.0, 1.4)]
DROP = "cost"
