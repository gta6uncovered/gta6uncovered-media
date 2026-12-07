NAME = '048 All 8 GTA 6 garages vs one Miami Beach room'
SOURCE = 'GameLeap GTA 6 garages (27 Nov 2026) · Elliman Report Q4 2025 (Miami Beach condo $/sf)'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "All eight garages in GTA 6 cost a hundred sixty grand." 2 "$160K in Vice Beach buys you THIS much" 3 "GTA 6's whole garage empire vs one real room" 4 "Guess how big $160K is in real Miami Beach" 5 "Eight garages... or one bedroom" -> kept 1 (in-game price frame 1), end on 5 + our floor plan
LINES = [
    ("hook", "All eight garages in GTA 6 cost a hundred sixty grand. Total."),
    ("rate", "Real Miami Beach condos sell for about a thousand twenty seven a foot."),
    ("math", "So a hundred sixty grand buys one hundred fifty six square feet."),
    ("end", "Eight garages in Leonida. One small bedroom in Miami Beach."),
]
SHOTS = {"hook": [("t3", 18.0, 1.9), ("@b", 0)], "rate": [("t2", 126.0, 0.9), ("@b", 0)], "math": [("@k", 0)], "end": [("@b", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$160,000', y=430, size=220, col='y', pop=False), dict(type='text', s='ALL 8 GARAGES (IN GAME)', y=600, size=76)],
    "rate": [dict(type='text', s='$1,027 / SF', y=450, size=150, col='y'), dict(type='text', s='MIAMI BEACH CONDO (AVG SALE)', y=600, size=56, delay=0.3)],
    "math": [dict(type='formula', ql='BUDGET', q='$160,000', rl='/ PRICE PER SF', r='$1,027', cl='= REAL SPACE', c='156 SF', y=360, step=0.6)],
    "end": [dict(type='plan', wft=12, hft=13, px=52, y=380, label='156 SF')],
}
IMPACTS = [("hook", 0.3), ("math", 1.3)]
TICKS = []
DROP = "math"
