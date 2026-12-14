NAME = '056 GTA 6 Liberty City ship vs One World Trade Center'
SOURCE = 'Dexerto (9 Dec 2026) · One World Trade Center $3.9B (2012 est., Wikipedia) · Alinea est. via TweakTown'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6 fans found a ship that says Liberty City." 2 "Liberty City is hiding in GTA 6" 3 "What would Liberty City really cost?" 4 "GTA 6 sales could buy ONE New York tower" 5 "Rockstar left a Liberty City clue" -> kept 1 (thing fans WANT, rule 12 route b) + 4 as the payoff
LINES = [
    ("hook", "GTA 6 fans found a ship that says Liberty City. They want it next."),
    ("real", "Real Liberty City is New York. Its tallest tower cost three point nine billion."),
    ("math", "At eighty dollars a copy, that's forty nine million copies of GTA 6."),
    ("end", "An estimated fifty seven million sold. Enough for one tower. Not a city."),
]
SHOTS = {"hook": [("@b", 0)], "real": [("@k", 0)], "math": [("@b", 0)], "end": [("@r", 0)]}
CARDS = {
    "hook": [dict(type='stamp', l1='SHIP FOUND IN GTA 6', l2='LIBERTY CITY', y=460, col='a', ang=-5), dict(type='text', s='FANS: DLC NEXT? (RUMOUR)', y=720, size=66, delay=0.5)],
    "real": [dict(type='text', s='$3.9 BILLION', y=430, size=170, col='y'), dict(type='text', s='ONE WORLD TRADE CENTER (2012 EST.)', y=590, size=60, delay=0.3)],
    "math": [dict(type='formula', ql='ONE TOWER', q='$3.9B', rl='÷ GTA 6 PRICE', r='$79.99', cl='= COPIES', c='48.8M', y=380, step=0.55)],
    "end": [dict(type='bars', vmax=57000000, y=360, gap=0.6, items=[('COPIES NEEDED', 48800000, 'r', '48.8M'), ('SOLD (EST.)', 57000000, 'g', '~57M')]), dict(type='text', s='1 TOWER. NOT A CITY.', y=740, size=90, col='y', delay=1.2)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "math"
