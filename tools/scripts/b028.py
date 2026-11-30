NAME = '028 Real Cost Vice City hospital bed'
SOURCE = 'RLB Quarterly Cost Report Q4 2025, Miami hospital'
PROG = 2
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "Get wasted in Vice City and you wake up in a 1.7 million dollar bed." 2 "The real cost of dying in GTA 6" 3 "Hospitals cost 3x a house" 4 "Every respawn = $1.7M" 5 "Vice City hospital priced" -> kept 1
LINES = [
    ("hook", "Get wasted in Vice City, you wake up in a one point seven million dollar bed."),
    ("rate", "Miami hospitals: four ninety five to seven hundred a square foot."),
    ("qty", "Twenty five hundred square feet per bed, theatres included. My assumption."),
    ("cost", "One point two to one point seven million, per bed."),
    ("ask", "And GTA charges you how much? Comment COST."),
]
SHOTS = {"hook": [("t3", 51.0, 1.9), ("t1", 27.0, 1.9)], "rate": [("t1", 31.0, 1.9), ("t2", 126.0, 0.9)], "qty": [("t1", 37.0, 2.5), ("t3", 69.0, 0.9)],
         "cost": [("t2", 126.0, 0.9), ("t1", 36.0, 0.9)], "ask": [("t3", 51.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='WASTED', y=420, size=200, col='r'), dict(type='counter', to=1.75, pre='$', suf='M BED', fmt='d2', y=600, size=120, dur=1.2)],
    "rate": [dict(type='bars', vmax=700, y=400, gap=1.0, items=[('LOW', 495, 'y', '$495/SF'), ('HIGH', 700, 'r', '$700/SF')])],
    "qty": [dict(type='formula', ql='PER BED (ASSUMED)', q='2,500 SF', rl='x RATE', r='$495-700', cl='= PER BED', c='$1.24-1.75M', y=360, step=0.8)],
    "cost": [dict(type='stamp', l1='ONE HOSPITAL BED', l2='$1.2M - $1.75M', y=470, col='r')],
    "ask": [dict(type='text', s='GTA BILL: $?', y=430, size=140, col='y'), dict(type='text', s='COMMENT "COST"', y=580, size=110, delay=0.6)],
}
IMPACTS = [("hook", 0.3), ("cost", 0.1)]
TICKS = [("hook", 0.9, 1.2)]
DROP = "cost"
