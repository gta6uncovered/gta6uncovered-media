NAME = '083 GTA 6 cops keep finding you heat icons fix'
SOURCE = 'GTABase wanted level guide · The Tab (8 Dec 2026) · AllThingsHow Pay n Spray'
PROG = 2; SPEED = 1.18
TAG = 'FIX'
# Hooks: 1 "GTA 6 cops keep finding you? Look under your wanted stars." 2 "Lost the cops but they spot you again?" 3 "What are the red icons under the stars?" 4 "How to clear heat in GTA 6" 5 "Why cops remember you in GTA 6" -> kept 1 (search words + answer in 3 s)
LINES = [('hook', 'GTA 6 cops keep finding you? Look under your wanted stars.'),
 ('why', 'Those red icons are what they remember: your outfit, your car, your gun.'),
 ('do', 'Change your clothes or hat. Respray or swap the car. Put the long gun away.'),
 ('end', 'Each icon you clear is one less way to spot you. Then hide in a bush or a parked car.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'COPS KEEP FINDING YOU?', 'y': 390, 'size': 100, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'LOOK UNDER YOUR STARS', 'y': 510, 'size': 78, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'stars', 'y': 820, 's': 1.1}],
 'why': [{'type': 'text', 's': 'RED ICONS = HEAT', 'y': 400, 'size': 130, 'col': 'r'},
         {'type': 'chips', 'items': ['OUTFIT', 'CAR', 'GUN'], 'y': 600, 'size': 70, 'step': 0.6},
         {'type': 'icon', 'name': 'siren', 'y': 900, 's': 1.1}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('OUTFIT', 'CLOTHES / HAT'), ('CAR', 'RESPRAY / SWAP'), ('LONG GUN', 'PUT IT AWAY')], 'step': 0.9}],
 'end': [{'type': 'text', 's': 'ICONS GONE = HARD TO SPOT', 'y': 400, 'size': 95, 'col': 'g'},
         {'type': 'text', 's': 'THEN HIDE: BUSH OR PARKED CAR', 'y': 530, 'size': 64, 'col': 'w', 'delay': 2.0},
         {'type': 'icon', 'name': 'palm', 'y': 860, 's': 1.0, 'delay': 1.2}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
