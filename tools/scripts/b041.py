NAME = '041 Real Cost the bridge to Key West'
SOURCE = 'Forbes (2 Dec 2026) · Wikipedia: Seven Mile Bridge · WUSF (May 2024)'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6 fans want Key West. Real Key West needs a seven mile bridge." 2 "The bridge Rockstar would have to build" 3 "440 concrete spans to reach Key West" 4 "$45M in 1982" 5 "Florida is replacing this bridge" -> kept 1 (news + one object)
LINES = [
    ("hook", "GTA 6 fans want Key West. The real one needs a seven mile bridge."),
    ("cost", "Florida built it in 1982. Four hundred forty spans, forty five million."),
    ("today", "About a hundred twenty seven million in today's money."),
    ("ask", "Now Florida plans to replace it. New price? Nobody knows yet."),
]
SHOTS = {"hook": [("t1", 36.0, 0.9), ("t2", 7.0, 1.4)], "cost": [("t2", 8.6, 1.9), ("t1", 33.0, 0.9)], "today": [("t2", 140.0, 1.9)],
         "ask": [("t2", 153.0, 2.5)]}
CARDS = {
    "hook": [dict(type='text', s='7 MILES', y=430, size=230, col='y', pop=False), dict(type='text', s='OF BRIDGE TO KEY WEST', y=600, size=84, delay=0.4)],
    "cost": [dict(type='chips', items=['BUILT 1982', '440 SPANS', '6.8 MILES', '$45M'], y=430, size=56, step=0.4)],
    "today": [dict(type='counter', to=127, pre='$', suf='M', y=440, size=240, dur=1.2), dict(type='text', s="IN 2025 DOLLARS", y=610, size=84, delay=0.8)],
    "ask": [dict(type='text', s='REPLACEMENT?', y=420, size=150, col='y'), dict(type='text', s='PRICE: ???', y=590, size=130, col='r', delay=0.6)],
}
IMPACTS = [("today", 1.2)]
TICKS = [("today", 0.0, 1.2)]
DROP = "today"
