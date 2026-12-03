NAME = '042 Rockstar reported sideways plan for GTA 6'
SOURCE = 'Jason Schreier (Bloomberg) via Forbes, 2 Dec 2026 · Alinea est. · our math'
PROG = 1; SPEED = 1.18
TAG = 'AFFECTS YOU'
# Hooks: 1 "No eight year wait for the next GTA? Rockstar's reported plan: go sideways." 2 "GTA 6 might get a Vice City-style sequel" 3 "Rockstar isn't starting GTA 7" 4 "$2.3 BILLION expansion?" 5 "DLC is back?" -> kept 1 (affects you + one-word twist)
LINES = [
    ("hook", "Rockstar reportedly won't start another eight year game. The plan? Go sideways."),
    ("proof", "GTA 3's tech gave us Vice City in under a year."),
    ("math", "A forty dollar expansion times fifty seven million players? Two point three billion."),
    ("ask", "Story DLC or GTA 6 Online first? Pick one."),
]
SHOTS = {"hook": [("t1", 31.0, 1.9), ("t3", 69.0, 0.9)], "proof": [("t1", 33.0, 0.9), ("t2", 126.0, 0.9)], "math": [("t1", 37.0, 2.5)],
         "ask": [("t3", 48.0, 1.9)]}
CARDS = {
    "hook": [dict(type='strike', s='8-YEAR WAIT', y=430, size=170, at=0.7), dict(type='text', s='GO SIDEWAYS', y=600, size=120, col='y', delay=1.0)],
    "proof": [dict(type='chips', items=['GTA 3 (2001)', '+ <1 YEAR', '= VICE CITY'], y=450, size=60, step=0.4)],
    "math": [dict(type='formula', ql='IF $40 DLC', q='$40', rl='x PLAYERS (EST.)', r='57M', cl='= (OUR MATH)', c='$2.3B', y=360, step=0.6)],
    "ask": [dict(type='text', s='STORY DLC', y=420, size=150, col='y'), dict(type='text', s='OR ONLINE?', y=590, size=140, delay=0.6)],
}
IMPACTS = [("hook", 1.0), ("math", 1.3)]
TICKS = []
DROP = "math"
