NAME = '043 Real Cost Vice City apartment build vs buy'
SOURCE = 'RLB Q4 2025 Miami multifamily · Elliman Report Q4 2025 Miami Beach condo'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "A thousand foot Vice City apartment costs under three hundred grand to build." 2 "Build $285K, sell $1M" 3 "Who keeps the $700K?" 4 "Guess what this apartment sells for" 5 "Your rent pays for THIS" -> kept 1
LINES = [
    ("hook", "A thousand foot Vice City apartment costs under three hundred grand to build."),
    ("rate", "Miami apartment blocks: one eighty five to two eighty five a foot."),
    ("sell", "But Miami Beach condos sell for over a thousand a foot. On average."),
    ("ask", "Build: three hundred grand. Buy: a million. Who keeps the gap?"),
]
SHOTS = {"hook": [("t1", 37.0, 2.5)], "rate": [("t1", 31.0, 1.9), ("t2", 126.0, 0.9)], "sell": [("t1", 22.0, 0.9), ("t1", 33.0, 0.9)],
         "ask": [("t3", 9.0, 1.9), ("t2", 153.0, 2.5)]}
CARDS = {
    "hook": [dict(type='text', s='$285,000', y=430, size=210, col='y', pop=False), dict(type='text', s='1,000 SF APARTMENT (EST.)', y=600, size=80, delay=0.4)],
    "rate": [dict(type='formula', ql='APARTMENT', q='1,000 SF', rl='x RATE', r='$185-285', cl='= BUILD (EST.)', c='$185-285K', y=360, step=0.5)],
    "sell": [dict(type='text', s='$1,027/SF', y=430, size=210, col='g'), dict(type='text', s='AVERAGE SALE PRICE', y=600, size=84, delay=0.4)],
    "ask": [dict(type='bars', vmax=1030, y=380, gap=0.7, items=[('BUILD', 285, 'g', '$285K'), ('BUY', 1027, 'r', '$1.03M')])],
}
IMPACTS = [("sell", 0.3)]
TICKS = []
DROP = "sell"
