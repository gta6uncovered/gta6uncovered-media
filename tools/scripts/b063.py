NAME = '063 GTA 6 lose all cash when wasted'
SOURCE = 'GTABase · allthings.how · PC Gamer · BLS Q3 2026 ($1,232 a week)'
PROG = 0; SPEED = 1.18
TAG = 'WARNING'
# Hooks: 1 "GTA 6 lets you carry twenty thousand dollars. Don't." 2 "You lose ALL your cash when you die in GTA 6" 3 "Stop walking around with $20K in GTA 6" 4 "One death = 16 weeks of pay" 5 "Do this before every GTA 6 shootout" -> kept 1 (number + warning)
LINES = [('hook', "GTA 6 lets you carry twenty thousand dollars. Don't."),
 ('danger', 'Get wasted or busted once, and all the cash in your pocket is gone. Plus a bank fee.'),
 ('math', "That's sixteen weeks of real US pay, lost in one second."),
 ('end', 'Any ATM takes your cash. Deposit first. Then start trouble.')]
SHOTS = {'hook': [('@k', 0)], 'danger': [('@r', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$20,000', 'y': 410, 'size': 220, 'col': 'g', 'pop': False},
          {'type': 'text', 's': 'IN YOUR POCKET (GAME MAX)', 'y': 570, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'wallet', 'y': 950, 's': 1.15}],
 'danger': [{'type': 'text', 's': 'WASTED?', 'y': 400, 'size': 180, 'col': 'r'},
            {'type': 'text', 's': 'YOU LOSE ALL OF IT', 'y': 550, 'size': 86, 'col': 'w', 'delay': 0.4},
            {'type': 'icon', 'name': 'wallet', 'y': 1000, 's': 1.0, 'empty': 1},
            {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'fly': 1}],
 'math': [{'type': 'text', 's': '16 WEEKS', 'y': 450, 'size': 210, 'col': 'y'},
          {'type': 'text', 's': 'OF REAL PAY, GONE ($1,232/WEEK)', 'y': 620, 'size': 62, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'wallet', 'y': 980, 's': 1.0}],
 'end': [{'type': 'text', 's': 'ATM FIRST', 'y': 430, 'size': 190, 'col': 'g'},
         {'type': 'text', 's': 'THEN START TROUBLE', 'y': 580, 'size': 80, 'col': 'w', 'delay': 1.6},
         {'type': 'icon', 'name': 'atm', 'y': 980, 's': 1.1}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
