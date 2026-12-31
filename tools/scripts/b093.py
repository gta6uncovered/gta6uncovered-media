NAME = '093 GTA 6 hot dog stash bag money glitch'
SOURCE = 'PowerUp Gaming (28 Dec 2026) · Cosmic Book News (30 Dec 2026) · player reports, may be patched'
PROG = 2; SPEED = 1.20
TAG = 'TRICK'
# Hooks: 1 "Two hot dogs. Eight dollars. Players turned one GTA 6 stash bag into a hundred and twenty thousand." 2 "GTA 6 money glitch after the patch" 3 "The hot dog glitch Rockstar missed" 4 "$8 -> $120,000" 5 "Do this before the next patch" -> kept 1, YouTube title = 2 (search words)
LINES = [('hook', 'Two hot dogs, eight dollars. Players turned one GTA 6 stash bag into a hundred twenty grand.'),
 ('where', 'Emerald Springs. Hot dog cart, wooden ramp, fenced triangle.'),
 ('do', 'Back to the rail. Drop the bag behind you, turn, pick it up. Repeat.'),
 ('end', 'If you bend down, it failed. Near the cap it resets. Sell, start small.')]
SHOTS = {'hook': [('@r', 0)], 'where': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '$120,000', 'y': 400, 'size': 220, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'BAG FROM $8 OF HOT DOGS (IN GAME)', 'y': 570, 'size': 64, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'cash', 'y': 870, 's': 1.15}],
 'where': [{'type': 'text', 's': 'EMERALD SPRINGS', 'y': 400, 'size': 120, 'col': 'y'},
           {'type': 'chips', 'items': ['HOT DOG CART', 'WOODEN RAMP', 'FENCED TRIANGLE'], 'y': 580, 'size': 60, 'step': 0.9}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('BACK TO RAIL', ''), ('DROP BAG', 'BEHIND'), ('TURN CAMERA', ''), ('PICK UP', 'REPEAT')], 'step': 0.7}],
 'end': [{'type': 'text', 's': 'BENT DOWN = FAILED', 'y': 400, 'size': 110, 'col': 'r'},
         {'type': 'text', 's': 'SELL BEFORE THE RESET', 'y': 560, 'size': 96, 'col': 'g', 'delay': 1.6},
         {'type': 'text', 's': 'PLAYER-REPORTED. MAY GET PATCHED.', 'y': 700, 'size': 50, 'col': 'gr', 'delay': 2.4}]}
IMPACTS = [('hook', 0.3), ('end', 1.6)]
TICKS = []
DROP = 'end'
