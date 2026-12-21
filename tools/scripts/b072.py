NAME = '072 GTA 6 gold teeth vs real'
SOURCE = 'The Tab (11 Dec 2026) · Leonida Notebook · Luxe Grillz · BLS Q3 2026'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6's most expensive outfit is your teeth: $22,000." 2 "These teeth cost $22,000 in GTA 6" 3 "GTA 6 overcharges you for gold teeth" 4 "18 weeks of work for a smile" 5 "Real grillz are cheaper than GTA 6" -> kept 1
LINES = [('hook', 'The most expensive thing you can wear in GTA 6? Gold teeth. Twenty two thousand dollars.'),
 ('real', 'In real life, one gold tooth with top diamonds is about twenty two hundred.'),
 ('math', 'Eight of them? Under eighteen thousand. The game charges you more.'),
 ('end', "That's eighteen weeks of real pay. For a smile.")]
SHOTS = {'hook': [('@k', 0)], 'real': [('@b', 0)], 'math': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$22,000', 'y': 410, 'size': 230, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'GOLD + DIAMOND TEETH (IN GAME)', 'y': 575, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'grill', 'y': 930, 's': 1.15}],
 'real': [{'type': 'text', 's': '$2,235', 'y': 430, 'size': 220, 'col': 'y'},
          {'type': 'text', 's': 'ONE REAL VVS DIAMOND TOOTH (14K)', 'y': 600, 'size': 60, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'grill', 'y': 930, 's': 0.95}],
 'math': [{'type': 'formula', 'q': '8 TEETH', 'r': '$2,235', 'c': '$17,880', 'y': 480, 'step': 0.5},
          {'type': 'text', 's': 'GTA 6 CHARGES $22,000', 'y': 960, 'size': 76, 'col': 'r', 'delay': 1.9},
          {'type': 'icon', 'name': 'grill', 'y': 1180, 's': 0.6, 'delay': 1.9}],
 'end': [{'type': 'text', 's': '18 WEEKS', 'y': 430, 'size': 220, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL PAY ($1,232/WEEK)', 'y': 600, 'size': 68, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'grill', 'y': 940, 's': 1.1}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
