SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b005_terrace.png", "assets/b005_cut.png", "assets/b005_tent.png"]
SOURCE = "Sources: TCNA Handbook EJ171 movement joints and tile-heat example, via Mapei 'Get Moving' (Realta Mapei). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (object + twist frame 1), rule 6 (fake-fail + benefit), rule 8 (verdict):
# 1 "They leave gaps in your new floor. On purpose. Genius or lazy?"  (KEPT: fake-fail + one-word verdict, object in 4 words)
# 2 "Your tiler left black lines all over your floor. Mistake?"  3 "In the sun, your floor grows 2.5 cm. So how does it not crack?"
# 4 "Why is there rubber, not cement, between these tiles?"  5 "One missing gap, and your tiles pop up like a tent."
# 2nd best (3, impossible-physics F4) used as the YouTube title.
BEATS = [
 dict(cap="They leave gaps in your new floor. On purpose. Genius or lazy?",
      text="They leave gaps in your new floor. On purpose. Genius, or lazy?",
      head=["GAPS IN YOUR", "NEW FLOOR?", "GENIUS OR LAZY?"], img=0, frm=(0.5,0.62,1.0), to=(0.5,0.68,1.15)),
 dict(cap="It gets worse. They fill them with soft rubber, not cement. Every few metres.",
      text="It gets worse. They fill them with soft rubber, not cement. Every few metres.",
      img=0, frm=(0.55,0.7,1.5), to=(0.62,0.66,1.9),
      card=dict(rows=[("In the sun", "every 3.66 m"), ("Indoors", "every 7.6 m")], note="TCNA EJ171 (via Mapei)", y=1100)),
 dict(cap="Our guy thought the tiler just ran out of tiles.",
      text="Our guy thought the tiler just ran out of tiles.",
      img=0, frm=(0.3,0.82,1.7), to=(0.32,0.78,1.4)),
 dict(cap="You see... in the sun, a tile can heat up about 37 degrees in a few hours. And hot tiles grow.",
      text="You see... in the sun, a tile can heat up about thirty seven degrees in a few hours. And hot tiles grow.",
      img=1, frm=(0.5,0.35,1.2), to=(0.55,0.42,1.6),
      card=dict(rows=[("Tile in the sun", "+37 C in hours")], note="Mapei example, west-facing tile", y=1250)),
 dict(cap="A 7.6 metre tiled floor can grow almost 2.5 cm. With no gap, the tiles push each other...",
      text="A seven point six metre tiled floor can grow almost two and a half centimetres. With no gap, the tiles push each other...",
      img=1, frm=(0.5,0.45,1.6), to=(0.45,0.44,2.1),
      card=dict(rows=[("7.6 m of tiles", "~2.5 cm bigger")], note="Mapei 'Get Moving' example", y=1250)),
 dict(cap="...and pop up like a tent. Cracked tiles, and you pay to redo the floor.",
      text="and pop up like a tent. Cracked tiles, and you pay to redo the floor.",
      img=2, frm=(0.62,0.55,1.8), to=(0.5,0.62,1.1)),
 dict(cap="That gap isn't a mistake... it's what keeps your floor flat.",
      text="That gap isn't a mistake. It's what keeps your floor flat.",
      head=["THE GAP", "SAVES YOUR FLOOR"], img=0, frm=(0.5,0.6,1.1), to=(0.5,0.62,1.0)),
]
