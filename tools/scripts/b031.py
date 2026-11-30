NAME = '031 Real Cost one Vice City parking space'
SOURCE = 'RLB Quarterly Cost Report Q4 2025, Miami parking'
PROG = 2
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "One underground parking space in Vice City: up to 100 thousand dollars to build." 2 "Your parking spot costs more than your car" 3 "The most expensive thing in Vice City is empty" 4 "$100K for nothing" 5 "Why Miami garages cost so much" -> kept 1
LINES = [
    ("hook", "One underground parking space in Vice City: up to a hundred thousand to build."),
    ("rate", "Miami basement parking: one seventy to two eighty five a foot."),
    ("qty", "Three fifty square feet per space, ramps included. My assumption."),
    ("cost", "Sixty to a hundred grand. Above ground: forty four to sixty eight."),
    ("ask", "Pricier than your car? Comment COST."),
]
SHOTS = {"hook": [("t1", 25.0, 1.9), ("t3", 45.0, 1.9)], "rate": [("t1", 31.0, 1.9), ("t2", 140.0, 1.9)], "qty": [("t3", 18.0, 1.9)],
         "cost": [("t1", 27.0, 1.9), ("t3", 69.0, 0.9)], "ask": [("t3", 45.0, 1.9), ("t1", 25.0, 1.9)]}
CARDS = {
    "hook": [dict(type='counter', to=99750, pre='$', y=440, size=190, dur=1.6), dict(type='text', s='ONE PARKING SPACE', y=600, size=90, col='y', delay=1.0)],
    "rate": [dict(type='bars', vmax=285, y=400, gap=1.0, items=[('ABOVE GROUND', 195, 'y', '$125-195/SF'), ('BASEMENT', 285, 'r', '$170-285/SF')])],
    "qty": [dict(type='text', s='350 SF', y=430, size=190, col='y'), dict(type='text', s='PER SPACE (ASSUMED)', y=600, size=80, delay=0.6)],
    "cost": [dict(type='formula', ql='BASEMENT', q='$60-100K', rl='ABOVE GROUND', r='$44-68K', cl='PER SPACE', c='UP TO $100K', y=360, step=0.7)],
    "ask": [dict(type='text', s='SPOT > CAR?', y=430, size=150, col='y'), dict(type='text', s='COMMENT "COST"', y=590, size=110, delay=0.6)],
}
IMPACTS = [("hook", 1.6), ("cost", 0.1)]
TICKS = [("hook", 0.0, 1.6)]
DROP = "cost"
