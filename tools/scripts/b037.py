NAME = '037 Real Cost one Leonida motel room'
SOURCE = 'RLB Quarterly Cost Report Q4 2025, Miami hotel 3-star'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST · ESTIMATE'
# Hooks: 1 "Guess what one room in a Leonida roadside motel costs to build." 2 "A cheap motel room: $147K" 3 "The cheapest bed in Leonida isn't cheap" 4 "Motel vs mansion" 5 "Why motels charge $200 a night" -> kept 1 (guess-first test)
LINES = [
    ("hook", "Guess what one room in a Leonida roadside motel costs to build."),
    ("rate", "Miami three star hotel rate: three twenty to four twenty a foot."),
    ("qty", "Three fifty square feet a room, my assumption."),
    ("cost", "A hundred twelve to a hundred forty seven grand. Per room, before land. Still cheap?"),
]
SHOTS = {"hook": [("t2", 34.6, 2.3), ("t1", 19.0, 1.9)], "rate": [("t1", 27.0, 1.9)], "qty": [("t2", 153.0, 2.5)],
         "cost": [("t1", 25.0, 1.9), ("t3", 55.0, 0.9)]}
CARDS = {
    "hook": [dict(type='text', s='GUESS THE PRICE', y=420, size=130, col='y', pop=False), dict(type='text', s='ONE MOTEL ROOM', y=580, size=110, pop=False)],
    "rate": [dict(type='chips', items=['3-STAR RATE', '$320-420/SF', 'MIAMI 2025'], y=450, size=56)],
    "qty": [dict(type='text', s='350 SF', y=430, size=210, col='y'), dict(type='text', s='PER ROOM (ASSUMED)', y=600, size=84, delay=0.5)],
    "cost": [dict(type='formula', ql='ROOM', q='350 SF', rl='x RATE', r='$320-420', cl='= PER ROOM (EST.)', c='$112-147K', y=360, step=0.5)],
}
IMPACTS = [("cost", 1.1)]
TICKS = []
DROP = "cost"
