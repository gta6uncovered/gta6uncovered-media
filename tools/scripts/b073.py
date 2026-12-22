NAME = '073 GTA 6 lawyer bill vs real'
SOURCE = 'GTABOOM (18 Dec 2026) · TheClick.gg (8 Dec) · US Courts: Gideon v. Wainwright · BLS Q3 2026'
PROG = 0; SPEED = 1.12
TAG = 'REAL COST'
# Hooks: 1 "GTA 6's lawyer charges you $75,000. Then he comes back." 2 "Never call this lawyer in GTA 6" 3 "$225,000 for a lawyer?" 4 "The biggest robbery in GTA 6 is the lawyer" 5 "3.5 years of pay for one lawyer" -> kept 1, 5 is the payoff
LINES = [('hook', 'The lawyer in GTA 6 charges you seventy five thousand dollars.'),
 ('danger', 'Then he wants another hundred and fifty thousand.'),
 ('real', "In a real criminal case, if you can't pay, the court gives you a lawyer. That rule came from Florida."),
 ('end', "In the game? That's three and a half years of real pay.")]
SHOTS = {'hook': [('t2', 50.3), ('@k', 0)], 'danger': [('@r', 0)], 'real': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$75,000', 'y': 410, 'size': 230, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'LAWYER BILL (IN GAME)', 'y': 575, 'size': 78, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'gavel', 'y': 930, 's': 1.15}],
 'danger': [{'type': 'text', 's': '+ $150,000', 'y': 430, 'size': 190, 'col': 'r'},
            {'type': 'text', 's': 'BILL NUMBER TWO', 'y': 580, 'size': 80, 'col': 'w', 'delay': 0.3},
            {'type': 'icon', 'name': 'cash', 'y': 930, 's': 1.15, 'delay': 0.4}],
 'real': [{'type': 'text', 's': "CAN'T PAY?", 'y': 420, 'size': 170, 'col': 'y'},
          {'type': 'text', 's': 'THE COURT APPOINTS A LAWYER', 'y': 560, 'size': 68, 'col': 'w', 'delay': 0.9},
          {'type': 'text', 's': 'GIDEON v. WAINWRIGHT, FLORIDA, 1963', 'y': 650, 'size': 50, 'col': 'gr', 'delay': 2.6},
          {'type': 'icon', 'name': 'gavel', 'y': 960, 's': 1.05}],
 'end': [{'type': 'text', 's': '3.5 YEARS', 'y': 430, 'size': 210, 'col': 'y'},
         {'type': 'text', 's': 'OF REAL PAY = $225,000', 'y': 600, 'size': 74, 'col': 'w', 'delay': 0.4},
         {'type': 'icon', 'name': 'gavel', 'y': 940, 's': 1.1}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
