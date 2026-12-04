"""Prototype frame: 'Every Type of X Explained in N Minutes' - long-form taxonomy explainer (learning run 2026-12-04, score 7).
Proof: Codist (@CodistCS, ~1.8 yr, 21 long videos, 60.4K subs, avg ~130.7K views; top 'Every Type of API Simply Explained
in 9 Minutes!' 1.1M) - OutlierKit 10 Oct 2026. Practical Engineering's 'Every Kind of Bridge Explained in 15 Minutes' (2024)
shows the same template works for construction. Our version: Hidden Build long-form, search-driven, one simple drawing per type.
Free: PIL only. 1920x1080 thumbnail / chapter card. Drawings are schematic, not to scale."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(F, s)
W, H = 1920, 1080
BG, INK, SOIL, CON, YEL, GREY = (245, 240, 228), (25, 30, 38), (196, 160, 112), (150, 155, 165), (250, 190, 30), (110, 115, 125)
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
def c(x, y, t, f, fill):
    w = d.textlength(t, font=f); d.text((x - w / 2, y), t, font=f, fill=fill)
d.rectangle([0, 0, W, 170], fill=INK)
c(W / 2, 22, 'EVERY TYPE OF FOUNDATION', B(78), YEL)
c(W / 2, 112, 'explained in 10 minutes  -  by a civil engineer / QS in Dubai', B(34), BG)

cells = ['STRIP', 'PAD', 'RAFT', 'PILES', 'PILE CAP', 'CAISSON']
cw, top, gl = W / 6, 230, 560          # cell width, cell top, ground line y
for i, name in enumerate(cells):
    x0 = i * cw; cx = x0 + cw / 2
    d.rectangle([x0 + 10, gl, x0 + cw - 10, 980], fill=SOIL)              # soil
    d.rectangle([cx - 70, top + 60, cx + 70, gl - 20], outline=GREY, width=4)  # building above (ghost)
    d.line([x0 + 10, gl, x0 + cw - 10, gl], fill=INK, width=4)            # ground line
    if name == 'STRIP':
        d.rectangle([cx - 20, gl - 20, cx + 20, gl + 60], fill=CON, outline=INK, width=3)
        d.rectangle([cx - 80, gl + 60, cx + 80, gl + 110], fill=CON, outline=INK, width=3)
    elif name == 'PAD':
        d.rectangle([cx - 18, gl - 20, cx + 18, gl + 90], fill=CON, outline=INK, width=3)
        d.rectangle([cx - 90, gl + 90, cx + 90, gl + 150], fill=CON, outline=INK, width=3)
    elif name == 'RAFT':
        d.rectangle([x0 + 25, gl + 10, x0 + cw - 25, gl + 80], fill=CON, outline=INK, width=3)
    elif name == 'PILES':
        for dx in (-60, 0, 60):
            d.rectangle([cx + dx - 12, gl + 10, cx + dx + 12, 960], fill=CON, outline=INK, width=3)
        d.rectangle([x0 + 25, gl - 5, x0 + cw - 25, gl + 25], fill=CON, outline=INK, width=3)
    elif name == 'PILE CAP':
        d.rectangle([cx - 18, gl - 20, cx + 18, gl + 40], fill=CON, outline=INK, width=3)
        d.rectangle([cx - 90, gl + 40, cx + 90, gl + 110], fill=CON, outline=INK, width=3)
        for dx in (-60, 60):
            d.rectangle([cx + dx - 14, gl + 110, cx + dx + 14, 960], fill=CON, outline=INK, width=3)
    else:  # caisson
        d.rectangle([cx - 45, gl - 10, cx + 45, 900], fill=CON, outline=INK, width=3)
        d.ellipse([cx - 75, 880, cx + 75, 960], fill=CON, outline=INK, width=3)   # belled base
    c(cx, 995, name, B(40), INK)
    d.ellipse([cx - 26, top - 20, cx + 26, top + 32], fill=YEL); c(cx, top - 14, str(i + 1), B(32), INK)
c(W / 2, 1045 - 6, '', B(10), INK)
out = os.path.join(D, 'every_type_sample_2026-12-04.png'); im.save(out); print(out)
