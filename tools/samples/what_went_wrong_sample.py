"""Prototype frame: 'What Went Wrong' - a QS/civil engineer explains a real construction failure
(learning run 2026-12-03, score 8). Free: PIL only. 1080x1920 (Short cover / long-form chapter card).
Case: Hyatt Regency walkway, Kansas City, 1981 (public NBS/NIST report): the hanger-rod detail was changed
from one continuous rod to two offset rods, which doubled the load on the 4th-floor box-beam connection.
Numbers here are the well-known textbook summary; re-check against the NBS report before any upload.
Tone rule: respectful, no gore, no blame beyond the official findings, never a Dubai/UAE developer case."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(LAT, s)
W, H = 1080, 1920
BG, INK, RED, GRN, GREY = (18, 24, 33), (240, 236, 226), (230, 57, 70), (82, 196, 120), (120, 130, 145)
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
def t(xy, txt, f, fill):
    x, y = xy; bb = d.textbbox((x, y), txt, font=f); d.rectangle([bb[0]-8, bb[1]-6, bb[2]+8, bb[3]+6], fill=BG); d.text((x, y), txt, font=f, fill=fill)
def c(y, t, f, fill):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill)
# grid paper feel
for x in range(0, W, 40): d.line([x, 0, x, H], fill=(26, 34, 46))
for y in range(0, H, 40): d.line([0, y, W, y], fill=(26, 34, 46))
c(90, 'WHAT WENT WRONG', B(84), RED)
c(200, 'One drawing change. 114 lives.', B(46), INK)
c(265, 'Kansas City, 1981', B(36), GREY)

def panel(x0, title, col, offset):
    d.rounded_rectangle([x0, 380, x0 + 460, 1380], 26, outline=col, width=6)
    tw = d.textlength(title, font=B(44)); d.text((x0 + 230 - tw / 2, 405), title, font=B(44), fill=col)
    cx = x0 + 230
    d.rectangle([x0 + 20, 520, x0 + 440, 545], fill=GREY)            # ceiling
    if not offset:
        d.line([cx, 545, cx, 1300], fill=INK, width=10)                # one continuous rod
        for yb in (820, 1180):
            d.rectangle([x0 + 70, yb, x0 + 390, yb + 60], fill=(70, 80, 95), outline=INK, width=3)
            d.ellipse([cx - 16, yb + 60, cx + 16, yb + 92], fill=col)   # nut
        t((x0 + 40, 900), 'each nut carries', B(30), INK)
        t((x0 + 40, 945), '1 walkway', B(40), col)
    else:
        d.line([cx - 40, 545, cx - 40, 880], fill=INK, width=10)       # rod 1 to 4th floor beam
        d.rectangle([x0 + 70, 820, x0 + 390, 880], fill=(70, 80, 95), outline=INK, width=3)
        d.ellipse([cx - 56, 880, cx - 24, 912], fill=RED)
        d.line([cx + 40, 820, cx + 40, 1240], fill=INK, width=10)      # rod 2 hangs from same beam
        d.rectangle([x0 + 70, 1180, x0 + 390, 1240], fill=(70, 80, 95), outline=INK, width=3)
        d.ellipse([cx + 24, 1240, cx + 56, 1272], fill=col)
        d.ellipse([cx - 90, 840, cx + 10, 940], outline=RED, width=6)  # failure point
        t((x0 + 30, 960), 'this nut carries', B(30), INK)
        t((x0 + 30, 1005), '2 walkways', B(40), RED)
    t((x0 + 80, 780), '4th-floor walkway', B(26), GREY)
    t((x0 + 80, 1140), '2nd-floor walkway', B(26), GREY)

panel(60, 'AS DESIGNED', GRN, False)
panel(560, 'AS BUILT', RED, True)
d.rounded_rectangle([60, 1440, W - 60, 1640], 26, fill=(40, 20, 26), outline=RED, width=4)
c(1470, 'Two rods instead of one. Looked harmless.', B(36), INK)
c(1540, 'The load on one nut DOUBLED.', B(52), RED)
c(1700, 'Engineering failures,', B(40), GREY)
c(1760, 'explained with the drawings.', B(40), GREY)
out = os.path.join(D, 'what_went_wrong_sample_2026-12-03.png'); im.save(out); print(out)
