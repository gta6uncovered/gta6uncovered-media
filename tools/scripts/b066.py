NAME = '066 GTA 6 bank 40 percent interest vs real'
SOURCE = 'games.gg · Conquest Capped (3 Dec 2026) · FDIC national savings rate 0.39% (Nov 2026)'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6's bank pays two thousand dollars on five thousand." 2 "The best savings account is in GTA 6" 3 "40% interest. There's a catch." 4 "86 years at a real bank" 5 "Your bank vs BuckMe" -> kept 1 with 40% on frame 1
LINES = [('hook', "Save five thousand dollars in GTA 6, and the bank adds two thousand. That's forty percent."),
 ('danger', 'The catch? You can never take it out again.'),
 ('math', 'The average real US savings account pays zero point three nine percent a year.'),
 ('end', "To earn the same forty percent there, you'd wait eighty six years.")]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '+40%', 'y': 410, 'size': 260, 'col': 'g', 'pop': False},
          {'type': 'text', 's': '$5,000 SAVED, +$2,000 (IN GAME)', 'y': 590, 'size': 64, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'piggy', 'y': 980, 's': 1.15}],
 'danger': [{'type': 'stamp', 'l1': 'MONEY OUT?', 'l2': 'NEVER', 'y': 520, 'col': 'r'}, {'type': 'icon', 'name': 'vault', 'y': 960, 's': 0.95, 'delay': 0.3}],
 'math': [{'type': 'text', 's': '0.39%', 'y': 430, 'size': 240, 'col': 'y'},
          {'type': 'text', 's': 'REAL US AVERAGE, PER YEAR (FDIC)', 'y': 600, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'piggy', 'y': 960, 's': 0.75}],
 'end': [{'type': 'text', 's': '86 YEARS', 'y': 450, 'size': 220, 'col': 'y'},
         {'type': 'text', 's': 'TO EARN 40% IN A REAL BANK', 'y': 630, 'size': 70, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'piggy', 'y': 1000, 's': 1.0, 'delay': 0.4}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
