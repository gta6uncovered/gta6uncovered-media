"""Prototype frame: 'Payment Chain' - flat 2D stickman 'hierarchy machine' reels set on a Dubai site (Discovery 2026-12-07, score 7).
Proof: FB page MR Ali Stickman (AI-labelled flat cartoon): employee sweats turning a wheel, a rope/pulley lifts coins
to the manager and the boss who counts them - 'The employee sweats, the boss counts the coins!' 1.1M reactions /
8K comments / 45K shares, seen in the Page's FB Reels feed 7 Dec 2026.
Our angle (original, not a copy): a building cutaway; the labourer turns the crank on the ground floor and the money
goes UP through subcontractor -> main contractor -> developer; the QS on the side keeps the 5% retention. Every reel
= one real site money truth (retention, variations, back-to-back payment, pay-when-paid). Free: PIL (+ free TTS).
No rates are shown; Malayalam line is a DRAFT for Mohamed to check."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s, layout_engine=ImageFont.Layout.RAQM)
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
INK = (34, 34, 40); GOLD = (250, 196, 40); WHITE = (255, 255, 255)
im = Image.new('RGB', (W, H), (246, 236, 214)); d = ImageDraw.Draw(im)

def ctext(y, s, font, fill, stroke=0, sf=INK, x=None):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2 if x is None else x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)

def stick(cx, base, r=42, head=WHITE, hat=None, tie=None, vest=None, face='smile', arms='down', glasses=False):
    top = base - 2 * r - 190
    d.ellipse([cx - r, top, cx + r, top + 2 * r], fill=head, outline=INK, width=5)
    if hat:
        d.chord([cx - r - 4, top - 26, cx + r + 4, top + 50], 180, 360, fill=hat, outline=INK, width=4)
        d.rectangle([cx - r - 16, top + 18, cx + r + 16, top + 26], fill=hat, outline=INK, width=3)
    ey = top + r + 4
    if glasses:
        d.rectangle([cx - 36, ey - 12, cx - 4, ey + 8], fill=INK); d.rectangle([cx + 4, ey - 12, cx + 36, ey + 8], fill=INK)
    else:
        for ex in (cx - 16, cx + 16):
            d.ellipse([ex - 7, ey - 8, ex + 7, ey + 8], fill=INK)
    if face == 'smile':
        d.arc([cx - 20, ey + 2, cx + 20, ey + 30], 20, 160, fill=INK, width=4)
    else:  # exhausted: open mouth + sweat drops
        d.ellipse([cx - 10, ey + 14, cx + 10, ey + 30], fill=INK)
        for sx, sy in [(cx + r + 8, top + 10), (cx + r + 22, top + 40), (cx - r - 20, top + 20)]:
            d.polygon([(sx, sy), (sx - 7, sy + 16), (sx + 7, sy + 16)], fill=(90, 170, 240))
    neck = top + 2 * r
    body = [cx, neck, cx, neck + 120]
    if vest:
        d.rounded_rectangle([cx - 30, neck + 10, cx + 30, neck + 110], 10, fill=vest, outline=INK, width=4)
        d.line([(cx - 30, neck + 60), (cx + 30, neck + 60)], fill=(235, 235, 235), width=6)
    elif tie:
        d.polygon([(cx - 30, neck + 8), (cx + 30, neck + 8), (cx + 24, neck + 110), (cx - 24, neck + 110)], fill=(40, 40, 50))
        d.polygon([(cx - 6, neck + 10), (cx + 6, neck + 10), (cx + 9, neck + 70), (cx, neck + 82), (cx - 9, neck + 70)], fill=tie)
    else:
        d.line([(body[0], body[1]), (body[2], body[3])], fill=INK, width=8)
    if arms == 'crank':
        d.line([(cx, neck + 40), (cx + 80, neck + 30)], fill=INK, width=8); d.line([(cx, neck + 40), (cx + 80, neck + 60)], fill=INK, width=8)
    elif arms == 'count':
        d.line([(cx, neck + 40), (cx - 60, neck + 80)], fill=INK, width=8); d.line([(cx, neck + 40), (cx + 60, neck + 80)], fill=INK, width=8)
    else:
        d.line([(cx, neck + 40), (cx - 50, neck + 110)], fill=INK, width=8); d.line([(cx, neck + 40), (cx + 50, neck + 110)], fill=INK, width=8)
    d.line([(cx, neck + 120), (cx - 40, base)], fill=INK, width=8); d.line([(cx, neck + 120), (cx + 40, base)], fill=INK, width=8)

def coins(x, y, n, spread=60):
    for i in range(n):
        cx = x + ((i * 37) % (2 * spread)) - spread; cy = y - (i // 4) * 14
        d.ellipse([cx - 22, cy - 10, cx + 22, cy + 10], fill=GOLD, outline=(170, 120, 10), width=3)

# title bar
d.rectangle([0, 0, W, 300], fill=INK)
ctext(50, 'WHO REALLY GETS PAID', B(72), GOLD)
ctext(140, 'ON A DUBAI SITE?', B(72), WHITE)
ctext(235, 'PAYMENT CHAIN  #1', B(34), (200, 200, 200))

# building cutaway: 4 floors, slab lines, columns
floors = [(320, 640), (640, 960), (960, 1280), (1280, 1600)]  # top -> bottom
names = [('DEVELOPER', ''), ('MAIN CONTRACTOR', ''), ('SUBCONTRACTOR', ''), ('LABOURER', '')]
fills = [(232, 222, 200), (224, 214, 192), (216, 206, 184), (208, 198, 176)]
for (y0, y1), f in zip(floors, fills):
    d.rectangle([40, y0, 820, y1], fill=f)
    d.rectangle([40, y1 - 22, 820, y1], fill=(170, 170, 165), outline=INK, width=3)   # slab
for x in (40, 800):
    d.rectangle([x, 320, x + 20, 1600], fill=(150, 150, 145), outline=INK, width=3)    # columns
d.rectangle([0, 1600, W, 1640], fill=(200, 175, 130))

# rope + pulley rising through the floors on the right
d.ellipse([700, 330, 780, 410], fill=(130, 130, 140), outline=INK, width=5)
d.line([(740, 370), (740, 1500)], fill=(120, 80, 40), width=6)
for y in (560, 880, 1200):
    d.rectangle([712, y, 768, y + 40], fill=(120, 80, 40), outline=INK, width=3)   # buckets of coins
    coins(740, y - 4, 3, spread=18)

# characters per floor (labels on the left)
for (y0, y1), (nm, amt) in zip(floors, names):
    d.rounded_rectangle([70, y0 + 20, 70 + d.textlength(nm, font=B(30)) + 30, y0 + 66], 10, fill=INK)
    d.text((85, y0 + 26), nm, font=B(30), fill=WHITE)
stick(560, 618, head=WHITE, tie=(200, 30, 40), glasses=True, arms='count')          # developer
coins(660, 590, 14, spread=50)
d.rounded_rectangle([420, 560, 500, 616], 6, fill=(120, 80, 40), outline=INK, width=3)  # desk
stick(560, 938, head=WHITE, hat=WHITE, tie=(40, 90, 200), arms='count')            # main contractor
coins(650, 912, 9, spread=40)
stick(560, 1258, head=WHITE, hat=(250, 160, 30), vest=(40, 160, 90))                 # subcontractor
coins(645, 1232, 5, spread=30)
stick(430, 1578, head=WHITE, hat=(250, 200, 30), vest=(255, 120, 20), face='tired', arms='crank')  # labourer
# crank wheel the labourer turns
d.ellipse([520, 1390, 680, 1550], outline=INK, width=10)
for a in range(0, 360, 45):
    import math
    d.line([(600, 1470), (600 + 76 * math.cos(math.radians(a)), 1470 + 76 * math.sin(math.radians(a)))], fill=INK, width=5)
d.line([(680, 1470), (740, 1470)], fill=INK, width=6)

# QS on the outside of the building keeping the retention
stick(950, 1578, head=WHITE, hat=WHITE, arms='down')
d.rounded_rectangle([870, 1110, 1060, 1190], 12, fill=GOLD, outline=INK, width=4)
d.text((890, 1122), '5%', font=B(30), fill=INK); d.text((890, 1154), 'RETENTION', font=B(22), fill=INK)
d.rounded_rectangle([986, 1430, 1050, 1500], 6, fill=(80, 140, 220), outline=INK, width=4)   # clipboard
d.text((895, 1060), 'THE QS', font=B(30), fill=INK)

# caption + Malayalam line (big, top-of-bottom like the proof format)
d.rectangle([0, 1640, W, H], fill=INK)
ctext(1665, '"Pay when paid" means YOU wait last.', B(44), GOLD)
ctext(1740, 'പണിയെടുക്കുന്നവന് ഏറ്റവും അവസാനം പണം!', ML(36), WHITE)
ctext(1860, 'DRAFT prototype - free (PIL) - no real rates shown yet', B(22), (150, 150, 150))

out = os.path.join(D, 'payment_chain_sample_2026-12-07.png'); im.save(out); print(out)
