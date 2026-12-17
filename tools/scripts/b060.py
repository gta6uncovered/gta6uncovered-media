NAME = '060 GTA 6 all 8 vaults vs real pay'
SOURCE = 'Conquest Capped (11 Dec 2026) · timesaver.gg · BLS Q3 2026 · top of each payout range'
PROG = 0; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "Rob all eight GTA 6 bank vaults and you make up to 1.23 million dollars." 2 "GTA 6 has $1.23M sitting in 8 vaults" 3 "How long would YOU work for all 8 GTA 6 vaults?" 4 "19 years of work vs 8 vaults" 5 "The full GTA 6 bank run" -> kept 1 (big in-game price frame 1), 4 is the payoff
LINES = [('hook', 'Rob all eight GTA 6 bank vaults, and you make up to one point two three million dollars.'),
 ('danger', 'But each one gives you four stars, the moment you take the money.'),
 ('math', "A real US worker makes about twelve hundred a week. That's the median."),
 ('end', 'So that one bank run is nineteen years of real pay.')]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$1,230,000', 'y': 410, 'size': 200, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'ALL 8 BANK VAULTS (IN GAME, MAX)', 'y': 560, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'vaults8', 'y': 960, 's': 1.0}],
 'danger': [{'type': 'text', 's': '4 STARS', 'y': 420, 'size': 190, 'col': 'r'},
            {'type': 'text', 's': 'THE MOMENT YOU TAKE IT', 'y': 570, 'size': 70, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'stars', 'y': 760, 's': 1.0},
            {'type': 'icon', 'name': 'siren', 'y': 1080, 's': 1.1, 'delay': 0.3}],
 'math': [{'type': 'text', 's': '$1,232 / WEEK', 'y': 430, 'size': 150, 'col': 'y'},
          {'type': 'text', 's': 'REAL US MEDIAN, FULL TIME (BLS)', 'y': 580, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'n': 3}],
 'end': [{'type': 'text', 's': '19 YEARS', 'y': 450, 'size': 220, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL PAY = 8 VAULTS', 'y': 640, 'size': 74, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'vault', 'y': 1010, 's': 0.95, 'delay': 0.5}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
