NAME = '091 GTA 6 do you lose money when you die'
SOURCE = 'AllThingsHow (death tests, 15 Dec 2026) · GameBrief (cash, stash, BuckMe) · GTABase'
PROG = 2; SPEED = 1.14
TAG = 'FIX'
# Hooks: 1 "Do you lose money when you die in GTA 6? Yes. Twice." 2 "Dying in GTA 6 empties your pocket AND your bank" 3 "Wasted = up to $20,000 gone" 4 "Where to keep money in GTA 6 so you never lose it" 5 "The bank fee nobody told you about" -> kept 1 (exact search words), 3 on frame 1
LINES = [('hook', 'Do you lose money when you die in GTA 6? Yes. Twice.'),
 ('cash', 'All your pocket cash, up to twenty thousand. Then a fee from your BuckMe bank.'),
 ('fee', 'In one guide\'s test, about three thousand four hundred dollars.'),
 ('end', 'The fix: keep big money in your safehouse stash. It stayed untouched.')]
SAY = {'BuckMe': 'buck me'}
SHOTS = {'hook': [('@r', 0)], 'cash': [('@k', 0)], 'fee': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$20,000', 'y': 400, 'size': 220, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'LOST WHEN YOU DIE? (IN GAME)', 'y': 570, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'wallet', 'y': 870, 's': 1.15}],
 'cash': [{'type': 'text', 's': 'LOSS 1: POCKET CASH', 'y': 400, 'size': 100, 'col': 'r'},
          {'type': 'text', 's': 'LOSS 2: BUCKME FEE', 'y': 540, 'size': 100, 'col': 'r', 'delay': 1.6},
          {'type': 'icon', 'name': 'atm', 'y': 920, 's': 1.0, 'delay': 1.6}],
 'fee': [{'type': 'receipt', 'title': 'BUCKME, AFTER DYING (TESTED)', 'y': 400, 'rows': [('Bank balance', '$455,973'), ('Death fee', '-$3,419')], 'tl': 'GONE', 'total': '$3,419', 'step': 0.5}],
 'end': [{'type': 'text', 's': 'STASH = $0 LOST', 'y': 410, 'size': 140, 'col': 'g'},
         {'type': 'text', 's': 'KEEP BIG MONEY IN YOUR SAFEHOUSE', 'y': 550, 'size': 62, 'col': 'w', 'delay': 0.8},
         {'type': 'icon', 'name': 'vault', 'y': 900, 's': 1.0}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
