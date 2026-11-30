NAME = '025 GTA 6 hidden first person view'
SOURCE = 'VGC, GTA 6 first-person explained (18 Nov 2026)'
PROG = 0
TAG = 'HIDDEN TRICK'
# Hooks: 1 "GTA 6 has NO first person mode. But there's a hidden one." 2 "Two buttons unlock first person" 3 "Rockstar removed first person... almost" 4 "GTA 5 waited a YEAR for first person" 5 "You've been playing GTA 6 wrong" -> kept 1
LINES = [
    ("hook", "GTA 6 has no first person mode. But there's a hidden one."),
    ("how", "Hold L2 to focus. Then click both sticks."),
    ("catch", "Full first person camera. Until you move."),
    ("gta5", "GTA 5 only got first person a year later, on the re-release."),
    ("ask", "Would you play GTA 6 in first person? Yes or no."),
]
SHOTS = {"hook": [("t3", 45.0, 1.9), ("t1", 25.0, 1.9)], "how": [("t3", 51.0, 1.9)], "catch": [("t1", 27.0, 1.9), ("t2", 126.0, 0.9)],
         "gta5": [("t3", 18.0, 1.9)], "ask": [("t3", 48.0, 1.9), ("t1", 33.0, 0.9)]}
CARDS = {
    "hook": [dict(type='strike', s='FIRST PERSON MODE', y=430, size=100, at=0.7), dict(type='text', s='...OR IS THERE?', y=580, size=110, col='y', delay=1.4)],
    "how": [dict(type='chips', items=['HOLD L2', '+', 'CLICK L3 + R3'], y=450, step=0.5, size=60)],
    "catch": [dict(type='text', s='FULL CAMERA', y=420, size=120, col='g'), dict(type='text', s='UNTIL YOU MOVE', y=570, size=100, col='r', delay=0.9)],
    "gta5": [dict(type='bars', vmax=12, y=400, gap=0.9, items=[('GTA 5 (2013)', 12, 'r', '+1 YEAR'), ('GTA 6 (2026)', 1, 'g', 'DAY 1, HIDDEN')])],
    "ask": [dict(type='text', s='FIRST PERSON?', y=430, size=120, col='y'), dict(type='text', s='YES  /  NO', y=580, size=130, delay=0.6)],
}
IMPACTS = [("hook", 0.7), ("how", 0.2)]
TICKS = []
DROP = "how"
