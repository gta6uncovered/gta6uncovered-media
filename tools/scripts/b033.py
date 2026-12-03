NAME = '033 Take-Two just hinted GTA 6 PC'
SOURCE = 'GamesRadar (2 Dec 2026), Take-Two DMCA notices · our math'
PROG = 1; SPEED = 1.18
TAG = 'PC PLAYERS'
# Hooks: 1 "Take-Two just wiped 7,800 GTA 6 PC port pages." 2 "GTA 6 PC is coming - Take-Two said it by accident" 3 "PC players: here's your date" 4 "7,855 pages gone in one day" 5 "Don't download that GTA 6 PC port" -> kept 1 (number + twist)
LINES = [
    ("hook", "Take-Two just wiped seven thousand eight hundred GTA 6 PC port pages."),
    ("twist", "But its notices mention a commercial release. On PC."),
    ("math", "GTA 5 took nineteen months to reach PC. Same gap? June twenty twenty eight."),
    ("ask", "Would you wait, or buy a console?"),
]
SHOTS = {"hook": [("t1", 31.0, 1.9), ("t3", 69.0, 0.9)], "twist": [("t2", 34.6, 2.3)], "math": [("t1", 37.0, 2.5), ("t3", 9.0, 1.9)],
         "ask": [("t3", 48.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='7,855', y=430, size=230, col='r', pop=False), dict(type='text', s='PC PORT PAGES TAKEN DOWN', y=600, size=76, delay=0.5)],
    "twist": [dict(type='stamp', l1='TAKE-TWO NOTICE SAYS', l2='"COMMERCIAL RELEASE"', y=460, col='a')],
    "math": [dict(type='formula', ql='GTA 6 CONSOLES', q='NOV 2026', rl='+ GTA 5 PC GAP', r='19 MONTHS', cl='= PC? (OUR MATH)', c='JUN 2028', y=360, step=0.7)],
    "ask": [dict(type='text', s='WAIT?', y=420, size=170, col='y'), dict(type='text', s='OR BUY A CONSOLE?', y=590, size=100, delay=0.6)],
}
IMPACTS = [("hook", 0.5), ("twist", 0.2)]
TICKS = []
DROP = "math"
