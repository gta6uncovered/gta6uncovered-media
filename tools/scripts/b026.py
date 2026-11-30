NAME = '026 Real Cost Part 1 Vice Beach mansion'
SOURCE = 'RLB Quarterly Cost Report Q4 2025, Miami single family'
PROG = 2
TAG = 'REAL COST · PART 1'
# Hooks: 1 "A Vice Beach mansion: 2.1 million dollars to build." 2 "What a GTA 6 beach house costs in concrete" 3 "Guess what this house sells for" 4 "Your dream GTA 6 house, priced" 5 "Building a mansion vs buying one" -> kept 1 (Part 2 = sale price)
LINES = [
    ("hook", "A Vice Beach mansion costs two point one million dollars to build."),
    ("rate", "Miami single family homes: up to five thirty a square foot, top spec."),
    ("qty", "Four thousand square feet, pool not included. My assumption."),
    ("cost", "Four thousand times five thirty. Two point one two million."),
    ("ask", "Now guess what it sells for. Part 2 tomorrow. Comment COST."),
]
SHOTS = {"hook": [("t3", 66.0, 1.9), ("t1", 33.0, 0.9)], "rate": [("t1", 22.0, 0.9), ("t2", 126.0, 0.9)], "qty": [("t1", 37.0, 2.5)],
         "cost": [("t3", 4.6, 1.4), ("t1", 31.0, 1.9)], "ask": [("t3", 66.0, 1.9), ("t2", 153.0, 2.5)]}
CARDS = {
    "hook": [dict(type='counter', to=2.12, pre='$', suf='M', fmt='d2', y=440, size=220, dur=1.5), dict(type='text', s='TO BUILD', y=610, size=100, col='y', delay=1.0)],
    "rate": [dict(type='bars', vmax=530, y=400, gap=1.0, items=[('BASIC', 195, 'gr', '$195/SF'), ('TOP SPEC', 530, 'y', '$530/SF')])],
    "qty": [dict(type='text', s='4,000 SF', y=430, size=170, col='y'), dict(type='text', s='ASSUMPTION', y=590, size=80, col='a', delay=0.6)],
    "cost": [dict(type='formula', ql='AREA', q='4,000 SF', rl='x RATE', r='$530/SF', cl='= BUILD COST', c='$2.12M', y=360, step=0.6)],
    "ask": [dict(type='text', s='IT SELLS FOR...?', y=430, size=120, col='y'), dict(type='text', s='PART 2 TOMORROW', y=580, size=100, delay=0.7)],
}
IMPACTS = [("hook", 1.5), ("cost", 1.3)]
TICKS = [("hook", 0.0, 1.5)]
DROP = "cost"
