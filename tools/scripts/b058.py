NAME = '058 GTA 6 best vault 205K vs real pay'
SOURCE = 'Conquest Capped (11 Dec 2026) · FandomWire (21 Nov 2026) · TweakTown (30 Nov 2026) · BLS Q3 2026'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6's best bank vault pays up to two hundred five thousand dollars." 2 "$205K in 30 seconds" 3 "Which GTA 6 bank pays most?" 4 "Real workers need 3 years for one GTA 6 vault" 5 "Lombank vs Fleeca" -> kept 1 (big in-game price frame 1) + 4 as the payoff ratio
LINES = [
    ("hook", "GTA 6's best bank vault pays up to two hundred five thousand dollars."),
    ("real", "You get about thirty seconds before the cops arrive."),
    ("math", "A real US full time worker earns about twelve hundred a week. That's the median."),
    ("end", "So one vault is three point two years of real pay. In thirty seconds."),
]
SHOTS = {"hook": [("@k", 0)], "real": [("@r", 0)], "math": [("@b", 0)], "end": [("@g", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$205,000', y=430, size=220, col='g', pop=False), dict(type='text', s='ONE LOMBANK VAULT (IN GAME)', y=600, size=70)],
    "real": [dict(type='text', s='~30 SEC', y=450, size=230, col='r'), dict(type='text', s='BEFORE THE COPS ARRIVE', y=630, size=74, delay=0.3)],
    "math": [dict(type='text', s='$1,232 / WEEK', y=430, size=150, col='y'), dict(type='text', s='REAL US MEDIAN, FULL TIME (BLS)', y=580, size=62, delay=0.3)],
    "end": [dict(type='text', s='3.2 YEARS', y=460, size=210, col='y'), dict(type='text', s='OF REAL PAY = 30 SECONDS', y=640, size=74, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
