NAME = '064 GTA 6 vault vs real bank robbery'
SOURCE = 'Conquest Capped (11 Dec 2026) · FBI Crime in the US 2019 · 18 U.S.C. 2113(a) · BLS Q3 2026'
PROG = 1; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "GTA 6's best bank vault pays two hundred five thousand dollars. Real life?" 2 "A real bank robbery pays $4,213" 3 "The worst paid job in America" 4 "GTA 6 lied to you about bank robbery" 5 "20 years for 3 weeks of pay" -> kept 1, 5 is the payoff
LINES = [('hook', "GTA 6's best bank vault pays two hundred five thousand dollars. And real life?"),
 ('real', 'The FBI says the average bank robbery takes just forty two hundred.'),
 ('danger', 'And it can cost you up to twenty years in prison.'),
 ('end', 'Twenty years, for about three weeks of normal pay. Worst job ever?')]
SHOTS = {'hook': [('@k', 0)], 'real': [('@b', 0)], 'danger': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$205,000', 'y': 410, 'size': 220, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'ONE GTA 6 VAULT (IN GAME)', 'y': 570, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'vault', 'y': 950, 's': 1.0}],
 'real': [{'type': 'text', 's': '$4,213', 'y': 430, 'size': 230, 'col': 'y'},
          {'type': 'text', 's': 'AVERAGE REAL BANK ROBBERY (FBI)', 'y': 590, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'n': 1}],
 'danger': [{'type': 'text', 's': '20 YEARS', 'y': 420, 'size': 210, 'col': 'r'},
            {'type': 'text', 's': 'MAXIMUM PRISON TERM (US LAW)', 'y': 580, 'size': 64, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'bars', 'y': 930, 's': 1.1}],
 'end': [{'type': 'text', 's': '3 WEEKS OF PAY', 'y': 420, 'size': 140, 'col': 'y', 'delay': 0.5},
         {'type': 'text', 's': 'FOR UP TO 20 YEARS', 'y': 550, 'size': 84, 'col': 'r', 'delay': 0.8},
         {'type': 'icon', 'name': 'bars', 'y': 920, 's': 1.0}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
