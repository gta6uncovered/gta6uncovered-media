NAME = '085 GTA 6 free PC download sites warning'
SOURCE = 'GTABOOM (DomainTools 18 Dec, Gridinsoft, Malwarebytes, Huntress 10 Dec) · GTA Intel'
PROG = 2; SPEED = 1.18
TAG = 'WARNING'
# Hooks: 1 "GTA 6 free on PC? Security researchers tested those sites." 2 "Don't click 'GTA 6 free download'" 3 "GTA 6 free on PC? Here's what you really get" 4 "There is no GTA 6 PC version yet" 5 "The free GTA 6 site wants your password" -> kept 1 (search words, loop stays open until beat 2)
LINES = [('hook', 'GTA 6 free on PC? Researchers tested those sites.'),
 ('none', 'Not one gave the game. Surveys, and a fake Google sign-in.'),
 ('worse', 'Fake GitHub installers steal passwords and crypto wallets.'),
 ('end', 'GTA 6 is PS5 and Xbox only. Seventy nine ninety nine. Free is the trap.')]
SHOTS = {'hook': [('@r', 0)], 'none': [('@k', 0)], 'worse': [('@r', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': 'GTA 6 FREE ON PC?', 'y': 390, 'size': 115, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'RESEARCHERS TESTED THE SITES', 'y': 510, 'size': 64, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'wallet', 'y': 860, 's': 1.1}],
 'none': [{'type': 'text', 's': 'GAMES DELIVERED: 0', 'y': 400, 'size': 110, 'col': 'r'},
          {'type': 'chips', 'items': ['SURVEYS', 'FAKE GOOGLE LOGIN'], 'y': 600, 'size': 64, 'step': 0.9}],
 'worse': [{'type': 'text', 's': 'FAKE INSTALLERS', 'y': 400, 'size': 120, 'col': 'r'},
           {'type': 'chips', 'items': ['PASSWORDS', 'CRYPTO WALLETS'], 'y': 580, 'size': 64, 'step': 0.8},
           {'type': 'icon', 'name': 'siren', 'y': 900, 's': 1.0, 'delay': 0.6}],
 'end': [{'type': 'text', 's': 'PS5 + XBOX ONLY', 'y': 400, 'size': 120, 'col': 'g'},
         {'type': 'text', 's': '$79.99', 'y': 600, 'size': 200, 'col': 'y', 'delay': 1.2},
         {'type': 'text', 's': 'FREE = THE TRAP', 'y': 780, 'size': 90, 'col': 'r', 'delay': 2.6}]}
IMPACTS = [('hook', 0.3), ('none', 0.15), ('end', 2.6)]
TICKS = []
DROP = 'end'
