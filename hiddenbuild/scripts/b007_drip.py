SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b007_drip.png", "assets/b007_plug.png", "assets/b007_burst.png", "assets/b007_tube.png"]
SOURCE = "Sources: Watts (thermal expansion); Washington State Dept of Health (water heaters); National Board of Boiler Inspectors (never cap); Ariston manual (drip while heating). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), rule 6 (viewer's loss by second 3-4), F12 (what-if + impact):
# 1 "What if you plugged this drip?"  (KEPT: F12 what-if, object seen in 1 s, loss said by second 3-4)
# 2 "Your water heater drips on purpose. Never plug it."  (2nd best -> YouTube title)
# 3 "There is a bomb stopper above your shower."  4 "Heat 150 litres and you get 2 litres extra. Where does it go?"
# 5 "The most dangerous cork in your home."
BEATS = [
 dict(cap="What if you plugged this drip?",
      text="What if you plugged this drip?",
      head=["WHAT IF YOU", "PLUGGED", "THIS DRIP?"], img=0, frm=(0.5,0.52,1.0), to=(0.54,0.56,1.2)),
 dict(cap="Worst case? Your water heater explodes.",
      text="Worst case? Your water heater explodes.",
      head=["WORST CASE:", "YOUR HEATER", "EXPLODES"], img=2, frm=(0.55,0.5,1.25), to=(0.5,0.5,1.0)),
 dict(cap="Our guy plugged it anyway. He thinks he saved a plumber's bill.",
      text="Our guy plugged it anyway. He thinks he saved a plumber's bill.",
      img=1, frm=(0.4,0.62,1.9), to=(0.36,0.62,1.6)),
 dict(cap="You see... hot water grows. Heat 150 litres, and you get about 2 litres extra.",
      text="You see... hot water grows. Heat a hundred and fifty litres, and you get about two litres extra.",
      img=0, frm=(0.64,0.5,1.4), to=(0.65,0.5,1.6),
      card=dict(rows=[("150 L, heated", "~2 L extra")], note="Watts: 40 gal grows ~1/2 gal; litres = our conversion", y=1250)),
 dict(cap="Closed tank? That extra water pushes on the steel.",
      text="Closed tank? That extra water pushes on the steel.",
      img=1, frm=(0.65,0.42,1.7), to=(0.65,0.42,2.1)),
 dict(cap="So this safety valve lets a little out. A small drip while it heats? That's normal.",
      text="So this safety valve lets a little out. A small drip while it heats? That's normal.",
      img=0, frm=(0.56,0.63,1.9), to=(0.56,0.66,2.4)),
 dict(cap="Plug it, and if the thermostat fails too, the water passes 100 degrees. The tank opens, and it flashes into steam.",
      text="Plug it, and if the thermostat fails too, the water passes a hundred degrees. The tank opens, and it flashes into steam.",
      img=2, frm=(0.62,0.42,1.9), to=(0.5,0.5,1.0)),
 dict(cap="So never plug it. Run a tube to a drain. Dripping non-stop? Call a plumber.",
      text="So never plug it. Run a tube to a drain. Dripping non stop? Call a plumber.",
      img=3, frm=(0.5,0.68,1.7), to=(0.5,0.62,1.3),
      card=dict(rows=[("Small drip, heating", "normal"), ("Non-stop drip", "call plumber")], y=1300)),
 dict(cap="That drip isn't a fault... it's the valve protecting your bathroom.",
      text="That drip isn't a fault. It's the valve protecting your bathroom.",
      head=["THE DRIP", "PROTECTS YOU"], img=3, frm=(0.5,0.54,1.15), to=(0.5,0.52,1.0)),
]
