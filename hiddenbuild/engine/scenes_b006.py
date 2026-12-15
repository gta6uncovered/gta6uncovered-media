"""Code-drawn scenes for b006 (why your sink keeps water in its bend on purpose: the P-trap water seal).
Output: hiddenbuild/assets/b006_*.png (1440x2560). No AI images, no brand or logo."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, shaded, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
GAS = (120, 175, 50); WATER = (60, 150, 225); EMPTY = (238, 240, 242)
WEIR = 1322  # water level = bottom of the trap arm


def path():
    p = [(620, y) for y in range(1010, 1440, 6)]
    p += [(750 - 130 * math.cos(math.radians(a)), 1440 + 130 * math.sin(math.radians(a))) for a in range(0, 181, 3)]
    p += [(880, y) for y in range(1440, 1316, -6)]
    p += [(930 - 50 * math.cos(math.radians(a)), 1316 - 50 * math.sin(math.radians(a))) for a in range(0, 91, 5)]
    return p + [(x, 1266) for x in range(930, 1270, 6)]


def mask(r):
    m = Image.new('L', (CW, CH), 0); d = ImageDraw.Draw(m)
    for x, y in path(): d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    d.rectangle([0, 0, 900, 984], fill=0)  # pipe mouth is open at the basin floor
    d.rectangle([1270 - r, 700, 1270 + r, CH], fill=255)  # stack in the wall, down to the sewer
    return m


def cloud(im, x, y, r, a=150, col=GAS):
    lay = Image.new('RGBA', im.size, col + (0,)); d = ImageDraw.Draw(lay)
    for dx, dy, k in ((0, 0, 1), (-.8, .2, .7), (.8, .15, .75), (.3, -.5, .7), (-.4, -.45, .65)):
        d.ellipse([x + dx * r - r * k, y + dy * r - r * k, x + dx * r + r * k, y + dy * r + r * k], fill=col + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(10)); im.paste(lay, (0, 0), lay)


def arrow(d, x, y0, y1, col, w=20):
    s = 1 if y1 > y0 else -1
    d.line([x, y0, x, y1 - s * 30], fill=col, width=w); d.polygon([(x, y1 + s * 12), (x - 38, y1 - s * 40), (x + 38, y1 - s * 40)], fill=col)


def scene(name, wet=True, flow=False, **w):
    random.seed(6)
    im = Image.new('RGB', (CW, CH), (205, 228, 232)); d = ImageDraw.Draw(im)
    for x in range(0, 1120, 160):
        for y in range(0, 900, 160): d.rectangle([x, y, x + 156, y + 156], fill=(216, 236, 239))
    d.rectangle([0, 960, 1120, 1900], fill=(176, 132, 92)); d.rectangle([60, 1010, 1090, 1850], fill=(120, 86, 60))   # open cabinet
    d.rectangle([0, 1900, CW, CH], fill=(228, 218, 200)); d.line([0, 1900, 1120, 1900], fill=INK, width=8)
    d.rectangle([1120, 0, CW, CH], fill=(190, 176, 160)); d.line([1120, 0, 1120, CH], fill=INK, width=8)               # cut wall
    for y in range(0, CH, 90):
        d.line([1120, y, CW, y], fill=(165, 150, 135), width=5); d.line([1200 + (y // 90 % 2) * 110, y, 1200 + (y // 90 % 2) * 110, y + 90], fill=(165, 150, 135), width=5)
    d.rectangle([0, 900, 1120, 966], fill=(245, 245, 240), outline=INK, width=7)                                     # counter
    d.rounded_rectangle([330, 770, 910, 1030], radius=90, fill=(250, 252, 255), outline=INK, width=9)               # basin, cut open
    d.rounded_rectangle([375, 750, 865, 985], radius=70, fill=(214, 224, 232)); d.rectangle([320, 735, 920, 800], fill=(216, 236, 239))
    d.rounded_rectangle([320, 780, 400, 812], radius=12, fill=(250, 252, 255), outline=INK, width=6)
    d.rounded_rectangle([840, 780, 920, 812], radius=12, fill=(250, 252, 255), outline=INK, width=6)
    d.line([(960, 900), (960, 660), (620, 660), (620, 715)], fill=INK, width=64, joint='curve'); d.line([(960, 900), (960, 660), (620, 660), (620, 710)], fill=(188, 196, 206), width=48, joint='curve')
    im.paste(INK, (0, 0), mask(88)); im.paste((205, 210, 216), (0, 0), mask(80)); im.paste(INK, (0, 0), mask(60))
    inner = np.array(mask(54)) > 0; yy, xx = np.mgrid[0:CH, 0:CW]; px = np.array(im)
    water = inner & (yy > WEIR) & (xx < 950)
    sewer = inner & ~water & (xx > 800)
    px[inner] = EMPTY; px[sewer] = GAS
    if wet: px[water] = WATER
    else: px[inner] = GAS
    im = Image.fromarray(px); d = ImageDraw.Draw(im)
    if wet:
        for x in (620, 880): d.line([x - 50, WEIR + 3, x + 50, WEIR + 3], fill=(200, 232, 255), width=9)
    for k in range(16): # gas bubbles in the stack
        x, y = 1270 + random.randint(-34, 34), 780 + k * 108; d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(165, 215, 90))
    for y in (2080, 1700, 1010): arrow(d, 1270, y, y - 170, (240, 250, 200))
    if flow:
        d.rectangle([598, 715, 642, WEIR], fill=WATER)
    if not wet:
        for x, y, r in ((620, 900, 80), (560, 700, 110), (720, 520, 130), (430, 430, 120), (900, 330, 120), (330, 660, 80)): cloud(im, x, y, r)
        d = ImageDraw.Draw(im); arrow(d, 620, 1230, 1060, (240, 250, 200))
        d.rounded_rectangle([700, 1660, 1000, 1880], radius=26, fill=(225, 80, 70), outline=INK, width=8)             # holiday suitcase
        d.arc([790, 1600, 910, 1720], 180, 360, fill=INK, width=16); d.rectangle([760, 1660, 785, 1880], fill=(250, 210, 90)); d.rectangle([915, 1660, 940, 1880], fill=(250, 210, 90))
    worker(im, 290, 1885, 0.85, **w)
    im.save(os.path.join(A, f'b006_{name}.png'))


scene('sink', mood='smug', arm_l=(-.5, .9), arm_r=(1.0, -.2), look=(1, -.2))
scene('dry', wet=False, mood='shock', arm_l=(-.5, -.8), arm_r=(.9, -.5), look=(1, -1), sweat=True)
scene('fix', flow=True, mood='happy', arm_l=(-.5, -.8), arm_r=(.8, -.7), look=(1, -.5))
print('scenes ok')
