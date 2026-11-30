NAME = '029 Real Cost Part 2 Vice Beach mansion sale'
SOURCE = 'Elliman Report Q4 2025 (Miami Beach SF $/sf) / RLB Q4 2025'
PROG = 0
TAG = 'REAL COST · PART 2'
# Hooks: 1 "That 2.1 million dollar mansion sells for 6.8 million." 2 "Where does 4.6 million go?" 3 "The house is the cheap part" 4 "Miami Beach: you pay for the address" 5 "Build 2.1, sell 6.8" -> kept 1
LINES = [
    ("hook", "That two million dollar mansion? It sells for six point eight."),
    ("sale", "Miami Beach homes average sixteen ninety three a square foot."),
    ("fees", "Build plus twenty percent fees, my assumption: two point five."),
    ("gap", "So four point three million is the land, the address and the profit."),
    ("ask", "The house is the cheap part. Build or buy? Comment COST."),
]
SHOTS = {"hook": [("t3", 66.0, 1.9), ("t1", 22.0, 0.9)], "sale": [("t1", 33.0, 0.9), ("t2", 126.0, 0.9)], "fees": [("t1", 37.0, 2.5)],
         "gap": [("t3", 9.0, 1.9), ("t2", 153.0, 2.5)], "ask": [("t3", 66.0, 1.9), ("t1", 22.0, 0.9)]}
CARDS = {
    "hook": [dict(type='counter', to=6.77, pre='$', suf='M', fmt='d2', y=440, size=230, dur=1.6, col='g'), dict(type='text', s='SALE PRICE', y=610, size=100, delay=1.1)],
    "sale": [dict(type='formula', ql='AREA', q='4,000 SF', rl='x MIAMI BEACH AVG', r='$1,693/SF', cl='= SELLS FOR', c='$6.77M', y=360, step=0.7)],
    "fees": [dict(type='formula', ql='BUILD (PART 1)', q='$2.12M', rl='+ FEES (ASSUMED)', r='20%', cl='= TOTAL BUILD', c='$2.54M', y=360, step=0.7)],
    "gap": [dict(type='bars', vmax=6.77, y=380, gap=1.0, items=[('BUILD + FEES', 2.54, 'y', '$2.5M'), ('SALE', 6.77, 'g', '$6.8M')]), dict(type='text', s='LAND + PROFIT = $4.2M', y=700, size=80, col='y', delay=2.2)],
    "ask": [dict(type='text', s='BUILD OR BUY?', y=430, size=140, col='y'), dict(type='text', s='COMMENT "COST"', y=590, size=110, delay=0.6)],
}
IMPACTS = [("hook", 1.6), ("gap", 0.1)]
TICKS = [("hook", 0.0, 1.6)]
DROP = "gap"
