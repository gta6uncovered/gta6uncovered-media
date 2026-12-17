SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b008_wedge.png", "assets/b008_smoke.png", "assets/b008_closed.png", "assets/b008_magnet.png"]
SOURCE = "Sources: UL FSRI, Close Before You Doze (room tests, US); UL (3 minutes or less); Stony Brook University fire door guide; Kansas Fire Marshal (no wedges). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), rule 6 (viewer's loss by second 3-4), F12 (what-if + impact):
# 1 "What if you wedge this door open?"  (KEPT: F12 what-if, object seen in 1 s, loss said by second 3-4)
# 2 "That heavy door in your building isn't broken. Never wedge it."  (2nd best -> YouTube title)
# 3 "The most dangerous piece of wood in your building."  4 "One closed door: 500 degrees on this side, under 40 on that side."
# 5 "Why is your stairs door so annoying? On purpose."
BEATS = [
 dict(cap="What if you wedge this door open?",
      text="What if you wedge this door open?",
      head=["WHAT IF YOU", "WEDGE THIS", "DOOR OPEN?"], img=0, frm=(0.5,0.5,1.0), to=(0.56,0.46,1.12)),
 dict(cap="In a fire, your way out fills with smoke.",
      text="In a fire, your way out fills with smoke.",
      head=["YOUR WAY OUT", "FILLS WITH SMOKE"], img=1, frm=(0.62,0.5,1.2), to=(0.5,0.5,1.0)),
 dict(cap="Our guy did it anyway. Two shopping bags. Zero free hands.",
      text="Our guy did it anyway. Two shopping bags. Zero free hands.",
      img=0, frm=(0.25,0.64,1.8), to=(0.4,0.66,1.5)),
 dict(cap="You see... this is a fire door. It stands between the fire and your stairs.",
      text="You see... this is a fire door. It stands between the fire and your stairs.",
      img=2, frm=(0.35,0.55,1.5), to=(0.55,0.57,1.35)),
 dict(cap="US fire tests compared two rooms. Door open? Over 500 degrees. Door closed? Under 40.",
      text="U S fire tests compared two rooms. Door open? Over five hundred degrees. Door closed? Under forty.",
      img=2, frm=(0.45,0.5,1.0), to=(0.48,0.54,1.25),
      card=dict(rows=[("Door open", "over 500 °C"), ("Door closed", "under 40 °C")], note="UL FSRI: 1,000+ °F vs under 100 °F (°C rounded)", y=1180)),
 dict(cap="And the poison gas, carbon monoxide? 100 times more with the door open.",
      text="And the poison gas, carbon monoxide? A hundred times more with the door open.",
      img=1, frm=(0.7,0.42,1.5), to=(0.75,0.5,1.9),
      card=dict(rows=[("Open", "10,000 ppm"), ("Closed", "~100 ppm")], note="Carbon monoxide, same UL FSRI tests", y=1180)),
 dict(cap="In a modern home fire, you may have 3 minutes or less to get out.",
      text="In a modern home fire, you may have three minutes or less to get out.",
      head=["3 MINUTES", "OR LESS"], img=1, frm=(0.8,0.62,1.7), to=(0.6,0.55,1.1)),
 dict(cap="Need it open? Use an approved magnet, wired to the fire alarm. Alarm rings, the door shuts by itself.",
      text="Need it open? Use an approved magnet, wired to the fire alarm. Alarm rings, the door shuts by itself.",
      img=3, frm=(0.55,0.42,1.6), to=(0.55,0.5,1.2)),
 dict(cap="That door isn't heavy to annoy you... it's there to buy you time.",
      text="That door isn't heavy to annoy you. It's there to buy you time.",
      head=["THIS DOOR", "BUYS YOU TIME"], img=2, frm=(0.55,0.54,1.2), to=(0.5,0.52,1.0)),
]
