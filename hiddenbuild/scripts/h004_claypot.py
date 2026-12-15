SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h004_pot.jpg", "assets/h004_cutaway.jpg"]
SOURCE = "Sources: TIME (3 vs 27 days); National Geographic ($2-4); MIT D-Lab, Mali (6.7 C average); Wikipedia 'Pot-in-pot refrigerator' (2500 BC, under 40% humidity); DEWA 23 fils; Gov. of Bermuda fridge guide (400 kWh/yr). AI visuals, not a real photo."
# Hooks tested (F11): 1 "A fridge with no electricity? It's two clay pots." (KEPT: impossible + object + instantly picturable)
# 2 "This 4 dollar pot keeps vegetables 9 times longer."  (2nd best, used as title)  3 "Your fridge's great-grandfather has no plug."
# 4 "How does wet sand keep tomatoes cold in a desert?"  5 "Stop throwing away vegetables. Try two pots and sand."
BEATS = [
 dict(cap="A fridge with no electricity? It's just two clay pots.",
      text="A fridge, with no electricity? It's just two clay pots.",
      head=["A FRIDGE WITH", "NO ELECTRICITY?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.12)),
 dict(cap="Cut it open: a small pot inside a big pot, with wet sand between.",
      text="Cut it open. A small pot inside a big pot, with wet sand between.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.52,1.3),
      card=dict(rows=[("Pots + wet sand", "$2 to $4")], note="National Geographic", y=1270)),
 dict(cap="The water dries through the clay and carries the heat away. Like sweat.",
      text="The water dries through the clay, and carries the heat away. Like sweat.",
      img=1, frm=(0.25,0.5,1.8), to=(0.3,0.6,1.8)),
 dict(cap="MIT tested these in Mali: 6.7 degrees cooler on average.",
      text="M I T tested these in Mali. Six point seven degrees cooler, on average.",
      img=0, frm=(0.5,0.55,1.5), to=(0.5,0.5,1.25),
      card=dict(rows=[("Inside the pot", "-6.7 °C")], note="MIT D-Lab, average", y=1270)),
 dict(cap="So an aubergine usually lasts 3 days. In here: a reported 27.",
      text="So an aubergine usually lasts three days. In here, a reported twenty seven.",
      img=1, frm=(0.5,0.42,1.5), to=(0.5,0.45,1.8),
      card=dict(rows=[("Normal", "3 days"), ("In the pot", "27 days")], note="as reported by TIME", y=1190)),
 dict(cap="Egypt was cooling water in clay jars around 2500 BC.",
      text="Egypt was cooling water in clay jars around twenty five hundred B C.",
      img=0, frm=(0.5,0.35,1.3), to=(0.5,0.5,1.5)),
 dict(cap="The catch: vegetables only, and it needs dry air. Humid coast? It struggles.",
      text="The catch? Vegetables only, and it needs dry air. On a humid coast, it struggles.",
      img=0, frm=(0.4,0.75,1.7), to=(0.6,0.75,1.7),
      card=dict(rows=[("Works best under", "40% humidity")], y=1190)),
 dict(cap="A fridge: about AED 92 a year in power. The pot: zero. Genius or overrated?",
      text="A fridge? About ninety two dirhams a year in power. The pot? Zero. Genius, or overrated?",
      head=["UP TO 9x LONGER.", "POWER BILL: ZERO."], img=1, frm=(0.5,0.5,1.1), to=(0.5,0.5,1.0),
      card=dict(rows=[("400 kWh x 23 fils", "~AED 92/yr"), ("Clay pot", "AED 0")], note="our estimate, lowest DEWA slab, before fees", y=1260)),
]
