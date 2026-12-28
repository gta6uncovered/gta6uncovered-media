"""Code-drawn scenes for b019 (the little hole near the top of your bathroom sink = overflow).
Hook sink with the hole, cut-open overflow channel, plug-in overflow save, air = faster drain, gunk + smell, cleaning fix.
Output: assets/b019_*.png (1440x2560). No AI images, no brand or logo."""
import os
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
TILE = (205, 228, 232); TILE2 = (180, 208, 214); WHITE = (248, 248, 245); CHROME = (190, 195, 205)
WATER = (90, 170, 235); RED = (225, 50, 45); GREEN = (50, 175, 90); GUNK = (120, 110, 60); PAPER = (250, 244, 232)
CAB = (150, 110, 80); G = 2300
def save(im, n): im.save(os.path.join(A, f'b019_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def bathroom():
    im = Image.new('RGB', (CW, CH), TILE); d = ImageDraw.Draw(im)
    for x in range(0, CW, 180): d.line([x, 0, x, G], fill=TILE2, width=4)
    for y in range(0, G, 180): d.line([0, y, CW, y], fill=TILE2, width=4)
    d.rectangle([0, G, CW, CH], fill=(170, 165, 160)); d.line([0, G, CW, G], fill=INK, width=9)
    return im, d
def sink(d, x=220, y=1150, water=0.0, gunk=False, plug=False):
    """Basin front view: x..x+1000 wide. Overflow hole at (x+500, y+120). water = 0..1 fill level."""
    d.rounded_rectangle([x - 40, y - 40, x + 1040, y + 40], radius=30, fill=WHITE, outline=INK, width=10)
    d.chord([x, y - 300, x + 1000, y + 420], 0, 180, fill=WHITE, outline=INK, width=10)
    if water > 0:
        top = y + 380 - int(330 * water)
        d.chord([x + 30, y - 270, x + 970, y + 390], 0, 180, fill=WATER)
        d.rectangle([x + 30, y + 41, x + 970, top], fill=WHITE)
        d.line([x + 60, top, x + 940, top], fill=(60, 130, 200), width=6)
        d.arc([x, y - 300, x + 1000, y + 420], 0, 180, fill=INK, width=10)
        d.rectangle([x - 40, y + 30, x + 1040, y + 40], fill=WHITE)
    hx, hy = x + 500, y + 120
    d.ellipse([hx - 55, hy - 30, hx + 55, hy + 30], fill=GUNK if gunk else INK, outline=INK, width=6)
    if plug: d.ellipse([hx - 70, y + 330, hx + 70, y + 370], fill=CHROME, outline=INK, width=6)
    # tap
    d.rectangle([x + 470, y - 260, x + 530, y - 40], fill=CHROME, outline=INK, width=6)
    d.rectangle([x + 380, y - 280, x + 530, y - 220], fill=CHROME, outline=INK, width=6)
    # pedestal / pipe
    d.rectangle([x + 440, y + 420, x + 560, G], fill=WHITE, outline=INK, width=8)
    return hx, hy
# 1 hook: the hole, worker pointing
im, d = bathroom()
hx, hy = sink(d)
d.ellipse([hx - 110, hy - 85, hx + 110, hy + 85], outline=RED, width=14)
d.line([(hx + 100, hy - 80), (hx + 260, hy - 300)], fill=RED, width=14)
worker(im, 1150, G, .9, mood='shock', arm_l=(-1.4, -1.0), arm_r=(1.0, -.6), look=(-1, -.3)); save(im, 'hook')
# 2 cut open: overflow channel inside the bowl to the drain
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 150, F(110), INK); ctext(d, 'YOUR SINK', 720, 265, F(90), RED)
d.polygon([(200, 600), (1240, 600), (1100, 1300), (340, 1300)], fill=WHITE, outline=INK, width=12)       # bowl section
d.polygon([(250, 640), (1190, 640), (1060, 1250), (380, 1250)], fill=(235, 240, 242))
d.line([(1040, 760), (1110, 760), (1110, 1420), (760, 1420)], fill=(255, 170, 60), width=46)            # overflow channel
d.ellipse([1000, 720, 1070, 800], fill=INK)
d.rectangle([660, 1250, 780, 1700], fill=CHROME, outline=INK, width=8)                                  # drain tail
d.arc([560, 1600, 880, 1960], 0, 180, fill=CHROME, width=60); d.arc([560, 1600, 880, 1960], 0, 180, fill=INK, width=6)
d.rectangle([840, 1700, 1300, 1780], fill=CHROME, outline=INK, width=8)
for (x, y) in ((1110, 900), (1110, 1150), (950, 1420)):
    d.polygon([(x - 25, y - 30), (x + 25, y - 30), (x, y + 20)] if x == 1110 else [(x + 30, y - 25), (x + 30, y + 25), (x - 20, y)], fill=INK)
ctext(d, 'HIDDEN CHANNEL', 720, 370, F(80), (220, 120, 30)); ctext(d, 'TO THE SAME DRAIN', 720, 470, F(60), INK)
save(im, 'cut')
# 3 overflow save: plug in, tap running, water leaves through the hole
im, d = bathroom()
hx, hy = sink(d, water=0.88, plug=True)
for i in range(4): d.line([(720 + i * 0, 900), (720, 1300)], fill=WATER, width=26)
for k in range(3): d.arc([hx - 120 - k * 40, hy - 60 - k * 30, hx - 30, hy + 60 + k * 30], 300, 60, fill=(60, 130, 200), width=8)
ctext(d, 'PLUG IN. TAP ON.', 720, 420, F(110), INK); ctext(d, 'NO FLOOD', 720, 570, F(120), GREEN, stroke=5)
worker(im, 1180, G, .85, mood='happy', arm_l=(-1.5, -.8), arm_r=(1.0, .2), look=(-1, -.2)); save(im, 'overflow')
# 4 air in = faster drain
im, d = bathroom()
hx, hy = sink(d, water=0.4)
for (x, y) in ((hx + 160, hy - 60), (hx + 240, hy - 130), (hx + 320, hy - 200)):
    d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=WHITE, width=8)
