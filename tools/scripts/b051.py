NAME = '051 GTA 6 free car registration tip'
SOURCE = 'The Tab: GTA 6 registration costs (25 Nov 2026)'
PROG = 0; SPEED = 1.18
TAG = 'TIP'
CAP_Y = 1420
# Hooks: 1 "Don't waste your free car registration in GTA 6." 2 "The $100,000 mistake in GTA 6" 3 "Stolen car vanished? Here's why" 4 "Register THIS car first" 5 "GTA 6's free $100K" -> kept 1+2 merged (warning + $ figure)
LINES = [
    ("hook", "Don't waste your free car registration in GTA 6. It's worth up to a hundred grand."),
    ("why", "Unregistered cars can vanish. It unlocks in chapter two."),
    ("math", "The first one is free. Then a Manchez costs eight hundred. A Thrax, a hundred thousand."),
    ("end", "Register your priciest car first. A hundred grand saved."),
]
SHOTS = {"hook": [("t3", 48.0, 1.9), ("@g", 0)], "why": [("@r", 0)], "math": [("@b", 0)], "end": [("t2", 140.0, 0.9), ("@g", 0)]}
CARDS = {
    "hook": [dict(type='stamp', l1='FREE REGISTRATION', l2="DON'T WASTE IT", y=470, col='g')],
    "why": [dict(type='chips', items=['UNREGISTERED = CAN VANISH', 'UNLOCKS: CHAPTER 2'], y=440, step=0.5, bg='r')],
    "math": [dict(type='bars', vmax=100000, y=400, gap=0.9, items=[('MANCHEZ', 800, 'g', '$800'), ('THRAX', 100000, 'r', '$100,000')])],
    "end": [dict(type='text', s='$100,000', y=450, size=200, col='g'), dict(type='text', s='SAVED (OUR MATH)', y=620, size=80, delay=0.3)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "math"
