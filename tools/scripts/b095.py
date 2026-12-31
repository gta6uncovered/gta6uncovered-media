NAME = '095 GTA 6 car impounded get it back free'
SOURCE = 'Beebom (impound lots) · AllThingsHow (updated 17 Dec 2026)'
PROG = 2; SPEED = 1.16
TAG = 'FIX'
# Hooks: 1 "Car impounded in GTA 6? Don't pay the seven hundred." 2 "Where is my car in GTA 6? Impound fix" 3 "GTA 6 impound: get your car back free" 4 "Scooter Bros wants $700. Do this." 5 "Your car isn't gone" -> kept 1, YouTube title = 3 (search words)
LINES = [('hook', "Car impounded in GTA 6? Don't pay the seven hundred."),
 ('where', "It's at a police lot: Key Lento, Hamlet, Port Gellhorn or Vice Beach."),
 ('do', "Climb the fence, don't smash the gate. Take your car and drive out."),
 ('end', "Expect one or two stars. Respray or change clothes. Your car, zero dollars.")]
SHOTS = {'hook': [('@r', 0)], 'where': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'CAR IMPOUNDED?', 'y': 390, 'size': 130, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'SKIP THE ~$700 FEE (IN GAME)', 'y': 520, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 870, 's': 1.15, 'col': (200, 60, 60)}],
 'where': [{'type': 'text', 's': '4 POLICE LOTS', 'y': 390, 'size': 130, 'col': 'y'},
           {'type': 'chips', 'items': ['KEY LENTO', 'HAMLET', 'PORT GELLHORN', 'VICE BEACH'], 'y': 570, 'size': 60, 'step': 0.6}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('CLIMB FENCE', ''), ("DON'T SMASH", 'GATE'), ('TAKE CAR', ''), ('DRIVE OUT', '')], 'step': 0.6}],
 'end': [{'type': 'icon', 'name': 'stars', 'y': 330, 's': 0.8},
         {'type': 'text', 's': 'RESPRAY / CHANGE CLOTHES', 'y': 520, 'size': 74, 'col': 'w', 'delay': 0.8},
         {'type': 'text', 's': 'YOUR CAR: $0', 'y': 680, 'size': 140, 'col': 'g', 'delay': 2.2}]}
IMPACTS = [('hook', 0.3), ('end', 2.2)]
TICKS = []
DROP = 'end'
