NAME = '076 GTA 6 car disappeared register'
SOURCE = 'WantedLevelGuide · HowToVideoGame · MeowDB (7 Dec 2026) · The Tab · BLS Q3 2026'
PROG = 0; SPEED = 1.12
TAG = 'WARNING'
# Hooks: 1 "Your stolen car in GTA 6 can vanish when you reload." 2 "GTA 6 car disappeared? Here is why" 3 "Do not waste your free registration" 4 "$100,000 to keep one car" 5 "GTA 6 deletes your best car" -> kept 1 (loss first)
LINES = [('hook', 'Your best stolen car in GTA 6 can vanish, the moment you reload.'),
 ('danger', 'To keep it, you must register it. And the top one costs a hundred thousand dollars.'),
 ('math', "That's a year and a half of real pay."),
 ('end', "But your first one is free, in Chapter 2. Don't waste it on a cheap car.")]
SHOTS = {'hook': [('t1', 70.3), ('@r', 0)], 'danger': [('@k', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'YOUR CAR CAN VANISH', 'y': 400, 'size': 115, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'GTA 6: NOT REGISTERED = NOT YOURS', 'y': 515, 'size': 60, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'poof', 'y': 860, 's': 1.15, 'at': 1.7}],
 'danger': [{'type': 'text', 's': 'REGISTER IT', 'y': 400, 'size': 150, 'col': 'w'},
            {'type': 'text', 's': 'UP TO $100,000 (IN GAME)', 'y': 540, 'size': 80, 'col': 'r', 'delay': 1.8},
            {'type': 'icon', 'name': 'car', 'y': 860, 's': 1.15, 'col': (60, 130, 230)}],
 'math': [{'type': 'text', 's': '1.5 YEARS', 'y': 430, 'size': 210, 'col': 'y'},
          {'type': 'text', 's': 'OF REAL PAY ($1,232/WEEK)', 'y': 600, 'size': 68, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1}],
 'end': [{'type': 'text', 's': 'FIRST ONE: FREE', 'y': 410, 'size': 140, 'col': 'g'},
         {'type': 'text', 's': 'CHAPTER 2, MOSES, NO TRACKER', 'y': 530, 'size': 66, 'col': 'w', 'delay': 0.8},
         {'type': 'icon', 'name': 'car', 'y': 860, 's': 1.15, 'col': (245, 190, 40)}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
