SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b016_hook.png", "assets/b016_cut.png", "assets/b016_card.png", "assets/b016_ladder.png", "assets/b016_flags.png", "assets/b016_pencil.png"]
SOURCE = "Sources: BRE Digest 251 bands (Designing Buildings Wiki; BRE 'Assessing cracks in houses'); bank card 0.76 mm = ISO/IEC 7810. Code-drawn cartoon. Not a structural survey."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible), rule 6 (viewer's own wall/money by s3-4), rule 8 verdict, O50 decoder shell:
# 1 "Two cracks in one wall. One costs you a tin of filler. One can mean the building is moving."  (KEPT: viewer's own wall + money stake + danger in line 1)
# 2 "Crack in your wall? A bank card tells you if it's fine or dangerous."  (2nd best -> YouTube title)
# 3 "Wall cracks explained: what hairline, stepped and sideways cracks mean."  (O50 decoder shell, search phrase -> description line 1)
# 4 "This crack looks scary. It's nothing. This one looks small. Call an engineer."  5 "Panic or paint? Your wall crack, in 30 seconds."
BEATS = [
 dict(cap="Two cracks in one wall. One costs you a tin of filler. One can mean the building is moving.",
      text="Two cracks in one wall. One costs you a tin of filler. One can mean the building is moving.",
      head=["WALL CRACK?", "FINE OR DANGER?"], img=0, frm=(0.5,0.55,1.0), to=(0.5,0.5,1.2)),
 dict(cap="Cut it open: a hairline often stays in the plaster skin. A crack THROUGH the blocks? The building is moving.",
      text="Cut it open. A hairline often stays in the plaster skin. A crack through the blocks? The building is moving.",
      img=1, frm=(0.3,0.5,1.35), to=(0.6,0.45,1.05)),
 dict(cap="Quick test: a bank card is 0.76 mm thick. If it slides in, it's more than a hairline.",
      text="Quick test. A bank card is under one millimetre thick. If it slides in, it's more than a hairline.",
      img=2, frm=(0.45,0.45,1.3), to=(0.5,0.5,1.0),
      card=dict(rows=[("Bank card", "0.76 mm")], note="ISO/IEC 7810", y=1300)),
 dict(cap="UK building scientists (BRE): up to 5 mm is cosmetic, fill and paint. Over 25 mm is structural.",
      text="U K building scientists say up to five millimetres is cosmetic. Fill and paint. Over twenty five is structural.",
      img=3, frm=(0.5,0.3,1.25), to=(0.5,0.75,1.25),
      card=dict(rows=[("Up to 5 mm", "cosmetic"), ("Over 25 mm", "structural")], note="BRE Digest 251", y=1500)),
 dict(cap="Red flags at ANY width: stair steps, sideways cracks, or one end wider.",
      text="Red flags at any width: stair steps, sideways cracks, or one end wider.",
      img=4, frm=(0.5,0.4,1.0), to=(0.6,0.45,1.25)),
 dict(cap="You see, the trick is time: pencil both ends, write the date. Growing? Call a pro.",
      text="You see, the trick is time. Pencil both ends, write the date. Growing? Call a pro.",
      img=5, frm=(0.45,0.5,1.0), to=(0.5,0.45,1.3)),
 dict(cap="One tin of filler, or one phone call. Panic, or paint?",
      text="One tin of filler, or one phone call. Panic, or paint?",
      head=["PANIC,", "OR PAINT?"], img=0, frm=(0.5,0.5,1.2), to=(0.5,0.55,1.0)),
]
