NAME = '055 GTA 6 mission stuck fix update'
SOURCE = 'Rockstar Support: Title Update 930.087.001 notes (8 Dec 2026) · GamerFuzion'
PROG = 0; SPEED = 1.18
TAG = 'FIX'
CAP_Y = 1420
# Hooks: 1 "GTA 6 mission stuck? Power Play, Cartel Heist, or Fully Catered?" 2 "Can't flip the whiteboard in Power Play?" 3 "GTA 6 bags missing from the van?" 4 "GTA 6 crashed after Fully Catered?" 5 "Lost GTA 6 progress? Do this" -> kept 1 (problem in players' words, 3 searches in one; GTA_YT_RESCUE fix 2)
LINES = [
    ("hook", "GTA 6 mission stuck? Power Play, Cartel Heist, or Fully Catered?"),
    ("fix", "Install Rockstar's December eighth update. It fixes all three."),
    ("list", "The whiteboard flips again. The bags stay in the van. Fully Catered stops crashing."),
    ("end", "But autosave is only improved, not fixed. Save manually before every big mission."),
]
SHOTS = {"hook": [("@r", 0)], "fix": [("@b", 0)], "list": [("@k", 0)], "end": [("@g", 0)]}
CARDS = {
    "hook": [dict(type='stamp', l1='MISSION STUCK?', l2='3 FIXES', y=470, col='r')],
    "fix": [dict(type='text', s='UPDATE 930.087.001', y=430, size=100, col='y'), dict(type='text', s='8 DEC 2026 · PS5 + XBOX', y=560, size=64, delay=0.3)],
    "list": [dict(type='chips', items=['POWER PLAY: WHITEBOARD', 'CARTEL HEIST: BAGS', 'FULLY CATERED: CRASH'], y=420, step=0.55, bg='g')],
    "end": [dict(type='stamp', l1='AUTOSAVE: "IMPROVED"', l2='SAVE MANUALLY', y=480, col='a')],
}
IMPACTS = [("hook", 0.3), ("end", 0.2)]
TICKS = []
DROP = "list"
