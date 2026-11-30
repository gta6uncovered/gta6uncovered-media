NAME = '023 Real Cost GTA 6 week one builds Vice City'
SOURCE = 'Alinea Analytics est. (27 Nov 2026) / FDOT U09 / RLB Q4 2025'
PROG = 2
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "GTA 6 made 4.7 billion in one week. That builds 182 miles of real Vice City road." 2 "Rockstar could build Vice City for real" 3 "What GTA 6's first week buys in concrete" 4 "4.7 billion = 41 skyscrapers" 5 "Your $70 helped build..." -> kept 1 (number + payoff)
LINES = [
    ("hook", "GTA 6 made an estimated four point seven billion in one week."),
    ("road", "A mile of Miami highway: twenty five point eight million."),
    ("math", "That's a hundred and eighty two miles of road."),
    ("more", "Or forty one skyscrapers. Or two stadiums."),
    ("ask", "Rockstar could build Vice City for real. Comment COST."),
]
SHOTS = {"hook": [("t1", 31.0, 1.9), ("t2", 34.6, 2.3)], "road": [("t2", 34.6, 2.3), ("t1", 25.0, 1.9)], "math": [("t1", 36.0, 0.9), ("t2", 140.0, 1.9)],
         "more": [("t3", 9.0, 1.9), ("t1", 33.0, 0.9)], "ask": [("t2", 153.0, 2.5), ("t1", 37.0, 2.5)]}
CARDS = {
    "hook": [dict(type='counter', to=4.7, pre='$', suf='B', fmt='d1', y=440, size=230, dur=1.4), dict(type='text', s='IN 7 DAYS', y=610, size=100, col='y', delay=0.9)],
    "road": [dict(type='text', s='1 MILE OF HIGHWAY', y=420, size=90), dict(type='text', s='$25.79M', y=560, size=150, col='y', delay=0.6)],
    "math": [dict(type='formula', ql='WEEK ONE', q='$4.7B', rl='/ PER MILE', r='$25.79M', cl='= HIGHWAY', c='182 MILES', y=360, step=0.7)],
    "more": [dict(type='bars', vmax=182, y=380, gap=0.9, items=[('SKYSCRAPERS', 41, 'y', '41 x $114M'), ('NFL STADIUMS', 2, 'a', '2 x $2.1B'), ('MILES OF ROAD', 182, 'g', '182')])],
    "ask": [dict(type='text', s='BUILD IT FOR REAL?', y=430, size=100, col='y'), dict(type='text', s='COMMENT "COST"', y=570, size=110, delay=0.7)],
}
IMPACTS = [("hook", 1.4), ("math", 1.4)]
TICKS = [("hook", 0.0, 1.4)]
DROP = "math"
