"""Code-drawn scenes for b020 (the red glass bulb in a ceiling sprinkler: no wires, bursts at ~68 C).
Hook sprinkler on a ceiling, cut-open bulb + plug, burst + spray, movie myth vs real (one head), hanger danger, calm ending.
Output: assets/b020_*.png (1440x2560). No AI images, no brand or logo."""
import os
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
WALL = (232, 226, 214); CEIL = (245, 243, 238); BRASS = (215, 175, 70); RED = (225, 45, 40); BULB = (240, 70, 60)
WATER = (90, 170, 235); GREEN = (50, 175, 90); FIRE = (255, 140, 30); FIRE2 = (255, 210, 60); PAPER = (250, 244, 232)
FLOOR = (170, 150, 125); G = 2300; CY = 380
def save(im, n): im.save(os.path.join(A, f'b020_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room():
    im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, CW, CY], fill=CEIL); d.line([0, CY, CW, CY], fill=INK, width=9)
    d.rectangle([0, G, CW, CH], fill=FLOOR); d.line([0, G, CW, G], fill=INK, width=9)
    return im, d
def head(d, x, y=CY, s=1.0, bulb=True, broken=False):
    """Pendent sprinkler hanging from the ceiling at (x, y). Returns the bulb centre."""
    k = lambda v: int(v * s)
    d.rectangle([x - k(40), y, x + k(40), y + k(70)], fill=BRASS, outline=INK, width=6)            # threaded body
    d.polygon([(x - k(40), y + k(70)), (x - k(70), y + k(300)), (x - k(45), y + k(300)), (x - k(15), y + k(80))], fill=BRASS, outline=INK)
    d.polygon([(x + k(40), y + k(70)), (x + k(70), y + k(300)), (x + k(45), y + k(300)), (x + k(15), y + k(80))], fill=BRASS, outline=INK)
    d.rectangle([x - k(130), y + k(300), x + k(130), y + k(325)], fill=BRASS, outline=INK, width=6) # deflector
    for i in range(-3, 4): d.line([x + k(i * 36), y + k(300), x + k(i * 36), y + k(325)], fill=INK, width=4)
    bx, by = x, y + k(185)
    if bulb and not broken:
        d.rounded_rectangle([bx - k(20), y + k(80), bx + k(20), y + k(295)], radius=k(20), fill=BULB, outline=INK, width=5)
        d.ellipse([bx - k(9), y + k(110), bx + k(9), y + k(128)], fill=(255, 190, 180))               # air bubble
    if broken:
        for (dx, dy) in ((-60, 150), (55, 120), (-30, 260), (70, 240), (0, 330)):
            d.polygon([(bx + k(dx), by + k(dy - 185)), (bx + k(dx + 18), by + k(dy - 170)), (bx + k(dx - 6), by + k(dy - 150))], fill=BULB, outline=INK)
    return bx, by
def spray(d, x, y, w=520, n=13):
    for i in range(n):
        t = i / (n - 1) - .5
        d.line([(x + t * 120, y), (x + t * w * 2, y + 900)], fill=WATER, width=14)
    for i in range(30):
        px = x + ((i * 97) % (w * 2)) - w; py = y + 300 + ((i * 53) % 700)
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=WATER)
def fire(d, x, y, s=1.0):
    k = lambda v: int(v * s)
    d.polygon([(x - k(150), y), (x - k(90), y - k(260)), (x - k(30), y - k(150)), (x + k(10), y - k(380)), (x + k(70), y - k(170)), (x + k(130), y - k(280)), (x + k(160), y)], fill=FIRE, outline=INK, width=6)
    d.polygon([(x - k(80), y), (x - k(40), y - k(130)), (x + k(10), y - k(220)), (x + k(60), y - k(110)), (x + k(90), y)], fill=FIRE2)
