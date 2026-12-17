NAME = '067 GTA 6 demolition derby vs real pay'
SOURCE = 'GTABase · Conquest Capped (3 Dec 2026) · BLS Q3 2026'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "This GTA 6 job is legal, and it pays sixty three hundred dollars a win." 2 "The GTA 6 job with no cops" 3 "$6,300 for crashing cars" 4 "5 weeks of pay in 6 minutes" 5 "Best legal money in GTA 6?" -> kept 1
LINES = [('hook', 'This GTA 6 job is legal, and one win pays up to sixty three hundred dollars.'),
 ('danger', 'Demolition derby. About six minutes of everyone trying to wreck you.'),
 ('math', 'A real US worker makes about twelve hundred a week.'),
 ('end', 'So six minutes of crashing is five weeks of real pay. Would you quit?')]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$6,300', 'y': 410, 'size': 240, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'ONE LEGAL WIN (IN GAME, MAX)', 'y': 580, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'derby', 'y': 950, 's': 1.0}],
 'danger': [{'type': 'text', 's': '~6 MINUTES', 'y': 420, 'size': 180, 'col': 'r'},
            {'type': 'text', 's': 'EVERYONE WANTS TO WRECK YOU', 'y': 570, 'size': 66, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'derby', 'y': 950, 's': 1.1}],
 'math': [{'type': 'text', 's': '$1,232 / WEEK', 'y': 430, 'size': 150, 'col': 'y'},
          {'type': 'text', 's': 'REAL US MEDIAN, FULL TIME (BLS)', 'y': 580, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'n': 3}],
 'end': [{'type': 'text', 's': '5 WEEKS', 'y': 450, 'size': 230, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL PAY = 6 MINUTES', 'y': 640, 'size': 72, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'derby', 'y': 1000, 's': 1.0, 'delay': 0.5}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
