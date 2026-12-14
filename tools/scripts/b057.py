NAME = '057 GTA 6 2 million savings goal 10 percent back'
SOURCE = 'Player.One (8 Dec 2026, citing PowerPyx + MetaForge) · Insider Gaming (8 Dec 2026)'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6 asks you to lock away two million dollars." 2 "The worst deal in GTA 6's bank app" 3 "$2M in, $200K back" 4 "Stop saving at $100K in GTA 6" 5 "Is Family Savings worth it?" -> kept 1 (big in-game number frame 1, rule 12a), ratio ending (rule 11)
LINES = [
    ("hook", "GTA 6 asks you to lock away two million dollars in Family Savings."),
    ("real", "Reach it, and BuckMe pays you back two hundred thousand. Ten percent."),
    ("math", "The other one point eight million stays locked. That's forty five Atlantic Court garages."),
    ("end", "Two million in, two hundred grand back. Smart, or a waste?"),
]
SHOTS = {"hook": [("@k", 0)], "real": [("@b", 0)], "math": [("@r", 0)], "end": [("@b", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$2,000,000', y=430, size=200, col='y', pop=False), dict(type='text', s='SAVINGS GOAL (IN GAME)', y=600, size=74)],
    "real": [dict(type='bars', vmax=2000000, y=400, gap=0.8, items=[('YOU LOCK', 2000000, 'r', '$2,000,000'), ('YOU GET BACK', 200000, 'g', '$200,000')])],
    "math": [dict(type='text', s='$1,800,000', y=430, size=190, col='r'), dict(type='text', s='= 45 ATLANTIC COURT GARAGES', y=600, size=66, delay=0.5)],
    "end": [dict(type='text', s='10%', y=470, size=280, col='y'), dict(type='text', s='BACK. SMART OR A WASTE?', y=660, size=74, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
