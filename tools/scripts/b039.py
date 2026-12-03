NAME = '039 Real Cost one Miami cruise terminal'
SOURCE = 'Caribbean Journal (Jan 2026) · Miami-Dade FY26-27 budget · our math'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "One cruise terminal in real Miami: three hundred forty five million dollars." 2 "This building = 4.3M copies of GTA 6" 3 "Vice City's port is the priciest place on the map" 4 "$345M to park a ship" 5 "Port or airport?" -> kept 1
LINES = [
    ("hook", "One cruise terminal in real Miami: three hundred forty five million dollars."),
    ("convert", "That's four point three million copies of GTA 6."),
    ("big", "And the whole port's plan? Three point seven five billion."),
    ("ask", "Port or airport: which part of Vice City do we price next?"),
]
SHOTS = {"hook": [("t3", 9.0, 1.9), ("t1", 23.0, 1.9)], "convert": [("t3", 4.6, 1.4)], "big": [("t1", 23.0, 1.9), ("t3", 14.0, 0.9)],
         "ask": [("t3", 55.0, 0.9), ("t1", 36.0, 0.9)]}
CARDS = {
    "hook": [dict(type='text', s='$345,000,000', y=430, size=170, col='y', pop=False), dict(type='text', s='ONE CRUISE TERMINAL', y=600, size=90, delay=0.4)],
    "convert": [dict(type='formula', ql='TERMINAL G', q='$345M', rl='÷ GTA 6 PRICE', r='$79.99', cl='= COPIES (OUR MATH)', c='4.3M', y=360, step=0.5)],
    "big": [dict(type='counter', to=3.75, pre='$', suf='B', fmt='d2', y=440, size=230, dur=1.2), dict(type='text', s='PORTMIAMI CAPITAL PLAN', y=610, size=80, delay=0.8)],
    "ask": [dict(type='text', s='PORT', y=420, size=170, col='y'), dict(type='text', s='OR AIRPORT?', y=590, size=130, delay=0.5)],
}
IMPACTS = [("big", 1.2)]
TICKS = [("big", 0.0, 1.2)]
DROP = "big"
