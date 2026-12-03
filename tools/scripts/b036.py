NAME = '036 Robbery calls fell 50 percent after GTA 6'
SOURCE = 'Greensboro Police Dept (X, 1 Dec 2026) via MobiDevices'
PROG = 1; SPEED = 1.18
TAG = 'PICK A SIDE'
# Hooks: 1 "One US city says robbery calls fell fifty percent after GTA 6." 2 "GTA 6 is stopping real crime?" 3 "Police noticed something after GTA 6 launched" 4 "-50%" 5 "Criminals are busy playing GTA 6" -> kept 1
LINES = [
    ("hook", "One US city says robbery calls fell fifty percent after GTA 6."),
    ("data", "Greensboro police: car theft calls down a third. Vandalism, a quarter."),
    ("twist", "But police say they can't prove it's the game."),
    ("ask", "Coincidence, or did GTA 6 keep people home? Pick a side."),
]
SHOTS = {"hook": [("t1", 25.0, 1.9), ("t3", 69.0, 0.9)], "data": [("t2", 34.6, 2.3), ("t1", 27.0, 1.9)], "twist": [("t1", 31.0, 1.9)],
         "ask": [("t3", 45.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='-50%', y=430, size=260, col='r', pop=False), dict(type='text', s='ROBBERY + FIGHT CALLS', y=610, size=84, delay=0.4)],
    "data": [dict(type='bars', vmax=50, y=330, gap=0.4, items=[('ROBBERY/FIGHTS', 50, 'r', '-50%'), ('CAR THEFT', 33, 'a', '-33%'), ('VANDALISM', 25, 'y', '-25%'), ('BREAK-INS', 6, 'g', '-6%')])],
    "twist": [dict(type='stamp', l1='POLICE SAY', l2="CAN'T PROVE THE LINK", y=460)],
    "ask": [dict(type='text', s='COINCIDENCE', y=420, size=140, col='y'), dict(type='text', s='OR GTA 6?', y=590, size=140, delay=0.6)],
}
IMPACTS = [("hook", 0.4), ("twist", 0.2)]
TICKS = []
DROP = "data"
CAP_Y = 1470
