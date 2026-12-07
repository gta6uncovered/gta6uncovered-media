NAME = '045 GTA 6 dying wipes your pocket cash'
SOURCE = 'The Games Wiki: GTA 6 death and respawning (Dec 2026) · Vandal (Nov 2026)'
PROG = 2; SPEED = 1.18
TAG = 'WARNING'
CAP_Y = 1420
# Hooks: 1 "Die once in GTA 6 and every dollar in your pocket is gone." 2 "Stop carrying cash in GTA 6" 3 "The GTA 6 death tax nobody explains" 4 "Wasted = broke?" 5 "Where your heist money really goes" -> kept 1 (warning + affects YOU, like 030 guns = best GTA YT Short)
LINES = [
    ("hook", "Die once in GTA 6, and every dollar in your pocket is gone."),
    ("why", "Wasted or busted, same rule. Pocket cash drops to zero."),
    ("fix", "Money in the bank only loses a small BuckMe fee. Safehouse cash is safe too."),
    ("end", "So bank it before every heist. How much have you lost?"),
]
SHOTS = {"hook": [("t3", 51.0, 1.9), ("@r", 0)], "why": [("@r", 0)], "fix": [("@g", 0)], "end": [("t1", 33.0, 0.9), ("@g", 0)]}
CARDS = {
    "hook": [dict(type='stamp', l1='DIE ONCE =', l2='POCKET CASH GONE', y=470, col='r')],
    "why": [dict(type='chips', items=['WASTED', 'BUSTED', '= $0 IN POCKET'], y=440, step=0.45, bg='r')],
    "fix": [dict(type='bars', vmax=10, y=380, gap=0.6, items=[('POCKET', 0.6, 'r', '$0 LEFT'), ('BANK', 9.6, 'g', 'SMALL FEE ONLY'), ('SAFEHOUSE', 10, 'g', 'KEPT')])],
    "end": [dict(type='text', s='BANK IT', y=450, size=200, col='g'), dict(type='text', s='BEFORE EVERY HEIST', y=620, size=80, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("why", 0.9)]
TICKS = []
DROP = "fix"
