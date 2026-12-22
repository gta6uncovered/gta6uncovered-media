"""Code-drawn scenes for b013 (the tiny holes at the bottom of your window: weep holes). Window with slots, worker
sealing them, rain spilling inside, cut-open sill with the drain path, glass-of-water test.
Output: assets/b013_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
WALL = (236, 214, 176); ROOM = (246, 238, 222); FLOOR = (190, 140, 95); SKY = (150, 205, 240); GLASS = (175, 220, 245)
FRAME = (245, 246, 248); RED = (225, 50, 45); BLUE = (60, 140, 230); WATER = (110, 180, 245); G = 2300; WY = 820
def save(im, n): im.save(os.path.join(A, f'b013_{n}.png'))
def drop(d, x, y, s=1.0, col=BLUE):
    r = 22 * s
    d.polygon([(x, y - 2.2 * r), (x - r, y), (x + r, y)], fill=col)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=INK, width=max(3, int(5 * s)))
def rain(d, n=40, top=0, bottom=1500, seed=3):
    import random; r = random.Random(seed)
    for _ in range(n):
        x, y = r.randint(0, CW), r.randint(top, bottom); d.line([(x, y), (x - 18, y + 70)], fill=(200, 225, 250), width=7)
def window(d, x, y, w=900, h=900, slots=True, sealed=False, glow=False):
    d.rectangle([x - 30, y - 30, x + w + 30, y + h + 70], fill=(205, 185, 150), outline=INK, width=10)   # opening
    d.rectangle([x, y, x + w, y + h + 40], fill=FRAME, outline=INK, width=12)
    for gx in (x + 40, x + w // 2 + 10):
        d.rectangle([gx, y + 40, gx + w // 2 - 50, y + h - 40], fill=GLASS, outline=INK, width=8)
        d.line([(gx + 60, y + 120), (gx + 200, y + 40 + 20)], fill='white', width=16)
        d.line([(gx + 60, y + 260), (gx + 300, y + 60)], fill=(225, 242, 252), width=10)
    sy = y + h + 6                                                                                          # bottom rail
    d.rectangle([x, sy - 10, x + w, sy + 34], fill=(232, 234, 238), outline=INK, width=8)
    if slots:
        for sx in (x + 160, x + w - 300):
            d.rounded_rectangle([sx, sy, sx + 140, sy + 24], radius=10, fill=(40, 44, 52))
            if sealed: d.rounded_rectangle([sx - 20, sy - 6, sx + 160, sy + 30], radius=14, fill=(250, 250, 250), outline=(170, 170, 175), width=4)
            if glow:
                for k in (1, 2, 3): d.rounded_rectangle([sx - 22 * k, sy - 18 * k, sx + 140 + 22 * k, sy + 24 + 18 * k], radius=16, outline=RED, width=8)
    d.rectangle([x - 60, y + h + 70, x + w + 60, y + h + 110], fill=(215, 200, 170), outline=INK, width=8)    # sill
# 1 hook: outside wall, window with the two slots circled, worker pointing
im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
window(d, 270, WY, glow=True)
d.rectangle([0, G - 60, CW, CH], fill=(200, 180, 140)); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
worker(im, 1190, G, 1.0, mood='shock', arm_l=(-1.25, -1.2), arm_r=(.9, -.4), look=(-1, -1)); save(im, 'window')
# 2 the mistake: worker sealing the slots with a silicone gun (wind whistle lines)
im = Image.new('RGB', (CW, CH), WALL); d = ImageDraw.Draw(im)
window(d, 270, WY, sealed=True)
for i in range(4): d.arc([60 + i * 40, 980 + i * 90, 260 + i * 40, 1080 + i * 90], 200, 340, fill=(120, 140, 160), width=9)
d.rectangle([0, G - 60, CW, CH], fill=(200, 180, 140)); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
worker(im, 1060, G, 1.0, mood='smug', arm_l=(-1.6, -1.55), arm_r=(-1.6, -1.2), look=(-1, -1)); d = ImageDraw.Draw(im)
d.rounded_rectangle([560, 1690, 800, 1770], radius=20, fill=(240, 240, 245), outline=INK, width=9)     # caulk gun
d.polygon([(560, 1710), (450, 1745), (450, 1760), (560, 1752)], fill=(230, 230, 235), outline=INK, width=7)
d.rectangle([740, 1770, 790, 1880], fill=(120, 120, 130), outline=INK, width=8)
for hx in (715,): d.ellipse([hx - 24, 1702, hx + 24, 1750], fill=(250, 200, 160), outline=INK, width=4)
save(im, 'seal')
# 3 the flood: indoor view, rain outside, water over the inner track and onto the floor, shocked worker
im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
d.rectangle([270, WY, 1170, WY + 900], fill=(90, 110, 140)); rain(d, 30, WY + 20, WY + 880)
window(d, 270, WY, slots=False)
d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
d.rectangle([270, WY + 930, 1170, WY + 970], fill=WATER, outline=INK, width=6)                                   # brim-full track
for x in (360, 560, 800, 1040):
    d.line([(x, WY + 970), (x - 10, WY + 1180), (x + 20, G - 80)], fill=WATER, width=30, joint='curve')
d.ellipse([120, G - 110, 1320, G + 40], fill=WATER, outline=INK, width=8)
worker(im, 1180, G, 1.0, mood='shock', arm_l=(-1.3, -1.0), arm_r=(1.1, -1.4), look=(-1, 0), sweat=True)
save(im, 'flood')
# 4 cut-open sill: rain gets past the glass seal, falls into the track, runs out through the hole
im = Image.new('RGB', (CW, CH), (214, 232, 246)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 720, CH], fill=(120, 150, 190)); rain(d, 30, 0, 1500, 7)                               # outside half
ctext = lambda s, x, y, f, c: d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c)
ctext('OUTSIDE', 360, 330, F(90), (240, 245, 255)); ctext('INSIDE', 1080, 330, F(90), INK)
d.rectangle([640, 420, 840, 1250], fill=GLASS, outline=INK, width=12)                                    # glass edge-on
d.polygon([(380, 1250), (1180, 1250), (1180, 1560), (380, 1560)], fill=FRAME, outline=INK)               # frame body
d.rectangle([380, 1250, 1180, 1560], outline=INK, width=14)
d.rectangle([560, 1290, 1120, 1400], fill=(205, 215, 228), outline=INK, width=8)                          # hidden track
d.rectangle([600, 1355, 1080, 1400], fill=WATER)
d.polygon([(560, 1400), (600, 1400), (470, 1530), (380, 1530), (380, 1490), (440, 1490)], fill=(205, 215, 228), outline=INK, width=6)  # channel to hole
d.rectangle([330, 1490, 380, 1530], fill=(40, 44, 52))
for x, y in ((700, 820), (740, 1000), (720, 1180), (760, 1330), (520, 1450)): drop(d, x, y, 1.1)
pts = [(420, 1510), (300, 1560), (230, 1700), (210, 1900)]
d.line(pts, fill=INK, width=34, joint='curve'); d.line(pts, fill=WATER, width=20, joint='curve')
d.polygon([(170, 1880), (250, 1880), (210, 1960)], fill=WATER, outline=INK, width=6)
for r in (70, 120, 170): d.ellipse([640 - r, 1460 - r, 640 + r, 1460 + r], outline=RED, width=8)
ctext('HIDDEN DRAIN', 900, 1720, F(84), RED)
save(im, 'cut')
# 5 the test: worker pours a glass of water into the track, it comes out of the slot outside
im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
window(d, 270, WY, slots=False)
d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
worker(im, 760, G, 1.0, mood='happy', arm_l=(-1.0, -1.85), arm_r=(.9, -.6), look=(-1, -1)); d = ImageDraw.Draw(im)
d.polygon([(420, 1560), (540, 1520), (580, 1680), (470, 1720)], fill=(215, 240, 255), outline=INK, width=9)   # tilted glass
d.line([(430, 1600), (380, 1745)], fill=WATER, width=26)
d.rounded_rectangle([980, 300, 1360, 600], radius=30, fill='white', outline=INK, width=9)              # inset: outside
d.rectangle([1000, 320, 1340, 400], fill=FRAME, outline=INK, width=6); d.rounded_rectangle([1110, 380, 1230, 400], radius=6, fill=(40, 44, 52))
d.line([(1170, 400), (1160, 540)], fill=WATER, width=20); drop(d, 1160, 560, .9)
d.ellipse([1240, 440, 1330, 530], fill=(50, 175, 90), outline=INK, width=8); d.line([(1262, 488), (1282, 508), (1310, 462)], fill='white', width=12)
save(im, 'test')
fs = [Image.open(os.path.join(A, f'b013_{n}.png')).resize((288, 512)) for n in ('window', 'seal', 'flood', 'cut', 'test')]
c = Image.new('RGB', (1440, 512)); [c.paste(f, (288 * i, 0)) for i, f in enumerate(fs)]
c.save('/tmp/claude-0/-home-claude-gta6uncovered-media/5d8bf05c-ec05-59d3-a6f8-7b0e8d481176/scratchpad/b13.png')
