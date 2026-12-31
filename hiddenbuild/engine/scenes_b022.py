"""Code-drawn scenes for b022 (the U-bend under your sink holds ~5 cm of water ON PURPOSE = the trap seal that blocks sewer gas).
Hook open cabinet + water in the bend, cut-open trap (water plug vs sewer gas), rotten-egg gas, slow evaporation (~3 mm a week),
back from a long trip = dry trap + smell, fix (run every tap, a jug of water in the floor drain, spoon of oil).
Output: assets/b022_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
TILE = (232, 226, 214); TILE2 = (210, 202, 188); WHITE = (248, 248, 245); CHROME = (190, 195, 205)
WATER = (80, 165, 235); RED = (225, 50, 45); GREEN = (50, 175, 90); GAS = (120, 170, 60); PAPER = (250, 244, 232)
CAB = (165, 120, 85); CAB2 = (135, 95, 65); DARK = (60, 50, 45); G = 2300
def save(im, n): im.save(os.path.join(A, f'b022_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room():
    im = Image.new('RGB', (CW, CH), TILE); d = ImageDraw.Draw(im)
    for x in range(0, CW, 200): d.line([x, 0, x, G], fill=TILE2, width=4)
    for y in range(0, G, 200): d.line([0, y, CW, y], fill=TILE2, width=4)
    d.rectangle([0, G, CW, CH], fill=(175, 165, 155)); d.line([0, G, CW, G], fill=INK, width=9)
    return im, d
def gas(d, x, y, n=3, s=1.0):
    for k in range(n):
        xx = x + k * 70 * s
        for j in range(3):
            d.arc([xx - 30 * s, y - 60 * s - j * 70 * s, xx + 30 * s, y - j * 70 * s], 90 if j % 2 else 270, 270 if j % 2 else 90, fill=GAS, width=int(12 * s))
def cabinet(d, level=1.0, x0=170, x1=1270, top=900):
    """Open under-sink cabinet with a chrome U-bend. level 0..1 = water in the bend."""
    d.rectangle([x0 - 40, top - 70, x1 + 40, top], fill=WHITE, outline=INK, width=10)            # counter
    d.rectangle([x0, top, x1, G], fill=DARK, outline=INK, width=10)                              # open inside
    d.rectangle([x0 - 60, top, x0, G], fill=CAB, outline=INK, width=8); d.rectangle([x1, top, x1 + 60, G], fill=CAB, outline=INK, width=8)
    cx = (x0 + x1) // 2
    d.rectangle([cx - 45, top, cx + 45, 1450], fill=CHROME, outline=INK, width=8)                # tail pipe down
    bx0, bx1, by = cx - 45, cx + 255, 1450                                                       # bend from cx to cx+210
    d.arc([bx0, by - 150, bx1, by + 150], 0, 180, fill=INK, width=104); d.arc([bx0 + 4, by - 146, bx1 - 4, by + 146], 0, 180, fill=CHROME, width=88)
    if level > 0:                                                                                # water inside the bend (bottom part)
        a = int(90 * level)
        d.arc([bx0 + 14, by - 136, bx1 - 14, by + 136], 90 - a, 90 + a, fill=WATER, width=60)
    d.rectangle([cx + 165, 1250, cx + 255, 1450], fill=CHROME, outline=INK, width=8)              # rise to the wall
    d.rectangle([cx + 165, 1210, x1, 1300], fill=CHROME, outline=INK, width=8)                    # arm to the wall
    return cx, by
# 1 hook: open cabinet, water sitting in the bend, red circle
im, d = room()
cx, by = cabinet(d)
d.ellipse([cx - 120, by + 20, cx + 330, by + 260], outline=RED, width=14)
d.line([(cx + 320, by + 200), (cx + 470, by + 420)], fill=RED, width=14)
worker(im, 300, G, .8, mood='shock', arm_l=(-1.0, -.4), arm_r=(1.4, -.9), look=(1, .2)); save(im, 'hook')
# 2 cut open: the trap in section, water plug, sewer gas below, room above
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN: U-BEND', 720, 640, F(96), INK); ctext(d, 'WATER PLUG', 720, 760, F(90), (40, 120, 200))
d.rectangle([380, 900, 560, 1600], fill=WHITE, outline=INK, width=12)                            # inlet leg
d.rectangle([880, 1150, 1060, 1600], fill=WHITE, outline=INK, width=12)                          # outlet leg
d.chord([380, 1420, 1060, 2000], 0, 180, fill=WHITE, outline=INK, width=12); d.rectangle([392, 1420, 1048, 1712], fill=WHITE)
d.chord([560, 1520, 880, 1830], 0, 180, fill=PAPER, outline=INK, width=12); d.rectangle([560, 1420, 880, 1672], fill=PAPER)
d.line([(560, 1400), (560, 1672)], fill=INK, width=12); d.line([(880, 1150), (880, 1672)], fill=INK, width=12)
d.rectangle([392, 1500, 548, 1712], fill=WATER); d.rectangle([892, 1500, 1048, 1712], fill=WATER)
d.chord([392, 1430, 1048, 1988], 0, 180, fill=WATER); d.chord([560, 1520, 880, 1830], 0, 180, fill=PAPER, outline=INK, width=12)
d.rectangle([1060, 1150, 1330, 1330], fill=WHITE, outline=INK, width=12)                         # to the sewer
gas(d, 1120, 1300, 2, .9)
d.line([(1070, 1420), (1330, 1420)], fill=RED, width=10); ctext(d, 'BLOCKED', 1200, 1440, F(56), RED)
d.line([(330, 1500), (330, 1712)], fill=INK, width=6)
for yy in (1500, 1712): d.line([(305, yy), (355, yy)], fill=INK, width=6)
ctext(d, '~5 CM', 200, 1570, F(64), INK)
save(im, 'cut')
# 3 rotten-egg gas from the sewer
im, d = room()
cx, by = cabinet(d, level=0)
gas(d, cx + 150, 1250, 3, 1.3); gas(d, cx - 300, 1150, 2, 1.1)
d.ellipse([980, 1700, 1180, 1960], fill=WHITE, outline=INK, width=8); d.line([(1000, 1820), (1050, 1780), (1100, 1840), (1160, 1800)], fill=INK, width=8)
ctext(d, 'ROTTEN EGGS', 720, 680, F(100), GAS, stroke=5)
worker(im, 300, G, .8, mood='worried', arm_l=(-1.0, -1.5), arm_r=(1.0, -1.5), look=(1, 0), sweat=True); save(im, 'gas')
# 4 slow evaporation: level drops, calendar
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
for i, (lv, lab) in enumerate(((1.0, 'WEEK 0'), (0.6, 'WEEK 8'), (0.0, 'WEEK 16'))):
    x = 120 + i * 420
    d.rectangle([x + 20, 1050, x + 80, 1400], fill=CHROME, outline=INK, width=6); d.rectangle([x + 220, 1150, x + 280, 1400], fill=CHROME, outline=INK, width=6)
    d.arc([x, 1250, x + 300, 1560], 0, 180, fill=INK, width=70); d.arc([x + 6, 1256, x + 294, 1554], 0, 180, fill=CHROME, width=58)
    if lv: d.arc([x + 14, 1264, x + 286, 1546], 90 - int(90 * lv), 90 + int(90 * lv), fill=WATER, width=40)
    ctext(d, lab, x + 150, 940, F(66), INK)
    if lv == 0: gas(d, x + 120, 1000, 2, .8)
d.ellipse([1180, 330, 1340, 490], fill=(255, 200, 60), outline=INK, width=8)
for a in range(0, 360, 45):
    r = math.radians(a); d.line([(1260 + 100 * math.cos(r), 410 + 100 * math.sin(r)), (1260 + 140 * math.cos(r), 410 + 140 * math.sin(r))], fill=(255, 170, 40), width=12)
ctext(d, '~3 MM A WEEK', 720, 640, F(110), RED, stroke=5)
save(im, 'evap')
# 5 back from a long trip: suitcase, dry trap, smell in the flat
im, d = room()
cx, by = cabinet(d, level=0)
gas(d, cx + 150, 1250, 3, 1.3)
d.rectangle([1040, 1820, 1340, 2280], fill=(60, 120, 190), outline=INK, width=10); d.rectangle([1130, 1740, 1250, 1820], outline=INK, width=12)
d.ellipse([1070, 2270, 1120, 2320], fill=INK); d.ellipse([1260, 2270, 1310, 2320], fill=INK)
worker(im, 420, G, .8, mood='shock', arm_l=(-1.0, -1.6), arm_r=(0.5, -1.7), look=(1, 0), sweat=True); save(im, 'trip')
# 6 the fix: run the taps + a jug into the floor drain + spoon of oil
im, d = room()
d.ellipse([560, 2190, 880, 2260], fill=CHROME, outline=INK, width=8)
for k in range(5): d.line([(600 + k * 60, 2200), (600 + k * 60, 2250)], fill=INK, width=6)
d.polygon([(800, 1700), (980, 1700), (1000, 1950), (780, 1950)], fill=WHITE, outline=INK, width=8)
d.polygon([(780, 1720), (700, 1800), (760, 1810)], fill=WHITE, outline=INK)
d.line([(700, 1805), (700, 2190)], fill=WATER, width=26)
d.ellipse([200, 1700, 420, 1780], fill=(255, 205, 60), outline=INK, width=8); d.line([(410, 1740), (520, 1690)], fill=CHROME, width=16)
ctext(d, 'OIL', 310, 1800, F(60), INK)
ctext(d, '1 JUG OF WATER', 720, 680, F(100), (40, 120, 200), stroke=5); ctext(d, 'EVERY DRAIN', 720, 820, F(90), GREEN, stroke=5)
worker(im, 1140, G, .8, mood='happy', arm_l=(-1.5, -.9), arm_r=(1.0, .2), look=(-1, .3)); save(im, 'fix')
fs = [Image.open(os.path.join(A, f'b022_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'gas', 'evap', 'trip', 'fix')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b22.png'))
