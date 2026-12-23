"""Prototype frames, Discovery 2026-12-23 (two cards scoring 7).
A) 'Pravasi Psychology' - dark stage, two stickmen under spotlights, small 'PSYCHOLOGY' label, one big two-colour headline.
   Proof (Facebook, read 23 Dec 2026): Zenith Decodes 'What Happens If Friendship Survives Everything' 191K reactions / 20K shares;
   Stickman Discovers 270.6K / 40K shares (19 Nov, comment-keyword 'SOLUTION'); Stickman Wisdom 77.8K / 10K; Minimal Stick 72.6K / 8.7K.
   Our angle: the feelings of Gulf expats (distance, family calls, going home), English + one Malayalam line.
B) 'Where did your name come from?' - 9-minute stickman doodle explainer on Facebook (Zenn: 101.7K / 9.3K shares in 3 days, 8:54).
   Our angle: Kerala house names (tharavadu names) and Gulf family names. Every fact needs 2 sources; Malayalam wording is DRAFT.
Free: PIL only. Run: python3 spotlight_psych_sample.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, datetime
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s, layout_engine=ImageFont.Layout.RAQM)
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
GOLD, WHITE, INK = (240, 170, 60), (245, 245, 245), (20, 20, 24)


def ctext(d, y, s, font, fill):
    w = d.textlength(s, font=font); d.text(((W - w) / 2, y), s, font=font, fill=fill)


def stick(d, cx, top, ink, r=70, lean=0, hat=False):
    d.ellipse([cx - r, top, cx + r, top + 2 * r], fill=(250, 250, 250), outline=ink, width=6)
    if hat:
        d.chord([cx - r - 4, top - 40, cx + r + 4, top + 70], 180, 360, fill=(255, 200, 40), outline=ink, width=5)
    for ex in (cx - 24, cx + 24):
        d.ellipse([ex - 9, top + 62, ex + 9, top + 82], fill=ink)
    d.arc([cx - 26, top + 80, cx + 26, top + 118], 20, 160, fill=ink, width=5)
    n = top + 2 * r
    d.line([(cx, n), (cx + lean, n + 230)], fill=WHITE, width=11)
    d.line([(cx, n + 70), (cx - 90, n + 170)], fill=WHITE, width=11)
    d.line([(cx, n + 70), (cx + 90, n + 160)], fill=WHITE, width=11)
    d.line([(cx + lean, n + 230), (cx - 60, n + 400)], fill=WHITE, width=11)
    d.line([(cx + lean, n + 230), (cx + 60, n + 400)], fill=WHITE, width=11)


# ---------- A: spotlight psychology reel ----------
im = Image.new('RGB', (W, H), (12, 12, 16))
glow = Image.new('RGB', (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
for cx in (300, 780):  # two spotlight cones
    g.polygon([(cx - 40, 480), (cx + 40, 480), (cx + 260, 1500), (cx - 260, 1500)], fill=(90, 72, 40))
    g.ellipse([cx - 260, 1440, cx + 260, 1560], fill=(120, 96, 52))
glow = glow.filter(ImageFilter.GaussianBlur(40))
im = Image.blend(im, glow, 0.85); d = ImageDraw.Draw(im)
for cx in (300, 780):
    d.ellipse([cx - 50, 450, cx + 50, 510], fill=(255, 230, 170))
ctext(d, 190, 'P S Y C H O L O G Y', B(30), (170, 170, 175))
ctext(d, 250, 'DISTANCE DOESN\'T', B(70), WHITE)
ctext(d, 335, 'BREAK REAL BONDS', B(78), GOLD)
# Dubai stickman (hard hat) and Kerala stickman, a phone-call line between them
stick(d, 300, 900, INK, hat=True); stick(d, 780, 900, INK)
d.text((210, 1520), 'DUBAI', font=B(44), fill=(200, 200, 205)); d.text((690, 1520), 'KERALA', font=B(44), fill=(200, 200, 205))
for i in range(0, 300, 6):  # glowing thread
    x = 390 + i; y = 1130 + int(22 * __import__('math').sin(i / 30))
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 190, 80))
d.polygon([(540, 1040), (510, 1005), (540, 1020), (570, 1005)], fill=(230, 60, 70))
d.ellipse([505, 985, 545, 1025], fill=(230, 60, 70)); d.ellipse([535, 985, 575, 1025], fill=(230, 60, 70))
d.polygon([(507, 1012), (573, 1012), (540, 1060)], fill=(230, 60, 70))
ctext(d, 1650, 'The ones who still call after 10 years abroad', B(38), WHITE)
ctext(d, 1710, 'ദൂരം കൂടിയാലും ബന്ധം കുറയില്ല', ML(46), GOLD)
ctext(d, 1830, 'prototype - Discovery 2026-12-23', B(22), (90, 90, 95))
im.save(os.path.join(D, 'spotlight_psych_sample_2026-12-23.png'))

# ---------- B: long-form name-origin doodle cover (16:9 frame) ----------
W2, H2 = 1920, 1080
im = Image.new('RGB', (W2, H2), (8, 8, 10)); d = ImageDraw.Draw(im)
d.rounded_rectangle([560, 300, 1360, 800], 18, fill=(233, 214, 178), outline=(120, 96, 60), width=6)
for r in range(4):  # tax-record shelves / name ledger
    for c in range(8):
        d.ellipse([600 + c * 90, 330 + r * 70, 660 + c * 90, 380 + r * 70], outline=(150, 120, 80), width=4)
d.rectangle([980, 600, 1320, 780], fill=(250, 246, 236), outline=(150, 120, 80), width=4)
for i in range(5):
    d.line([(1000, 625 + i * 30), (1290, 625 + i * 30)], fill=(170, 150, 120), width=4)
d.ellipse([700, 560, 860, 720], fill=WHITE, outline=INK, width=6)
for ex in (755, 805):
    d.ellipse([ex - 10, 615, ex + 10, 640], fill=INK)
d.line([(760, 685), (800, 680)], fill=INK, width=5)
f1, f2 = B(64), B(64)
s1, s2 = 'Where Did Your ', 'House Name'
w = d.textlength(s1 + s2 + ' Come From?', font=f1); x = (W2 - w) / 2
d.text((x, 150), s1, font=f1, fill=WHITE); x += d.textlength(s1, font=f1)
d.text((x, 150), s2, font=f2, fill=GOLD); x += d.textlength(s2, font=f2)
d.text((x, 150), ' Come From?', font=f1, fill=WHITE)
s = 'Your house name is older than your passport.'
d.text(((W2 - d.textlength(s, font=B(48))) / 2, 860), s, font=B(48), fill=WHITE)
s = 'തറവാട്ടുപേരിന്റെ കഥ'
d.text(((W2 - d.textlength(s, font=ML(52))) / 2, 940), s, font=ML(52), fill=GOLD)
im.save(os.path.join(D, 'name_origin_longform_sample_2026-12-23.png'))
print('ok')
