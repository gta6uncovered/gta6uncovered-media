NAME = '075 GTA 6 when to sell DacityCoin'
SOURCE = 'VICE (12 Dec 2026) · GTABOOM (17 Dec) · Conquest Capped · BLS Q3 2026'
PROG = 2; SPEED = 1.18
TAG = 'TIP'
# Hooks: 1 "When do you sell DacityCoin in GTA 6? When the helicopter lands." 2 "Do NOT do the bike jump yet" 3 "$25,250 to $0 in four seconds" 4 "Sold DacityCoin too early?" 5 "GTA 6 crypto crash" -> kept 1 (exact search + instant answer), 3 is the danger beat
LINES = [('hook', 'When do you sell DacityCoin in GTA 6? Right when the helicopter lands.'),
 ('price', 'In the elevator, you get twenty two thousand. At the landing, over twenty five.'),
 ('danger', 'Do the bike jump first, and it crashes to zero in four seconds.'),
 ('end', "That's twenty weeks of real pay, gone. So sell first. Then jump.")]
SHOTS = {'hook': [('@k', 0)], 'price': [('@b', 0)], 'danger': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$25,250', 'y': 400, 'size': 210, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'DACITYCOIN: WHEN TO SELL (IN GAME)', 'y': 545, 'size': 58, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'coinchart', 'y': 890, 's': 1.0, 'labels': [(120, -225, 'SELL HERE', 'g', 4)]}],
 'price': [{'type': 'text', 's': 'WAIT FOR THE LANDING', 'y': 400, 'size': 110, 'col': 'y'},
           {'type': 'text', 's': '+$2,900 FOR 5,000 COINS', 'y': 510, 'size': 76, 'col': 'w', 'delay': 1.6},
           {'type': 'icon', 'name': 'coinchart', 'y': 880, 's': 1.0, 'labels': [(-250, -60, '$22,350', 'w', 1), (120, -225, '$25,250', 'g', 4)], 'dur': 2.6}],
 'danger': [{'type': 'text', 's': '$0', 'y': 420, 'size': 260, 'col': 'r'},
            {'type': 'text', 's': 'AFTER THE BIKE JUMP', 'y': 580, 'size': 82, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'coinchart', 'y': 920, 's': 1.0, 'crash': 1, 'dur': 2.2}],
 'end': [{'type': 'text', 's': '20 WEEKS OF PAY', 'y': 400, 'size': 130, 'col': 'y'},
         {'type': 'stamp', 'l1': 'SELL FIRST', 'l2': 'THEN JUMP', 'y': 700, 'col': 'g', 'delay': 1.7},
         {'type': 'icon', 'name': 'cash', 'y': 1050, 's': 1.1, 'delay': 0.2}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
