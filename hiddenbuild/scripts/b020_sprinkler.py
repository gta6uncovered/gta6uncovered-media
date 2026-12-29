SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b020_hook.png", "assets/b020_cut.png", "assets/b020_burst.png", "assets/b020_myth.png", "assets/b020_hanger.png", "assets/b020_end.png"]
SOURCE = "Sources: Fire Protection Association (UK); QRFS; Prince William County Fire & Rescue. Full list in the description. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (28 Dec: a NUMBER on a recognisable object on frame 1), F4 (looks impossible), rule 6 (YOUR risk by s3), F1 cut-open by s6, rule 8 verdict:
# 1 "No wires. No electricity. Yet at 68 degrees, this little glass bulb turns on the water."  (KEPT: number + impossible + object in line 1)
# 2 "Why does the sprinkler on your ceiling have a red glass bulb?"  (2nd best, search phrase -> YouTube title)
# 3 "Hang your shirt here and up to 150 litres a minute hits your floor."  (strong money/risk, used as beat 5)
# 4 "In movies every sprinkler goes off. Real life? Just one."  5 "Genius or scary: a fire alarm with no wires?"
BEATS = [
 dict(cap="No wires. No electricity. Yet at 68°C, this little glass bulb turns on the water.",
      text="No wires. No electricity. Yet at sixty eight degrees, this little glass bulb turns on the water.",
      head=["NO WIRES.", "68°C = WATER"], img=0, frm=(0.5,0.3,1.25), to=(0.5,0.4,1.0)),
 dict(cap="Cut it open: liquid inside the glass, holding a plug against a pipe full of water.",
      text="Cut it open. Liquid inside the glass, holding a plug against a pipe full of water.",
      img=1, frm=(0.5,0.45,1.0), to=(0.5,0.5,1.2)),
 dict(cap="Fire heats it. The liquid expands, and at about 68°C the glass shatters. Plug out. Water on.",
      text="Fire heats it. The liquid expands, and at about sixty eight degrees, the glass shatters. Plug out. Water on.",
      img=2, frm=(0.5,0.4,1.15), to=(0.5,0.5,1.0)),
 dict(cap="In movies, every sprinkler goes off. In real life, only the ones over the fire.",
      text="In movies, every sprinkler goes off. In real life, only the ones over the fire.",
      img=3, frm=(0.5,0.45,1.0), to=(0.6,0.45,1.15),
      card=dict(rows=[("Fires put out", "94%"), ("Heads used", "4 or fewer")], note="US data quoted by the Fire Protection Association (UK)", y=1050)),
 dict(cap="But hang your shirt on one, and it can break. Up to 150 litres a minute, straight onto your floor.",
      text="But hang your shirt on one, and it can break. Up to a hundred and fifty litres a minute, straight onto your floor.",
      img=4, frm=(0.5,0.35,1.2), to=(0.5,0.5,1.0),
      card=dict(rows=[("One head", "up to 150 L/min")], note="15-40 US gal/min, Prince William County Fire & Rescue", y=1150)),
 dict(cap="You see, it needs no power, no button, no human. Just heat.",
      text="You see, it needs no power, no button, no human. Just heat.",
      img=5, frm=(0.5,0.45,1.0), to=(0.5,0.4,1.15)),
 dict(cap="No wires. Just a 68°C glass bulb guarding your ceiling. Genius, or scary?",
      text="No wires. Just a sixty eight degree glass bulb guarding your ceiling. Genius, or scary?",
      head=["68°C GLASS.", "GENIUS OR SCARY?"], img=0, frm=(0.5,0.4,1.0), to=(0.5,0.3,1.25)),
]
