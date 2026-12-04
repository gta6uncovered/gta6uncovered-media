"""Prototype frame: 'Site Jokes' - 10-second stickman joke reels on a Dubai construction site (Discovery 2026-12-04, score 7).
Proof: FB page RedStick (AI-labelled 10 s stickman skits, two characters, one punchline, huge yellow captions):
'Who is Stupid?' 612K reactions / 31K shares (24 Sep), 'You Are So Young!' 524K / 17K shares (6 Sep). Seen in
Mohamed's FB Reels feed 4 Dec 2026. Newer RedStick reels: 24K and 379 -> hit-driven, needs volume.
Our angle (original characters, not a copy): an engineer with a hard hat vs a site foreman, joke from real site life,
English caption + Malayalam line. Free: PIL + any free TTS. Malayalam wording is DRAFT; Mohamed must check it."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s, layout_engine=ImageFont.Layout.RAQM)
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
INK = (34, 34, 40)

# sky + sand
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(150 + 80 * t), int(200 + 30 * t), 245) if y < 1150 else (228, 204, 160))
# skyline + tower crane far back
for x, h in [(40, 380), (150, 520), (250, 300), (700, 460), (820, 600), (930, 340)]:
    d.rectangle([x, 1150 - h, x + 90, 1150], fill=(176, 196, 220))
d.line([(560, 1150), (560, 420)], fill=(240, 180, 40), width=16)
d.line([(380, 440), (980, 440)], fill=(240, 180, 40), width=14)
d.line([(900, 440), (900, 640)], fill=INK, width=4)
d.rectangle([870, 640, 930, 690], fill=(120, 120, 130))
# the crooked block wall (the joke)
for row in range(7):
    off = row * 14
    for c in range(5):
        x = 600 + c * 84 + off + (row % 2) * 40
        y = 1140 - row * 46
        d.rectangle([x, y - 42, x + 80, y], fill=(205, 205, 200), outline=(150, 150, 145), width=3)

def stick(cx, top, head_fill, hat=None, vest=None, mouth='smile'):
    r = 95
    d.ellipse([cx - r, top, cx + r, top + 2 * r], fill=head_fill, outline=INK, width=6)
    if hat:
        d.chord([cx - r - 6, top - 50, cx + r + 6, top + 90], 180, 360, fill=hat, outline=INK, width=5)
        d.rectangle([cx - r - 30, top + 34, cx + r + 30, top + 48], fill=hat, outline=INK, width=4)
    ey = top + 100
    for ex in (cx - 32, cx + 32):
        d.ellipse([ex - 14, ey - 16, ex + 14, ey + 16], fill=INK)
    if mouth == 'smile':
        d.arc([cx - 36, ey + 10, cx + 36, ey + 60], 20, 160, fill=INK, width=7)
    else:
        d.line([(cx - 30, ey + 46), (cx + 30, ey + 40)], fill=INK, width=7)
        d.line([(cx - 52, ey - 40), (cx - 12, ey - 28)], fill=INK, width=7)
        d.line([(cx + 12, ey - 28), (cx + 52, ey - 40)], fill=INK, width=7)
    neck = top + 2 * r
    d.line([(cx, neck), (cx, neck + 270)], fill=INK, width=12)
    if vest:
        d.rounded_rectangle([cx - 60, neck + 30, cx + 60, neck + 230], 20, fill=vest, outline=INK, width=5)
        d.line([(cx - 60, neck + 140), (cx + 60, neck + 140)], fill=(235, 235, 235), width=10)
    d.line([(cx, neck + 90), (cx - 110, neck + 210)], fill=INK, width=12)
    d.line([(cx, neck + 90), (cx + 110, neck + 190)], fill=INK, width=12)
    d.line([(cx, neck + 270), (cx - 70, neck + 430)], fill=INK, width=12)
    d.line([(cx, neck + 270), (cx + 70, neck + 430)], fill=INK, width=12)

stick(290, 760, (255, 255, 255), hat=(255, 255, 255), mouth='angry')          # engineer (white hard hat)
d.rounded_rectangle([370, 1010, 470, 1080], 8, fill=(80, 140, 220), outline=INK, width=4)  # drawing in hand
stick(760, 760, (255, 214, 102), hat=(250, 160, 30), vest=(255, 120, 20))       # foreman (orange vest)

def ctext(y, s, font, fill, stroke=8):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=INK)

# top label
d.rounded_rectangle([60, 70, 1020, 190], 30, fill=INK)
ctext(98, 'SITE JOKES  #1', B(62), (255, 214, 0), stroke=0)
# setup line (engineer) + punchline (foreman), big captions like the proof format
ctext(250, '"Why is this wall', B(74), (255, 255, 255))
ctext(340, 'not straight?!"', B(74), (255, 255, 255))
ctext(1420, '"Sir, the drawing', B(88), (255, 230, 0))
ctext(1525, 'was folded!"', B(88), (255, 230, 0))
ctext(1660, 'സാറേ, ഡ്രോയിംഗ് മടക്കിയതായിരുന്നു!', ML(44), (255, 255, 255), stroke=6)
ctext(1790, 'DRAFT prototype - free (PIL) - Malayalam to be checked', B(26), (60, 60, 60), stroke=0)

out = os.path.join(D, 'site_joke_sample_2026-12-04.png'); im.save(out); print(out)
