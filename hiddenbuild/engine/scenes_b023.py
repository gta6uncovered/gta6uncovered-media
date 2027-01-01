"""Code-drawn scenes for b023 (your water meter has a tiny LEAK DIAL; 2-hour no-water test finds hidden leaks).
Hook meter + dripping tap, cut-open meter face (digits + red leak star), 2-hour test, drip = money, toilet dye test.
Output: assets/b023_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
WALL = (236, 230, 218); WALL2 = (214, 206, 192); BRASS = (205, 160, 70); BRASS2 = (165, 120, 45); WHITE = (248, 248, 245)
CHROME = (190, 195, 205); WATER = (80, 165, 235); RED = (225, 50, 45); GREEN = (50, 175, 90); PAPER = (250, 244, 232)
BLUE = (40, 120, 200); G = 2300
def save(im, n): im.save(os.path.join(A, f'b023_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room():
    im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
    for y in range(0, G, 180): d.line([0, y, CW, y], fill=WALL2, width=4)
    d.rectangle([0, G, CW, CH], fill=(175, 165, 155)); d.line([0, G, CW, G], fill=INK, width=9)
    return im, d
def star(d, cx, cy, r, rot, col=RED):
    pts = []
    for k in range(10):
        a = math.radians(rot + k * 36); rr = r if k % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=INK)
def meter(d, cx, cy, s=1.0, rot=0):
    """Brass water meter on a pipe: round dial face, digit window, red leak star."""
    d.rectangle([0, cy - 45 * s, CW, cy + 45 * s], fill=CHROME, outline=INK, width=8)
    d.ellipse([cx - 260 * s, cy - 260 * s, cx + 260 * s, cy + 260 * s], fill=BRASS, outline=INK, width=int(12 * s))
    d.ellipse([cx - 215 * s, cy - 215 * s, cx + 215 * s, cy + 215 * s], fill=WHITE, outline=INK, width=int(8 * s))
    d.rectangle([cx - 150 * s, cy - 130 * s, cx + 150 * s, cy - 50 * s], fill=INK)
    for i, ch in enumerate('00427'):
        d.text((cx - 140 * s + i * 58 * s, cy - 128 * s), ch, font=F(int(70 * s)), fill=WHITE if i < 4 else RED)
    star(d, cx, cy + 90 * s, 70 * s, rot)
    d.ellipse([cx - 10 * s, cy + 80 * s, cx + 10 * s, cy + 100 * s], fill=INK)
def tap(d, x, y, drip=True):
    d.rectangle([x, y, x + 220, y + 60], fill=CHROME, outline=INK, width=8)
    d.rectangle([x + 160, y + 60, x + 220, y + 150], fill=CHROME, outline=INK, width=8)
    d.rectangle([x + 40, y - 70, x + 100, y], fill=CHROME, outline=INK, width=8); d.rectangle([x, y - 100, x + 140, y - 70], fill=CHROME, outline=INK, width=8)
    if drip:
        for k, yy in enumerate((y + 200, y + 330)):
            d.polygon([(x + 190, yy - 40), (x + 165, yy + 10), (x + 215, yy + 10)], fill=WATER); d.ellipse([x + 165, yy - 10, x + 215, yy + 35], fill=WATER)
# 1 hook: meter box under the sink with the star spinning + dripping tap
im, d = room()
meter(d, 720, 1450, 1.15, rot=20)
for a in (200, 240, 280): d.arc([720 - 180, 1555 - 180, 720 + 180, 1555 + 180], a, a + 25, fill=RED, width=14)
tap(d, 180, 700)
worker(im, 1150, G, .75, mood='shock', arm_l=(-1.4, -.8), arm_r=(1.0, -1.2), look=(-1, 0)); save(im, 'hook')
# 2 cut open: big dial face, "LEAK DIAL" label pointing at the star
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'INSIDE YOUR METER', 720, 560, F(96), INK)
meter(d, 720, 1350, 1.9, rot=55)
d.line([(900, 1700), (1200, 2050)], fill=RED, width=14); ctext(d, 'LEAK DIAL', 1050, 2080, F(90), RED, stroke=4)
ctext(d, 'SPINS ON A TINY FLOW', 720, 2250, F(64), INK)
save(im, 'cut')
# 3 the 2-hour test: all taps closed, clock, meter
im, d = room()
d.ellipse([470, 450, 970, 950], fill=WHITE, outline=INK, width=14)
for h in range(12):
    a = math.radians(h * 30); d.line([(720 + 200 * math.cos(a), 700 + 200 * math.sin(a)), (720 + 230 * math.cos(a), 700 + 230 * math.sin(a))], fill=INK, width=10)
d.pieslice([500, 480, 940, 920], -90, -30, fill=(255, 205, 60)); d.line([(720, 700), (720, 520)], fill=INK, width=16); d.line([(720, 700), (850, 620)], fill=INK, width=16)
ctext(d, '2 HOURS', 720, 1000, F(110), RED, stroke=5); ctext(d, 'NO WATER USED', 720, 1130, F(76), INK)
meter(d, 720, 1700, .9, rot=0)
worker(im, 260, G, .7, mood='smug', arm_l=(-1.0, .3), arm_r=(1.3, -.6), look=(1, 0)); save(im, 'test')
# 4 the drip = money: tap drips into a bucket, a year of it
im, d = room()
tap(d, 440, 600)
d.polygon([(480, 1500), (960, 1500), (900, 2100), (540, 2100)], fill=(110, 160, 220), outline=INK, width=10)
d.rectangle([490, 1520, 950, 1620], fill=WATER)
ctext(d, '3,000+ GALLONS', 720, 1250, F(96), BLUE, stroke=5)
ctext(d, 'A YEAR', 720, 1370, F(70), INK)
worker(im, 1180, G, .7, mood='worried', arm_l=(-1.2, -.5), arm_r=(1.0, -1.4), look=(-1, 0), sweat=True); save(im, 'drip')
# 5 toilet dye test: tank with colour, colour seeps to the bowl, 10 minutes
im, d = room()
d.rectangle([420, 900, 1020, 1350], fill=WHITE, outline=INK, width=12)                       # tank
d.rectangle([440, 1000, 1000, 1330], fill=(70, 150, 230))                                    # dyed water
d.rectangle([540, 1350, 900, 1600], fill=WHITE, outline=INK, width=12)
d.ellipse([360, 1520, 1080, 1800], fill=WHITE, outline=INK, width=12); d.ellipse([460, 1560, 980, 1740], fill=(70, 150, 230), outline=INK, width=8)
d.rectangle([560, 1780, 880, 2300], fill=WHITE, outline=INK, width=12)
d.line([(700, 1350), (700, 1600)], fill=(70, 150, 230), width=20)
ctext(d, 'FOOD COLOUR', 720, 560, F(100), BLUE, stroke=5); ctext(d, '10 MINUTES', 720, 700, F(90), RED, stroke=5)
worker(im, 1220, G, .65, mood='shock', arm_l=(-1.4, -.6), arm_r=(1.0, -1.3), look=(-1, 0)); save(im, 'toilet')
fs = [Image.open(os.path.join(A, f'b023_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'test', 'drip', 'toilet')]
c = Image.new('RGB', (1200, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b23.png'))
