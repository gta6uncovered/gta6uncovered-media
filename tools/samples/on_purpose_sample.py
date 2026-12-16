"""Prototype cover: "Built wrong ON PURPOSE" (learning run 2026-12-16, score 7).
Proof: one story ("he built his bridge 6 inches too short on purpose") re-made as 16+ separate YouTube Shorts; views NOT read.
Subject: Capital Gate core, Abu Dhabi: built leaning the other way (theoretical offset 350 mm at the top, building.co.uk), then pulled upright
by the floors and steel (building.co.uk + Wikipedia). Lean is drawn exaggerated. 100% PIL, no AI image."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; B = lambda n: ImageFont.truetype(F, n)
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y/H; d.line([0, y, W, y], fill=(int(18+50*t), int(44+62*t), int(84+50*t)))
G = 1560; d.rectangle([0, G, W, H], fill=(196, 158, 104)); d.rectangle([0, G, W, G+14], fill=(226, 190, 134))
def T(x, y, t, n, c, s=10): d.text((x, y), t, font=B(n), fill=c, anchor='mm', stroke_width=s, stroke_fill=(10, 14, 22))
N = 14; h = 58
def core(cx, lean, floors):
    """lean = px offset at the top (exaggerated); 4 m lifts, each stepped sideways"""
    w = 92
    for i in range(N):
        x = cx + lean*(i+1)/N; y = G - (i+1)*h
        d.polygon([(x+w, y), (x+w+34, y-20), (x+w+34, y+h-20), (x+w, y+h)], fill=(112, 118, 126))
        d.rectangle([x-w, y, x+w, y+h-3], fill=(190, 195, 200) if i % 2 else (174, 180, 186), outline=(96, 102, 110), width=3)
        d.rectangle([x-24, y+14, x+24, y+h-3], fill=(52, 60, 72))
        if floors:                                      # slabs + steel on the leaning side
            r = 70 + 12*i
            d.rectangle([x+w+34, y+h-16, x+w+34+r, y+h-4], fill=(255, 190, 70), outline=(120, 80, 20), width=2)
    if floors:
        a = [(cx+lean*(i+1)/N+w+34+70+12*i, G-i*h-10) for i in range(N)]
        d.line(a, fill=(90, 200, 235), width=10)
    top = G - N*h
    for y in range(top-60, G, 44): d.line([cx, y, cx, y+22], fill=(255, 80, 70), width=7)
core(330, -110, False); core(700, 0, True)
T(540, 165, 'THEY BUILT IT', 104, (255, 255, 255), 13); T(540, 290, 'CROOKED', 138, (255, 205, 40), 14); T(540, 415, 'ON PURPOSE', 112, (255, 255, 255), 13)
T(250, 1625, '1. LEANS LEFT', 46, (255, 255, 255), 8); T(780, 1625, '2. FLOORS PULL IT UP', 42, (255, 255, 255), 8)
T(540, 1735, 'ABU DHABI: GENIUS OR CRAZY?', 56, (255, 205, 40))
d.text((540, 1830), 'Capital Gate core. Real offset: 350 mm at the top (design). Lean drawn exaggerated.', font=B(21), fill=(50, 36, 20), anchor='mm')
d.text((540, 1868), 'PROTOTYPE - sources: building.co.uk, Wikipedia', font=B(21), fill=(50, 36, 20), anchor='mm')
im.save(D + '/on_purpose_sample_2026-12-16.png')
