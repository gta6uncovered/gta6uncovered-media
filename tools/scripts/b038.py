NAME = '038 GTA 6 57 million copies equals 2150 mansions'
SOURCE = 'Alinea Analytics est. via TweakTown (Dec 2026) · RLB Q4 2025 · our math'
PROG = 1; SPEED = 1.18
TAG = 'GTA MONEY IN CONCRETE'
# Hooks: 1 "GTA 6 has sold an estimated fifty seven million copies." 2 "GTA 6 money = 2,150 mansions" 3 "What $4.5 BILLION builds in Vice City" 4 "57 million players, 2,000 mansions" 5 "Rockstar could build Vice Beach for real" -> kept 1 (huge number in 1 s, like 005)
LINES = [
    ("hook", "GTA 6 has sold an estimated fifty seven million copies."),
    ("math", "At eighty bucks each, that's about four and a half billion dollars, before platform cuts."),
    ("convert", "Enough to build two thousand Vice Beach mansions."),
    ("ask", "Fifty seven million players. Two thousand mansions. Who gets one?"),
]
SHOTS = {"hook": [("t1", 31.0, 1.9), ("t3", 9.0, 1.9)], "math": [("t1", 37.0, 2.5)], "convert": [("t2", 8.6, 1.9), ("t3", 4.6, 1.4)],
         "ask": [("t1", 22.0, 0.9), ("t2", 140.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='57,000,000', y=430, size=190, col='y', pop=False), dict(type='text', s='COPIES SOLD (ESTIMATE)', y=600, size=80, delay=0.4)],
    "math": [dict(type='formula', ql='COPIES (EST.)', q='57M', rl='x STANDARD', r='$79.99', cl='= GROSS (OUR MATH)', c='$4.56B', y=360, step=0.6)],
    "convert": [dict(type='counter', to=2150, y=430, size=230, dur=1.3), dict(type='text', s='MANSIONS AT $2.12M (EST.)', y=600, size=76, delay=0.8)],
    "ask": [dict(type='text', s='WHO GETS ONE?', y=450, size=140, col='y')],
}
IMPACTS = [("convert", 1.3)]
TICKS = [("convert", 0.0, 1.3)]
DROP = "convert"
