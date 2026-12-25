"""Code-drawn scenes for b016 (the crack in your wall: hairline = paint, wide/stepped/horizontal = call a pro; BRE Digest 251 bands).
Wall with two cracks, cut-open wall (plaster skin vs blockwork), bank-card test, width ladder, red-flag shapes, pencil-mark test.
Output: assets/b016_*.png (1440x2560). No AI images, no brand or logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
WALL = (244, 236, 220); WALL2 = (230, 220, 200); FLOOR = (190, 160, 120); RED = (225, 50, 45); GREEN = (50, 175, 90)
AMBER = (240, 165, 30); BLOCK = (200, 196, 188); MORTAR = (160, 155, 148); G = 2300
def save(im, n): im.save(os.path.join(A, f'b016_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room():
    im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
    return im, d
def hairline(d, x, y0, y1, seed=1, w=3):
    random.seed(seed); pts = []; yy = y0
    while yy < y1: pts.append((x + random.randint(-14, 14), yy)); yy += 40
    d.line(pts, fill=(120, 110, 100), width=w)
def stepped(d, x, y, steps=6, sx=70, sy=80, w=22):
    pts = [(x, y)]
    for i in range(steps): x += sx; pts.append((x, y)); y += sy; pts.append((x, y))
    d.line(pts, fill=INK, width=w, joint='curve'); return pts
def blocks(d, x0, y0, x1, y1, bw=240, bh=120):
    d.rectangle([x0, y0, x1, y1], fill=MORTAR)
    r = 0
    for y in range(y0, y1, bh):
        off = (bw // 2) * (r % 2)
        for x in range(x0 - off, x1, bw):
            d.rectangle([max(x0, x + 8), y + 8, min(x1, x + bw - 8), min(y1, y + bh - 8)], fill=BLOCK, outline=(150, 145, 138), width=3)
        r += 1
def card(d, x, y, ang=0, s=1.0):
    w, h = 520 * s, 330 * s; c = (x, y); pts = []
    for px, py in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        a = math.radians(ang); pts.append((c[0] + px * math.cos(a) - py * math.sin(a), c[1] + px * math.sin(a) + py * math.cos(a)))
    d.polygon(pts, fill=(70, 120, 200), outline=INK); d.line(pts + [pts[0]], fill=INK, width=8)
    return pts
# 1 hook: one wall, two cracks: thin hairline (FINE?) + wide stepped one (DANGER?)
im, d = room()
hairline(d, 430, 420, 1500, seed=3, w=7)
stepped(d, 760, 600, steps=6, sx=75, sy=105, w=26)
ctext(d, 'FINE?', 430, 1560, F(120), GREEN, stroke=6)
ctext(d, 'DANGER?', 980, 1380, F(120), RED, stroke=6)
worker(im, 720, G, 1.0, mood='shock', arm_l=(-1.3, -.8), arm_r=(1.3, -.8), look=(0, -1)); save(im, 'hook')
# 2 cut open the wall: plaster skin over blockwork; hairline stops in plaster, the other runs through the blocks
im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 110, F(110), INK); ctext(d, 'THE WALL', 720, 240, F(90), RED)
blocks(d, 120, 480, 1320, 1900)
d.rectangle([120, 480, 380, 1900], fill=WALL); d.line([380, 480, 380, 1900], fill=INK, width=8)            # plaster skin (left strip, thick for clarity)
d.rectangle([120, 480, 1320, 1900], outline=INK, width=12)
hairline(d, 250, 520, 1860, seed=5, w=5)
ctext(d, 'PLASTER', 250, 1950, F(64), INK); ctext(d, 'BLOCKS', 850, 1950, F(64), INK)
pts = stepped(d, 560, 560, steps=5, sx=120, sy=240, w=20)
for r in (120,): d.ellipse([250 - r, 1150 - r * 2.4, 250 + r, 1150 + r * 2.4], outline=GREEN, width=8)
save(im, 'cut')
# 3 the card test: bank card at a crack (0.76 mm thick)
im, d = room()
d.line([(300, 500), (380, 820), (360, 1100), (450, 1400), (430, 1750)], fill=INK, width=10)
card(d, 700, 1000, ang=-18)
d.rectangle([520, 930, 640, 1010], fill=(230, 200, 90), outline=INK, width=5)                                   # chip
ctext(d, '0.76 mm', 880, 1260, F(110), INK, stroke=0)
worker(im, 1120, G, 1.0, mood='smug', arm_l=(-1.6, -1.2), arm_r=(.8, -.4), look=(-1, -.5)); save(im, 'card')
# 4 width ladder: BRE Digest 251 bands
im = Image.new('RGB', (CW, CH), (250, 244, 232)); d = ImageDraw.Draw(im)
ctext(d, 'HOW WIDE?', 720, 120, F(120), INK)
rows = [('< 0.1 mm', 'HAIRLINE: NO REPAIR', GREEN, 4), ('UP TO 1 mm', 'FILL + PAINT', GREEN, 10), ('1-5 mm', 'FILL, CHECK DOORS', AMBER, 26),
        ('5-15 mm', 'OPEN UP + REPAIR', AMBER, 52), ('15-25 mm', 'WALL REPAIR', RED, 80), ('> 25 mm', 'STRUCTURAL', RED, 110)]
for i, (w, t, col, lw) in enumerate(rows):
    y = 380 + i * 290
    d.rounded_rectangle([90, y, 1350, y + 250], radius=30, fill='white', outline=col, width=10)
    d.line([(170, y + 30), (200, y + 120), (180, y + 220)], fill=INK, width=max(3, lw // 2))
    d.text((300, y + 40), w, font=F(86), fill=col, stroke_width=3, stroke_fill=INK)
    d.text((300, y + 150), t, font=F(62), fill=INK)
save(im, 'ladder')
# 5 red flags: stepped, horizontal, wider at one end
im, d = room()
ctext(d, 'RED FLAGS', 720, 120, F(130), RED, stroke=6)
stepped(d, 160, 420, steps=4, sx=70, sy=80, w=16); ctext(d, 'STEPPED', 330, 1150, F(70), INK)
d.line([(820, 700), (1340, 720)], fill=INK, width=22); ctext(d, 'SIDEWAYS', 1080, 800, F(70), INK)
d.polygon([(820, 1000), (900, 1000), (870, 1700), (860, 1700)], fill=INK); ctext(d, 'WIDER AT', 1100, 1250, F(70), INK); ctext(d, 'ONE END', 1100, 1340, F(70), INK)
worker(im, 380, G, .95, mood='worried', arm_l=(-1.0, -.5), arm_r=(1.4, -1.0), look=(1, -1), sweat=True); save(im, 'flags')
# 6 the pencil test: mark both ends + the date, check again in a month
im, d = room()
d.line([(560, 520), (640, 900), (610, 1250), (690, 1560)], fill=INK, width=12)
for (x, y) in ((560, 520), (690, 1560)): d.line([(x - 90, y), (x + 90, y)], fill=RED, width=12)
d.text((760, 470), '25 DEC', font=F(80), fill=RED); d.text((800, 1580), '25 DEC', font=F(80), fill=RED)
d.text((760, 900), 'GROWING?', font=F(90), fill=INK); d.text((760, 1010), 'CALL A PRO', font=F(90), fill=RED, stroke_width=3, stroke_fill=INK)
d.polygon([(330, 1100), (460, 1060), (480, 1100), (350, 1140)], fill=(250, 200, 60), outline=INK)              # pencil
worker(im, 300, G, .95, mood='happy', arm_l=(-.4, -.9), arm_r=(1.4, -1.2), look=(1, -1)); save(im, 'pencil')
fs = [Image.open(os.path.join(A, f'b016_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'card', 'ladder', 'flags', 'pencil')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b16.png'))
