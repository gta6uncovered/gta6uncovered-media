NAME = '087 GTA 6 wont start offline PS5 license fix'
SOURCE = 'GTABOOM (21 Dec 2026) · PlayStation Support: Console Sharing and Offline Play · Shacknews (Xbox home console)'
PROG = 2; SPEED = 1.18
TAG = 'FIX'
# Hooks: 1 "GTA 6 won't start offline? One player at sea got locked out." 2 "Your $79.99 game, locked at sea" 3 "Can't verify your license? GTA 6 fix" 4 "Taking your PS5 on holiday? Do this first" 5 "Turn this on before you go offline" -> kept 1 + 2 on frame 1 (search phrase + price tag)
LINES = [('hook', "GTA 6 won't start offline? One player at sea got locked out."),
 ('why', "His PS5 couldn't verify the license. One setting was off."),
 ('do', 'Online first: Settings, Users and Accounts, Other, Console Sharing. Enable.'),
 ('end', 'Launch it once online. On Xbox, set it as your home Xbox.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': "WON'T START OFFLINE?", 'y': 390, 'size': 100, 'col': 'y', 'pop': False},
          {'type': 'text', 's': '$79.99 GAME, LOCKED (PS5)', 'y': 510, 'size': 70, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'palm', 'y': 1010, 's': 0.85}],
 'why': [{'type': 'text', 's': 'LICENSE CHECK FAILED', 'y': 400, 'size': 96, 'col': 'r'},
         {'type': 'chips', 'items': ['NO INTERNET', 'SETTING OFF'], 'y': 600, 'size': 70, 'step': 0.8}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('SETTINGS', ''), ('USERS + ACCOUNTS', ''), ('OTHER', ''), ('CONSOLE SHARING', 'ENABLE')], 'step': 0.9}],
 'end': [{'type': 'text', 's': 'PLAY OFFLINE', 'y': 400, 'size': 140, 'col': 'g'},
         {'type': 'text', 's': 'XBOX: MAKE IT YOUR HOME XBOX', 'y': 540, 'size': 62, 'col': 'w', 'delay': 1.3},
         {'type': 'icon', 'name': 'stars', 'y': 880, 's': 1.0, 'delay': 2.4}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
