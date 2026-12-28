NAME = '088 GTA 6 Evergreen Cabin 67200 jewels real law'
SOURCE = 'Beebom (3 Dec 2026) · PC Games (Evergreen Cabin) · Fla. Stat. 810.02(3), 775.082(3)(d)'
PROG = 0; SPEED = 1.16
TAG = 'REAL COST'
# Hooks: 1 "This cabin in GTA 6 hides sixty seven thousand dollars in jewels." 2 "$67,200 behind one locked door" 3 "Rob this GTA 6 cabin in real life and..." 4 "The GTA 6 cabin with a ritual room" 5 "Code 7304 opens this" -> kept 1 (object + number), 5 is the ending
LINES = [('hook', 'This cabin in GTA 6 hides sixty seven thousand dollars in jewels.'),
 ('guard', 'Guards watch the doors. If they see you, they call the cops.'),
 ('real', 'In real Florida, breaking into a home is a felony. Up to fifteen years.'),
 ('end', 'In the game, the door upstairs takes one code: seven three zero four.')]
SHOTS = {'hook': [('@r', 0)], 'guard': [('@k', 0)], 'real': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$67,200 IN JEWELS', 'y': 390, 'size': 112, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'ONE HIDDEN CABIN (IN GAME)', 'y': 510, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'cash', 'y': 860, 's': 1.15}],
 'guard': [{'type': 'text', 's': 'GUARDS + COPS', 'y': 400, 'size': 130, 'col': 'r'},
           {'type': 'icon', 'name': 'siren', 'y': 780, 's': 1.15, 'delay': 0.3}],
 'real': [{'type': 'text', 's': '15 YEARS (MAX)', 'y': 410, 'size': 150, 'col': 'r'},
          {'type': 'text', 's': 'HOME BURGLARY = 2ND-DEGREE FELONY', 'y': 560, 'size': 54, 'col': 'w', 'delay': 0.4},
          {'type': 'text', 's': 'FLORIDA STATUTES 810.02 + 775.082', 'y': 650, 'size': 46, 'col': 'gr', 'delay': 1.4},
          {'type': 'icon', 'name': 'gavel', 'y': 950, 's': 1.05}],
 'end': [{'type': 'text', 's': 'CODE: 7304', 'y': 420, 'size': 180, 'col': 'y'},
         {'type': 'text', 's': 'THE LOCKED DOOR UPSTAIRS', 'y': 590, 'size': 70, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'vault', 'y': 900, 's': 1.0, 'delay': 0.8}]}
IMPACTS = [('hook', 0.3), ('real', 0.15), ('end', 2.4)]
TICKS = []
DROP = 'end'
