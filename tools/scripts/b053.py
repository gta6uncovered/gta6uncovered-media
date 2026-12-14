NAME = '053 GTA 6 garages 20 percent off BuckMe Gold tip'
SOURCE = 'Conquest Capped (11 Dec 2026) · Insider Gaming (8 Dec 2026)'
PROG = 1; SPEED = 1.18
TAG = 'TIP'
# Hooks: 1 "Buying garages in GTA 6? Stop. You're overpaying forty grand." 2 "Don't buy GTA 6 garages yet." 3 "All 8 GTA 6 garages: $200K, or $160K if you wait" 4 "The GTA 6 garage discount nobody uses" 5 "GTA 6's free Atlantic Court garage" -> kept 1 (warning + $ + you; rule 6 benefit)
LINES = [
    ("hook", "Buying garages in GTA 6? Stop. You're overpaying forty grand."),
    ("why", "Put a hundred grand into Family Savings in the BuckMe app. That unlocks BuckMe Gold."),
    ("math", "Twenty percent off every garage. All eight drop from two hundred grand to one sixty."),
    ("end", "Forty grand saved. That's the Atlantic Court garage, for free."),
]
SHOTS = {"hook": [("@r", 0)], "why": [("@b", 0)], "math": [("@k", 0)], "end": [("@g", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$200,000', y=430, size=220, col='r', pop=False), dict(type='text', s='ALL 8 GARAGES (IN GAME)', y=600, size=74), dict(type='stamp', l1='BEFORE YOU BUY', l2='WAIT', y=860, col='r', delay=0.5)],
    "why": [dict(type='chips', items=['FAMILY SAVINGS $100,000', '= BUCKME GOLD', '20% OFF ALL GARAGES'], y=440, step=0.6, bg='a')],
    "math": [dict(type='bars', vmax=200000, y=420, gap=0.9, items=[('FULL PRICE', 200000, 'r', '$200,000'), ('BUCKME GOLD', 160000, 'g', '$160,000')])],
    "end": [dict(type='text', s='$40,000', y=450, size=220, col='g'), dict(type='text', s='SAVED = ATLANTIC COURT, FREE', y=620, size=70, delay=0.4)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
