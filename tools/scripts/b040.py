NAME = '040 Real Cost the cheapest building in Vice City'
SOURCE = 'RLB Quarterly Cost Report Q4 2025, Miami industrial + hospital'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "The cheapest building per foot in Vice City? The warehouse." 2 "Every GTA shootout ends here" 3 "Guess the cheapest building in Miami" 4 "$80 a foot" 5 "Warehouse vs hospital" -> kept 1 (one-word twist)
LINES = [
    ("hook", "The cheapest building per foot in Vice City? The warehouse."),
    ("rate", "Eighty to one fifty a foot. A hospital is up to seven hundred."),
    ("qty", "Fifty thousand feet, my assumption: four to seven and a half million."),
    ("ask", "Cheapest per foot, still millions. So why does every GTA shootout end in one?"),
]
SHOTS = {"hook": [("t1", 23.0, 1.9), ("t2", 34.6, 2.3)], "rate": [("t1", 27.0, 1.9)], "qty": [("t3", 18.0, 1.9), ("t1", 31.0, 1.9)],
         "ask": [("t3", 45.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='CHEAPEST?', y=430, size=200, col='y', pop=False), dict(type='text', s='THE WAREHOUSE', y=600, size=110, delay=0.5)],
    "rate": [dict(type='bars', vmax=700, y=380, gap=0.6, items=[('WAREHOUSE', 150, 'g', '$80-150/SF'), ('HOSPITAL', 700, 'r', '$495-700/SF')])],
    "qty": [dict(type='formula', ql='SIZE (ASSUMED)', q='50,000 SF', rl='x RATE', r='$80-150', cl='= BUILD (EST.)', c='$4-7.5M', y=360, step=0.6)],
    "ask": [dict(type='strike', s='SAFE PLACE', y=430, size=150, at=0.8), dict(type='text', s='SHOOTOUT SPOT', y=600, size=110, col='r', delay=1.0)],
}
IMPACTS = [("hook", 0.5), ("qty", 1.3)]
TICKS = []
DROP = "qty"
