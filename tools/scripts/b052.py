NAME = '052 GTA 6 cops remember your clothes'
SOURCE = 'GTA BOOM: lose heat by swapping outfits (19 Nov 2026)'
PROG = 1; SPEED = 1.18
TAG = 'TIP'
CAP_Y = 1420
# Hooks: 1 "GTA 6 cops remember your clothes. So change them." 2 "The trunk trick that loses the cops" 3 "Stop running from GTA 6 police. Do this" 4 "5 outfits in your trunk = freedom" 5 "Why the cops keep finding you" -> kept 1 (one-word twist: clothes)
LINES = [
    ("hook", "GTA 6 cops remember your clothes. So change them."),
    ("how", "Your car trunk holds five outfits. Break line of sight, wait for the stars to flash."),
    ("swap", "Swap from the item wheel. Your clothing description is gone."),
    ("end", "Your face and car still count. But five outfits? Load them now."),
]
SHOTS = {"hook": [("t1", 33.0, 1.9), ("@r", 0)], "how": [("@k", 0)], "swap": [("@b", 0)], "end": [("t2", 126.0, 0.9), ("@r", 0)]}
CARDS = {
    "hook": [dict(type='stamp', l1='COPS REMEMBER', l2='YOUR CLOTHES', y=470, col='r')],
    "how": [dict(type='text', s='5 OUTFITS', y=440, size=180, col='y'), dict(type='text', s='IN YOUR CAR TRUNK', y=610, size=80, delay=0.3)],
    "swap": [dict(type='chips', items=['BREAK LINE OF SIGHT', 'STARS FLASH', 'SWAP OUTFIT'], y=420, step=0.45, bg='a')],
    "end": [dict(type='bars', vmax=10, y=400, gap=0.6, items=[('CLOTHES', 10, 'g', 'CLEARED'), ('FACE / CAR', 3, 'r', 'STILL SEEN')])],
}
IMPACTS = [("hook", 0.3), ("swap", 1.5)]
TICKS = []
DROP = "swap"
