NAME = '080 GTA 6 register cheap car loss'
SOURCE = 'AllThingsHow + XboxPlay Hamlet Pay n Spray prices (Dec 2026) · our math'
PROG = 0; SPEED = 1.14
TAG = 'WARNING'
SAY = {"Pay 'n' Spray": 'pay and spray'}
# Hooks: 1 "In GTA 6, keeping this car costs more than the car." 2 "$4,000 to keep a $1,100 car" 3 "Don't register cheap cars in GTA 6" 4 "You lose $2,900 the second you register it" 5 "Keep it or sell it?" -> kept 1 (loss, the answer comes at the end)
LINES = [('hook', 'In GTA 6, keeping this car costs more than the car.'),
 ('fee', "Register a Bravado Dorado at Pay 'n' Spray: four thousand dollars, in game."),
 ('sell', 'Sell it instead: eleven hundred.'),
 ('end', "Register it, and you're down twenty nine hundred. Sell the cheap ones. Keep only cars worth more than the fee.")]
SHOTS = {'hook': [('@r', 0)], 'fee': [('@b', 0)], 'sell': [('@g', 0)], 'end': [('@k', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'KEEP IT = LOSE MONEY', 'y': 390, 'size': 110, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'GTA 6: THE $1,100 CAR TRAP', 'y': 510, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'car', 'y': 860, 's': 1.15, 'col': (245, 190, 40)}],
 'fee': [{'type': 'receipt', 'title': 'HAMLET PAY N SPRAY (IN GAME)', 'y': 420, 'rows': [('Bravado Dorado', 'register'), ('New plates + papers', '')], 'tl': 'FEE', 'total': '$4,000', 'step': 0.5},
         {'type': 'icon', 'name': 'car', 'y': 900, 's': 1.1, 'col': (245, 190, 40), 'delay': 1.0}],
 'sell': [{'type': 'text', 's': 'SELL IT: $1,100', 'y': 420, 'size': 140, 'col': 'g'},
          {'type': 'icon', 'name': 'cash', 'y': 820, 's': 1.15}],
 'end': [{'type': 'text', 's': '-$2,900', 'y': 430, 'size': 230, 'col': 'r'},
         {'type': 'text', 's': 'SELL CHEAP ONES', 'y': 610, 'size': 100, 'col': 'y', 'delay': 2.2},
         {'type': 'text', 's': 'KEEP ONLY CARS WORTH MORE THAN THE FEE', 'y': 730, 'size': 54, 'col': 'w', 'delay': 3.0}]}
IMPACTS = [('hook', 0.3), ('end', 0.1)]
TICKS = []
DROP = 'end'
