NAME = '078 GTA 6 cops remember your car respray'
SOURCE = 'GTABase police guide · AllThingsHow + NiaDB Pay n Spray prices · Kelley Blue Book (paint cost)'
PROG = 0; SPEED = 1.14
TAG = 'WARNING'
SAY = {"Pay 'n' Spray": 'pay and spray'}
# Hooks: 1 "Cops in GTA 6 remember your car, even after you lose them." 2 "A hundred dollars makes the GTA 6 police forget you." 3 "Lost the cops? Your car still gives you away." 4 "Why do GTA 6 cops find you again?" 5 "$100 respray vs $4,000 real" -> kept 1 (loss, question stays open on frame 1)
LINES = [('hook', 'Cops in GTA 6 remember your car, even after you lose them.'),
 ('danger', "Drive it near the crime again, and they know it's you."),
 ('fix', "The fix: a Pay 'n' Spray respray, from a hundred dollars. Car heat: gone."),
 ('end', 'A real repaint? About four thousand. Forty times more. Respray first, then drive home.')]
SHOTS = {'hook': [('@r', 0)], 'danger': [('@k', 0)], 'fix': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'COPS REMEMBER YOUR CAR', 'y': 400, 'size': 100, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'GTA 6: LOST THEM? NOT OVER', 'y': 515, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 880, 's': 1.15, 'col': (220, 40, 40)}],
 'danger': [{'type': 'text', 's': 'SAME CAR = SPOTTED', 'y': 410, 'size': 120, 'col': 'r'},
            {'type': 'icon', 'name': 'siren', 'y': 820, 's': 1.15}],
 'fix': [{'type': 'text', 's': 'RESPRAY: $100', 'y': 400, 'size': 150, 'col': 'g'},
         {'type': 'text', 's': '(IN GAME)  CAR HEAT: GONE', 'y': 540, 'size': 70, 'col': 'w', 'delay': 1.6},
         {'type': 'icon', 'name': 'car', 'y': 880, 's': 1.15, 'col': (60, 130, 230), 'delay': 1.0}],
 'end': [{'type': 'text', 's': 'REAL REPAINT: ~$4,000', 'y': 400, 'size': 105, 'col': 'y'},
         {'type': 'text', 's': '40x MORE', 'y': 560, 'size': 150, 'col': 'r', 'delay': 1.6},
         {'type': 'text', 's': 'RESPRAY FIRST. THEN GO HOME.', 'y': 720, 'size': 64, 'col': 'g', 'delay': 2.5}]}
IMPACTS = [('hook', 0.3), ('end', 1.6)]
TICKS = []
DROP = 'end'
