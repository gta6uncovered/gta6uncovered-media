NAME = '062 GTA 6 ATM hour vs real pay'
SOURCE = 'KeenGamer · Conquest Capped (3 Dec 2026), reported by guides · BLS Q3 2026 ($1,232 / 40 h)'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "One hour of ATM jobs in GTA 6 pays about a hundred thousand dollars." 2 "GTA 6 pays $100K an hour" 3 "Your hourly pay vs GTA 6" 4 "The best hourly job in GTA 6" 5 "1 GTA hour = 18 months of work" -> kept 1
LINES = [('hook', 'One hour of ATM jobs in GTA 6 pays about a hundred thousand dollars.'),
 ('danger', 'But rip one off the wall, and the alarm brings the cops.'),
 ('math', 'A real US worker makes about thirty one dollars an hour.'),
 ('end', 'So one hour in the game is a year and a half of real work. Genius, or broken?')]
SHOTS = {'hook': [('@b', 0)], 'danger': [('@r', 0)], 'math': [('@k', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$100,000', 'y': 410, 'size': 220, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'PER HOUR, ATM JOBS (IN GAME)', 'y': 570, 'size': 68, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'atm', 'y': 960, 's': 1.15}],
 'danger': [{'type': 'text', 's': 'ALARM!', 'y': 430, 'size': 210, 'col': 'r'},
            {'type': 'icon', 'name': 'atm', 'y': 860, 's': 1.0, 'shake': 1},
            {'type': 'icon', 'name': 'siren', 'y': 1240, 's': 0.8, 'delay': 0.3}],
 'math': [{'type': 'text', 's': '$31 / HOUR', 'y': 430, 'size': 190, 'col': 'y'},
          {'type': 'text', 's': 'REAL US MEDIAN, FULL TIME (BLS)', 'y': 590, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'n': 1}],
 'end': [{'type': 'text', 's': '1.5 YEARS', 'y': 450, 'size': 210, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL WORK = 1 GTA HOUR', 'y': 630, 'size': 72, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'atm', 'y': 1010, 's': 0.95, 'delay': 0.5}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
