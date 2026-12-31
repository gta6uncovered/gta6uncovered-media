NAME = '097 GTA 6 BuckMe full pending payments fix'
SOURCE = 'Rockstar Support: Cannot put any more money in my BuckMe account (19 Nov 2026) · GameBrief (limits)'
PROG = 2; SPEED = 1.16
TAG = 'FIX'
# Hooks: 1 "BuckMe full in GTA 6? Your checking starts at fifteen thousand." 2 "GTA 6 can't put money in the bank? FIX" 3 "Where did my GTA 6 money go?" 4 "Your heist money is pending, not lost" 5 "The $15,000 bank limit" -> kept 1, YouTube title = 2 (search words)
LINES = [('hook', 'BuckMe full in GTA 6? Your checking starts at fifteen thousand.'),
 ('why', "Extra payments wait as pending. Rockstar says they're not lost."),
 ('do', 'The limit rises with the story. Keep playing main missions and hit the Family Savings goals.'),
 ('end', 'Until then, put cash in your safehouse stash. Not in your pocket.')]
SAY = {'BuckMe': 'buck me'}
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$15,000', 'y': 400, 'size': 230, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'BUCKME FULL? (IN GAME)', 'y': 570, 'size': 76, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'atm', 'y': 980, 's': 1.0}],
 'why': [{'type': 'stamp', 'l1': 'EXTRA PAYMENTS', 'l2': 'PENDING, NOT LOST', 'y': 520, 'col': 'a'},
         {'type': 'text', 's': 'ROCKSTAR SUPPORT, 19 NOV', 'y': 760, 'size': 56, 'col': 'gr', 'delay': 1.6}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('MAIN MISSIONS', ''), ('FAMILY SAVINGS', 'GOALS'), ('LIMIT GOES UP', ''), ('PENDING', 'PAID')], 'step': 0.7}],
 'end': [{'type': 'text', 's': 'STASH IT', 'y': 400, 'size': 180, 'col': 'g'},
         {'type': 'text', 's': 'POCKET CASH = LOST IF WASTED', 'y': 560, 'size': 66, 'col': 'r', 'delay': 1.4},
         {'type': 'icon', 'name': 'vault', 'y': 900, 's': 1.0}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
