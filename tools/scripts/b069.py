NAME = '069 GTA 6 before Tourist Trap save money'
SOURCE = 'GTABase · Rare Thief · Conquest Capped (3 Dec 2026) · Beebom'
PROG = 0; SPEED = 1.18
TAG = 'WARNING'
# Hooks: 1 "GTA 6: do not start Tourist Trap yet. It wipes your money." 2 "Lost all your money after Chapter 1?" 3 "Do this before Tourist Trap in GTA 6" 4 "GTA 6 takes your cash after this mission" 5 "The only safe place for your money" -> kept 1 (exact mission name = search)
LINES = [('hook', "Don't start Tourist Trap in GTA 6 yet. That mission wipes your money."),
 ('list', 'Pocket cash, BuckMe checking, even the floor stash. All gone. Only Family Savings survives.'),
 ('do', 'So move five thousand into Family Savings first.'),
 ('end', "You can't withdraw it, but it counts toward your perks. Then press start.")]
SHOTS = {'hook': [('@r', 0)], 'list': [('@k', 0)], 'do': [('@g', 0)], 'end': [('@b', 0)]}
CARDS = {'hook': [{'type': 'stamp', 'l1': 'TOURIST TRAP?', 'l2': 'NOT YET', 'y': 470, 'col': 'r'},
          {'type': 'text', 's': 'IT WIPES YOUR MONEY', 'y': 690, 'size': 84, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'wallet', 'y': 1060, 's': 1.0, 'empty': 1},
          {'type': 'icon', 'name': 'cash', 'y': 960, 's': 1.1, 'fly': 1}],
 'list': [{'type': 'text', 's': 'WHAT YOU LOSE', 'y': 400, 'size': 110, 'col': 'y'},
          {'type': 'icon', 'name': 'keeplose', 'y': 610, 's': 1.0, 'lose': ['POCKET CASH', 'BUCKME CHECKING', 'FLOOR STASH'], 'keep': ['FAMILY SAVINGS'], 'gap': 2.6}],
 'do': [{'type': 'text', 's': '$5,000', 'y': 420, 'size': 230, 'col': 'g'},
        {'type': 'text', 's': 'INTO FAMILY SAVINGS FIRST', 'y': 590, 'size': 74, 'col': 'w', 'delay': 0.3},
        {'type': 'icon', 'name': 'piggy', 'y': 980, 's': 1.1}],
 'end': [{'type': 'text', 's': 'NO WITHDRAWALS', 'y': 410, 'size': 110, 'col': 'r'},
         {'type': 'text', 's': 'BUT IT COUNTS TOWARD PERKS', 'y': 530, 'size': 68, 'col': 'g', 'delay': 1.2},
         {'type': 'icon', 'name': 'piggy', 'y': 920, 's': 1.1}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