# 1 hook: ceiling sprinkler, red circle, worker looking up
im, d = room()
bx, by = head(d, 720, s=1.6)
d.ellipse([bx - 120, by - 230, bx + 120, by + 230], outline=RED, width=14)
worker(im, 720, G, 1.0, mood='shock', arm_l=(-1.4, -1.4), arm_r=(1.0, -.4), look=(0, -1)); save(im, 'hook')
# 2 cut open the bulb
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 150, F(110), INK); ctext(d, 'THE RED BULB', 720, 265, F(90), RED)
d.rectangle([520, 420, 920, 760], fill=(120, 160, 200), outline=INK, width=10)                          # pipe full of water
ctext(d, 'WATER', 720, 520, F(70), 'white', stroke=4); ctext(d, 'PUSHING', 720, 610, F(55), 'white', stroke=4)
d.rectangle([560, 760, 880, 820], fill=(170, 170, 180), outline=INK, width=8)                           # plug / cap
ctext(d, 'PLUG', 720, 830, F(50), INK)
d.rounded_rectangle([640, 900, 800, 1700], radius=80, fill=BULB, outline=INK, width=10)               # bulb
d.ellipse([690, 980, 750, 1040], fill=(255, 195, 185), outline=INK, width=4)
for y in (1150, 1300, 1450): d.line([(660, y), (780, y)], fill=(255, 150, 140), width=6)
d.line([(820, 1300), (1040, 1300)], fill=INK, width=8); ctext(d, 'LIQUID', 1170, 1240, F(60), INK); ctext(d, 'INSIDE', 1170, 1310, F(60), INK)
d.line([(760, 1010), (1000, 1010)], fill=INK, width=6); ctext(d, 'AIR', 1100, 975, F(56), INK)
d.rectangle([380, 1700, 1060, 1760], fill=BRASS, outline=INK, width=8)
ctext(d, 'BULB HOLDS THE PLUG IN', 720, 1880, F(72), INK); save(im, 'cut')
# 3 heat -> burst -> spray
im, d = room()
fire(d, 720, G - 20, 1.2)
bx, by = head(d, 720, s=1.6, broken=True)
spray(d, 720, CY + 520)
ctext(d, '~68°C:', 720, 1250, F(140), RED, stroke=6); ctext(d, 'GLASS SHATTERS', 720, 1420, F(105), 'white', stroke=6)
save(im, 'burst')
# 4 myth vs real: one head over the fire, the rest dry
im, d = room()
for x in (200, 720, 1240): head(d, x, s=.9, broken=(x == 1240))
spray(d, 1240, CY + 290, w=260, n=9)
fire(d, 1240, G - 20, .8)
ctext(d, 'MOVIES: ALL OF THEM', 560, 900, F(78), INK); d.line([(170, 945), (950, 945)], fill=RED, width=16)
ctext(d, 'REAL: ONLY THE HOT ONE', 600, 1060, F(78), GREEN, stroke=4)
worker(im, 520, G, .85, mood='happy', arm_l=(-1.2, .2), arm_r=(1.5, -.9), look=(1, -.4)); save(im, 'myth')
# 5 shirt on a hanger hooked on the sprinkler -> leak into your flat
im, d = room()
bx, by = head(d, 720, s=1.6, broken=True)
spray(d, 720, CY + 520, w=600)
d.arc([620, CY + 360, 820, CY + 520], 180, 360, fill=INK, width=12)                                    # hanger hook
d.polygon([(720, CY + 440), (480, CY + 620), (960, CY + 620)], outline=INK, fill=None); d.line([(480, CY + 620), (960, CY + 620)], fill=INK, width=10)
d.polygon([(500, CY + 630), (940, CY + 630), (1000, CY + 1150), (440, CY + 1150)], fill=(90, 120, 200), outline=INK, width=8)  # shirt
d.rectangle([0, G - 70, CW, G], fill=WATER)
worker(im, 1220, G, .7, mood='worried', arm_l=(-1.4, -1.6), arm_r=(1.4, -1.6), look=(-1, -.4), sweat=True); save(im, 'hanger')
# 6 calm ending: no power, just heat
im, d = room()
bx, by = head(d, 720, s=1.6)
d.ellipse([bx - 120, by - 230, bx + 120, by + 230], outline=GREEN, width=14)
ctext(d, 'NO POWER. NO BUTTON.', 720, 1050, F(88), INK); ctext(d, 'JUST HEAT.', 720, 1180, F(120), RED, stroke=5)
worker(im, 720, G, .95, mood='happy', arm_l=(-1.5, -1.5), arm_r=(1.0, .2), look=(0, -1)); save(im, 'end')
fs = [Image.open(os.path.join(A, f'b020_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'burst', 'myth', 'hanger', 'end')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b20.png'))
