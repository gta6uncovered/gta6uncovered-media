"""Code-drawn scenes for h010 (Jewel of Muscat: a 9th-century-style Arab dhow sewn with coconut rope, no nails, sailed Oman -> Singapore in 2010).
Hook dhow at sea, cut-open seam (drilled holes + coir stitches + wadding), numbers (37,000 holes / 130 km rope), rope = road Dubai -> Abu Dhabi,
fish-oil seal, voyage map Oman -> Sri Lanka -> Singapore, Belitung wreck 1998. Output: assets/h010_*.png (1440x2560). No AI images, no logo, no real person."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
SKY = (250, 205, 150); SEA = (40, 120, 175); SEA2 = (30, 95, 150); WOOD = (170, 110, 60); WOOD2 = (135, 85, 45); ROPE = (215, 175, 105)
SAIL = (245, 235, 210); RED = (225, 50, 45); YEL = (255, 205, 60); PAPER = (250, 244, 232); LAND = (215, 185, 130); GREEN = (50, 175, 90); DARK = (60, 40, 25)
def save(im, n): im.save(os.path.join(A, f'h010_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def sea(top=1500):
    im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
    d.ellipse([1000, 500, 1240, 740], fill=(255, 235, 170))
    d.rectangle([0, top, CW, CH], fill=SEA)
    for y in range(top + 60, CH, 110):
        for x in range(-40, CW, 220): d.arc([x, y, x + 200, y + 60], 200, 340, fill=SEA2, width=8)
    return im, d
def dhow(d, cx, wl, s=1.0, stitches=True):
    k = lambda v: v * s
    hull = [(cx - k(560), wl - k(230)), (cx + k(600), wl - k(300)), (cx + k(380), wl + k(60)), (cx - k(420), wl + k(60))]
    d.polygon(hull, fill=WOOD, outline=INK, width=int(k(12)))
    for j in range(1, 4):                                                                   # plank seams
        t = j / 4; y0 = wl - k(230) + (k(290)) * t; y1 = wl - k(300) + k(360) * t
        x0 = cx - k(560) + k(140) * t; x1 = cx + k(600) - k(220) * t
        d.line([(x0, y0), (x1, y1)], fill=WOOD2, width=int(k(8)))
        if stitches:
            for i in range(14):
                u = (i + .5) / 14; px = x0 + (x1 - x0) * u; py = y0 + (y1 - y0) * u
                d.line([(px - k(14), py - k(16)), (px + k(14), py + k(16))], fill=ROPE, width=int(k(7)))
    d.line([(cx - k(40), wl - k(260)), (cx - k(40), wl - k(1050))], fill=DARK, width=int(k(22)))      # mast
    d.polygon([(cx - k(40), wl - k(1030)), (cx + k(520), wl - k(880)), (cx - k(30), wl - k(330))], fill=SAIL, outline=INK, width=int(k(10)))
def arrow(d, a, b, col, w=14):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 45 * math.cos(ang + s), b[1] + 45 * math.sin(ang + s))], fill=col, width=w)
# 1 hook: dhow at sea, "nail" crossed out
im, d = sea(1700)
dhow(d, 720, 1760, 1.05)
Y = -1350
d.rectangle([140, 2150 + Y, 420, 2190 + Y], fill=(150, 150, 160), outline=INK, width=6); d.polygon([(420, 2150 + Y), (480, 2170 + Y), (420, 2190 + Y)], fill=(150, 150, 160), outline=INK)
d.rectangle([110, 2130 + Y, 170, 2210 + Y], fill=(150, 150, 160), outline=INK, width=6)
d.line([(90, 2060 + Y), (520, 2290 + Y)], fill=RED, width=24); d.line([(520, 2060 + Y), (90, 2290 + Y)], fill=RED, width=24)
ctext(d, '0 NAILS', 380, 1000, F(100), 'white', stroke=6); save(im, 'hook')
# 2 cut open: two planks edge to edge, drilled holes, coir stitches, wadding pad
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN: THE SEAM', 720, 480, F(96), INK)
d.rectangle([120, 800, 1320, 1240], fill=WOOD, outline=INK, width=12); d.rectangle([120, 1260, 1320, 1700], fill=WOOD, outline=INK, width=12)
for y in (900, 1020, 1140, 1360, 1480, 1600): d.line([(140, y), (1300, y + 10)], fill=WOOD2, width=5)
d.rounded_rectangle([120, 1205, 1320, 1295], radius=30, fill=(230, 200, 140), outline=INK, width=8)   # wadding
for i in range(7):
    x = 230 + i * 165
    d.ellipse([x - 20, 1110, x + 20, 1150], fill=DARK); d.ellipse([x + 60, 1350, x + 100, 1390], fill=DARK)
    d.line([(x, 1130), (x + 80, 1370)], fill=ROPE, width=18); d.line([(x + 80, 1370), (x + 165, 1130)], fill=ROPE, width=18)
arrow(d, (1150, 1900), (1000, 1380), RED); ctext(d, 'COCONUT ROPE', 1000, 1920, F(80), RED, stroke=3)
arrow(d, (300, 1950), (330, 1300), INK); ctext(d, 'WADDING', 330, 1980, F(70), INK)
ctext(d, 'NO NAILS. NO PEGS.', 720, 2200, F(84), INK); save(im, 'cut')
# 3 numbers: 37,000 holes, 130 km of rope
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
for i in range(26):
    for j in range(8): d.ellipse([140 + i * 45, 700 + j * 45, 165 + i * 45, 725 + j * 45], fill=DARK)
ctext(d, '37,000', 720, 1130, F(200), RED, stroke=7); ctext(d, 'HOLES DRILLED', 720, 1370, F(72), INK)
for r in range(6): d.arc([470 - r * 35, 1620 - r * 25, 970 + r * 35, 2060 + r * 25], 0, 330, fill=ROPE, width=22)
save(im, 'numbers')
# 4 rope = almost the road Dubai -> Abu Dhabi
im = Image.new('RGB', (CW, CH), LAND); d = ImageDraw.Draw(im)
d.rectangle([0, 0, CW, 650], fill=SEA)
d.line([(1150, 900), (900, 1300), (700, 1700), (350, 2100)], fill=ROPE, width=40, joint='curve')
d.ellipse([1110, 860, 1190, 940], fill=RED, outline=INK, width=6); d.ellipse([310, 2060, 390, 2140], fill=RED, outline=INK, width=6)
ctext(d, 'DUBAI', 1100, 980, F(80), INK); ctext(d, 'ABU DHABI', 430, 2180, F(80), INK)
ctext(d, 'ROPE LENGTH', 720, 750, F(90), 'white', stroke=5); ctext(d, 'ALMOST THIS DRIVE', 820, 1500, F(70), INK)
save(im, 'road')
# 5 voyage map Oman -> Sri Lanka -> Singapore, 138 days
im = Image.new('RGB', (CW, CH), SEA); d = ImageDraw.Draw(im)
d.polygon([(0, 700), (380, 650), (460, 900), (300, 1050), (0, 1100)], fill=LAND, outline=INK, width=8)        # Arabia / Oman
d.polygon([(560, 650), (900, 650), (820, 1350), (700, 1500), (620, 1100)], fill=LAND, outline=INK, width=8)    # India
d.ellipse([780, 1530, 880, 1680], fill=LAND, outline=INK, width=8)                                             # Sri Lanka
d.polygon([(1180, 1500), (1440, 1350), (1440, 2000), (1300, 2100), (1240, 1850)], fill=LAND, outline=INK, width=8)  # Malay peninsula
pts = [(430, 960), (600, 1400), (830, 1620), (1050, 1850), (1270, 2050)]
for a, b in zip(pts, pts[1:]):
    for t in range(0, 10, 2): d.line([(a[0] + (b[0] - a[0]) * t / 10, a[1] + (b[1] - a[1]) * t / 10), (a[0] + (b[0] - a[0]) * (t + 1) / 10, a[1] + (b[1] - a[1]) * (t + 1) / 10)], fill=YEL, width=16)
for p in (pts[0], pts[2], pts[4]): d.ellipse([p[0] - 30, p[1] - 30, p[0] + 30, p[1] + 30], fill=RED, outline=INK, width=6)
ctext(d, 'OMAN', 250, 820, F(64), INK); ctext(d, 'SRI LANKA', 830, 1720, F(56), INK); ctext(d, 'SINGAPORE', 1020, 1960, F(64), 'white', stroke=4)
ctext(d, '138 DAYS AT SEA', 720, 430, F(96), YEL, stroke=5); save(im, 'map')
# 6 history: wreck on the seabed, 9th century, found 1998
im = Image.new('RGB', (CW, CH), SEA2); d = ImageDraw.Draw(im)
d.rectangle([0, 1900, CW, CH], fill=(200, 180, 130))
d.polygon([(250, 1900), (1150, 1850), (1050, 2050), (350, 2080)], fill=WOOD2, outline=INK, width=10)
for x in range(330, 1100, 110): d.line([(x, 1890), (x + 20, 2060)], fill=DARK, width=10)
for x, y in ((420, 1800), (600, 1760), (800, 1790), (960, 1770)): d.ellipse([x, y, x + 90, y + 70], fill=(240, 240, 235), outline=INK, width=6)   # cargo bowls
ctext(d, '9TH CENTURY', 720, 700, F(130), YEL, stroke=6); ctext(d, 'SEWN DHOW WRECK', 720, 880, F(84), 'white', stroke=4)
ctext(d, 'FOUND 1998, INDONESIA', 720, 1020, F(70), 'white', stroke=4); save(im, 'wreck')
fs = [Image.open(os.path.join(A, f'h010_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'numbers', 'road', 'map', 'wreck')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/h10.png'))
