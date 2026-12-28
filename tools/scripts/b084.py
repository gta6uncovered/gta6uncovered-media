NAME = '084 GTA 6 Christmas house lights all year real bill'
SOURCE = 'AllThingsHow + Insider Gaming (Key Lento house) · ElectricChoice (EIA Sep 2026, 18.17c/kWh) · our estimate'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "This house in GTA 6 keeps its Christmas lights on, every night, all year." 2 "Christmas never ends on Sunset Drive" 3 "What would this house's power bill be?" 4 "$1,784 for Christmas lights?" 5 "Leave your lights up all year? Here's the bill" -> kept 1 (object + 365 on frame 1), 4 is the payoff
LINES = [('hook', 'This GTA 6 house keeps its Christmas lights on every night, all year.'),
 ('bill', 'A big old-bulb display in real life: about two twenty a season.'),
 ('year', 'All year, like the game? Seventeen eighty four.'),
 ('end', 'The same display in LED: about three fifty seven. Swap the bulbs.')]
SHOTS = {'hook': [('@r', 0)], 'bill': [('@k', 0)], 'year': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '365 NIGHTS OF LIGHTS', 'y': 390, 'size': 100, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'KEY LENTO HOUSE (IN GAME)', 'y': 510, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'gifts', 'y': 860, 's': 1.15}],
 'bill': [{'type': 'text', 's': '$220', 'y': 420, 'size': 220, 'col': 'y'},
          {'type': 'text', 's': '45 NIGHTS, OLD BULBS (REAL)', 'y': 590, 'size': 66, 'col': 'w', 'delay': 0.4},
          {'type': 'text', 's': 'BIG DISPLAY, US AVERAGE RATE', 'y': 680, 'size': 50, 'col': 'gr', 'delay': 1.2}],
 'year': [{'type': 'text', 's': '$1,784', 'y': 420, 'size': 220, 'col': 'r'},
          {'type': 'text', 's': 'ALL YEAR, LIKE THE GAME', 'y': 590, 'size': 72, 'col': 'w', 'delay': 0.4},
          {'type': 'text', 's': 'ESTIMATE: $220 x 365/45 NIGHTS', 'y': 680, 'size': 50, 'col': 'gr', 'delay': 1.0}],
 'end': [{'type': 'text', 's': 'LED: $357', 'y': 410, 'size': 170, 'col': 'g'},
         {'type': 'text', 's': 'SAVE ~$1,427 A YEAR', 'y': 570, 'size': 84, 'col': 'y', 'delay': 1.8},
         {'type': 'icon', 'name': 'gifts', 'y': 900, 's': 1.0, 'delay': 0.8}]}
IMPACTS = [('hook', 0.3), ('year', 0.15), ('end', 1.8)]
TICKS = []
DROP = 'end'
