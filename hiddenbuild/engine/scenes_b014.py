"""Code-drawn scenes for b014 (the two buttons on your toilet: dual flush 6 L / 3 L, and the worn seal that leaks).
Toilet with two buttons, two jugs, cut-open cistern, smart flush, worn seal leak, ripple test.
Output: assets/b014_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
TILE = (222, 236, 240); TILE2 = (205, 224, 230); FLOOR = (150, 160, 175); PORC = (250, 250, 252); SHADE = (220, 224, 232)
RED = (225, 50, 45); BLUE = (60, 140, 230); WATER = (120, 190, 245); GREEN = (50, 175, 90); G = 2300
def save(im, n): im.save(os.path.join(A, f'b014_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def room(floor=True):
    im = Image.new('RGB', (CW, CH), TILE); d = ImageDraw.Draw(im)
    for y in range(0, G, 180): d.line([(0, y), (CW, y)], fill=TILE2, width=6)
    for x in range(0, CW, 180): d.line([(x, 0), (x, G)], fill=TILE2, width=6)
    if floor: d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
    return im, d
def drop(d, x, y, s=1.0, col=BLUE):
    r = 22 * s
    d.polygon([(x, y - 2.2 * r), (x - r, y), (x + r, y)], fill=col)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=INK, width=max(3, int(5 * s)))
def buttons(d, cx, top, glow=False, s=1.0):
    """Two flush buttons on the cistern lid: big (left) + small (right)."""
    d.rounded_rectangle([cx - 150 * s, top - 34 * s, cx + 150 * s, top + 14 * s], radius=int(24 * s), fill=(200, 205, 215), outline=INK, width=8)
    d.rounded_rectangle([cx - 136 * s, top - 26 * s, cx + 40 * s, top + 6 * s], radius=int(16 * s), fill=(240, 242, 246), outline=INK, width=6)
    d.rounded_rectangle([cx + 52 * s, top - 26 * s, cx + 136 * s, top + 6 * s], radius=int(16 * s), fill=(240, 242, 246), outline=INK, width=6)
    if glow:
        for k in (1, 2, 3): d.rounded_rectangle([cx - 150 * s - 26 * k, top - 34 * s - 22 * k, cx + 150 * s + 26 * k, top + 14 * s + 22 * k], radius=30, outline=RED, width=8)
def toilet(d, cx, base, glow=False, cut=False):
    """Side-ish front view: cistern on top of bowl. Returns cistern box."""
    cx0, cx1, ct, cb = cx - 330, cx + 330, base - 1250, base - 640
    d.rounded_rectangle([cx0, ct, cx1, cb], radius=40, fill=PORC, outline=INK, width=12)          # cistern
    d.rounded_rectangle([cx0 - 20, ct - 40, cx1 + 20, ct + 30], radius=24, fill=PORC, outline=INK, width=12)  # lid
    buttons(d, cx, ct - 40, glow)
    d.rectangle([cx - 270, cb - 10, cx + 270, cb + 70], fill=SHADE, outline=INK, width=10)       # neck
    d.chord([cx - 420, cb + 30, cx + 420, base - 120], 0, 180, fill=PORC, outline=INK, width=12)  # bowl
    d.rounded_rectangle([cx - 430, cb + 40, cx + 430, cb + 120], radius=30, fill=(245, 246, 250), outline=INK, width=12)  # seat
    d.polygon([(cx - 170, base - 260), (cx + 170, base - 260), (cx + 210, base), (cx - 210, base)], fill=PORC, outline=INK)
    d.line([(cx - 170, base - 260), (cx - 210, base)], fill=INK, width=12); d.line([(cx + 170, base - 260), (cx + 210, base)], fill=INK, width=12)
    return cx0, ct, cx1, cb
def cutaway(d, x0, y0, x1, y1, level, seal='ok', label=True):
    """Cut-open cistern: water, central flush valve with rubber seal at the bottom, FULL / HALF marks."""
    d.rectangle([x0, y0, x1, y1], fill=(236, 240, 246), outline=INK, width=14)
    wy = y1 - (y1 - y0) * level
    d.rectangle([x0 + 14, wy, x1 - 14, y1 - 14], fill=WATER)
    for k in range(4): d.arc([x0 + 40 + k * 140, wy - 18, x0 + 180 + k * 140, wy + 18], 0, 180, fill=(80, 150, 220), width=6)
    cx = (x0 + x1) // 2
    d.rectangle([cx - 46, y0 + 150, cx + 46, y1 - 90], fill=(245, 245, 250), outline=INK, width=9)        # valve tube
    d.rectangle([cx - 110, y1 - 90, cx + 110, y1 - 40], fill=(60, 64, 72) if seal == 'ok' else (120, 70, 60), outline=INK, width=8)  # seal
    if seal == 'worn':
        for xx in (cx - 70, cx + 10, cx + 60): d.line([(xx, y1 - 90), (xx + 18, y1 - 40)], fill=RED, width=9)
    d.rectangle([cx - 60, y1 - 40, cx + 60, y1 + 60], fill=SHADE, outline=INK, width=8)                   # outlet
    d.line([(cx, y0 + 60), (cx, y0 + 150)], fill=INK, width=12)                                       # rod to buttons
    if label:
        for frac, t in ((0.86, 'FULL'), (0.43, 'HALF')):
            yy = y1 - (y1 - y0) * frac
            for xx in range(x0 + 20, cx - 70, 50): d.line([(xx, yy), (xx + 26, yy)], fill=RED, width=8)
            d.text((x1 + 26, yy - 40), t, font=F(70), fill=RED, stroke_width=6, stroke_fill='white')
    return cx
# 1 hook: toilet with the two buttons circled, shocked worker pointing
im, d = room(); toilet(d, 600, G, glow=True)
for x, y in ((1130, 500), (1250, 640)): d.text((x, y), '?', font=F(220), fill=RED, stroke_width=10, stroke_fill='white')
worker(im, 1180, G, 1.0, mood='shock', arm_l=(-1.4, -1.1), arm_r=(.8, -.5), look=(-1, -1)); save(im, 'toilet')
# 2 the two flushes: big button -> big jug 6 L, small button -> small jug 3 L
im, d = room()
d.rounded_rectangle([170, 360, 1270, 640], radius=40, fill=PORC, outline=INK, width=10); buttons(d, 720, 520, s=2.2)
def jug(x, w, h, label):
    d.rounded_rectangle([x - w // 2, G - 70 - h, x + w // 2, G - 70], radius=40, fill=(235, 245, 252), outline=INK, width=12)
    d.rounded_rectangle([x - w // 2 + 14, G - 70 - h * 0.82, x + w // 2 - 14, G - 84], radius=30, fill=WATER)
    ctext(d, label, x, G - 70 - h - 210, F(170), 'white', stroke=12)
jug(440, 460, 900, '6 L'); jug(1070, 340, 450, '3 L')
d.line([(420, 700), (440, 1090)], fill=INK, width=14); d.polygon([(400, 1070), (480, 1070), (440, 1140)], fill=INK)
d.line([(1010, 700), (1070, 1540)], fill=INK, width=14); d.polygon([(1030, 1520), (1110, 1520), (1070, 1590)], fill=INK)
save(im, 'litres')
# 3 cut-open cistern: one rubber plug, two stopping points
im, d = room(floor=False)
d.rectangle([0, 0, CW, CH], fill=(214, 232, 246))
ctext(d, 'CUT OPEN', 720, 230, F(110), INK)
cx = cutaway(d, 230, 560, 1070, 1900, 0.86)
d.line([(cx, 470), (cx, 560)], fill=INK, width=12); buttons(d, cx, 470, s=1.5)
for r in (90, 140, 190): d.ellipse([cx - r, 1835 - r, cx + r, 1835 + r], outline=RED, width=8)
ctext(d, 'ONE RUBBER PLUG', 720, 2080, F(90), RED)
save(im, 'cut')
# 4 the smart flush: worker presses the small button, a full 3 L bottle is saved beside him
im, d = room(); toilet(d, 520, G)
worker(im, 1080, G, 1.0, mood='happy', arm_l=(-1.6, -1.9), arm_r=(.9, -.4), look=(-1, -1)); d = ImageDraw.Draw(im)
d.rounded_rectangle([1200, 1500, 1380, 2230], radius=50, fill=(235, 245, 252), outline=INK, width=10)
d.rounded_rectangle([1214, 1560, 1366, 2216], radius=40, fill=WATER); d.rectangle([1250, 1440, 1330, 1500], fill=BLUE, outline=INK, width=8)
d.ellipse([1240, 1300, 1340, 1400], fill=GREEN, outline=INK, width=8); d.line([(1262, 1350), (1282, 1372), (1318, 1326)], fill='white', width=12)
save(im, 'smart')
# 5 the trap: worn seal, water trickling into the bowl all day, clock
im, d = room(floor=False); d.rectangle([0, 0, CW, CH], fill=(238, 226, 222))
cx = cutaway(d, 230, 520, 1070, 1700, 0.8, seal='worn', label=False)
d.line([(cx, 1760), (cx - 10, 2050), (cx + 20, 2300)], fill=WATER, width=34, joint='curve')
for x, y in ((cx - 60, 1900), (cx + 70, 2050), (cx - 40, 2220)): drop(d, x, y, 1.0)
d.ellipse([1110, 300, 1390, 580], fill='white', outline=INK, width=12)                                      # clock
d.line([(1250, 440), (1250, 340)], fill=INK, width=14); d.line([(1250, 440), (1330, 470)], fill=INK, width=12)
ctext(d, '24 / 7', 1250, 600, F(80), RED)
for r in (90, 140, 190): d.ellipse([cx - r, 1635 - r, cx + r, 1635 + r], outline=RED, width=8)
save(im, 'leak')
# 6 the test: top view of the bowl, ripples at the back, worker with a magnifier
im, d = room()
d.ellipse([170, 520, 1270, 1700], fill=PORC, outline=INK, width=14)                                          # bowl rim (top view)
d.ellipse([300, 660, 1140, 1560], fill=(232, 236, 242), outline=INK, width=8)
d.ellipse([420, 880, 1020, 1480], fill=WATER, outline=INK, width=6)
for r in (40, 90, 140): d.arc([720 - r, 900 - r * 0.5, 720 + r, 900 + r * 0.5], 0, 180, fill='white', width=8)
d.ellipse([600, 380, 840, 620], outline=RED, width=10)
worker(im, 1080, G, 1.0, mood='worried', arm_l=(-1.3, -1.6), arm_r=(.9, -.4), look=(-1, -1)); d = ImageDraw.Draw(im)
d.ellipse([700, 1420, 900, 1620], fill=(220, 240, 255), outline=INK, width=14); d.line([(880, 1600), (960, 1700)], fill=INK, width=24)
save(im, 'test')
fs = [Image.open(os.path.join(A, f'b014_{n}.png')).resize((240, 427)) for n in ('toilet', 'litres', 'cut', 'smart', 'leak', 'test')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save('/tmp/claude-0/-home-claude-gta6uncovered-media/648b9105-7039-5b06-94a2-c87ce25bafba/scratchpad/b14.png')
