SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b012_box.png", "assets/b012_ring.png", "assets/b012_leak.png", "assets/b012_off.png"]
SOURCE = "Sources: TLC Electrical (30 mA RCD, typically 30-50 ms; test at least every 6 months); RS (25-40 ms; about every 3 months); Government of Western Australia (test button, every 3 months). Simplified. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible/wrong), rule 6 (viewer's stake by second 3-4):
# 1 "This button fakes an electric shock. In YOUR house."  (KEPT: wrong-looking claim + viewer's home in 1 s)
# 2 "Have you ever pressed the T button in your electrical box?"  (2nd best -> YouTube title)
# 3 "The most important button in your home. Nobody presses it."  4 "What if the switch that saves your life is stuck?"
# 5 "Your home can cut the power in 40 milliseconds. If it still works."
BEATS = [
 dict(cap="This button fakes an electric shock. In YOUR house.",
      text="This button fakes an electric shock. In your house.",
      head=["FAKE SHOCK", "IN YOUR HOUSE?"], img=0, frm=(0.5,0.52,1.0), to=(0.46,0.5,1.25)),
 dict(cap="It checks the one switch built to save you from a real one.",
      text="It checks the one switch built to save you from a real one.",
      img=2, frm=(0.5,0.68,1.0), to=(0.55,0.72,1.3)),
 dict(cap="Cut it open. A metal ring compares the current going out with the current coming back.",
      text="Cut it open. A metal ring compares the current going out, with the current coming back.",
      img=1, frm=(0.5,0.45,1.0), to=(0.5,0.42,1.25)),
 dict(cap="Touch a faulty kettle, and some of it leaks through YOU. Now the two don't match.",
      text="Touch a faulty kettle, and some of it leaks through you. Now the two don't match.",
      img=2, frm=(0.45,0.66,1.3), to=(0.6,0.74,1.4)),
 dict(cap="Just 30 milliamps missing? Click. Power off in about 40 milliseconds.",
      text="Just thirty milliamps missing? Click. Power off in about forty milliseconds.",
      img=1, frm=(0.5,0.4,1.5), to=(0.5,0.42,1.1),
      card=dict(rows=[("Leak that trips it", "30 mA"), ("Power cut in", "~40 ms")], note="Typical home RCD: 25-50 ms (RS, TLC Electrical)", y=1240)),
 dict(cap="But does yours still work? Press the T. Power goes off? Good. Switch it back on.",
      text="But does yours still work? Press the T. Power goes off? Good. Switch it back on.",
      img=3, frm=(0.5,0.45,1.0), to=(0.5,0.42,1.2)),
 dict(cap="Nothing happens? Call an electrician. Guides say test it every 3 to 6 months.",
      text="Nothing happens? Call an electrician. Guides say, test it every three to six months.",
      img=0, frm=(0.5,0.52,1.0), to=(0.5,0.52,1.08),
      card=dict(rows=[("Press the T every", "3-6 months")], note="WA Government: 3 months / TLC Electrical: 6 months", y=230)),
 dict(cap="So when did you last press yours? This year, or never?",
      text="So, when did you last press yours? This year, or never?",
      head=["LAST PRESSED?", "OR NEVER?"], img=0, frm=(0.46,0.5,1.25), to=(0.5,0.52,1.0)),
]
