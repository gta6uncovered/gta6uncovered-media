NAME = '044 GTA 6 100K car registration vs real Florida'
SOURCE = 'The Tab (25 Nov 2026) · FLHSMV fee schedule (base state fees)'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6 charges a hundred grand to register one car." 2 "Guess what Florida charges for the same thing" 3 "Rockstar's DMV is the most expensive in America" 4 "$100K for a license plate?" 5 "Your GTA 6 registration vs real Florida" -> kept 1 (in-game price tag, number in 1 s; rule 12)
LINES = [
    ("hook", "GTA 6 charges a hundred grand to register one car. The Truffade Thrax."),
    ("real", "Real Florida? A two twenty five first time fee, plus title, plate and tax."),
    ("math", "Three hundred sixty three dollars. Total."),
    ("end", "Rockstar's DMV costs two hundred seventy six times more."),
]
SHOTS = {"hook": [("t1", 25.0, 1.9), ("@b", 0)], "real": [("@b", 0)], "math": [("@k", 0)], "end": [("@b", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$100,000', y=430, size=220, col='y', pop=False), dict(type='text', s='TO REGISTER ONE CAR (IN GAME)', y=600, size=70)],
    "real": [dict(type='receipt', title='REAL FLORIDA (FLHSMV)', y=380, step=0.45, rows=[('Initial reg. fee', '$225.00'), ('Title (new)', '$77.25'), ('New plate', '$28.00'), ('Yearly tax 3,500 lb+', '$32.50')], total='$362.75')],
    "math": [dict(type='bars', vmax=100000, y=430, gap=0.5, items=[('GTA 6', 100000, 'r', '$100,000'), ('FLORIDA', 363, 'g', '$363')])],
    "end": [dict(type='text', s='276x', y=470, size=260, col='y'), dict(type='text', s='MORE THAN REAL FLORIDA', y=650, size=70, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
