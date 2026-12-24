"""Code-drawn scenes for b015 (the dirty AC filter: rinse it, the AC uses 5-15% less power - US DOE).
Grey filter at the sink, cut-open indoor unit with the filter in front of the coil, AC 'breathing through a blanket',
bill card, rinse at the tap. Output: assets/b015_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
ROOM = (246, 238, 222); ROOM2 = (232, 222, 204); FLOOR = (190, 160, 120); RED = (225, 50, 45)
BLUE = (70, 150, 235); COLD = (120, 200, 255); WARM = (255, 140, 70); GREY = (140, 135, 128); DUST = (165, 155, 140)
CLEAN = (215, 240, 255); GREEN = (50, 175, 90); G = 2300
def save(im, n): im.save(os.path.join(A, f'b015_{n}.png'))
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
def mesh(d, x0, y0, x1, y1, dirty=True):
    """Filter panel: frame + mesh; dirty = grey fluff blobs."""
    d.rounded_rectangle([x0, y0, x1, y1], radius=20, fill=GREY if dirty else CLEAN, outline=INK, width=10)
    for x in range(x0 + 30, x1 - 10, 34): d.line([(x, y0 + 14), (x, y1 - 14)], fill=(110, 105, 100) if dirty else (150, 200, 235), width=4)
    for y in range(y0 + 30, y1 - 10, 34): d.line([(x0 + 14, y), (x1 - 14, y)], fill=(110, 105, 100) if dirty else (150, 200, 235), width=4)
    if dirty:
        k = 0
        for y in range(y0 + 40, y1 - 30, 90):
            for x in range(x0 + 40 + (k % 2) * 45, x1 - 40, 120):
                d.ellipse([x - 34, y - 22, x + 34, y + 22], fill=DUST, outline=(120, 112, 100), width=3)
            k += 1
def indoor(d, x0, y0, x1, y1, dirty=True):
    d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=(245, 246, 248), outline=INK, width=12)
    d.rectangle([x0 + 40, y1 - 70, x1 - 40, y1 - 40], fill=(210, 214, 220), outline=INK, width=6)       # vent louvre
    return (x0, y0, x1, y1)
# 1 hook: worker holds up a grey filter beside a wall AC, question marks
im, d = room(); indoor(d, 260, 380, 1180, 760)
mesh(d, 300, 1200, 900, 1900, dirty=True)
for x, y in ((1000, 1050), (1130, 1230)): d.text((x, y), '?', font=F(220), fill=RED, stroke_width=10, stroke_fill='white')
worker(im, 1080, G, 1.0, mood='shock', arm_l=(-1.5, -1.0), arm_r=(.8, -.5), look=(-1, -.6)); save(im, 'hook')
# 2 cut-open indoor unit: room air -> filter (grey) -> cold coil -> cool air out
im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 120, F(110), INK); ctext(d, 'THE FILTER', 720, 250, F(90), RED)
d.rounded_rectangle([120, 560, 1320, 1500], radius=50, fill=(245, 246, 248), outline=INK, width=14)
mesh(d, 200, 640, 1240, 820, dirty=True)                                                                      # filter on top (air inlet)
d.rectangle([240, 900, 1200, 1180], fill=COLD, outline=INK, width=8)                                          # coil
for x in range(260, 1200, 30): d.line([x, 908, x, 1172], fill=(60, 120, 200), width=5)
d.ellipse([560, 1210, 880, 1440], fill=(210, 214, 220), outline=INK, width=8)                                 # fan
for x in range(260, 1220, 160): arrow(d, (x + 30, 360), (x, 600), WARM, 14)                                   # room air in
for x in range(300, 1200, 180): arrow(d, (x, 1540), (x, 1760), BLUE, 14)                                      # cool air out
for r in (110, 160): d.ellipse([720 - r * 3.2, 730 - r, 720 + r * 3.2, 730 + r], outline=RED, width=8)
save(im, 'cut')
# 3 the joke: AC breathing through a blanket, weak air, sweating worker
im, d = room(); indoor(d, 260, 380, 1180, 760)
d.polygon([(220, 340), (1220, 340), (1260, 980), (1100, 940), (900, 1010), (700, 950), (480, 1020), (300, 950), (180, 990)], fill=GREY, outline=INK)
for (x, y) in ((420, 560), (700, 620), (980, 540), (560, 820), (880, 860)): d.ellipse([x - 50, y - 30, x + 50, y + 30], fill=DUST, outline=(120, 112, 100), width=3)
for x in (500, 760, 1020): d.line([(x, 1060), (x + 10, 1140)], fill=BLUE, width=8)                           # tiny weak air
worker(im, 720, G, 1.0, mood='worried', arm_l=(-1.2, -.3), arm_r=(1.2, -.3), look=(0, -1), sweat=True); save(im, 'blanket')
# 4 the bill: big paper bill, 'up to -15%' stamp
im = Image.new('RGB', (CW, CH), (255, 226, 190)); d = ImageDraw.Draw(im)
d.rectangle([270, 330, 1170, 1650], fill='white', outline=INK, width=12)
for y in range(470, 1300, 110): d.line([(360, y), (1080, y)], fill=(205, 205, 210), width=14)
d.rectangle([300, 1360, 760, 1520], fill=(240, 240, 244), outline=INK, width=6)
ctext(d, 'AC POWER', 530, 1400, F(66), INK)
d.ellipse([700, 880, 1360, 1540], fill=(235, 250, 238), outline=GREEN, width=22)
ctext(d, 'UP TO', 1030, 1030, F(90), GREEN)
ctext(d, '-15%', 1030, 1140, F(170), GREEN, stroke=6)
worker(im, 520, 2350, .85, mood='happy', arm_l=(-.9, -.9), arm_r=(.9, -.9), look=(1, -1)); save(im, 'bill')
# 5 the fix: rinse at the tap, filter turns clean blue
im, d = room()
d.rectangle([140, 1500, 1000, 1640], fill=(235, 238, 242), outline=INK, width=10)                             # sink edge
d.rectangle([540, 1100, 600, 1300], fill=(190, 195, 200), outline=INK, width=8); d.rectangle([540, 1100, 760, 1150], fill=(190, 195, 200), outline=INK, width=8)
d.line([(720, 1160), (720, 1500)], fill=COLD, width=40)
mesh(d, 300, 1260, 900, 1480, dirty=False)
for x, y in ((380, 1210), (850, 1230)): d.text((x, y - 120), '+', font=F(120), fill=GREEN, stroke_width=6, stroke_fill='white')
worker(im, 1160, G, 1.0, mood='happy', arm_l=(-1.6, -.9), arm_r=(.8, -.5), look=(-1, -.6)); save(im, 'rinse')
fs = [Image.open(os.path.join(A, f'b015_{n}.png')).resize((288, 512)) for n in ('hook', 'cut', 'blanket', 'bill', 'rinse')]
c = Image.new('RGB', (1440, 512)); [c.paste(f, (288 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b15.png'))
