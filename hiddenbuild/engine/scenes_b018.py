"""Code-drawn scenes for b018 (the fuse hidden inside your 3-pin plug, BS 1363 / UAE Type G).
Kitchen with a dead kettle, cut-open plug (fuse + longer earth pin), fuse colours (3 A red / 13 A brown),
earth pin opens the socket shutters, wrong fuse = hot thin cable, swap the fuse.
Output: assets/b018_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
WALL = (245, 232, 210); WALL2 = (232, 216, 190); BENCH = (150, 110, 80); RED = (225, 50, 45); GREEN = (50, 175, 90)
BRASS = (215, 170, 60); WHITE = (248, 248, 245); BROWN = (140, 85, 45); BLUE = (60, 110, 220); YG = (120, 190, 60)
PAPER = (250, 244, 232); G = 2300
def save(im, n): im.save(os.path.join(A, f'b018_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def kitchen():
    im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
    for x in range(0, CW, 160): d.line([x, 0, x, 1500], fill=WALL2, width=3)
    d.rectangle([0, 1500, CW, 1620], fill=BENCH, outline=INK, width=8)
    d.rectangle([0, 1620, CW, G], fill=(205, 185, 160), outline=INK, width=6)
    d.rectangle([0, G, CW, CH], fill=(170, 160, 150)); d.line([0, G, CW, G], fill=INK, width=9)
    return im, d
def socket(d, x, y, s=1.0, plugged=True):
    d.rounded_rectangle([x, y, x + 300 * s, y + 300 * s], radius=int(24 * s), fill=WHITE, outline=INK, width=8)
    d.rectangle([x + 200 * s, y + 40 * s, x + 260 * s, y + 90 * s], fill=RED, outline=INK, width=4)   # switch
    if not plugged:
        d.rectangle([x + 130 * s, y + 70 * s, x + 170 * s, y + 140 * s], fill=INK)
        d.rectangle([x + 60 * s, y + 190 * s, x + 120 * s, y + 225 * s], fill=INK)
        d.rectangle([x + 180 * s, y + 190 * s, x + 240 * s, y + 225 * s], fill=INK)
def plug_body(d, x, y, s=1.0):
    d.rounded_rectangle([x, y, x + 260 * s, y + 300 * s], radius=int(40 * s), fill=WHITE, outline=INK, width=8)
    return x + 130 * s, y + 300 * s
def kettle(d, x, y, dead=True):
    d.rounded_rectangle([x, y, x + 360, y + 420], radius=80, fill=(200, 205, 215), outline=INK, width=10)
    d.polygon([(x + 360, y + 80), (x + 470, y + 20), (x + 470, y + 70), (x + 360, y + 160)], fill=(200, 205, 215), outline=INK)
    d.arc([x - 140, y + 60, x + 60, y + 340], 90, 270, fill=INK, width=24)
    d.rectangle([x - 20, y + 420, x + 380, y + 470], fill=(70, 70, 80), outline=INK, width=6)
    d.ellipse([x + 150, y + 330, x + 200, y + 380], fill=(90, 90, 90) if dead else RED, outline=INK, width=4)
def cable(d, pts, col=INK, w=16): d.line(pts, fill=col, width=w, joint='curve')
# 1 hook: dead kettle, plug in the wall, worker shocked
im, d = kitchen()
kettle(d, 160, 1030)
socket(d, 980, 700); plug_body(d, 1000, 720)
cable(d, [(1130, 1020), (1100, 1300), (800, 1440), (560, 1440), (540, 1500)])
ctext(d, '?', 340, 820, F(200), RED, stroke=6)
worker(im, 1000, G, 1.0, mood='shock', arm_l=(-1.4, -1.0), arm_r=(1.2, -.9), look=(-1, -.2)); save(im, 'hook')
# 2 cut open the plug: pins, fuse, wires
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 110, F(110), INK); ctext(d, 'YOUR PLUG', 720, 240, F(90), RED)
d.rounded_rectangle([270, 480, 1170, 1900], radius=90, fill=(235, 235, 232), outline=INK, width=14)
d.rounded_rectangle([330, 540, 1110, 1840], radius=70, fill=(215, 215, 212), outline=INK, width=6)
d.rectangle([660, 560, 780, 1000], fill=BRASS, outline=INK, width=8)              # earth pin (top, long)
d.rectangle([380, 1300, 520, 1420], fill=BRASS, outline=INK, width=8)             # neutral terminal
d.rectangle([920, 1300, 1060, 1420], fill=BRASS, outline=INK, width=8)            # live terminal
d.rounded_rectangle([890, 900, 1090, 1260], radius=40, fill=WHITE, outline=INK, width=8)   # fuse
d.rectangle([890, 900, 1090, 960], fill=(190, 190, 195), outline=INK, width=6)
d.rectangle([890, 1200, 1090, 1260], fill=(190, 190, 195), outline=INK, width=6)
d.line([(990, 960), (980, 1020), (1000, 1080), (980, 1140), (990, 1200)], fill=(120, 120, 120), width=6)
cable(d, [(720, 1000), (720, 1700)], YG, 34)
cable(d, [(450, 1420), (620, 1700)], BLUE, 34)
cable(d, [(990, 1420), (820, 1700)], BROWN, 34)
d.rounded_rectangle([560, 1690, 880, 1900], radius=30, fill=(60, 60, 65), outline=INK, width=8)
ctext(d, 'FUSE', 990, 380, F(80), RED, stroke=3); d.line([(990, 480), (990, 895)], fill=RED, width=10); d.line([(990, 850), (990, 895)], fill=RED, width=10)
ctext(d, 'EARTH PIN', 470, 360, F(64), INK); ctext(d, '(LONGEST)', 470, 410+20, F(50), GREEN)
ctext(d, 'LIVE', 990, 1960, F(60), BROWN); ctext(d, 'NEUTRAL', 450, 1960, F(60), BLUE)
save(im, 'cut')
# 3 fuse colours: 3 A red, 13 A brown
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'TWO FUSES', 720, 110, F(110), INK)
for (x, col, amp, use1, use2) in ((240, RED, '3 A', 'LAMPS', 'CHARGERS'), (800, BROWN, '13 A', 'KETTLES', 'HEATERS')):
    d.rounded_rectangle([x, 500, x + 400, 1300], radius=80, fill=col, outline=INK, width=12)
    d.rectangle([x, 500, x + 400, 640], fill=(190, 190, 195), outline=INK, width=8)
    d.rectangle([x, 1160, x + 400, 1300], fill=(190, 190, 195), outline=INK, width=8)
    ctext(d, amp, x + 200, 820, F(120), WHITE, stroke=5)
    ctext(d, use1, x + 200, 1400, F(72), INK); ctext(d, use2, x + 200, 1490, F(72), INK)
save(im, 'colours')
# 4 earth pin opens the shutters
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'THE LONG PIN', 720, 110, F(110), INK); ctext(d, 'GOES IN FIRST', 720, 240, F(90), GREEN)
d.rounded_rectangle([170, 1150, 1270, 2150], radius=50, fill=WHITE, outline=INK, width=12)
d.rectangle([660, 1180, 780, 1420], fill=INK)                                     # earth hole
for x in (330, 950):                                                              # shutters (sliding)
    d.rectangle([x, 1600, x + 160, 1700], fill=INK); d.rectangle([x - 40, 1590, x + 120, 1710], fill=(240, 150, 60), outline=INK, width=6)
    d.line([(x + 140, 1650), (x + 60, 1650)], fill=INK, width=8); d.polygon([(x + 50, 1620), (x + 50, 1680), (x + 10, 1650)], fill=INK)
d.rectangle([660, 560, 780, 1400], fill=BRASS, outline=INK, width=8)               # pin going in
d.polygon([(720, 500), (640, 420), (800, 420)], fill=GREEN, outline=INK)
d.rectangle([690, 300, 750, 430], fill=GREEN, outline=INK, width=4)
ctext(d, 'SHUTTERS SLIDE OPEN', 720, 1820, F(64), (200, 100, 30))
save(im, 'shutter')
# 5 wrong fuse: 13 A in a lamp, thin cable glowing
im, d = kitchen()
d.line([(380, 1500), (380, 900)], fill=INK, width=24)
d.polygon([(220, 900), (540, 900), (460, 650), (300, 650)], fill=(250, 220, 120), outline=INK)
d.rectangle([260, 1480, 500, 1520], fill=INK)
socket(d, 1040, 700); plug_body(d, 1060, 720)
for w, col in ((40, (255, 170, 60)), (16, RED)):
    cable(d, [(1190, 1020), (1150, 1300), (800, 1420), (500, 1460)], col, w)
for (x, y) in ((900, 1320), (1060, 1260), (720, 1380)):
    for k in range(3): d.arc([x - 30 + k * 18, y - 120, x + 10 + k * 18, y - 40], 200, 340, fill=(150, 150, 150), width=6)
ctext(d, '13 A IN A LAMP?', 720, 260, F(110), RED, stroke=6)
ctext(d, 'THIN CABLE COOKS', 720, 400, F(80), INK)
worker(im, 760, G, .95, mood='worried', arm_l=(-1.5, -.4), arm_r=(1.0, -1.2), look=(1, -.3), sweat=True); save(im, 'wrong')
# 6 the fix: unplug, swap the fuse, kettle works
im, d = kitchen()
kettle(d, 140, 1030, dead=False)
for i in range(3): d.arc([180 + i * 90, 760, 260 + i * 90, 1000], 180, 360, fill=WHITE, width=10)
d.rounded_rectangle([900, 980, 1060, 1180], radius=30, fill=BROWN, outline=INK, width=8)
ctext(d, '13 A', 980, 1040, F(56), WHITE, stroke=3)
ctext(d, 'UNPLUG. SWAP', 720, 260, F(110), INK); ctext(d, 'THE SAME FUSE', 720, 400, F(90), GREEN, stroke=3)
worker(im, 1120, G, 1.0, mood='happy', arm_l=(-1.6, -1.6), arm_r=(1.0, -.4), look=(-1, -1)); save(im, 'fix')
fs = [Image.open(os.path.join(A, f'b018_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'colours', 'shutter', 'wrong', 'fix')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b18.png'))
