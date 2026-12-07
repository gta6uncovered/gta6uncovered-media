NAME = '049 GTA 6 Game Awards pick a side'
SOURCE = 'VGC / Wccftech (Nov 2026) · GamesRadar (TGA 2018 results)'
PROG = 1; SPEED = 1.18
TAG = 'PICK A SIDE'
# Hooks: 1 "GTA 6 has eight Game Awards nominations. Rockstar's last big game still lost." 2 "Will GTA 6 win Game of the Year tonight?" 3 "Red Dead 2 lost. Will GTA 6?" 4 "8 nominations, 1 trophy that matters" 5 "The record GTA 6 can't break" -> kept 1 (number + twist + debate)
LINES = [
    ("hook", "GTA 6 has eight Game Awards nominations. Rockstar's last big game still lost."),
    ("past", "Red Dead 2, in twenty eighteen: four awards. Game of the Year? God of War."),
    ("math", "The record is nine wins. GTA 6 can win eight, at most."),
    ("end", "Tonight in L A. Does GTA 6 take Game of the Year? Yes or no."),
]
SHOTS = {"hook": [("t2", 153.0, 1.9), ("@k", 0)], "past": [("@k", 0)], "math": [("@b", 0)], "end": [("t3", 60.0, 1.9)]}
CARDS = {
    "hook": [dict(type='text', s='8 NOMINATIONS', y=430, size=170, col='y', pop=False), dict(type='text', s='GTA 6 · THE GAME AWARDS', y=600, size=76)],
    "past": [dict(type='chips', items=['RDR2 · 2018', '4 AWARDS', 'GOTY: LOST'], y=440, step=0.45, bg='r')],
    "math": [dict(type='bars', vmax=9, y=400, gap=0.6, items=[('RECORD (E33, 2025)', 9, 'y', '9 WINS'), ('GTA 6 MAX', 8, 'a', '8 WINS')])],
    "end": [dict(type='stamp', l1='GAME OF THE YEAR?', l2='YES or NO', y=470, col='a')],
}
IMPACTS = [("hook", 0.3), ("past", 2.2)]
TICKS = []
DROP = "end"
