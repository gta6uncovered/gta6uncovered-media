SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b010_paint.png", "assets/b010_hot.png", "assets/b010_cut.png", "assets/b010_white.png"]
SOURCE = "Sources: US DOE Energy Saver 'Cool Roofs' (conventional roof 150 F / 66 C or more; reflective roof can stay over 50 F / 28 C cooler); Berkeley Lab Heat Island Group (white roof reflecting 80% ~31 C cooler than grey reflecting 20%). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible: no electricity), rule 6 (viewer's gain by second 3-4), rule 8 (verdict):
# 1 "Cool a house with PAINT? No electricity?"  (KEPT: impossible claim + object + action in 1 s)
# 2 "A dark roof can pass 66 C. One coat of white: up to 28 C cooler."  (2nd best -> YouTube title)
# 3 "Free AC from a paint roller?"  4 "What if your roof stayed black all summer?"
# 5 "The cheapest AC upgrade isn't an AC."
BEATS = [
 dict(cap="Cooling a house with PAINT? No electricity?",
      text="Cooling a house, with paint? No electricity?",
      head=["COOL A HOUSE", "WITH PAINT?"], img=0, frm=(0.5,0.6,1.2), to=(0.55,0.62,1.45)),
 dict(cap="A dark roof in summer sun can pass 66°C. That heat sinks into the room below YOU.",
      text="A dark roof in summer sun can pass sixty six degrees. That heat sinks into the room below you.",
      img=2, frm=(0.5,0.62,1.2), to=(0.5,0.66,1.0),
      card=dict(rows=[("Dark roof, summer sun", "66 °C+")], note="US DOE Energy Saver", y=600)),
 dict(cap="Our guy thought a roof was just for standing on. Now he's cooking.",
      text="Our guy thought a roof was just for standing on. Now he's cooking.",
      img=1, frm=(0.55,0.6,1.7), to=(0.55,0.58,1.4)),
 dict(cap="And your AC fights that heat all afternoon.",
      text="And your A C fights that heat, all afternoon.",
      img=2, frm=(0.75,0.75,1.8), to=(0.6,0.7,1.4)),
 dict(cap="You see, dark surfaces SOAK UP sunlight. White ones bounce most of it back to the sky.",
      text="You see, dark surfaces soak up sunlight. White ones bounce most of it back to the sky.",
      img=3, frm=(0.4,0.45,1.3), to=(0.45,0.55,1.1)),
 dict(cap="A reflective roof can stay over 28°C cooler. Same sun. Same house.",
      text="A reflective roof can stay over twenty eight degrees cooler. Same sun. Same house.",
      img=3, frm=(0.5,0.6,1.0), to=(0.5,0.62,1.2),
      card=dict(rows=[("Dark roof", "66 °C+"), ("Reflective roof", "28 °C+ cooler")], note="US DOE; Berkeley Lab: white ~31 °C cooler than grey", y=600)),
 dict(cap="Less heat in the roof = less work for your AC.",
      text="Less heat in the roof means less work for your A C.",
      img=3, frm=(0.3,0.75,1.6), to=(0.45,0.7,1.3)),
 dict(cap="One coat of white paint vs a hot top floor. Genius, or too simple?",
      text="One coat of white paint, versus a hot top floor. Genius, or too simple?",
      head=["PAINT vs A", "HOT TOP FLOOR"], img=0, frm=(0.55,0.6,1.4), to=(0.5,0.55,1.0)),
]
