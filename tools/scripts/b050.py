NAME = '050 GTA 6 free hotel room vs real Miami Beach'
SOURCE = 'GameLeap (Nov 2026) · GMCVB Aug 2026 (Miami Beach YTD) · RLB Q4 2025 Miami'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "In GTA 6 your Ocean Beach hotel room is free. A real one averages $340 a night." 2 "Guess what a night on real Ocean Beach costs" 3 "How long a real Miami hotel takes to pay for one room" 4 "Free in Leonida, $340 in Miami" 5 "Why Miami hotels charge $340" -> kept 1 (in-game price $0 + real price on frame 1)
LINES = [
    ("hook", "In GTA 6, your Ocean Beach hotel room is free. A real one averages three forty a night."),
    ("build", "Building that room? Up to six hundred twenty grand. Our estimate."),
    ("math", "Seventy one percent full, it earns about eighty nine grand a year."),
    ("end", "So five to seven years, just to pay back the build."),
]
SHOTS = {"hook": [("t2", 153.0, 1.9), ("@b", 0)], "build": [("@b", 0)], "math": [("@g", 0)], "end": [("t2", 126.0, 0.9), ("@k", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$0', y=390, size=200, col='g', pop=False), dict(type='text', s='GTA 6 HOTEL ROOM (IN GAME)', y=530, size=64, pop=False),
             dict(type='text', s='$340 / NIGHT', y=700, size=130, col='y', delay=1.6), dict(type='text', s='REAL MIAMI BEACH (AVG)', y=820, size=56, delay=1.8)],
    "build": [dict(type='formula', ql='ROOM (ASSUMED)', q='1,000 SF', rl='x RLB 5-STAR', r='$460-620', cl='= BUILD (EST.)', c='$460-620K', y=360, step=0.6)],
    "math": [dict(type='formula', ql='PER NIGHT', q='$340', rl='x 365 x 71.4% FULL', r='261', cl='= PER YEAR', c='~$89K', y=360, step=0.6)],
    "end": [dict(type='text', s='5-7 YEARS', y=450, size=200, col='y'), dict(type='text', s='TO PAY BACK ONE ROOM', y=620, size=76, delay=0.3)],
}
IMPACTS = [("hook", 1.6), ("end", 0.15)]
TICKS = [("math", 0.2, 1.4)]
DROP = "end"
