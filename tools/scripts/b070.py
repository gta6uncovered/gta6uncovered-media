NAME = '070 GTA 6 chain vs Christmas'
SOURCE = 'The Tab (11 Dec 2026) · PakGamersHub · Gallup (Nov 2026) · BLS Q3 2026'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "One chain in GTA 6 costs $8,400." 2 "This GTA 6 gift = 8 Christmases" 3 "Would you spend your Christmas money on this?" 4 "GTA 6 has an $8,400 body chain" 5 "Jason goes Christmas shopping" -> kept 1 (one object + in-game price), 2 is the payoff
LINES = [('hook', 'One chain in GTA 6 costs eight thousand four hundred dollars.'),
 ('danger', "That's almost seven weeks of real US pay. For one chain."),
 ('math', 'This Christmas, the average American plans about a thousand dollars of gifts. For everybody.'),
 ('end', 'So one GTA chain is eight whole Christmases. Worth it?')]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$8,400', 'y': 410, 'size': 230, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'ONE BODY CHAIN (IN GAME)', 'y': 575, 'size': 74, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'chain', 'y': 930, 's': 1.1}],
 'danger': [{'type': 'text', 's': '7 WEEKS', 'y': 430, 'size': 220, 'col': 'r'},
            {'type': 'text', 's': 'OF REAL PAY ($1,232/WEEK, BLS)', 'y': 600, 'size': 62, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'cash', 'y': 930, 's': 1.1, 'n': 6}],
 'math': [{'type': 'text', 's': '$1,011', 'y': 430, 'size': 220, 'col': 'y'},
          {'type': 'text', 's': 'ALL GIFTS, PER ADULT (GALLUP 2026)', 'y': 600, 'size': 60, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'gifts', 'y': 1110, 's': 1.6, 'n': 1, 'x': 1068}],
 'end': [{'type': 'text', 's': '8 CHRISTMASES', 'y': 430, 'size': 150, 'col': 'y'},
         {'type': 'text', 's': '= 1 CHAIN', 'y': 560, 'size': 90, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'gifts', 'y': 900, 's': 1.05}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
