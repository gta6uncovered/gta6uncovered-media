NAME = '024 7 million players 50 hours'
SOURCE = 'Alinea Analytics est. (R. Elliott, 27 Nov 2026) via Make Tech Easier'
PROG = 1
TAG = 'OUR MATH'
CAP_Y = 1400
# Hooks: 1 "7 MILLION players already have 50 hours in GTA 6. In eight days." 2 "350 million hours played" 3 "Are you one of the 7 million?" 4 "40,000 years of GTA 6" 5 "250K players hit 100 hours" -> kept 1
LINES = [
    ("hook", "Seven million players already have fifty hours in GTA 6. In about eight days."),
    ("math", "Our math: that's three hundred fifty million hours. Forty thousand years."),
    ("twist", "And two hundred fifty thousand passed one hundred hours. Twelve a day."),
    ("ask", "Are you one of the seven million? Tell me your hours."),
]
SHOTS = {"hook": [("t3", 57.0, 1.9), ("t1", 25.0, 1.9)], "math": [("t1", 27.0, 1.9), ("t3", 45.0, 1.9)], "twist": [("t3", 48.0, 1.9), ("t2", 140.0, 1.9)],
         "ask": [("t3", 39.0, 1.9), ("t1", 33.0, 0.9)]}
CARDS = {
    "hook": [dict(type='counter', to=7, suf='M', fmt='int', y=430, size=260, dur=1.0), dict(type='text', s='PLAYERS · 50+ HOURS', y=610, size=80, col='y', delay=0.8)],
    "math": [dict(type='formula', ql='PLAYERS', q='7,000,000', rl='x HOURS', r='50', cl='= TOTAL', c='40,000 YRS', y=360, step=0.7)],
    "twist": [dict(type='stamp', l1='250,000 PLAYERS', l2='100+ HOURS', y=470, col='r')],
    "ask": [dict(type='chips', items=['UNDER 10 H', '10-50 H', '50+ H', '100+ H'], y=440, step=0.4)],
}
IMPACTS = [("hook", 1.0), ("twist", 0.1)]
TICKS = [("hook", 0.0, 1.0)]
DROP = "twist"
