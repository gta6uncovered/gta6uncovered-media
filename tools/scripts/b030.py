NAME = '030 GTA 6 stop picking up guns'
SOURCE = 'Insider Gaming, GTA 6 weapons explained (Nov 2026)'
PROG = 1
TAG = 'WARNING'
CAP_Y = 1420
# Hooks: 1 "Stop picking up guns in GTA 6. You can lose them for good." 2 "The GTA 6 weapon rule nobody explains" 3 "Lost your guns? Here's why" 4 "Bought vs picked up: one comes back" 5 "Your trunk is your armory" -> kept 1
LINES = [
    ("hook", "Stop picking up guns in GTA 6. You can lose them for good."),
    ("why", "Picked up guns can't be owned or modified. Drop one, it's gone."),
    ("fix", "Buy it at Ammu-Nation instead. Owned guns come back from your car trunk or a weapon locker."),
    ("ask", "How many guns have you lost already? Tell me."),
]
SHOTS = {"hook": [("t3", 51.0, 1.9), ("t1", 25.0, 1.9)], "why": [("t1", 27.0, 1.9), ("t3", 60.0, 1.9)], "fix": [("t1", 27.0, 1.9), ("t2", 126.0, 0.9), ("t3", 48.0, 1.9)],
         "ask": [("t3", 60.0, 1.9)]}
CARDS = {
    "hook": [dict(type='stamp', l1='STOP PICKING UP', l2='GUNS', y=470, col='r')],
    "why": [dict(type='chips', items=['NOT OWNED', 'NO MODS', 'DROP = GONE'], y=440, step=0.5, bg='r')],
    "fix": [dict(type='bars', vmax=10, y=380, gap=1.2, items=[('PICKED UP', 1, 'r', 'TEMPORARY'), ('BOUGHT', 10, 'g', 'TRUNK + LOCKER')])],
    "ask": [dict(type='text', s='GUNS LOST:', y=430, size=130, col='y'), dict(type='text', s='?', y=590, size=180, delay=0.5)],
}
IMPACTS = [("hook", 0.3), ("fix", 0.1)]
TICKS = []
DROP = "fix"
