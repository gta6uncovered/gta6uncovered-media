"""Prototype frame: 'Secret Build' - wordless ~60 s build-timelapse Short of a hidden room/tiny house,
with OUR twist: a live QS cost counter + step label (learning run 2026-12-06, score 7).
Proof: BunkerCore (YouTube, joined 26 Apr 2026): 684K subs, 403M views, 136 Shorts, +268K subs in 28 days,
median 470K views, top 'Build of tinyhouse in the ditch by the road' ~55.1M (vidIQ youtube-stats, 3 Dec 2026).
Free: PIL frame now; the real Short = one frame per build layer (or Blender via pip bpy) + ffmpeg, no voice.
Cost figures below are PLACEHOLDERS - replace with Mohamed's own Dubai rates before any upload."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(LAT, s)
W, H = 1080, 1920
SKY, SAND, SOIL, BLOCK, CONC, INK, GOLD, GREEN, RED = (
    (196, 222, 240), (222, 196, 150), (150, 112, 76), (176, 176, 168), (128, 132, 138),
    (25, 28, 34), (255, 196, 40), (88, 160, 80), (220, 60, 60))
im = Image.new('RGB', (W, H), SKY); d = ImageDraw.Draw(im)
def c(y, t, f, fill, bg=None):
    w = d.textlength(t, font=f); x = (W - w) / 2
    if bg:
        bb = d.textbbox((x, y), t, font=f); d.rounded_rectangle([bb[0]-18, bb[1]-12, bb[2]+18, bb[3]+12], 14, fill=bg)
    d.text((x, y), t, font=f, fill=fill)

GROUND = 820
# villa wall + palm hint in the background
d.rectangle([40, 520, 360, GROUND], fill=(240, 232, 214), outline=INK, width=4)
d.rectangle([110, 600, 200, 700], fill=(150, 190, 220), outline=INK, width=3)
d.line([900, GROUND, 930, 560], fill=(120, 90, 60), width=18)
for dx, dy in ((-110, 20), (110, 30), (-60, -40), (70, -50)):
    d.line([930, 560, 930 + dx, 560 + dy], fill=GREEN, width=16)
# ground: grass strip + soil cross-section
d.rectangle([0, GROUND, W, H], fill=SOIL)
d.rectangle([0, GROUND, W, GROUND + 26], fill=GREEN)
for y in range(GROUND + 60, H, 70):
    for x in range((y // 70) % 2 * 45, W, 90): d.ellipse([x, y, x + 10, y + 7], fill=(132, 98, 66))
# excavated pit (sand backfill colour) and the room being built
PX0, PX1, PTOP, PBOT = 250, 830, GROUND, 1420
d.rectangle([PX0, PTOP, PX1, PBOT], fill=SAND)
d.rectangle([PX0 + 30, PBOT - 60, PX1 - 30, PBOT], fill=CONC, outline=INK, width=3)          # base slab
bh, bw = 46, 96
for row in range(7):                                                                          # block walls, 7 of 10 courses
    y1 = PBOT - 60 - row * bh; y0 = y1 - bh
    for side_x0 in (PX0 + 30, PX1 - 30 - 2 * bw):
        off = (row % 2) * bw // 2
        for k in range(2):
            x0 = side_x0 + k * bw - off * (k == 0) * 0
            d.rectangle([x0, y0, x0 + bw, y1], fill=BLOCK, outline=INK, width=2)
# crane hook lowering the next block
d.line([540, 300, 540, 900], fill=INK, width=5)
d.rectangle([492, 900, 588, 946], fill=BLOCK, outline=INK, width=3)
# ladder + worker silhouette (simple)
d.line([420, PBOT - 60, 470, GROUND - 10], fill=(90, 70, 40), width=8)
d.line([450, PBOT - 60, 500, GROUND - 10], fill=(90, 70, 40), width=8)
d.ellipse([640, 1180, 680, 1220], fill=GOLD, outline=INK, width=3)
d.line([660, 1220, 660, 1300], fill=INK, width=10); d.line([660, 1300, 630, 1360], fill=INK, width=9); d.line([660, 1300, 690, 1360], fill=INK, width=9)
d.line([660, 1240, 700, 1270], fill=INK, width=8)

c(70, 'A SECRET ROOM', B(92), INK)
c(180, 'under a Dubai villa yard', B(52), INK)
c(1490, 'STEP 4 / 7   BLOCK WALLS', B(50), (255, 255, 255), bg=INK)
c(1600, 'SPENT SO FAR', B(40), INK)
c(1650, 'AED 18,400', B(110), GOLD, bg=INK)
c(1810, 'placeholder numbers - verify with real rates', B(30), (80, 40, 30))
out = os.path.join(D, 'secret_build_sample_2026-12-06.png'); im.save(out); print(out)
