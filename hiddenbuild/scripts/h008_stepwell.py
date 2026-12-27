SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h008_top.jpg", "assets/h008_cut.jpg"]
SOURCE = "Sources: Wikipedia 'Chand Baori' (Abhaneri, Rajasthan; ~3,500 steps, 13 storeys, ~30 m deep; c. 800-900 AD; bottom air 5-6 C cooler than the surface; built to conserve water, used to escape the heat); Incredible India (Govt of India tourism). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible: 13 floors down, no machines), rule 6 (free cooling by s6), F1 (cut-open by ~10 s):
# 1 "Someone built a 13-floor building DOWN into the desert. No machines."  (KEPT: impossible picture in 1 s)
# 2 "3,500 steps down to a room that's 5 degrees cooler. No electricity."  (2nd best -> YouTube title)
# 3 "The world's deepest staircase was dug by hand 1,200 years ago."  4 "What if your AC was a staircase?"
# 5 "This hole in the desert is a free air conditioner."
BEATS = [
 dict(cap="Someone built a 13-floor building DOWN into the desert. No machines.",
      text="Someone built a thirteen floor building, down into the desert. No machines.",
      head=["13 FLOORS", "DOWN?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.6,1.25)),
 dict(cap="At the bottom, the air is 5 to 6 degrees cooler. No AC. No electricity.",
      text="At the bottom, the air is five to six degrees cooler. No A C. No electricity.",
      img=1, frm=(0.45,0.75,1.3), to=(0.45,0.6,1.05),
      card=dict(rows=[("Bottom vs top", "5-6 C cooler")], note="Wikipedia 'Chand Baori'", y=1150)),
 dict(cap="This is Chand Baori, a stepwell in India: ~3,500 steps, 30 m deep, ~1,200 years old.",
      text="This is Chand Baori, a stepwell in India. Three thousand five hundred steps, thirty metres deep, twelve hundred years old.",
      img=0, frm=(0.5,0.3,1.3), to=(0.5,0.55,1.1),
      card=dict(rows=[("Steps", "~3,500"), ("Depth", "~30 m")], note="Wikipedia 'Chand Baori'", y=1150)),
 dict(cap="Why so deep? The land is dry most of the year, so the well chases the water down.",
      text="Why so deep? The land is dry most of the year, so the well chases the water down.",
      img=1, frm=(0.5,0.5,1.0), to=(0.45,0.7,1.25)),
 dict(cap="Cut it open: stairs on three sides reach the water at any level, full or almost empty.",
      text="Cut it open. Stairs on three sides reach the water at any level, full, or almost empty.",
      img=1, frm=(0.55,0.35,1.35), to=(0.5,0.6,1.2)),
 dict(cap="Thick stone, deep shade. Villagers came down here to escape the heat.",
      text="Thick stone, deep shade. Villagers came down here to escape the heat.",
      img=0, frm=(0.5,0.75,1.4), to=(0.5,0.65,1.15)),
 dict(cap="Your AC burns power for 5 degrees. This used stairs and shade.",
      text="Your A C burns power for five degrees. This used stairs, and shade.",
      img=1, frm=(0.45,0.8,1.2), to=(0.5,0.5,1.0)),
 dict(cap="A free cool room, 13 floors deep, dug by hand. Genius, or madness?",
      text="A free cool room, thirteen floors deep, dug by hand. Genius, or madness?",
      head=["GENIUS,", "OR MADNESS?"], img=0, frm=(0.5,0.55,1.2), to=(0.5,0.5,1.0)),
]
