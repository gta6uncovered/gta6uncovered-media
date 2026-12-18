"""Code-drawn scenes for b009 (why builders spray water on new concrete: curing). Side view of a fresh slab + cut-open view.
Output: hiddenbuild/assets/b009_*.png (1440x2560). No AI images, no brand or logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
GROUND, SLAB_T = 1960, 1760          # ground line, top of slab
SKY = (150, 205, 240); SAND = (226, 196, 140); CONC = (168, 170, 176); WET = (120, 126, 136)


def base(hot=False, wet=False):
    im = Image.new('RGB', (CW, CH), (255, 196, 150) if hot else SKY); d = ImageDraw.Draw(im)
    d.ellipse([1040, 300, 1340, 600], fill=(255, 220, 60), outline=(255, 170, 40), width=14)          # sun
    for k in range(12):
        a = k * math.pi / 6; d.line([(1190 + 190 * math.cos(a), 450 + 190 * math.sin(a)), (1190 + 260 * math.cos(a), 450 + 260 * math.sin(a))], fill=(255, 190, 40), width=16)
    d.rectangle([0, GROUND, CW, CH], fill=SAND); d.line([0, GROUND, CW, GROUND], fill=INK, width=9)
    d.rectangle([60, SLAB_T, CW - 60, GROUND], fill=WET if wet else CONC, outline=INK, width=10)       # slab
    for x in range(110, CW - 100, 120): d.line([x, GROUND - 10, x + 50, SLAB_T + 20], fill=(140, 142, 150), width=5)
    for x in (60, CW - 60): d.rectangle([x - 22, SLAB_T - 30, x + 22, GROUND], fill=(176, 120, 70), outline=INK, width=7)  # formwork
    return im


def spray(im, a, b, seed=3):
    d = ImageDraw.Draw(im); random.seed(seed)
    d.line([a, b], fill=(40, 120, 60), width=20)                                                      # hose nozzle line
    for _ in range(140):
        t = random.random(); x = b[0] + t * 420 + random.randint(-50, 50); y = b[1] + t * (SLAB_T - b[1]) + random.randint(-40, 40) - 160 * math.sin(t * math.pi)
        r = random.randint(7, 15); d.ellipse([x - r, y - r, x + r, y + r], fill=(80, 170, 235))


def cracks(d):
    random.seed(7)
    for x0 in (230, 520, 820, 1110):
        pts = [(x0, SLAB_T)]
        for i in range(5): pts.append((pts[-1][0] + random.randint(-40, 40), pts[-1][1] + 40))
        d.line(pts, fill=INK, width=9)


def save(im, n): im.save(os.path.join(A, f'b009_{n}.png'))


# 1 spraying water on fresh concrete in the sun
im = base(wet=True)
worker(im, 300, 1745, .95, mood='happy', arm_l=(-.4, .7), arm_r=(1, .1), look=(1, .3))
spray(im, (420, 1330), (520, 1300)); save(im, 'spray')
# 2 cut-open: inside the slab, water + cement grains grow crystals that lock the stones
im = Image.new('RGB', (CW, CH), (60, 66, 78)); d = ImageDraw.Draw(im)
d.rounded_rectangle([120, 700, CW - 120, 2100], radius=60, fill=(196, 198, 204), outline=INK, width=12)
random.seed(5)
for _ in range(14):                                                                                   # stones
    x, y, r = random.randint(240, CW - 240), random.randint(820, 1980), random.randint(55, 95)
    d.ellipse([x - r, y - r * .8, x + r, y + r * .8], fill=(150, 130, 110), outline=INK, width=7)
for _ in range(70):                                                                                   # cement grains + needle crystals
    x, y = random.randint(200, CW - 200), random.randint(780, 2030)
    d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(110, 112, 120))
    for k in range(5):
        a = random.random() * 2 * math.pi; d.line([(x, y), (x + 46 * math.cos(a), y + 46 * math.sin(a))], fill=(250, 250, 245), width=5)
for _ in range(45):                                                                                   # water drops
    x, y = random.randint(200, CW - 200), random.randint(780, 2030); d.ellipse([x - 12, y - 16, x + 12, y + 12], fill=(80, 170, 235), outline=INK, width=3)
save(im, 'inside')
# 3 left dry in the sun: cracks + dusty surface
im = base(hot=True); d = ImageDraw.Draw(im); cracks(d)
for k in range(4):                                                                                    # steam = water escaping
    x = 280 + k * 280; d.arc([x - 60, 1560, x + 60, 1700], 200, 340, fill='white', width=12); d.arc([x - 40, 1440, x + 80, 1580], 20, 160, fill='white', width=12)
worker(im, 1130, 1745, .95, mood='shock', arm_l=(-.6, -.9), arm_r=(.6, -.9), look=(-1, .4), sweat=True); save(im, 'cracked')
# 4 covered with a wet sheet, kept damp for 7 days
im = base(wet=True); d = ImageDraw.Draw(im)
pts = [(60, SLAB_T - 6)] + [(60 + i * 66, SLAB_T - 26 - 14 * math.sin(i * .9)) for i in range(1, 20)] + [(CW - 60, SLAB_T - 6)]
d.polygon(pts + [(CW - 60, SLAB_T + 30), (60, SLAB_T + 30)], fill=(214, 186, 130)); d.line(pts, fill=INK, width=9)
for x in range(140, CW - 100, 150): d.ellipse([x, SLAB_T - 20, x + 26, SLAB_T + 8], fill=(80, 170, 235))
for i in range(7):                                                                                    # 7 ticks = 7 days
    x = 160 + i * 170; d.rounded_rectangle([x, 820, x + 130, 950], radius=18, fill='white', outline=INK, width=8)
    d.line([(x + 28, 885), (x + 58, 918), (x + 104, 846)], fill=(40, 160, 70), width=14)
worker(im, 1100, 1745, .95, mood='smug', arm_l=(-.9, -.4), arm_r=(.6, .6), look=(-1, -.3)); save(im, 'covered')
fs = [Image.open(os.path.join(A, f'b009_{n}.png')).resize((540, 960)) for n in ('spray', 'inside', 'cracked', 'covered')]
c = Image.new('RGB', (2160, 960)); [c.paste(f, (540 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('B9SHEET', '/tmp/claude-0/b9.png'))
