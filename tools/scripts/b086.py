NAME = '086 GTA 6 red icons under wanted stars explained'
SOURCE = 'GTABase wanted level guide · The Tab (8 Dec 2026) · AllThingsHow Pay n Spray ($100)'
PROG = 0; SPEED = 1.16
TAG = 'TIP'
# Hooks: 1 "See these red icons under your wanted stars in GTA 6?" 2 "What are these red icons in GTA 6?" 3 "Lost the cops? These icons say you didn't" 4 "The GTA 6 map is snitching on you" 5 "3 icons that get you caught again" -> kept 2 on frame 1 (question stays open), voice 1, 5 is the ending
LINES = [('hook', 'See these red icons under your wanted stars in GTA 6?'),
 ('why', 'Each one is something the cops now remember. Your outfit. Your car. Your gun.'),
 ('worse', 'Keep the same car, and the next cop who sees it starts the chase again.'),
 ('end', 'Change clothes, respray for a hundred, gun away. Three icons, gone.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'worse': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'WHAT ARE THESE RED ICONS?', 'y': 390, 'size': 92, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'UNDER YOUR STARS (IN GAME)', 'y': 505, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'stars', 'y': 820, 's': 1.1}],
 'why': [{'type': 'text', 's': 'WHAT COPS REMEMBER', 'y': 400, 'size': 105, 'col': 'r'},
         {'type': 'chips', 'items': ['OUTFIT', 'CAR', 'GUN'], 'y': 600, 'size': 74, 'step': 0.7},
         {'type': 'icon', 'name': 'disguise', 'y': 900, 's': 1.0}],
 'worse': [{'type': 'text', 's': 'SAME CAR = CHASE AGAIN', 'y': 400, 'size': 98, 'col': 'r'},
           {'type': 'icon', 'name': 'siren', 'y': 780, 's': 1.15, 'delay': 0.3}],
 'end': [{'type': 'icon', 'name': 'menu', 'y': 470, 's': 1.0, 'rows': [('OUTFIT', 'CHANGE'), ('CAR', 'RESPRAY $100'), ('GUN', 'PUT AWAY')], 'step': 0.8},
         {'type': 'text', 's': '3 ICONS. GONE.', 'y': 1000, 'size': 120, 'col': 'g', 'delay': 2.6}]}
IMPACTS = [('hook', 0.3), ('worse', 0.15), ('end', 2.6)]
TICKS = []
DROP = 'end'