d.line([(hx + 360, hy - 250), (hx + 80, hy - 20)], fill=GREEN, width=16)
d.polygon([(hx + 60, hy), (hx + 130, hy - 20), (hx + 90, hy - 80)], fill=GREEN)
for k in range(3): d.arc([700 - 40 * k, 1450 - 20 * k, 740 + 40 * k, 1520 + 20 * k], 0, 300, fill=(60, 130, 200), width=8)
ctext(d, 'AIR IN =', 720, 420, F(120), INK); ctext(d, 'FASTER DRAIN', 720, 570, F(110), GREEN, stroke=5)
save(im, 'air')
# 5 gunk + smell
im, d = bathroom()
hx, hy = sink(d, gunk=True)
for (x, y) in ((hx - 160, hy - 40), (hx, hy - 110), (hx + 160, hy - 40)):
    for k in range(3): d.arc([x - 40 + k * 22, y - 220, x + 10 + k * 22, y - 100], 200, 340, fill=(120, 150, 60), width=9)
ctext(d, 'GUNK INSIDE =', 720, 420, F(110), INK); ctext(d, 'THE SMELL', 720, 570, F(120), RED, stroke=5)
worker(im, 1170, G, .9, mood='worried', arm_l=(-1.2, -1.5), arm_r=(1.0, .2), look=(-1, -.3), sweat=True); save(im, 'gunk')
# 6 the fix: funnel, hot water, baking soda + vinegar, 15 min
im, d = bathroom()
hx, hy = sink(d)
d.polygon([(hx - 20, hy - 10), (hx + 20, hy - 10), (hx + 140, hy - 220), (hx - 100, hy - 220)], fill=(255, 200, 60), outline=INK, width=8)
for i in range(3): d.arc([hx - 80 + i * 60, hy - 420, hx - 20 + i * 60, hy - 240], 180, 360, fill=WHITE, width=10)
d.rounded_rectangle([140, 1650, 360, 1950], radius=20, fill=WHITE, outline=INK, width=8); ctext(d, 'SODA', 250, 1760, F(50), INK)
d.rounded_rectangle([1080, 1600, 1260, 1950], radius=20, fill=(230, 240, 200), outline=INK, width=8); ctext(d, 'VINE-', 1170, 1730, F(44), INK); ctext(d, 'GAR', 1170, 1790, F(44), INK)
ctext(d, 'FUNNEL + HOT WATER', 720, 420, F(90), INK); ctext(d, '15 MIN. DONE.', 720, 560, F(110), GREEN, stroke=5)
worker(im, 720, G, .8, mood='happy', arm_l=(-1.5, -1.6), arm_r=(1.5, -1.6), look=(0, -1)); save(im, 'fix')
fs = [Image.open(os.path.join(A, f'b019_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'overflow', 'air', 'gunk', 'fix')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b19.png'))
