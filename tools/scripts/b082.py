NAME = '082 GTA 6 Practice on the Safe not completing fix'
SOURCE = 'GameRiv (29 Nov 2026) · PowerPyx Safe Word walkthrough · player-reported fix'
PROG = 2; SPEED = 1.18
TAG = 'FIX'
SAY = {"Dre'Quan": 'Dray-kwon'}
# Hooks: 1 "GTA 6 Practice on the Safe not completing? Stop cracking it again." 2 "Perfect run but nothing happens?" 3 "Stuck after Safe Word?" 4 "Nicole says perfect, story won't move?" 5 "Chapter 3 stuck at the safe" -> kept 1 (exact search words)
LINES = [('hook', 'GTA 6 Practice on the Safe not completing? Stop cracking it again.'),
 ('why', "One perfect run is enough. Choose quit, not try again. You keep the pistol and fifteen hundred dollars."),
 ('do', "Then play the other pink markers: The Missing Link, Dre'Quan, and Cooties."),
 ('end', "Wait for Karim's call. Still stuck? Load a save from before Safe Word.")]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'PRACTICE ON THE SAFE', 'y': 390, 'size': 105, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'NOT COMPLETING? FIX', 'y': 510, 'size': 80, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'vault', 'y': 880, 's': 1.1}],
 'why': [{'type': 'text', 's': '1. ONE RUN = ENOUGH', 'y': 400, 'size': 120, 'col': 'g'},
         {'type': 'text', 's': 'QUIT, NOT TRY AGAIN', 'y': 530, 'size': 80, 'col': 'y', 'delay': 1.0},
         {'type': 'text', 's': 'KEEP: PISTOL + $1,500', 'y': 650, 'size': 66, 'col': 'w', 'delay': 2.4},
         {'type': 'icon', 'name': 'vault', 'y': 940, 's': 0.9}],
 'do': [{'type': 'text', 's': '2. OTHER PINK MARKERS', 'y': 400, 'size': 105, 'col': 'y'},
        {'type': 'icon', 'name': 'menu', 'y': 680, 's': 1.0, 'rows': [('THE MISSING LINK', 'ANDREA'), ("DRE'QUAN", 'AS JASON'), ('COOTIES', 'VIDEO')], 'step': 0.7}],
 'end': [{'type': 'text', 's': "3. WAIT FOR KARIM'S CALL", 'y': 400, 'size': 100, 'col': 'g'},
         {'type': 'text', 's': 'STILL STUCK? SAVE FROM BEFORE SAFE WORD', 'y': 530, 'size': 56, 'col': 'w', 'delay': 1.3},
         {'type': 'text', 's': 'PLAYER-REPORTED FIX', 'y': 640, 'size': 44, 'col': 'gr', 'delay': 1.3}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
