"""Prototype frame: 'Site Karma - the underground reveal' (Discovery 2026-12-31, score 7).
Proof tonight (FB, AI-labelled stickman pages): Stickman X Flect 'FLECT laughed at STICK for using solar panels...
karma' 701K / 7.4K shares; Animation Story World 'He laughed at his friend's tiny peanut plant - until harvest
revealed the treasure growing underground' 537.8K / 5.2K; Dania Suna giant-taro cutaway 224K; Laugh Stickman
'found gold on his land' 422K / 28K; Oops Stickman 1.8M / 33K. New since 27 Dec: the payoff is a CUTAWAY below ground.
Ours: the karma is hidden under the ground = foundations. Same two houses above, the cutaway shows why one survives.
Free: PIL only. Engineering wording is general practice; Mohamed checks it before any real reel."""
from PIL import Image, ImageDraw, ImageFont
import os, random
random.seed(7)
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
INK = (30, 30, 36)
G = 900  # ground line
for y in range(G):
    t = y / G
    d.line([(0, y), (W, y)], fill=(int(70 + 60 * t), int(90 + 60 * t), int(130 + 50 * t)))  # stormy sky
# rain
for _ in range(260):
    x, y = random.randint(0, W), random.randint(0, G - 40)
    d.line([(x, y), (x - 10, y + 34)], fill=(190, 210, 235), width=3)
# soil layers
d.rectangle([0, G, W, 1300], fill=(196, 160, 110))   # loose wet fill
for _ in range(500):
    x, y = random.randint(0, W), random.randint(G + 5, 1295)
    d.ellipse([x, y, x + 5, y + 5], fill=(170, 135, 90))
d.rectangle([0, 1300, W, 1560], fill=(150, 120, 90))  # clay
d.rectangle([0, 1560, W, H], fill=(110, 110, 118))    # rock
for x in range(0, W, 60):
    d.line([(x, 1560), (x + 40, 1600)], fill=(90, 90, 98), width=4)
# water seeping into fill
for i in range(8):
    y = G + 30 + i * 45
    d.line([(0, y), (W, y + 12)], fill=(120, 160, 200), width=3)
for txt, y in [('LOOSE FILL (WET)', G + 300), ('CLAY', 1400), ('ROCK', 1700)]:
    d.text((W // 4, y), txt, font=B(34), fill='white', anchor='mm', stroke_width=3, stroke_fill=INK)
d.line([(W // 2, G - 380), (W // 2, H)], fill='white', width=6)  # split

def house(x0, tilt):
    # tilted villa (left sinks)
    pts = [(x0, G - 300), (x0 + 380, G - 300 + tilt), (x0 + 380, G + tilt), (x0, G)]
    if tilt:
        pts = [(x0, G - 300 + tilt), (x0 + 380, G - 300), (x0 + 380, G), (x0, G + tilt)]
    d.polygon(pts, fill=(238, 232, 220), outline=INK, width=5)
    d.polygon([(pts[0][0] - 20, pts[0][1]), (pts[1][0] + 20, pts[1][1]), (x0 + 190, min(pts[0][1], pts[1][1]) - 120)],
              fill=(180, 70, 60), outline=INK, width=5)
    d.rectangle([x0 + 150, G - 150 + tilt // 2, x0 + 230, G - 10 + tilt // 2], fill=(120, 85, 60), outline=INK, width=4)

house(60, 70)    # left: shallow pad, sinking
house(640, 0)    # right: piles
# left foundation: thin pad sitting in loose fill + cracks
d.polygon([(40, G + 70), (460, G), (460, G + 40), (40, G + 110)], fill=(160, 160, 165), outline=INK, width=4)
for cx in (120, 300):
    d.line([(cx, G - 250), (cx + 30, G - 150), (cx + 5, G - 80)], fill=INK, width=5)
d.text((250, G + 180), 'thin pad on fill', font=B(36), fill=(200, 30, 30), anchor='mm', stroke_width=3, stroke_fill='white')
# right foundation: pile cap + piles to rock
d.rectangle([620, G, 1040, G + 60], fill=(160, 160, 165), outline=INK, width=4)
for px in (660, 790, 920, 1000):
    d.rectangle([px - 18, G + 60, px + 18, 1650], fill=(175, 175, 180), outline=INK, width=4)
d.text((830, 1280), 'piles to rock', font=B(36), fill=(20, 120, 40), anchor='mm', stroke_width=3, stroke_fill='white')

def stick(x, y, laugh=False, s=1.0):
    r = int(34 * s)
    d.ellipse([x - r, y - r, x + r, y + r], fill='white', outline=INK, width=5)
    d.line([(x, y + r), (x, y + int(130 * s))], fill=INK, width=7)
    d.line([(x, y + int(65 * s)), (x - 45, y + int(110 * s))], fill=INK, width=7)
    d.line([(x, y + int(65 * s)), (x + 45, y + int(30 * s) if laugh else y + int(110 * s))], fill=INK, width=7)
    d.line([(x, y + int(130 * s)), (x - 35, y + int(195 * s))], fill=INK, width=7)
    d.line([(x, y + int(130 * s)), (x + 35, y + int(195 * s))], fill=INK, width=7)
    d.ellipse([x - 14, y - 8, x - 6, y], fill=INK); d.ellipse([x + 6, y - 8, x + 14, y], fill=INK)
    if laugh:
        d.arc([x - 16, y + 4, x + 16, y + 26], 20, 160, fill=INK, width=4)
    else:
        d.arc([x - 16, y + 14, x + 16, y + 36], 200, 340, fill=INK, width=4)

stick(470, G - 205, laugh=False)   # owner of sinking house, worried
stick(600, G - 205, laugh=True)    # piles owner, calm smile
# caption bands
d.rectangle([0, 60, W, 330], fill=(15, 15, 20))
d.text((W // 2, 130), 'He laughed at his friend for', font=B(52), fill='white', anchor='mm')
d.text((W // 2, 200), 'burying AED 60,000', font=B(66), fill=(255, 210, 60), anchor='mm')
d.text((W // 2, 270), 'under the ground...', font=B(52), fill='white', anchor='mm')
d.rectangle([0, 1760, W, H], fill=(15, 15, 20))
d.text((W // 2, 1815), '...then the rain came.', font=B(54), fill='white', anchor='mm')
d.text((W // 2, 1880), 'HIDDEN BUILD  |  prototype, not posted', font=B(26), fill=(170, 170, 170), anchor='mm')
out = os.path.join(D, 'karma_underground_sample_2026-12-31.png')
im.save(out); print(out)
