"""Code-drawn scenes for b008 (why you never wedge a fire door open). Cross-section: corridor | wall + door | stairs.
Output: hiddenbuild/assets/b008_*.png (1440x2560). No AI images, no brand or logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
FLOOR, TOP, WX = 1960, 660, 640          # floor line, ceiling line, wall x
RED = (225, 50, 40); DOOR = (176, 58, 48); CONC = (150, 152, 158)


def base(hot=False):
    im = Image.new('RGB', (CW, CH), (92, 98, 110)); d = ImageDraw.Draw(im)
    d.rectangle([0, TOP, WX, FLOOR], fill=(255, 214, 170) if hot else (238, 226, 204))            # corridor
    d.rectangle([WX + 60, TOP, CW, FLOOR], fill=(206, 226, 234))                                  # stairs
    d.rectangle([0, FLOOR, CW, FLOOR + 90], fill=CONC); d.rectangle([0, TOP - 80, CW, TOP], fill=CONC)
    for y in (TOP, FLOOR, TOP - 80, FLOOR + 90): d.line([0, y, CW, y], fill=INK, width=9)
    for x in range(40, CW, 130):                                                                  # cut-concrete hatch
        for y0 in (TOP - 80, FLOOR): d.line([x, y0 + 78, x + 60, y0 + 14], fill=(112, 114, 122), width=6)
    for i in range(7):                                                                            # stair flight arriving from the floor above
        x = 1090 + i * 52; y = FLOOR - (i + 1) * 92
        d.rectangle([x, y, CW, FLOOR - 4], fill=(150 + i * 5, 157 + i * 5, 168 + i * 5)); d.line([(x, y + 92), (x, y), (CW, y)], fill=INK, width=7)
    d.line([(1070, 1600), (1440, 946)], fill=INK, width=26); d.line([(1070, 1600), (1440, 946)], fill=(255, 205, 60), width=14)
    d.line([(1078, 1590), (1078, FLOOR - 8)], fill=INK, width=14)
    d.rounded_rectangle([930, 720, 1250, 830], radius=14, fill=(30, 150, 80), outline=INK, width=8)  # exit sign: arrow + runner-free
    d.line([(980, 775), (1150, 775)], fill='white', width=20); d.polygon([(1205, 775), (1140, 738), (1140, 812)], fill='white')
    d.rectangle([WX, TOP, WX + 60, 1080], fill=CONC, outline=INK, width=8)                        # wall above the door
    return im


def flames(im, s=1.0):
    d = ImageDraw.Draw(im); random.seed(4)
    for col, k in (((235, 70, 30), 1.0), ((255, 140, 30), .72), ((255, 220, 80), .42)):
        for i in range(5):
            x = 40 + i * 95; h = (560 + 170 * math.sin(i * 2.1)) * k * s; w = 105 * (k * .6 + .4)
            d.polygon([(x - w, FLOOR - 6), (x - w * .8, FLOOR - h * .45), (x - w * .25, FLOOR - h * .6), (x + w * .1, FLOOR - h), (x + w * .55, FLOOR - h * .5), (x + w, FLOOR - 6)], fill=col)


def smoke(im, pts, seed=1):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); random.seed(seed)
    for (x0, y0, x1, y1, n, r0, r1) in pts:
        for _ in range(n):
            x, y, r = random.randint(x0, x1), random.randint(y0, y1), random.randint(r0, r1); g = random.randint(38, 78)
            d.ellipse([x - r, y - r * .8, x + r, y + r * .8], fill=(g, g, g + 5, 235))
    lay = lay.filter(ImageFilter.GaussianBlur(9)); im.paste(lay, (0, 0), lay)


def cover(im):  # redraw slabs + wall over smoke that spilled past the cut lines
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, CW, TOP - 80], fill=(92, 98, 110)); d.rectangle([0, TOP - 80, CW, TOP], fill=CONC)
    for y in (TOP - 80, TOP): d.line([0, y, CW, y], fill=INK, width=9)
    for x in range(40, CW, 130): d.line([x, TOP - 2, x + 60, TOP - 66], fill=(112, 114, 122), width=6)
    d.rectangle([WX, TOP, WX + 60, 1080], fill=CONC, outline=INK, width=8)


def door_open(d):
    d.rectangle([WX + 30, 1085, WX + 400, FLOOR - 6], fill=DOOR, outline=INK, width=11)
    d.rectangle([WX + 80, 1170, WX + 180, 1440], fill=(190, 220, 232), outline=INK, width=8)
    d.rectangle([WX + 310, 1530, WX + 366, 1560], fill=(225, 228, 232), outline=INK, width=6)
    d.line([(WX + 40, 1100), (WX + 190, 1060), (WX + 60, 1040)], fill=INK, width=14, joint='curve')  # closer arm


def wedge(d):
    d.polygon([(WX + 330, FLOOR - 4), (WX + 520, FLOOR - 4), (WX + 360, FLOOR - 92)], fill=(225, 160, 70)); d.line([(WX + 330, FLOOR - 4), (WX + 520, FLOOR - 4), (WX + 360, FLOOR - 92), (WX + 330, FLOOR - 4)], fill=INK, width=9)


def door_closed(d):
    d.rectangle([WX + 4, 1080, WX + 56, FLOOR - 6], fill=DOOR, outline=INK, width=10)
    d.rectangle([WX + 56, 1500, WX + 92, 1530], fill=(225, 228, 232), outline=INK, width=6)
    d.rounded_rectangle([WX + 56, 1100, WX + 150, 1140], radius=8, fill=(200, 205, 212), outline=INK, width=7)


def bag(d, x, y, col):
    d.arc([x - 34, y - 60, x + 34, y + 40], 180, 360, fill=INK, width=9)
    d.polygon([(x - 62, y), (x + 62, y), (x + 74, y + 150), (x - 74, y + 150)], fill=col); d.line([(x - 62, y), (x + 62, y), (x + 74, y + 150), (x - 74, y + 150), (x - 62, y)], fill=INK, width=8)


def arrow(d, a, b, col, w=26):
    t = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(t), math.sin(t)
    d.line([a, (b[0] - 36 * c, b[1] - 36 * s)], fill=col, width=w)
    d.polygon([b, (b[0] - 60 * c + 42 * s, b[1] - 60 * s - 42 * c), (b[0] - 60 * c - 42 * s, b[1] - 60 * s + 42 * c)], fill=col)


def save(im, n): im.save(os.path.join(A, f'b008_{n}.png'))


# 1 wedged open, shopping bags
im = base(); d = ImageDraw.Draw(im); door_open(d); wedge(d)
arrow(d, (1290, 1660), (1140, 1870), (255, 195, 30))
worker(im, 300, 1945, .95, mood='smug', arm_l=(-.55, .75), arm_r=(.55, .75), look=(1, .2))
d = ImageDraw.Draw(im); bag(d, 108, 1645, (90, 170, 120)); bag(d, 492, 1645, (90, 130, 210)); save(im, 'wedge')
# 2 fire: smoke pours through into the stairs
im = base(True); flames(im); d = ImageDraw.Draw(im); door_open(d); wedge(d)
smoke(im, [(0, 690, 640, 1080, 90, 60, 120), (640, 720, 1440, 1230, 130, 70, 140), (900, 1200, 1440, 1480, 26, 60, 110)])
cover(im); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
for r in (200, 330, 460): ld.ellipse([WX + 30 - r, 1330 - r, WX + 30 + r, 1330 + r], outline=RED + (150,), width=22)
im.paste(lay, (0, 0), lay)
worker(im, 1235, 1945, .9, mood='shock', arm_l=(-.5, -.9), arm_r=(.5, -.9), look=(-1, -.6), sweat=True); save(im, 'smoke')
# 3 door closed: fire and smoke stay on one side
im = base(True); flames(im); smoke(im, [(0, 690, 560, 1180, 130, 60, 120)], 2)
d = ImageDraw.Draw(im); d.rectangle([WX + 60, TOP, WX + 190, FLOOR - 5], fill=(206, 226, 234)); cover(im); d = ImageDraw.Draw(im); door_closed(d)
worker(im, 1010, 1945, .95, mood='happy', arm_l=(-.5, -.8), arm_r=(1, -.3), look=(1, 0)); save(im, 'closed')
# 4 magnet wired to the alarm
im = base(); d = ImageDraw.Draw(im); door_open(d)
d.line([(WX + 440, 1260), (WX + 440, 900), (430, 900), (430, 860)], fill=RED, width=14, joint='curve')
d.rounded_rectangle([WX + 396, 1210, WX + 490, 1310], radius=14, fill=(205, 210, 218), outline=INK, width=9); d.ellipse([WX + 418, 1232, WX + 468, 1288], fill=(120, 126, 136), outline=INK, width=7)
d.ellipse([340, 720, 520, 900], fill=RED, outline=INK, width=10); d.ellipse([395, 775, 465, 845], fill=(255, 235, 225), outline=INK, width=7)
for r in (125, 165): d.arc([430 - r, 810 - r, 430 + r, 810 + r], 140, 220, fill=RED, width=12); d.arc([430 - r, 810 - r, 430 + r, 810 + r], -40, 40, fill=RED, width=12)
worker(im, 300, 1945, .95, mood='happy', arm_l=(-.6, .5), arm_r=(.9, -.8), look=(1, -.6)); save(im, 'magnet')
fs = [Image.open(os.path.join(A, f'b008_{n}.png')).resize((540, 960)) for n in ('wedge', 'smoke', 'closed', 'magnet')]
c = Image.new('RGB', (2160, 960)); [c.paste(f, (540 * i, 0)) for i, f in enumerate(fs)]; c.save('/tmp/b8.png')
