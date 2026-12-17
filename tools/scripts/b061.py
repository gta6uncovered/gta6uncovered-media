NAME = '061 Comet 88 vs real 911 Turbo'
SOURCE = 'MetaForge (3 Dec 2026) · GTABoss · Classic.com 911 Turbo 3.3, 567 sales avg · BLS Q3 2026'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "Keeping this classic in GTA 6 costs thirty four thousand dollars." 2 "GTA 6 charges you $34K for a car you stole" 3 "GTA 6 Comet vs the real Porsche" 4 "You stole it. Now pay $34,250." 5 "2.5 years of pay for one car" -> kept 2 (fake-fail + in-game price)
LINES = [('hook', 'GTA 6 charges you thirty four thousand dollars, to keep a car you stole.'),
 ('danger', "Don't pay the registration, and the Comet eighty eight never becomes yours."),
 ('math', 'Its closest real match, a classic Porsche nine eleven Turbo, sells for about one fifty eight grand.'),
 ('end', "That's two and a half years of real pay. In the game? Six months.")]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$34,250', 'y': 410, 'size': 220, 'col': 'y', 'pop': False},
          {'type': 'text', 's': "TO KEEP A COMET '88 (IN GAME)", 'y': 570, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 930, 's': 1.15}],
 'danger': [{'type': 'stamp', 'l1': 'NOT REGISTERED?', 'l2': 'NOT YOURS', 'y': 520, 'col': 'r'}, {'type': 'icon', 'name': 'siren', 'y': 980, 's': 1.1, 'delay': 0.3}],
 'math': [{'type': 'text', 's': '$158,288', 'y': 430, 'size': 200, 'col': 'g'},
          {'type': 'text', 's': 'REAL 911 TURBO, AVERAGE SALE', 'y': 580, 'size': 66, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'car', 'y': 930, 's': 1.1, 'col': (190, 195, 205)}],
 'end': [{'type': 'text', 's': '2.5 YEARS', 'y': 420, 'size': 190, 'col': 'y'},
         {'type': 'text', 's': 'OF PAY FOR THE REAL ONE', 'y': 570, 'size': 70, 'col': 'w', 'delay': 0.3},
         {'type': 'text', 's': 'GTA 6: 6 MONTHS', 'y': 760, 'size': 110, 'col': 'g', 'delay': 1.6},
         {'type': 'icon', 'name': 'car', 'y': 1080, 's': 0.95, 'delay': 1.6}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
