NAME = '059 GTA 6 Online summer 2027 vs GTA 5 wait'
SOURCE = 'Kotaku via Dexerto (9 Dec 2026) + Digital Trends (10 Dec 2026) · GTA Online launch 1 Oct 2013 (Wikipedia)'
PROG = 1; SPEED = 1.18
TAG = 'OUR MATH'
# Hooks: 1 "GTA 6 Online won't come before summer 2027, a new report says." 2 "Still waiting for GTA 6 Online?" 3 "GTA 5 Online took 14 days. GTA 6?" 4 "GTA 6 Online is 15x later" 5 "When is GTA 6 Online?" -> kept 1 (thing fans WANT, rule 12b; 'report' label) + 4 as ratio ending
LINES = [
    ("hook", "GTA 6 Online? Not before summer twenty seven, says a new report."),
    ("real", "GTA 5 Online launched just fourteen days after GTA 5."),
    ("math", "GTA 6 launched November nineteenth. Summer is over two hundred days later."),
    ("end", "Fourteen days then. Two hundred plus now. Fifteen times longer. Worth the wait?"),
]
SHOTS = {"hook": [("@b", 0)], "real": [("@k", 0)], "math": [("@b", 0)], "end": [("@r", 0)]}
CARDS = {
    "hook": [dict(type='text', s='SUMMER 2027', y=430, size=190, col='y', pop=False), dict(type='text', s='GTA 6 ONLINE, AT THE EARLIEST (REPORT)', y=590, size=60)],
    "real": [dict(type='text', s='14 DAYS', y=450, size=220, col='g'), dict(type='text', s='GTA 5 TO GTA ONLINE (2013)', y=630, size=70, delay=0.3)],
    "math": [dict(type='bars', vmax=214, y=420, gap=0.9, items=[('GTA 5 (2013)', 14, 'g', '14 DAYS'), ('GTA 6 (EARLIEST)', 214, 'r', '214+ DAYS')])],
    "end": [dict(type='text', s='15x', y=470, size=280, col='y'), dict(type='text', s='LONGER. WORTH THE WAIT?', y=660, size=74, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
