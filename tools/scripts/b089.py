NAME = '089 GTA 6 autosave not working manual save fix'
SOURCE = 'VGC (autosave guide) · TheClick.gg (updated 8 Dec 2026) · patch 1.003.001 notes'
PROG = 2; SPEED = 1.16
TAG = 'FIX'
# Hooks: 1 "GTA 6 autosave didn't save your progress?" 2 "Lost hours in GTA 6? Autosave is the trap" 3 "Autosave is ONE slot" 4 "Never load an old save before you do this" 5 "GTA 6 autosave not working FIX" -> kept 1 (search words), 3 is the middle stake
LINES = [('hook', "GTA 6 autosave didn't save your progress?"),
 ('why', "It skips saves in missions, chases and fights. And loading an old save can overwrite it."),
 ('do', 'In free roam: pause, Game, Save Game, and pick an empty slot.'),
 ('end', 'Autosave is just one slot. Make your own before every mission.')]
SHOTS = {'hook': [('@r', 0)], 'why': [('@k', 0)], 'do': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'text', 's': "AUTOSAVE DIDN'T SAVE?", 'y': 390, 'size': 98, 'col': 'y', 'pop': False},
          {'type': 'text', 's': 'HOURS OF PROGRESS (IN GAME)', 'y': 510, 'size': 66, 'col': 'w', 'pop': False},
          {'type': 'icon', 'name': 'poof', 'y': 860, 's': 1.1}],
 'why': [{'type': 'text', 's': 'NO AUTOSAVE IN:', 'y': 400, 'size': 120, 'col': 'r'},
         {'type': 'chips', 'items': ['MISSIONS', 'CHASES', 'FIGHTS'], 'y': 590, 'size': 70, 'step': 0.6},
         {'type': 'text', 's': 'OLD SAVE LOADED = AUTOSAVE GONE', 'y': 760, 'size': 56, 'col': 'w', 'delay': 2.6}],
 'do': [{'type': 'icon', 'name': 'menu', 'y': 520, 's': 1.0, 'rows': [('FREE ROAM', ''), ('PAUSE', 'GAME'), ('SAVE GAME', ''), ('EMPTY SLOT', 'SAVE')], 'step': 0.7}],
 'end': [{'type': 'text', 's': 'AUTOSAVE = 1 SLOT', 'y': 400, 'size': 120, 'col': 'y'},
         {'type': 'text', 's': 'SAVE BEFORE EVERY MISSION', 'y': 540, 'size': 74, 'col': 'g', 'delay': 1.4}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
