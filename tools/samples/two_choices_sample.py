"""Prototype frame: 'Same Budget, Two Choices' - dark split-screen minimal-mannequin money reel, construction version
(Discovery 2026-12-08, score 7).
Proof: FB page DEMIC 'Same start, same 10 coins, two very different endings' (top: SPENDS FIRST -> car; bottom:
BUILDS FIRST -> house; glowing faceless mannequins, coin counters, dark stage): 282K reactions / 1.2K comments /
8.4K shares, in the Page's FB Reels feed 8 Dec 2026. FB search 'same salary two choices animation' the same night
returned 6+ copycat pages posting it within the last 24 h (one already Dubai: 'Same salary in Dubai, AED 15,000')
= the lane is hot AND filling fast. Our edge: the CONSTRUCTION version nobody does - same budget, one owner skips
the QS/BOQ, the other prices it first. Free: PIL (+ free TTS / music). ALL FIGURES ARE PLACEHOLDERS for Mohamed."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
R = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
W, H = 1080, 1920
BG = (14, 14, 18); FLOOR = (30, 30, 36); GOLD = (250, 196, 60); RED = (235, 70, 60); GREEN = (80, 210, 120)
GREY = (150, 150, 160); WHITE = (240, 240, 245)
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)

def ctext(y, s, f, fill, x=None):
    w = d.textlength(s, font=f); d.text(((W - w) / 2 if x is None else x, y), s, font=f, fill=fill)

def mannequin(gd, cx, base, col):
    gd.ellipse([cx - 26, base - 300, cx + 26, base - 248], fill=col)          # head
    gd.rounded_rectangle([cx - 34, base - 240, cx + 34, base - 120], 26, fill=col)  # torso
    gd.rounded_rectangle([cx - 30, base - 130, cx - 6, base], 10, fill=col)  # legs
    gd.rounded_rectangle([cx + 6, base - 130, cx + 30, base], 10, fill=col)
    gd.rounded_rectangle([cx - 52, base - 232, cx - 36, base - 130], 8, fill=col)  # arms
    gd.rounded_rectangle([cx + 36, base - 232, cx + 52, base - 130], 8, fill=col)

def add_glow(fn, col, r=22):
    g = Image.new('RGB', (W, H), (0, 0, 0)); fn(ImageDraw.Draw(g), col)
    g = g.filter(ImageFilter.GaussianBlur(r))
    from PIL import ImageChops
    im.paste(ImageChops.add(im, g))

def dashed_rect(x0, y0, x1, y1, col, dash=18, w=3):
    for x in range(x0, x1, dash * 2):
        d.line([x, y0, min(x + dash, x1), y0], fill=col, width=w); d.line([x, y1, min(x + dash, x1), y1], fill=col, width=w)
    for y in range(y0, y1, dash * 2):
        d.line([x0, y, x0, min(y + dash, y1)], fill=col, width=w); d.line([x1, y, x1, min(y + dash, y1)], fill=col, width=w)

def house(x, base, w, h, solid, col):
    roof = [(x - 20, base - h), (x + w // 2, base - h - 150), (x + w + 20, base - h)]
    if solid:
        d.rectangle([x, base - h, x + w, base], fill=(70, 72, 80), outline=col, width=3)
        d.polygon(roof, fill=(52, 54, 60), outline=col)
        for wx in (x + 40, x + w - 110):
            d.rectangle([wx, base - h + 50, wx + 70, base - h + 120], fill=(255, 205, 110))
        d.rectangle([x + w // 2 - 40, base - 150, x + w // 2 + 40, base], fill=(255, 190, 90))
    else:
        dashed_rect(x, base - h, x + w, base, col)
        for a, b in [(roof[0], roof[1]), (roof[1], roof[2])]:
            n = 10
            for i in range(0, n, 2):
                p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
                q = (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)
                d.line([p, q], fill=col, width=3)
        # half-built: grey block walls up to ~40%
        d.rectangle([x, base - int(h * 0.4), x + w, base], fill=(60, 60, 66))
        for yy in range(base - int(h * 0.4), base, 34):
            d.line([x, yy, x + w, yy], fill=(40, 40, 46), width=2)

def coins(x, base, n, col=GOLD):
    for i in range(n):
        d.ellipse([x, base - 16 - i * 14, x + 56, base - i * 14], fill=col, outline=(120, 90, 20), width=2)

# header
ctext(70, 'SAME AED 2,000,000.', B(64), WHITE)
ctext(150, 'TWO VILLA OWNERS.', B(64), WHITE)
ctext(240, 'placeholder figures - prototype only', R(26), GREY)

# --- top half: skips the QS
T0, T1 = 330, 1090
d.rectangle([40, T0, W - 40, T1], fill=(20, 20, 26))
ctext(T0 + 28, 'BUILDS WITHOUT A BOQ', B(40), RED)
fl = T1 - 110
d.rectangle([40, fl, W - 40, T1], fill=FLOOR)
add_glow(lambda g, c: mannequin(g, 210, fl, c), (110, 110, 120), 16)
d2 = ImageDraw.Draw(im); d = d2
mannequin(d, 210, fl, (175, 175, 185))
house(470, fl, 420, 300, False, GREY)
for i, (tx, ty, s) in enumerate([(520, fl - 500, '+ VARIATION'), (690, fl - 430, '+ CLAIM'), (560, fl - 360, '+ DELAY')]):
    w = d.textlength(s, font=B(28)); d.rounded_rectangle([tx - 12, ty - 8, tx + w + 12, ty + 40], 10, fill=RED)
    d.text((tx, ty), s, font=B(28), fill=WHITE)
d.text((100, fl + 22), 'SPENT', font=R(30), fill=GREY); d.text((230, fl + 12), 'AED 2.6M', font=B(52), fill=RED)
d.text((640, fl + 22), 'STATUS', font=R(30), fill=GREY); d.text((790, fl + 12), '40%', font=B(52), fill=RED)

# --- bottom half: prices it first
B0, B1 = 1120, 1800
d.rectangle([40, B0, W - 40, B1], fill=(20, 20, 26))
ctext(B0 + 28, 'PRICES IT FIRST', B(40), GOLD)
fl2 = B1 - 110
d.rectangle([40, fl2, W - 40, B1], fill=FLOOR)
add_glow(lambda g, c: mannequin(g, 210, fl2, c), (255, 210, 120), 26)
d = ImageDraw.Draw(im)
mannequin(d, 210, fl2, (255, 236, 190))
# BOQ sheet in hand
d.rectangle([262, fl2 - 230, 330, fl2 - 140], fill=WHITE, outline=GOLD, width=3)
for yy in range(fl2 - 218, fl2 - 150, 14):
    d.line([272, yy, 320, yy], fill=(120, 120, 130), width=2)
d.text((262, fl2 - 268), 'BOQ', font=B(30), fill=GOLD)
add_glow(lambda g, c: g.rectangle([500, fl2 - 300, 880, fl2], fill=c), (255, 180, 80), 40)
d = ImageDraw.Draw(im)
house(500, fl2, 380, 300, True, GOLD)
coins(920, fl2, 4)
d.text((100, fl2 + 22), 'SPENT', font=R(30), fill=GREY); d.text((230, fl2 + 12), 'AED 2.05M', font=B(52), fill=GREEN)
d.text((640, fl2 + 22), 'STATUS', font=R(30), fill=GREY); d.text((790, fl2 + 12), 'DONE', font=B(52), fill=GREEN)

ctext(1830, 'Which one are you? | Hidden Build', B(34), WHITE)
out = os.path.join(D, 'two_choices_sample_2026-12-08.png'); im.save(out); print(out)
