NAME = '081 GTA 6 free car repair save reload'
SOURCE = 'AllThingsHow Scooter Bros prices · GTABase + Player.One (save-and-reload repair, player-reported)'
PROG = 0; SPEED = 1.14
TAG = 'TIP'
# Hooks: 1 "A wrecked car in GTA 6 can cost nineteen hundred dollars to fix." 2 "Never pay for repairs in GTA 6" 3 "GTA 6 free repair trick" 4 "$1,925 repair bill vs $0" 5 "Stop paying Scooter Bros" -> kept 1 (loss first, fix at the end)
LINES = [('hook', 'A wrecked Comet in GTA 6 can cost nineteen twenty five to repair.'),
 ('bill', "That's one Scooter Bros bill. But your own car can be fixed for free."),
 ('do', 'Pause. Make a manual save in an empty slot. Then load it.'),
 ('end', 'Your car comes back repaired. Stolen cars may not. Nineteen twenty five, saved.')]
SHOTS = {'hook': [('@r', 0)], 'bill': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$1,925 REPAIR BILL', 'y': 390, 'size': 115, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'ONE WRECKED COMET (IN GAME)', 'y': 510, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 860, 's': 1.15, 'col': (200, 60, 60)}],
 'bill': [{'type': 'receipt', 'title': 'SCOOTER BROS (IN GAME)', 'y': 400, 'rows': [('Base fee', '$100'), ('Repair', '$1,825')], 'tl': 'TOTAL', 'total': '$1,925', 'step': 0.5},
          {'type': 'text', 's': 'OR: $0', 'y': 900, 'size': 130, 'col': 'g', 'delay': 2.2}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 560, 's': 1.0, 'rows': [('PAUSE', 'GAME'), ('SAVE / LOAD', ''), ('EMPTY SLOT', 'SAVE'), ('THEN', 'LOAD IT')], 'step': 0.6}],
 'end': [{'type': 'text', 's': 'REPAIRED: $0', 'y': 400, 'size': 140, 'col': 'g'},
         {'type': 'text', 's': 'STOLEN CARS MAY NOT WORK', 'y': 530, 'size': 62, 'col': 'w', 'delay': 1.4},
         {'type': 'text', 's': '$1,925 SAVED', 'y': 700, 'size': 120, 'col': 'y', 'delay': 2.6}]}
IMPACTS = [('hook', 0.3), ('end', 2.6)]
TICKS = []
DROP = 'end'
