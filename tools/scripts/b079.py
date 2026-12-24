NAME = '079 GTA 6 busted vs real Florida grand theft'
SOURCE = 'Dot Esports (4 Dec 2026) · GTABase · Florida Statutes 812.014(2)(c)6, 775.082, 775.083'
PROG = 0; SPEED = 1.14
TAG = 'REAL COST'
# Hooks: 1 "Grand Theft Auto is a real crime in Florida." 2 "The game's name is a real felony." 3 "Get busted in GTA 6 and you lose your pocket cash. And in real Florida?" 4 "One car in Leonida vs real Florida" 5 "Would you still steal it?" -> kept 3 (game price first, 064 shape: game -> real consequence that grows)
LINES = [('hook', 'Get busted with a stolen car in GTA 6, and you lose your pocket cash. And in real Florida?'),
 ('felony', 'Stealing any car there is grand theft. A felony.'),
 ('fine', 'Up to five thousand dollars in fines.'),
 ('end', 'And up to five years in prison. For one stolen car. Still worth it?')]
SHOTS = {'hook': [('@b', 0)], 'felony': [('@k', 0)], 'fine': [('@r', 0)], 'end': [('@k', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'BUSTED IN GTA 6', 'y': 380, 'size': 125, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'LOSE YOUR POCKET CASH (IN GAME)', 'y': 500, 'size': 62, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'wallet', 'y': 790, 's': 1.1},
          {'type': 'text', 's': 'AND REAL FLORIDA?', 'y': 1080, 'size': 90, 'col': 'r', 'delay': 3.2}],
 'felony': [{'type': 'stamp', 'l1': 'ANY CAR = GRAND THEFT', 'l2': 'FELONY', 'y': 480, 'col': 'r', 'delay': 0.2},
            {'type': 'icon', 'name': 'gavel', 'y': 900, 's': 1.1, 'delay': 0.8}],
 'fine': [{'type': 'text', 's': '$5,000', 'y': 430, 'size': 230, 'col': 'y'},
          {'type': 'text', 's': 'MAX FINE', 'y': 600, 'size': 80, 'col': 'w', 'delay': 0.4},
          {'type': 'icon', 'name': 'cash', 'y': 880, 's': 1.1}],
 'end': [{'type': 'text', 's': '5 YEARS', 'y': 430, 'size': 230, 'col': 'r'},
         {'type': 'text', 's': 'IN PRISON (MAX)', 'y': 600, 'size': 80, 'col': 'w', 'delay': 0.4},
         {'type': 'text', 's': 'STILL WORTH IT?', 'y': 780, 'size': 100, 'col': 'y', 'delay': 2.0}]}
IMPACTS = [('hook', 0.3), ('end', 0.1)]
TICKS = []
DROP = 'end'
