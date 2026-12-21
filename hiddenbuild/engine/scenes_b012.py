"""Code-drawn scenes for b012 (the test button in your electrical box: RCD). Box + T button, cut-open RCD ring,
leaking kettle through a person, lights-off test. Output: assets/b012_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
ROOM = (250, 226, 180); FLOOR = (190, 140, 95); RED = (225, 50, 45); BLUE = (50, 120, 225); YEL = (255, 215, 50); G = 2300
def save(im, n): im.save(os.path.join(A, f'b012_{n}.png'))
def base(wall=ROOM, fl=FLOOR):
    im = Image.new('RGB', (CW, CH), wall); d = ImageDraw.Draw(im)
    d.rectangle([0, G - 60, CW, CH], fill=fl); d.line([0, G - 60, CW, G - 60], fill=INK, width=9); return im, d
def ctext(d, x, y, s, f, col): d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=col)
def bolt(d, x, y, s, col=YEL):
    p = [(0, -60), (-34, 12), (-4, 12), (-16, 64), (36, -14), (6, -14), (22, -60)]
    d.polygon([(x + a * s, y + b * s) for a, b in p], fill=col, outline=INK, width=max(4, int(6 * s)))
def box(d, x, y, on=True):
    d.rounded_rectangle([x, y, x + 860, y + 620], radius=36, fill=(236, 239, 243), outline=INK, width=12)
    d.rounded_rectangle([x + 50, y + 110, x + 810, y + 510], radius=16, fill=(70, 76, 88), outline=INK, width=8)
    d.rectangle([x + 80, y + 150, x + 390, y + 470], fill='white', outline=INK, width=8)                 # RCD (double width)
    d.rectangle([x + 110, y + 190, x + 230, y + 430], fill=(210, 214, 220), outline=INK, width=6)
    ty = y + 210 if on else y + 330
    d.rectangle([x + 125, ty, x + 215, ty + 80], fill=(40, 150, 80) if on else RED, outline=INK, width=6)
    d.rounded_rectangle([x + 260, y + 250, x + 370, y + 360], radius=18, fill=YEL, outline=INK, width=9)   # T button
    ctext(d, x + 315, y + 262, 'T', F(84), INK)
    for i in range(5):
        bx = x + 415 + i * 76
        d.rectangle([bx, y + 150, bx + 68, y + 470], fill='white', outline=INK, width=6)
        d.rectangle([bx + 16, y + 230, bx + 52, y + 310], fill=(60, 70, 85))
# 1 hook: box on wall, worker's finger on the T
im, d = base(); box(d, 290, 860)
for a in range(0, 360, 30):
    r = math.radians(a); d.line([(605 + 95 * math.cos(r), 1165 + 95 * math.sin(r)), (605 + 135 * math.cos(r), 1165 + 135 * math.sin(r))], fill=RED, width=12)
worker(im, 960, G, 1.05, mood='shock', arm_l=(-1.45, -4.55), arm_r=(.8, -.6), look=(-1, -1)); d = ImageDraw.Draw(im)
save(im, 'box')
# 2 cut-open RCD: ring with live + neutral wires through it
im = Image.new('RGB', (CW, CH), (214, 232, 246)); d = ImageDraw.Draw(im)
d.rounded_rectangle([170, 520, 1270, 1560], radius=50, fill=(248, 249, 251), outline=INK, width=16)
d.rounded_rectangle([230, 580, 1210, 1500], radius=30, fill=(92, 100, 116), outline=INK, width=8)
d.ellipse([400, 700, 1040, 1340], fill=(205, 135, 60), outline=INK, width=12); d.ellipse([530, 830, 910, 1210], fill=(92, 100, 116), outline=INK, width=12)
for a in range(-40, 41, 8):                                                                              # sensing coil on ring
    r = math.radians(a); d.line([(720 + 195 * math.cos(r), 1020 + 195 * math.sin(r)), (720 + 315 * math.cos(r), 1020 + 315 * math.sin(r))], fill=(250, 215, 130), width=14)
for x, c, up in ((640, RED, 0), (800, BLUE, 1)):
    d.line([(x, 440), (x, 1660)], fill=INK, width=64); d.line([(x, 440), (x, 1660)], fill=c, width=46)
    for y in (620, 1020, 1420):
        s = -1 if up else 1; d.polygon([(x - 44, y - 26 * s), (x + 44, y - 26 * s), (x, y + 44 * s)], fill='white', outline=INK, width=6)
ctext(d, 420, 1380, 'OUT', F(84), (255, 140, 130)); ctext(d, 1030, 1380, 'BACK', F(84), (150, 200, 255))
save(im, 'ring')
# 3 faulty kettle: some current escapes through a person to the floor
im, d = base((255, 214, 190), (170, 175, 185))
d.rectangle([0, 1560, 640, G - 60], fill=(150, 105, 70), outline=INK, width=10); d.rectangle([0, 1500, 680, 1570], fill=(225, 225, 230), outline=INK, width=9)
d.line([(0, 1330), (110, 1330), (110, 1440), (200, 1440)], fill=INK, width=20)
d.polygon([(200, 1500), (520, 1500), (480, 1160), (240, 1160)], fill=(185, 195, 208), outline=INK, width=12)
d.arc([190, 1040, 530, 1290], 180, 360, fill=INK, width=26); d.polygon([(475, 1210), (590, 1160), (500, 1300)], fill=(185, 195, 208), outline=INK, width=10)
bolt(d, 360, 1340, 1.5)
worker(im, 960, G, 1.15, mood='shock', arm_l=(-1.75, -1.6), arm_r=(1, -1.2), look=(-1, 0), sweat=True); d = ImageDraw.Draw(im)
pts = [(490, 1490), (535, 1645), (760, 1880), (930, 1990), (905, 2160), (890, 2310)]
d.line(pts, fill=INK, width=34, joint='curve'); d.line(pts, fill=YEL, width=20, joint='curve')
for x, y in ((760, 1480), (1240, 1380), (700, 1950), (1250, 1900)): bolt(d, x, y, 1.0)
for r in (80, 140, 200): d.arc([890 - r, 2330 - r // 3, 890 + r, 2330 + r // 3], 0, 360, fill=RED, width=9)
save(im, 'leak')
# 4 test passed: lights off, switch down, happy worker with torch glow
im, d = base((62, 70, 105), (45, 48, 70))
d.line([(1130, 0), (1130, 420)], fill=INK, width=12); d.ellipse([1060, 410, 1200, 560], fill=(100, 105, 125), outline=INK, width=9)
d.ellipse([110, 440, 1330, 1420], fill=(112, 116, 142)); box(d, 290, 620, on=False)
worker(im, 960, G, 1.05, mood='happy', arm_l=(-1.0, -.9), arm_r=(.9, -1.0), look=(-1, -1)); d = ImageDraw.Draw(im)
d.ellipse([330, 1370, 620, 1660], fill=(50, 175, 90), outline=INK, width=12); d.line([(400, 1520), (460, 1585), (555, 1450)], fill='white', width=36, joint='curve')
save(im, 'off')
fs = [Image.open(os.path.join(A, f'b012_{n}.png')).resize((360, 640)) for n in ('box', 'ring', 'leak', 'off')]
c = Image.new('RGB', (1440, 640)); [c.paste(f, (360 * i, 0)) for i, f in enumerate(fs)]; c.save('/tmp/b12.png')
