SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b013_window.png", "assets/b013_seal.png", "assets/b013_flood.png", "assets/b013_cut.png", "assets/b013_test.png"]
SOURCE = "Sources: US PNNL Building America Solution Center 'Clean window weep holes' (purpose, glass-of-water test, cleaning tools, caulked holes trap water); Windows Canada 'Weep holes' (people caulk them to stop drafts/whistling; check about twice a year). Simplified. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks wrong), rule 6 (viewer's own home + cost by second 3-4), F12 what-if:
# 1 "Your window has holes in it. On purpose."  (KEPT: wrong-looking claim about the viewer's own home in 1 s)
# 2 "Ever seen the tiny slots at the bottom of your window? Never seal them."  (2nd best -> YouTube title)
# 3 "What if you sealed the little holes in your window?"  4 "The cheapest flood protection in your home: two tiny holes."
# 5 "People seal these holes to stop the whistle. Then the rain comes in."
BEATS = [
 dict(cap="Your window has HOLES in it. On purpose.",
      text="Your window has holes in it. On purpose.",
      head=["HOLES IN YOUR", "WINDOW? ON PURPOSE"], img=0, frm=(0.5,0.52,1.0), to=(0.45,0.62,1.3)),
 dict(cap="Worse: people seal them with silicone, to stop the wind whistling.",
      text="Worse. People seal them with silicone, to stop the wind whistling.",
      img=1, frm=(0.5,0.6,1.0), to=(0.42,0.66,1.35)),
 dict(cap="Then the next big rain... the track fills up and spills onto YOUR floor.",
      text="Then the next big rain, the track fills up, and spills onto your floor.",
      img=2, frm=(0.5,0.55,1.25), to=(0.5,0.7,1.0)),
 dict(cap="You see, no sliding window is fully watertight. Cut it open: water that sneaks in needs a way out.",
      text="You see, no sliding window is fully watertight. Cut it open. Water that sneaks in needs a way out.",
      img=3, frm=(0.5,0.4,1.0), to=(0.45,0.55,1.3)),
 dict(cap="The track is a little gutter. Those holes are its drain, back outside.",
      text="The track is a little gutter. Those holes are its drain, back outside.",
      img=3, frm=(0.4,0.6,1.5), to=(0.3,0.68,1.7)),
 dict(cap="Test yours: pour a glass of water in the track. It should come out outside.",
      text="Test yours. Pour a glass of water in the track. It should come out, outside.",
      img=4, frm=(0.5,0.55,1.0), to=(0.6,0.4,1.25)),
 dict(cap="Not draining? Dust. Clear it gently with a pipe cleaner. Never with silicone.",
      text="Not draining? Dust. Clear it gently with a pipe cleaner. Never with silicone.",
      img=4, frm=(0.45,0.65,1.3), to=(0.5,0.55,1.1),
      card=dict(rows=[("Check the holes", "~2x a year")], note="Windows Canada (wet climates); PNNL test", y=230)),
 dict(cap="The holes that look like a mistake keep your home dry. Seal them, or leave them?",
      text="The holes that look like a mistake, keep your home dry. Seal them, or leave them?",
      head=["LOOKS WRONG.", "KEEPS YOU DRY."], img=0, frm=(0.45,0.62,1.3), to=(0.5,0.52,1.0)),
]
