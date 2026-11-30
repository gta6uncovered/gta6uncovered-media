NAME = '027 PS5 40 million vs Xbox 13 million'
SOURCE = 'Alinea Analytics est. (27 Nov 2026) via Make Tech Easier'
PROG = 1
TAG = 'PICK A SIDE'
CAP_Y = 1420
# Hooks: 1 "PS5: 40 MILLION. Xbox: 13 MILLION." 2 "3 out of 4 GTA 6 copies were PlayStation" 3 "Xbox lost the GTA 6 war?" 4 "The console war is over" 5 "US = a third of all PS5 copies" -> kept 1
LINES = [
    ("hook", "PS5: forty million. Xbox: thirteen million. GTA 6's first week, estimated."),
    ("math", "Our math: three of every four copies were PlayStation."),
    ("us", "And one in three of those PS5 copies sold in the US alone."),
    ("ask", "So which side are you on? PS5 or Xbox?"),
]
SHOTS = {"hook": [("t1", 25.0, 1.9), ("t3", 45.0, 1.9)], "math": [("t2", 126.0, 0.9), ("t1", 27.0, 1.9)], "us": [("t1", 31.0, 1.9), ("t3", 4.6, 1.4)],
         "ask": [("t3", 48.0, 1.9), ("t2", 140.0, 1.9)]}
CARDS = {
    "hook": [dict(type='bars', vmax=40, y=380, gap=0.6, items=[('PS5', 40, 'a', '40M'), ('XBOX', 13, 'g', '13M')])],
    "math": [dict(type='text', s='3 OUT OF 4', y=430, size=190, col='y'), dict(type='text', s='= PLAYSTATION', y=600, size=90, delay=0.7)],
    "us": [dict(type='formula', ql='PS5 COPIES', q='40M', rl='x US SHARE', r='33.5%', cl='= US PS5', c='~13.4M', y=360, step=0.6)],
    "ask": [dict(type='text', s='PS5', y=420, size=170, col='a'), dict(type='text', s='OR XBOX?', y=590, size=140, col='g', delay=0.6)],
}
IMPACTS = [("hook", 0.6), ("math", 0.1)]
TICKS = []
DROP = "math"
