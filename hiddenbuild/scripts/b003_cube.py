SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b003_smash.png", "assets/b003_spa.png", "assets/b003_press.png"]
SOURCE = "Sources: Giatec; Heidelberg Materials UK; Tarmac (C32/40). 90 t = our calc. Code-drawn cartoon."
BEATS = [
 dict(cap="Builders make fresh concrete... just to SMASH it. Guess why.",
      text="Builders make fresh concrete, just to smash it. Guess why.",
      head=["THEY MIX CONCRETE", "JUST TO SMASH IT.", "WHY?"], img=0, frm=(0.5,0.55,1.0), to=(0.6,0.72,1.15)),
 dict(cap="It gets worse. First it goes in a warm bath. For 28 days.",
      text="It gets worse. First it goes in a warm bath. For twenty eight days.",
      img=1, frm=(0.5,0.6,1.35), to=(0.5,0.68,1.15)),
 dict(cap="Our guy calls it the most expensive spa day in Dubai.",
      text="Our guy calls it the most expensive spa day in Dubai.",
      img=1, frm=(0.66,0.48,2.2), to=(0.35,0.8,1.5)),
 dict(cap="You see... every truck of concrete for your floor gives up a few little 15 cm cubes.",
      text="You see... every truck of concrete for your floor gives up a few little fifteen centimetre cubes.",
      img=0, frm=(0.7,0.7,1.8), to=(0.55,0.68,1.3)),
 dict(cap="Your floor can't go to the lab. So the cubes go instead. And get crushed.",
      text="Your floor can't go to the lab. So the cubes go instead. And get crushed.",
      img=2, frm=(0.42,0.52,1.6), to=(0.45,0.5,1.2)),
 dict(cap="A normal 40-grade cube must hold about 90 tonnes before it breaks.",
      text="A normal forty grade cube must hold about ninety tonnes before it breaks.",
      img=2, frm=(0.5,0.45,1.1), to=(0.5,0.5,1.25),
      card=dict(rows=[("15 cm cube holds", "~90 t")], note="C32/40: 40 N/mm2 x 150 x 150 mm = 900 kN (our calc)", y=1180)),
 dict(cap="Breaks too early? They drill into your real floor to check it.",
      text="Breaks too early? They drill into your real floor to check it.",
      img=2, frm=(0.75,0.86,1.8), to=(0.6,0.7,1.3)),
 dict(cap="They smash the cube... so your floor never breaks.",
      text="They smash the cube, so your floor never breaks.",
      head=["SMASH THE CUBE,", "SAVE THE FLOOR."], img=0, frm=(0.5,0.5,1.05), to=(0.5,0.5,1.0)),
]
