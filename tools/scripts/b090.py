NAME = '090 GTA 6 impound fee vs real Miami tow'
SOURCE = 'Beebom + AllThingsHow (impound fees, Dec 2026) · Miami Beach Towing Bill of Rights (1 Jan 2026 rates) · Miami-Dade towing regulations'
PROG = 0; SPEED = 1.20
TAG = 'REAL COST'
# Hooks: 1 "Getting your impounded car back in GTA 6 costs about seven hundred dollars." 2 "Never let GTA 6 tow your car" 3 "$700 every time the cops take your car" 4 "Real tow trucks have a rule GTA 6 doesn't" 5 "The $72.50 rule every driver should know" -> kept 1 (bill on frame 1, 073 shape), 5 is the payoff
LINES = [('hook', 'Getting your impounded car back in GTA 6 costs about seven hundred dollars.'),
 ('bill', 'A real Miami Beach tow? Up to two eighty two, plus a hundred fifty fee.'),
 ('rule', 'But real life has a rule. Catch the truck before it drives off,'),
 ('end', 'and in Miami-Dade they must release it for half the tow. Seventy two fifty.')]
SHOTS = {'hook': [('@r', 0)], 'bill': [('@k', 0)], 'rule': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '~$700', 'y': 400, 'size': 230, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'TO GET YOUR CAR BACK (IN GAME)', 'y': 570, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 880, 's': 1.15, 'col': (200, 60, 60)}],
 'bill': [{'type': 'receipt', 'title': 'REAL MIAMI BEACH TOW (MAX)', 'y': 400, 'rows': [('Tow (car)', '$282'), ('Admin fee', '$150'), ('Storage', '+$46/day')], 'tl': 'DAY 1', 'total': '$478+', 'step': 0.5}],
 'rule': [{'type': 'text', 's': 'CATCH THE TRUCK', 'y': 420, 'size': 140, 'col': 'y'},
          {'type': 'text', 's': 'BEFORE IT LEAVES', 'y': 560, 'size': 90, 'col': 'w', 'delay': 0.6},
          {'type': 'icon', 'name': 'car', 'y': 930, 's': 1.05}],
 'end': [{'type': 'text', 's': '$72.50', 'y': 420, 'size': 230, 'col': 'g'},
         {'type': 'text', 's': 'HALF THE TOW RATE (MIAMI-DADE RULE)', 'y': 580, 'size': 62, 'col': 'w', 'delay': 0.5},
         {'type': 'text', 's': 'GAME: ~$700. REAL: $72.50', 'y': 720, 'size': 70, 'col': 'y', 'delay': 2.8}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
