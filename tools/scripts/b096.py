NAME = '096 GTA 6 death bank fee vs real ER bill rule'
SOURCE = 'AllThingsHow (death tests, 15 Dec 2026) · GameBrief · CMS.gov No Surprises Act (ER action plan)'
PROG = 0; SPEED = 1.20
TAG = 'REAL COST'
# Hooks: 1 "Dying in GTA 6 costs a bank fee. One test: three thousand four hundred." 2 "GTA 6 bills you for dying" 3 "$3,419 for dying" 4 "A real law protects you from this bill" 5 "Wasted? Pay up." -> kept 1 (bill + 'then' + real rule that protects the viewer = 073 shape)
LINES = [('hook', 'Dying in GTA 6 costs a bank fee. One test: three thousand four hundred.'),
 ('then', 'Then your pocket cash is gone too. Up to twenty thousand.'),
 ('real', 'Real life? A US law protects you from a surprise out of network ER bill.'),
 ('end', 'Usually you pay only your normal copay and deductible. The No Surprises Act.')]
SHOTS = {'hook': [('@r', 0)], 'then': [('@k', 0)], 'real': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$3,419', 'y': 400, 'size': 230, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'BANK FEE FOR DYING (IN GAME, TESTED)', 'y': 570, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'atm', 'y': 980, 's': 1.0}],
 'then': [{'type': 'text', 's': '+ $20,000', 'y': 420, 'size': 200, 'col': 'r'},
          {'type': 'text', 's': 'POCKET CASH GONE', 'y': 580, 'size': 86, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'wallet', 'y': 920, 's': 1.05, 'delay': 0.4}],
 'real': [{'type': 'text', 's': 'SURPRISE ER BILL?', 'y': 420, 'size': 130, 'col': 'y'},
          {'type': 'text', 's': 'OUT-OF-NETWORK EMERGENCY CARE', 'y': 560, 'size': 62, 'col': 'w', 'delay': 1.2},
          {'type': 'icon', 'name': 'siren', 'y': 900, 's': 1.0}],
 'end': [{'type': 'text', 's': 'ONLY YOUR COPAY', 'y': 410, 'size': 140, 'col': 'g'},
         {'type': 'text', 's': '+ DEDUCTIBLE. NO SURPRISES ACT (US)', 'y': 550, 'size': 60, 'col': 'w', 'delay': 1.4},
         {'type': 'text', 's': 'GAME: $3,419 + $20,000', 'y': 700, 'size': 76, 'col': 'r', 'delay': 2.8}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
