NAME = '092 GTA 6 100 dollar taxi skip vs free Metromover'
SOURCE = 'Player.One + GamerFuzion (GTA 6 fast travel, $100 skip) · Miami-Dade DTPW (fares, 1 Feb 2027 change; Metromover free)'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "Skipping one taxi ride in GTA 6 costs a hundred dollars." 2 "Stop skipping taxi rides in GTA 6" 3 "$100 a ride, any distance" 4 "The real Miami ride that costs zero" 5 "GTA 6 taxi vs real Miami transit" -> kept 1 (price on frame 1), 4 is the payoff
LINES = [('hook', 'Skipping one taxi ride in GTA 6 costs a hundred dollars.'),
 ('bill', 'On top of the fare. Any distance. Ten skips? A thousand dollars.'),
 ('real', 'Real Miami? A Metrorail ride is two twenty five. And the Metromover downtown?'),
 ('end', 'Zero. It stays free. In the game, skip on the bus or train instead. It is cheaper.')]
SHOTS = {'hook': [('@r', 0)], 'bill': [('@k', 0)], 'real': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$100', 'y': 400, 'size': 240, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'TO SKIP ONE TAXI RIDE (IN GAME)', 'y': 570, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 870, 's': 1.15, 'col': (240, 200, 40)}],
 'bill': [{'type': 'text', 's': '+ THE FARE', 'y': 380, 'size': 120, 'col': 'r'},
          {'type': 'text', 's': '10 SKIPS = $1,000', 'y': 540, 'size': 120, 'col': 'y', 'delay': 1.6},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.0}],
 'real': [{'type': 'receipt', 'title': 'REAL MIAMI TRANSIT', 'y': 400, 'rows': [('Metrorail ride', '$2.25'), ('From 1 Feb 2027', '$2.75')], 'tl': 'METROMOVER', 'total': '?', 'step': 0.5}],
 'end': [{'type': 'text', 's': '$0', 'y': 400, 'size': 260, 'col': 'g'},
         {'type': 'text', 's': 'REAL METROMOVER: STAYS FREE', 'y': 570, 'size': 70, 'col': 'w', 'delay': 0.4},
         {'type': 'text', 's': 'GAME: SKIP ON THE BUS / TRAIN', 'y': 700, 'size': 66, 'col': 'y', 'delay': 1.8}]}
IMPACTS = [('hook', 0.3), ('end', 0.1)]
TICKS = []
DROP = 'end'
