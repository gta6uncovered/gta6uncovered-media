NAME = '094 GTA 6 5 dollar toll vs real Card Sound toll'
SOURCE = 'TheClick.gg (5 Dec 2026) + Timesaver.gg (13 Dec, IGN) · Monroe County Card Sound Toll Authority (from 1 Oct 2026)'
PROG = 0; SPEED = 1.14
TAG = 'REAL COST'
# Hooks: 1 "Driving to the Keys in GTA 6 costs five dollars. Every time." 2 "GTA 6 charges you to drive. Here's how to skip it" 3 "Smash the toll booth? Still $5" 4 "The real toll is cheaper" 5 "Free tolls in GTA 6" -> kept 1 (price on frame 1), 5 is the fix ending
LINES = [('hook', 'Driving to the Keys in GTA 6 costs five dollars. Every time.'),
 ('bill', 'Both ways, in your own car, straight from your cash. Smash through? Still five.'),
 ('real', 'The real Keys toll road, Card Sound: two eighteen with SunPass. Three twenty eight by plate.'),
 ('end', 'In the game? Stolen cars pay zero.')]
SAY = {'SunPass': 'sun pass'}
SHOTS = {'hook': [('@r', 0)], 'bill': [('@k', 0)], 'real': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$5 TOLL', 'y': 400, 'size': 230, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'TO THE KEYS, EVERY TIME (IN GAME)', 'y': 570, 'size': 64, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 870, 's': 1.15}],
 'bill': [{'type': 'chips', 'items': ['NORTH: $5', 'SOUTH: $5'], 'y': 400, 'size': 80, 'step': 0.6},
          {'type': 'text', 's': 'SMASH THROUGH? STILL $5', 'y': 620, 'size': 90, 'col': 'r', 'delay': 2.6}],
 'real': [{'type': 'receipt', 'title': 'REAL CARD SOUND TOLL (KEYS)', 'y': 400, 'rows': [('SunPass', '$2.18'), ('Toll-by-Plate', '$3.28'), ('Plate fee/month', '$2.50')], 'tl': 'GAME', 'total': '$5.00', 'step': 0.6}],
 'end': [{'type': 'text', 's': 'STOLEN CAR = $0 TOLL', 'y': 410, 'size': 120, 'col': 'g'},
         {'type': 'text', 's': '(IN GAME, PLAYER-REPORTED)', 'y': 540, 'size': 56, 'col': 'gr', 'delay': 0.6},
         {'type': 'icon', 'name': 'car', 'y': 880, 's': 1.0, 'col': (60, 210, 120)}]}
IMPACTS = [('hook', 0.3), ('end', 0.1)]
TICKS = []
DROP = 'end'
