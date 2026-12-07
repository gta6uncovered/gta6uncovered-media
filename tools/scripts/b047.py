NAME = '047 GTA plus 10 months equals one GTA 6'
SOURCE = 'Engadget (20 Nov 2026, GTA+ $8/mo) · Rockstar GTA+ page · Beebom ($79.99)'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA plus costs eight dollars a month. Here's the catch." 2 "10 months of GTA+ = a second copy of GTA 6" 3 "Is GTA+ worth it? Do the math" 4 "Rockstar's $96 garage" 5 "You might be paying for GTA 6 twice" -> kept 5 + price (affects YOU, number on frame 1)
LINES = [
    ("hook", "You might be paying for GTA 6 twice. GTA plus is eight dollars a month."),
    ("get", "You get a garage, an Elegy, ten percent off, free scooters."),
    ("math", "Ten months of that is eighty dollars. GTA 6 itself is seventy nine ninety nine."),
    ("end", "One year of GTA plus? Ninety six dollars. More than the game."),
]
SHOTS = {"hook": [("t1", 31.0, 1.9), ("@k", 0)], "get": [("@b", 0)], "math": [("@b", 0)], "end": [("@k", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$8 / MONTH', y=430, size=200, col='y', pop=False), dict(type='text', s='GTA+ INSIDE GTA 6', y=600, size=80)],
    "get": [dict(type='chips', items=['CROSSTOWN GARAGE', 'ELEGY CAR', '10% OFF', 'FREE SCOOTERS'], y=420, step=0.4, bg='a')],
    "math": [dict(type='formula', ql='GTA+', q='$8 / MO', rl='x MONTHS', r='10', cl='= ONE GTA 6', c='$80', y=360, step=0.6)],
    "end": [dict(type='bars', vmax=96, y=400, gap=0.6, items=[('GTA 6', 79.99, 'g', '$79.99'), ('GTA+ 1 YEAR', 96, 'r', '$96')])],
}
IMPACTS = [("hook", 0.3), ("math", 1.8)]
TICKS = []
DROP = "end"
