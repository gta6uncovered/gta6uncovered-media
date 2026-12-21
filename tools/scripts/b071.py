NAME = '071 GTA 6 Unwanted Attention stuck fix'
SOURCE = 'GTA6Bugs · PrismGist · dtgre (20-24 Nov 2026) · player-reported fixes'
PROG = 2; SPEED = 1.18
TAG = 'FIX'
# Hooks: 1 "GTA 6 Unwanted Attention stuck? The garage door won't open?" 2 "Hat and glasses not working in GTA 6?" 3 "Stuck in Brian's garage?" 4 "Do this before you change your hat" 5 "GTA 6 Chapter 1 stuck" -> kept 1 (exact search words)
LINES = [('hook', "GTA 6 Unwanted Attention stuck? Garage door won't open? The order matters."),
 ('why', 'Take the cash first. Change your look before that, and it may not count.'),
 ('do', 'Then open the item wheel. Change your hat, and your glasses. Both.'),
 ('end', 'Close the wheel fully. Still stuck? Buy a new hat and glasses, then replay it.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@g', 0)], 'end': [('@b', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'UNWANTED ATTENTION', 'y': 390, 'size': 110, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'STUCK IN THE GARAGE? FIX', 'y': 510, 'size': 78, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'disguise', 'y': 900, 's': 1.15}],
 'why': [{'type': 'text', 's': '1. CASH FIRST', 'y': 420, 'size': 150, 'col': 'g'},
         {'type': 'text', 's': 'CHANGED EARLY? MAY NOT COUNT', 'y': 560, 'size': 66, 'col': 'r', 'delay': 1.7},
         {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.15}],
 'do': [{'type': 'text', 's': '2. HAT + GLASSES', 'y': 410, 'size': 130, 'col': 'y'},
        {'type': 'icon',
         'name': 'menu',
         'y': 650,
         's': 1.0,
         'rows': [('HOLD L1 / LB', ''), ('THEN R1 / RB', 'ITEMS'), ('HEADWEAR', 'CHANGE'), ('EYEWEAR', 'CHANGE')],
         'step': 0.6}],
 'end': [{'type': 'text', 's': '3. CLOSE THE WHEEL', 'y': 410, 'size': 120, 'col': 'g'},
         {'type': 'text', 's': 'STILL STUCK? NEW HAT + GLASSES', 'y': 540, 'size': 66, 'col': 'w', 'delay': 1.6},
         {'type': 'icon', 'name': 'disguise', 'y': 910, 's': 1.1}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
