"""Prototype frame: 'Insider trick exposed' Reel/Short with a suited cartoon animal narrator (Discovery 2026-12-03 evening, score 7).
Proof (Mohamed's FB Reels feed, 3 Dec 2026): Quiet Wolf (AI-labelled, made with Higgsfield) "OIL CHANGE SCAM (3000 miles isn't true)"
60.3K reactions / 1.7K comments / 6.2K shares (10%); same creator 12.4K / 1.3K shares (10%) and 21.4K / 875; Hollow's Bar
"They charge you more on purpose" (pricing psychology clip + cartoon wolf) 50.8K / 1.1K / 10K shares (20%).
Format: black frame, BIG white title "<X> SCAM", one-line subtitle in brackets, a 16:9 cartoon panel of a calm suited animal,
white subtitle pills, 30-60 s voice. Money: caption links a free guide (lead magnet) + an affiliate link.
Our angle (original character, not the wolf): "The Quiet Camel", a QS in a suit + hard hat who exposes Dubai property /
construction tricks Mohamed actually knows. Free: PIL only (motion = slow zoom + blink + caption pills in our engine)."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
R = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)

def ctext(y, s, f, fill=(255, 255, 255)):
    w = d.textlength(s, font=f); d.text(((W - w) / 2, y), s, font=f, fill=fill)

# Title block (Quiet-Wolf style layout)
ctext(330, 'SEA VIEW TRICK', B(100))
ctext(460, "( it's 4% of your window )", B(46))

# 16:9 panel: site office at golden hour
PX0, PY0, PX1, PY1 = 0, 580, 1080, 1188
for y in range(PY0, PY1):
    t = (y - PY0) / (PY1 - PY0)
    d.line([(PX0, y), (PX1, y)], fill=(int(236 - 40 * t), int(214 - 50 * t), int(170 - 50 * t)))
# window with towers + crane + a thin slice of sea
d.rectangle([600, 620, 1050, 960], fill=(150, 196, 230), outline=(90, 70, 50), width=12)
d.rectangle([612, 900, 1038, 948], fill=(40, 120, 170))           # sea strip
for x, h in [(612, 230), (680, 300), (742, 210), (800, 270), (872, 320), (940, 240)]:
    d.rectangle([x, 948 - h, x + 62, 948], fill=(112, 122, 140))  # towers block the view
d.rectangle([1002, 600+300, 1038, 948], fill=(40, 120, 170))  # the only sea you actually see
d.line([(700, 640), (700, 760)], fill=(240, 180, 40), width=8)   # crane mast
d.line([(640, 650), (840, 650)], fill=(240, 180, 40), width=8)   # crane jib
d.line([(825, 618), (825, 948)], fill=(90, 70, 50), width=8)
# red circle on the sea strip
d.ellipse([975, 870, 1066, 975], outline=(230, 40, 40), width=8)
# wall drawing + cabinet + desk
d.rectangle([60, 640, 420, 860], fill=(245, 245, 240), outline=(80, 80, 80), width=6)
for i in range(6): d.line([(80, 670 + i * 30), (400, 670 + i * 30)], fill=(120, 150, 200), width=3)
d.rectangle([70, 1040, 1080, 1188], fill=(120, 80, 50))          # desk

# The Quiet Camel (original character): suit, tie, white hard hat
cx = 400
d.rounded_rectangle([cx - 190, 930, cx + 190, 1188], 60, fill=(32, 40, 70))     # suit
d.polygon([(cx - 60, 930), (cx, 1040), (cx + 60, 930)], fill=(245, 245, 245))  # shirt
d.polygon([(cx - 14, 950), (cx + 14, 950), (cx + 24, 1060), (cx, 1090), (cx - 24, 1060)], fill=(170, 30, 40))  # tie
d.polygon([(cx - 60, 930), (cx - 10, 1010), (cx - 100, 990)], fill=(24, 30, 54))  # lapels
d.polygon([(cx + 60, 930), (cx + 10, 1010), (cx + 100, 990)], fill=(24, 30, 54))
d.rounded_rectangle([cx - 50, 820, cx + 50, 950], 30, fill=(200, 150, 90))        # neck
d.ellipse([cx - 120, 650, cx + 110, 850], fill=(206, 156, 96))                    # head
d.ellipse([cx + 40, 740, cx + 210, 860], fill=(214, 166, 108))                    # snout
d.ellipse([cx + 160, 775, cx + 182, 793], fill=(70, 45, 25))                      # nostril
d.arc([cx + 90, 800, cx + 200, 850], 10, 150, fill=(90, 55, 30), width=6)         # calm smirk
d.ellipse([cx - 10, 715, cx + 50, 770], fill=(255, 255, 255))                     # eye
d.ellipse([cx + 18, 732, cx + 44, 762], fill=(30, 20, 15))
d.line([(cx - 16, 718), (cx + 54, 728)], fill=(90, 55, 30), width=9)              # half-lidded brow
d.ellipse([cx - 120, 690, cx - 70, 740], fill=(186, 136, 80))                     # ear
d.chord([cx - 140, 600, cx + 120, 760], 180, 360, fill=(250, 250, 250))           # hard hat
d.rectangle([cx - 160, 676, cx + 140, 694], fill=(235, 235, 235))
d.line([(cx - 5, 604), (cx - 5, 676)], fill=(210, 210, 210), width=10)
# hoof on the desk holding a brochure
d.rounded_rectangle([cx + 150, 1000, cx + 360, 1090], 14, fill=(255, 255, 255), outline=(60, 60, 60), width=3)
d.text((cx + 166, 1016), 'SEA VIEW', font=B(30), fill=(20, 90, 150))
d.text((cx + 166, 1052), 'from AED 1.9M', font=R(21), fill=(40, 40, 40))

# caption pill inside the panel (subtitle style)
s = 'watch this'; f = B(44); w = d.textlength(s, font=f)
d.rounded_rectangle([(W - w) / 2 - 22, 1110, (W + w) / 2 + 22, 1172], 12, fill=(0, 0, 0))
d.text(((W - w) / 2, 1116), s, font=f, fill=(255, 255, 255))

# Narration lines under the panel
ctext(1260, '"Sea view" in a brochure means you can', B(40))
ctext(1312, 'see SOME sea from SOME window.', B(40))
ctext(1400, 'A quantity surveyor checks the drawings first.', R(34), (200, 200, 200))
ctext(1690, 'The Quiet Camel  |  Dubai property tricks, explained by a QS', R(28), (150, 150, 150))
ctext(1740, 'PROTOTYPE - claims must be checked before posting', R(24), (230, 90, 90))

out = os.path.join(D, 'insider_trick_sample_2026-12-03.png'); im.save(out); print(out)
