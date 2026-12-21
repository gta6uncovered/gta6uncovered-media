NAME = '077 GTA 6 Raul not calling fix'
SOURCE = 'MagGTA (19 Dec 2026) · GTA Culture (16 Dec) · TposeGaming · player-reported, not official'
PROG = 2; SPEED = 1.22
TAG = 'FIX'
# Hooks: 1 "GTA 6 Raul not calling? Four things to check." 2 "Stuck at 72% in GTA 6?" 3 "Chapter 4 stuck? No call from Raul?" 4 "Waiting for Raul's call for days?" 5 "This GTA 6 bug is not fixed" -> kept 1 (exact search words)
LINES = [('hook', 'GTA 6 Raul not calling in Chapter 4? Check these four things.'),
 ('list', "Pay Abe's seventy five thousand. Finish all three of Yasmani's jewelry jobs."),
 ('do', "Answer everything on Lucia's phone. Then play as Lucia, alone, for a day or two."),
 ('end', 'Last: new save slot, close the game fully, and reload. It worked for some players.')]
SHOTS = {'hook': [('@r', 0)], 'list': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'RAUL NOT CALLING?', 'y': 390, 'size': 125, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'GTA 6 CHAPTER 4: 4 CHECKS', 'y': 510, 'size': 76, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'phone', 'y': 900, 's': 1.05}],
 'list': [{'type': 'text', 's': '1 + 2', 'y': 390, 'size': 130, 'col': 'y'},
          {'type': 'icon',
           'name': 'menu',
           'y': 610,
           's': 1.0,
           'rows': [("PAY ABE'S FEE", '$75,000'), ('JEWELRY JOB 1', 'DONE?'), ('JEWELRY JOB 2', 'DONE?'), ('JEWELRY JOB 3', 'DONE?')],
           'step': 0.9}],
 'do': [{'type': 'text', 's': '3. LUCIA, ALONE', 'y': 410, 'size': 140, 'col': 'y'},
        {'type': 'text', 's': 'ANSWER EVERY TEXT + CALL', 'y': 540, 'size': 72, 'col': 'w', 'delay': 0.4},
        {'type': 'icon', 'name': 'phone', 'y': 900, 's': 1.0, 'who': 'LUCIA', 'msg': '0 UNREAD'}],
 'end': [{'type': 'text', 's': '4. NEW SAVE, FULL RESTART', 'y': 400, 'size': 100, 'col': 'g'},
         {'type': 'text', 's': 'PLAYER-REPORTED, NOT OFFICIAL', 'y': 505, 'size': 58, 'col': 'gr', 'delay': 0.6},
         {'type': 'icon', 'name': 'phone', 'y': 900, 's': 1.05, 'ring': 1, 'delay': 0.6}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
