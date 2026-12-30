"""Code-drawn scenes for b021 (AC remote on 18 C does not cool faster; DEWA: up to 9% per degree; set 24).
Hook remote showing 18 C under a wall AC, cut-open 'same speed' view, temperature race (18 vs 24 lines drop the same),
bill with '+9% per degree', fix remote on 24 + AUTO, calm ending.
Output: assets/b021_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
ROOM = (246, 238, 222); ROOM2 = (232, 222, 204); FLOOR = (190, 160, 120); RED = (225, 50, 45)
BLUE = (70, 150, 235); COLD = (120, 200, 255); GREEN = (50, 175, 90); LCD = (190, 225, 200); G = 2300
def save(im, n): im.save(os.path.join(A, f'b021_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room():
    im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
    for x in range(0, CW, 240): d.line([(x, 0), (x, G)], fill=ROOM2, width=4)
    d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
    return im, d
def arrow(d, a, b, col, w=16):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 50 * math.cos(ang + s), b[1] + 50 * math.sin(ang + s))], fill=col, width=w)
def wall_ac(d, x0=260, y0=300, x1=1180, y1=640, air=True):
    d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=(245, 246, 248), outline=INK, width=12)
    d.rectangle([x0 + 40, y1 - 70, x1 - 40, y1 - 40], fill=(210, 214, 220), outline=INK, width=6)
    d.ellipse([x1 - 110, y0 + 50, x1 - 80, y0 + 80], fill=GREEN)
    if air:
        for x in range(x0 + 80, x1 - 40, 170): arrow(d, (x, y1 + 20), (x - 30, y1 + 200), COLD, 12)
def remote(d, cx, cy, temp, s=1.0, col=INK, auto=False):
    k = lambda v: int(v * s)
    d.rounded_rectangle([cx - k(230), cy - k(560), cx + k(230), cy + k(560)], radius=k(110), fill=(250, 250, 252), outline=INK, width=k(14))
    d.rounded_rectangle([cx - k(170), cy - k(460), cx + k(170), cy - k(130)], radius=k(30), fill=LCD, outline=INK, width=k(10))
    f = F(k(190)); t = f'{temp}°'
    d.text((cx - d.textlength(t, font=f) / 2 + k(10), cy - k(440)), t, font=f, fill=col)
    d.text((cx - k(150), cy - k(200)), 'AUTO' if auto else 'COOL', font=F(k(46)), fill=INK)
    for i, (dx, dy) in enumerate(((-110, 30), (110, 30), (-110, 200), (110, 200), (0, 380))):
        r = k(70) if i < 4 else k(90)
        d.ellipse([cx + k(dx) - r, cy + k(dy) - r, cx + k(dx) + r, cy + k(dy) + r], fill=(215, 218, 225) if i != 4 else (230, 70, 60), outline=INK, width=k(8))
    ctext(d, '+', cx + k(110), cy + k(-20), F(k(90)), INK); ctext(d, '-', cx - k(110), cy + k(-20), F(k(90)), INK)
# 1 hook: wall AC + giant remote on 18, red circle, sweating worker pressing it
im, d = room(); wall_ac(d)
remote(d, 720, 1350, 18, s=1.0, col=RED)
d.ellipse([400, 760, 1040, 1110], outline=RED, width=16)
worker(im, 1200, G, .75, mood='worried', arm_l=(-1.6, -1.2), arm_r=(1.0, .2), look=(-1, -.6), sweat=True); save(im, 'hook')
# 2 cut open: the remote only sets a target; the compressor has one speed
im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 120, F(110), INK); ctext(d, 'THE REMOTE', 720, 250, F(90), RED)
remote(d, 330, 900, 18, s=.55, col=RED); remote(d, 1110, 900, 24, s=.55, col=GREEN)
ctext(d, 'IT ONLY SETS A STOP POINT', 720, 1300, F(80), INK)
for cx, col in ((330, RED), (1110, GREEN)):
    d.rounded_rectangle([cx - 230, 1450, cx + 230, 1850], radius=30, fill=(225, 228, 232), outline=INK, width=10)  # compressor box
    d.ellipse([cx - 130, 1520, cx + 130, 1780], fill='white', outline=INK, width=8)
    d.line([(cx, 1650), (cx + 80, 1570)], fill=col, width=14)                                                  # same needle
    ctext(d, 'COMPRESSOR', cx, 1880, F(52), INK)
ctext(d, 'NOT FASTER', 720, 2020, F(120), RED, stroke=5); save(im, 'cut')
# 3 temperature race: both lines fall the same; 18 keeps going = extra hours
im = Image.new('RGB', (CW, CH), (250, 246, 238)); d = ImageDraw.Draw(im)
ctext(d, 'ROOM TEMPERATURE', 720, 180, F(90), INK)
x0, y0, x1, y1 = 180, 400, 1300, 1700
d.line([(x0, y0), (x0, y1), (x1, y1)], fill=INK, width=12)
for t, y in ((32, 450), (24, 1050), (18, 1550)): d.text((40, y - 40), str(t), font=F(70), fill=INK)
d.line([(x0, 450), (720, 1050)], fill=BLUE, width=26)                    # same slope to 24
d.line([(720, 1050), (x1, 1050)], fill=GREEN, width=20)                  # 24 setting stops here
d.line([(720, 1050), (1170, 1550)], fill=RED, width=26)                  # 18 keeps going down, same slope
d.line([(1170, 1550), (x1, 1550)], fill=RED, width=20)
d.ellipse([690, 1020, 750, 1080], fill=GREEN, outline=INK, width=6)
ctext(d, 'SAME DROP TO 24', 720, 1760, F(96), INK)
ctext(d, 'THEN IT JUST KEEPS RUNNING', 720, 1880, F(72), RED, stroke=4); save(im, 'race')
# 4 the bill: '+9% per degree'
im = Image.new('RGB', (CW, CH), (255, 226, 190)); d = ImageDraw.Draw(im)
d.rectangle([270, 330, 1170, 1650], fill='white', outline=INK, width=12)
for y in range(470, 1300, 110): d.line([(360, y), (1080, y)], fill=(205, 205, 210), width=14)
d.rectangle([300, 1360, 760, 1520], fill=(240, 240, 244), outline=INK, width=6); ctext(d, 'COOLING', 530, 1400, F(66), INK)
d.ellipse([680, 860, 1380, 1560], fill=(255, 236, 234), outline=RED, width=22)
ctext(d, 'UP TO', 1030, 980, F(90), RED); ctext(d, '+9%', 1030, 1080, F(190), RED, stroke=6); ctext(d, 'PER °C', 1030, 1290, F(80), RED)
worker(im, 520, 2350, .85, mood='shock', arm_l=(-.9, -1.2), arm_r=(.9, -1.2), look=(1, -1)); save(im, 'bill')
# 5 fix: remote on 24 + AUTO, green tick
im, d = room(); wall_ac(d)
remote(d, 720, 1350, 24, s=1.0, col=GREEN, auto=True)
d.line([(1000, 1000), (1100, 1120), (1320, 820)], fill=GREEN, width=34)
worker(im, 260, G, .75, mood='happy', arm_l=(-1.2, -1.4), arm_r=(1.4, -1.0), look=(1, -.6)); save(im, 'fix')
# 6 calm ending
im, d = room(); wall_ac(d)
ctext(d, '18 IS NOT FASTER.', 720, 900, F(100), INK); ctext(d, '24 SAVES.', 720, 1040, F(150), GREEN, stroke=6)
worker(im, 720, G, 1.0, mood='happy', arm_l=(-1.5, -1.5), arm_r=(1.5, -1.5), look=(0, -1)); save(im, 'end')
fs = [Image.open(os.path.join(A, f'b021_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'race', 'bill', 'fix', 'end')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b21.png'))
