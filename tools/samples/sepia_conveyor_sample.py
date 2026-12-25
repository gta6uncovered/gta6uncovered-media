"""Prototype frame: 'Sepia money conveyor' - tiered office, cash bundles ride a conveyor DOWN from the owner's desk
to the worker's desk (Discovery 2026-12-25, score 7, re-confirms 'Payment Chain' 7 Dec + 'Same Budget, Two Choices' 8 Dec).
Proof: FB Redmagic Ln sepia AI-3D 'Business / Job' office conveyor reel: 1.7M reactions / 13.9K comments / 132K shares
(7.8%), Page Reels feed 25 Dec 2026. Same night, stickman money comparisons still exploding: Rise With Stickman
'They both save vs one saves, one spends' 175.8K / 9.9K shares in 5 days; Money Tales 'Poor vs rich after payday'
89.5K / 14K shares (15.6%); Stick Man 'paid people to lie in the mud' 377.7K in 10 days.
Ours: the CONSTRUCTION payment chain - Client -> Main contractor -> Subcontractor -> Site worker, one bundle shrinks at
each desk (retention, margin, deductions). Free: PIL only (+ free TTS). ALL FIGURES ARE PLACEHOLDERS for Mohamed."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, random
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
R = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
W, H = 1080, 1920
random.seed(7)

# sepia palette
PAPER = (222, 205, 176); DARK = (58, 44, 32); MID = (120, 96, 70); LIGHT = (176, 150, 116)
CASH = (196, 184, 140); WHITE = (248, 242, 230)
im = Image.new('RGB', (W, H), (92, 72, 52)); d = ImageDraw.Draw(im)

# back wall + window light
d.rectangle([0, 0, W, H], fill=(104, 82, 60))
d.polygon([(0, 260), (420, 260), (760, 1500), (0, 1500)], fill=(132, 108, 80))   # light shaft
for x in (40, 200):
    d.rectangle([x, 200, x + 140, 560], fill=(170, 148, 112), outline=DARK, width=6)
    d.line([x + 70, 200, x + 70, 560], fill=DARK, width=5); d.line([x, 380, x + 140, 380], fill=DARK, width=5)

def desk(x0, y0, w, label, sub):
    d.rectangle([x0, y0, x0 + w, y0 + 34], fill=MID, outline=DARK, width=4)            # top
    d.rectangle([x0 + 10, y0 + 34, x0 + w - 10, y0 + 150], fill=(88, 68, 48), outline=DARK, width=4)
    # simple seated figure behind desk
    cx = x0 + w // 2
    d.ellipse([cx - 34, y0 - 150, cx + 34, y0 - 82], fill=LIGHT, outline=DARK, width=4)
    d.rounded_rectangle([cx - 60, y0 - 84, cx + 60, y0 + 4], 26, fill=DARK)
    f = B(40); tw = d.textlength(label, font=f)
    d.rounded_rectangle([cx - tw / 2 - 18, y0 + 168, cx + tw / 2 + 18, y0 + 226], 14, fill=WHITE, outline=DARK, width=3)
    d.text((cx - tw / 2, y0 + 174), label, font=f, fill=DARK)
    f2 = R(30); tw2 = d.textlength(sub, font=f2)
    d.text((cx - tw2 / 2, y0 + 234), sub, font=f2, fill=WHITE)
    return cx, y0

# conveyor: diagonal belt from top-right to bottom-left
p0, p1 = (980, 520), (260, 1460)
for off in range(0, 46, 2):
    d.line([p0[0], p0[1] + off, p1[0], p1[1] + off], fill=(70, 56, 42) if off in (0, 44) else (96, 80, 60), width=3)
for t in [i / 22 for i in range(23)]:                                    # rollers
    x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t
    d.ellipse([x - 9, y + 30, x + 9, y + 48], fill=DARK)

# cash bundles shrinking as they go down (the point of the video)
for i, t in enumerate([0.06, 0.2, 0.34, 0.5, 0.66, 0.82]):
    x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t
    s = 1.0 - t * 0.6
    bw, bh = 92 * s, 40 * s
    for k in range(max(1, int(4 * s))):
        d.rectangle([x - bw / 2, y - bh - k * 10 * s, x + bw / 2, y - k * 10 * s], fill=CASH, outline=DARK, width=3)
    d.rectangle([x - 8 * s, y - bh - 3 * 10 * s, x + 8 * s, y], fill=(150, 130, 90))

desk(700, 470, 330, 'CLIENT', 'pays AED 100')
desk(420, 860, 330, 'MAIN CONTRACTOR', 'keeps margin + retention')
desk(120, 1250, 330, 'SUBCONTRACTOR', 'keeps his cut')
cx, _ = desk(640, 1540, 320, 'YOU (site)', 'gets AED ?')
d.line([300, 1500, 640, 1600], fill=DARK, width=10)  # last short belt to you

# film grain + vignette for the sepia AI look
noise = Image.effect_noise((W, H), 28).convert('RGB')
im = Image.blend(im, noise, 0.06)
vig = Image.new('L', (W, H), 0); vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -200, W + 260, H + 200], fill=255); vig = vig.filter(ImageFilter.GaussianBlur(160))
im = Image.composite(im, Image.new('RGB', (W, H), (30, 22, 16)), vig)
d = ImageDraw.Draw(im)

# headline (hook) + corner label like the proof reel
d.rounded_rectangle([60, 70, W - 60, 190], 20, fill=(30, 22, 16))
t = 'WHERE YOUR AED 100 GOES'; f = B(60); d.text(((W - d.textlength(t, font=f)) / 2, 96), t, font=f, fill=WHITE)
d.text((W - 330, 225), 'Construction', font=B(40), fill=WHITE)
t2 = 'Comment CHAIN for the real %'; f3 = B(40)
d.text(((W - d.textlength(t2, font=f3)) / 2, 1840), t2, font=f3, fill=WHITE)

out = os.path.join(D, 'sepia_conveyor_sample_2026-12-25.png')
im.save(out); print(out)
