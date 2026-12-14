NAME = '054 GTA 6 paper map 99 cents vs shipping'
SOURCE = 'TechRadar (4 Dec 2026, incl. player reports) · GamesRadar · Rockstar Store'
PROG = 2; SPEED = 1.18
TAG = 'REAL COST'
# Hooks: 1 "Rockstar's paper GTA 6 map costs ninety nine cents." 2 "The 99 cent GTA 6 map has a catch" 3 "$32 to ship a $0.99 map" 4 "Don't order the GTA 6 map yet" 5 "The GTA 6 map used to be free" -> kept 1 (price everyone knows, number in 1 s), ratio ending (rule 11)
LINES = [
    ("hook", "Rockstar's paper GTA 6 map costs ninety nine cents."),
    ("real", "Then shipping. About ten dollars in the US. Thirty two to Canada, players report."),
    ("tip", "Tip: it's a free download on the GTA 6 website. Or free with a physical game order."),
    ("end", "Otherwise, shipping costs thirty two times the map. Fair, or a scam?"),
]
SHOTS = {"hook": [("@b", 0)], "real": [("@k", 0)], "tip": [("@g", 0)], "end": [("@r", 0)]}
CARDS = {
    "hook": [dict(type='text', s='$0.99', y=430, size=240, col='y', pop=False), dict(type='text', s='OFFICIAL GTA 6 PAPER MAP', y=610, size=74)],
    "real": [dict(type='receipt', title='ROCKSTAR STORE ORDER (TO CANADA)', y=380, step=0.5, rows=[('Leonida map', '$0.99'), ('Shipping (US, approx.)', '~$10'), ('Shipping (Canada, reported)', '$32.00')], total='$32.99', tl='TOTAL (CA)')],
    "tip": [dict(type='chips', items=['FREE DOWNLOAD: GTA 6 SITE', 'FREE WITH A PHYSICAL ORDER'], y=450, step=0.6, bg='g')],
    "end": [dict(type='text', s='32x', y=470, size=260, col='y'), dict(type='text', s='SHIPPING vs THE MAP', y=650, size=74, delay=0.3), dict(type='text', s='FAIR OR A SCAM?', y=780, size=80, col='y', delay=0.9)],
}
IMPACTS = [("hook", 0.3), ("end", 0.15)]
TICKS = []
DROP = "end"
