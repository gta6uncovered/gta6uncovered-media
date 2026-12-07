NAME = '046 Only 1 in 60 PS5 players finished GTA 6'
SOURCE = 'GGRecon / SynchPulse (28 Nov 2026) · Sony via TweakTown (39M PS5 players)'
PROG = 1; SPEED = 1.18
TAG = 'OUR MATH'
# Hooks: 1 "Only one in sixty PS5 players has finished GTA 6." 2 "38 million people haven't seen the ending" 3 "Are you in the 1.7%?" 4 "GTA 6's ending is the rarest thing in Leonida" 5 "Nobody is finishing GTA 6. Here's the math" -> kept 1 (number + affects YOU + open question)
LINES = [
    ("hook", "Only one in sixty PS5 players has finished GTA 6."),
    ("data", "Chapter one, fifty six percent. Chapter three, under ten. The final mission, one point seven."),
    ("math", "Thirty nine million played on PS5. That's about six hundred sixty thousand finishers."),
    ("end", "Thirty eight million still haven't. Have you?"),
]
SHOTS = {"hook": [("t2", 140.0, 1.9), ("@b", 0)], "data": [("@b", 0)], "math": [("@k", 0)], "end": [("t1", 22.0, 1.9), ("@k", 0)]}
CARDS = {
    "hook": [dict(type='text', s='1 IN 60', y=430, size=240, col='y', pop=False), dict(type='text', s='FINISHED GTA 6 (PS5)', y=610, size=76)],
    "data": [dict(type='bars', vmax=60, y=360, gap=0.55, items=[('CHAPTER 1', 55.7, 'g', '55.7%'), ('CHAPTER 3', 9.6, 'y', '9.6%'), ('FINAL MISSION', 1.7, 'r', '1.7%')])],
    "math": [dict(type='formula', ql='PS5 PLAYERS', q='39M', rl='x FINISHED', r='1.7%', cl='= FINISHERS (EST.)', c='~663K', y=360, step=0.6)],
    "end": [dict(type='text', s='38 MILLION', y=450, size=170, col='y'), dict(type='text', s="HAVEN'T FINISHED", y=620, size=86, delay=0.3)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = [("math", 0.2, 1.4)]
DROP = "math"
