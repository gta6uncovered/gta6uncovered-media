NAME = '074 GTA 6 parachute vs real rig'
SOURCE = 'Dexerto wiki · PakGamersHub · ChutingStar via ThePricer (Oct 2026) · BLS Q3 2026'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6 sells you a parachute for $300. Would you jump with it?" 2 "A real parachute costs 28x more" 3 "The cheapest way to die in GTA 6" 4 "$300 vs $8,433" 5 "Why is a real parachute $8,400?" -> kept 1
LINES = [('hook', 'GTA 6 sells you a parachute for three hundred dollars. Would you jump with it?'),
 ('real', 'A real new skydiving rig starts around eight thousand four hundred.'),
 ('math', 'Twenty eight times more. But it packs a second parachute, in case the first one fails.'),
 ('end', "So it's three hundred dollars, or seven weeks of real pay. Which one?")]
SHOTS = {'hook': [('@k', 0)], 'real': [('@b', 0)], 'math': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$300', 'y': 400, 'size': 250, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'PARACHUTE (IN GAME)', 'y': 570, 'size': 80, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'chute', 'y': 955, 's': 0.88}],
 'real': [{'type': 'text', 's': '$8,433', 'y': 430, 'size': 220, 'col': 'y'},
          {'type': 'text', 's': 'REAL NEW RIG, FROM', 'y': 600, 'size': 72, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'chute', 'y': 965, 's': 0.88, 'cols': [(60, 120, 225), (250, 210, 60)]}],
 'math': [{'type': 'text', 's': '28x MORE', 'y': 420, 'size': 200, 'col': 'r'},
          {'type': 'text', 's': 'IT PACKS A SPARE', 'y': 570, 'size': 84, 'col': 'w', 'delay': 1.2},
          {'type': 'icon', 'name': 'chute', 'y': 900, 's': 0.62, 'x': 320},
          {'type': 'icon', 'name': 'chute', 'y': 900, 's': 0.62, 'x': 760, 'delay': 1.6, 'cols': [(60, 190, 110), (245, 245, 250)]}],
 'end': [{'type': 'text', 's': '$300 OR 7 WEEKS?', 'y': 430, 'size': 130, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL PAY ($1,232/WEEK)', 'y': 560, 'size': 64, 'col': 'w', 'delay': 0.6},
         {'type': 'icon', 'name': 'chute', 'y': 945, 's': 0.88}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
