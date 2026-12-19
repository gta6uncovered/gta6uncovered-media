"""Prototype frames: 'Bizarre Build History' (night scout 2026-12-19, score 8).
Shell copied from @bizzarehistory.tv (TikTok, first video 10 Dec 2026, 14 videos, ~26M plays in 9 days):
cover card = one big character/object, the YEAR in gold, a 2-3 word glowing title; inside = flat 2D scenes,
2-line centred captions, ~60-70 s. OUR twist: only true ENGINEERING / CONSTRUCTION stories, with the engineer's
reason at the end (Mohamed = QS/civil). Own drawings, own words. Free: PIL only. 1080x1920.
Case: Boston Molasses Flood, 15 Jan 1919 (tank ~15 m tall, ~8.7M litres, 21 dead; leaks were painted brown;
never filled with water to test). Well-known textbook summary: re-check in 2 sources before any script.
Tone rule: respectful, no gore."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os
D = os.path.dirname(os.path.abspath(__file__))
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(F, s)
W, H = 1080, 1920
GOLD, INK, MOL, STEEL = (255, 200, 70), (245, 240, 230), (92, 48, 18), (150, 160, 172)


def rays(bg_in, bg_out, col):
    im = Image.new('RGB', (W, H), bg_out); d = ImageDraw.Draw(im)
    cx, cy = W / 2, 820
    for i in range(24):
        a0, a1 = i * 15, i * 15 + 7
        pts = [(cx, cy)] + [(cx + 2200 * math.cos(math.radians(a)), cy + 2200 * math.sin(math.radians(a))) for a in (a0, a1)]
        d.polygon(pts, fill=col)
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([cx - 520, cy - 520, cx + 520, cy + 520], fill=200)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(Image.new('RGB', (W, H), bg_in), im, glow)
    for _ in range(0):
        pass
    return im


def tank(d, x0, y0, w, h, crack=True):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=STEEL, outline=(60, 66, 74), width=6)
    d.ellipse([x0, y0 - 50, x0 + w, y0 + 50], fill=(175, 184, 195), outline=(60, 66, 74), width=6)
    for yy in range(y0 + 60, y0 + h, 90):                       # riveted plate seams
        d.line([x0, yy, x0 + w, yy], fill=(90, 98, 108), width=4)
        for xx in range(x0 + 20, x0 + w, 34):
            d.ellipse([xx - 4, yy - 4, xx + 4, yy + 4], fill=(70, 76, 84))
    for yy in range(y0 + 140, y0 + h - 40, 170):                  # brown paint over the leaks
        d.ellipse([x0 + 60, yy, x0 + 130, yy + 120], fill=(110, 70, 40))
    if crack:
        pts = [(x0 + w * .55, y0 + 40), (x0 + w * .5, y0 + 200), (x0 + w * .6, y0 + 330), (x0 + w * .48, y0 + 470), (x0 + w * .58, y0 + h)]
        d.line(pts, fill=(25, 20, 18), width=12)


def glow_text(im, y, txt, size, col):
    f = B(size); d = ImageDraw.Draw(im); w = d.textlength(txt, font=f)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text(((W - w) / 2, y), txt, font=f, fill=col + (255,))
    im.paste(Image.new('RGB', (W, H), col), (0, 0), g.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p: int(p * .8)))
    d.text(((W - w) / 2, y), txt, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=col)


# ---- frame 1: cover card ----
im = rays((70, 40, 22), (24, 14, 10), (44, 26, 16)); d = ImageDraw.Draw(im)
tank(d, 340, 420, 400, 760)
d.polygon([(0, 1260), (300, 1140), (560, 1210), (820, 1100), (1080, 1180), (1080, 1500), (0, 1500)], fill=MOL)   # syrup wave
d.ellipse([610, 1060, 700, 1130], fill=MOL); d.ellipse([200, 1100, 290, 1170], fill=MOL)
for x in (120, 470, 900):                                                                                         # small houses in the wave
    d.rectangle([x, 1330, x + 110, 1440], fill=(200, 190, 170)); d.polygon([(x - 10, 1330), (x + 55, 1280), (x + 120, 1330)], fill=(150, 60, 50))
f = B(84); w = d.textlength('1919', font=f); d.text(((W - w) / 2, 1500), '1919', font=f, fill=GOLD)
glow_text(im, 1600, 'THE SYRUP', 120, (255, 140, 40))
glow_text(im, 1730, 'FLOOD', 120, (255, 140, 40))
im.save(os.path.join(D, 'bizarre_build_cover_2026-12-19.png'))

# ---- frame 2: inside scene, 2-line caption (the shell's rhythm) ----
im2 = Image.new('RGB', (W, H), (232, 214, 186)); d2 = ImageDraw.Draw(im2)
d2.rectangle([0, 1250, W, H], fill=(120, 110, 100))                                                             # street
tank(d2, 330, 330, 420, 900, crack=False)
for yy in (520, 760, 1000):
    d2.ellipse([395, yy, 470, yy + 70], fill=MOL)                                                               # leaks
d2.rectangle([170, 980, 250, 1250], fill=(60, 60, 70)); d2.ellipse([165, 900, 255, 990], fill=(240, 200, 160)) # worker with paint
d2.rectangle([250, 1040, 360, 1060], fill=(110, 70, 40))                                                         # brush
for i, line in enumerate(['It leaked from day one.', 'So they painted it BROWN.']):
    f = B(64); w = d2.textlength(line, font=f)
    d2.text(((W - w) / 2, 1450 + i * 95), line, font=f, fill=(255, 255, 255) if i == 0 else GOLD, stroke_width=6, stroke_fill=(20, 16, 12))
f = B(34); s = 'Engineer: it was never filled with water to test it.'; w = d2.textlength(s, font=f)
d2.text(((W - w) / 2, 1690), s, font=f, fill=(250, 245, 235), stroke_width=4, stroke_fill=(20, 16, 12))
im2.save(os.path.join(D, 'bizarre_build_scene_2026-12-19.png'))
print('ok')
