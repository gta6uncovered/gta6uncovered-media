NAME = '068 Xbox GTA 6 achievement suspension fix'
SOURCE = 'Xbox Support via VGC (14 Dec 2026) · GamesRadar (15 Dec 2026)'
PROG = 2; SPEED = 1.18
TAG = 'FIX'
# Hooks: 1 "On Xbox? One GTA 6 achievement can get you suspended for two days." 2 "Turn this Xbox setting off before you finish GTA 6 Chapter 2" 3 "Xbox is banning GTA 6 players" 4 "Trolls are reporting GTA 6 players" 5 "Suspended on Xbox for playing GTA 6?" -> kept 1
LINES = [('hook', 'On Xbox? One GTA 6 achievement can get you suspended for two days.'),
 ('why', 'Its name has swear words. Xbox shares it automatically, and people report you.'),
 ('news', "Xbox says it's fixed. On December fifteenth, a reporter got hit again."),
 ('end', 'So open settings, preferences, activity feed. Turn automatic sharing off.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'news': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': '2-DAY SUSPENSION', 'y': 400, 'size': 120, 'col': 'r', 'pop': False},
          {'type': 'text', 's': 'XBOX + GTA 6: ONE ACHIEVEMENT', 'y': 530, 'size': 64, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'bars', 'y': 900, 's': 1.1}],
 'why': [{'type': 'chips', 'items': ['SWEAR WORDS IN NAME', 'AUTO-SHARED', 'REPORTED'], 'y': 440, 'step': 0.8, 'bg': 'r'}, {'type': 'icon', 'name': 'siren', 'y': 1000, 's': 1.1, 'delay': 0.5}],
 'news': [{'type': 'text', 's': '14 DEC: "FIXED"', 'y': 430, 'size': 120, 'col': 'g'},
          {'type': 'text', 's': '15 DEC: AGAIN', 'y': 620, 'size': 140, 'col': 'r', 'delay': 1.7},
          {'type': 'icon', 'name': 'siren', 'y': 980, 's': 1.1, 'delay': 1.7}],
 'end': [{'type': 'text', 's': 'TURN THIS OFF', 'y': 390, 'size': 130, 'col': 'y'},
         {'type': 'icon', 'name': 'menu', 'y': 620, 's': 1.0, 'rows': [('SETTINGS', ''), ('PREFERENCES', ''), ('ACTIVITY FEED', ''), ('SHARE ACHIEVEMENTS', 'OFF')], 'step': 0.5}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
