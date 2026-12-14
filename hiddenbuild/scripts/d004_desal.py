SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d004_plant.jpg", "assets/d004_membrane.jpg"]
SOURCE = "Sources: DEWA 23 May 2023 (Hassyan SWRO 120 MIGD, $0.38923/m3); Lenntech (SWRO 55-85 bar). m3, AED and bathtub = our estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), 6 (impossible + benefit), 8 (verdict), F4 (impossible physics):
# 1 "Dubai has no rivers. So where does your tap water come from? The sea."  (KEPT: impossible + your water, 2 s)
# 2 "A bathtub of seawater made drinkable for 29 fils. Genius or crazy?"  (2nd best -> YouTube title)
# 3 "They squeeze the salt out of the sea. How?"  4 "85 bar: what it takes to make your shower water."
# 5 "Your tap water was the sea last week."
# Plant image is a 2-panel render: cy 0.25 = intake (top), cy 0.75 = cut-open hall (bottom); keep zoom >= 2 on it.
BEATS = [
 dict(cap="Dubai has no rivers. So where does your tap water come from? The sea.",
      text="Dubai has no rivers. So where does your tap water come from? The sea.",
      head=["NO RIVERS.", "SO WHERE IS YOUR", "WATER FROM?"], img=0, frm=(0.5,0.26,2.0), to=(0.42,0.27,2.4)),
 dict(cap="Cut one tube open: a rolled-up skin with holes too small for salt.",
      text="Cut one tube open. A rolled up skin, with holes too small for salt.",
      img=1, frm=(0.5,0.42,1.05), to=(0.45,0.4,1.45)),
 dict(cap="Pumps push the sea through it at up to 85 bar. Over 20 times your car tyre.",
      text="Pumps push the sea through it at up to eighty five bar. Over twenty times your car tyre.",
      img=0, frm=(0.4,0.76,2.1), to=(0.35,0.74,2.6),
      card=dict(rows=[("Pump pressure", "55-85 bar"), ("Car tyre", "~2.4 bar")], note="Lenntech SWRO design range; tyre = typical", y=1120)),
 dict(cap="Fresh water squeezes through. The salty leftover goes back to the sea.",
      text="Fresh water squeezes through. The salty leftover goes back to the sea.",
      img=1, frm=(0.7,0.5,1.5), to=(0.78,0.62,1.9)),
 dict(cap="Dubai's new Hassyan plant is built for about 545,000 m³ a day.",
      text="Dubai's new Hassyan plant is built for about five hundred forty five thousand cubic metres a day.",
      img=0, frm=(0.5,0.75,2.0), to=(0.55,0.76,2.3),
      card=dict(rows=[("Hassyan plant", "120 MIGD"), ("Per day", "~545,000 m³")], note="DEWA; m³ = our conversion", y=1120)),
 dict(cap="Agreed price: 39 US cents per cubic metre. About AED 1.43.",
      text="The agreed price? Thirty nine US cents per cubic metre. About one dirham forty three.",
      img=0, frm=(0.6,0.24,2.2), to=(0.5,0.25,2.0),
      card=dict(rows=[("Price per m³", "$0.389"), ("In dirhams", "~AED 1.43")], note="DEWA 2023 tariff; AED = our conversion", y=1120)),
 dict(cap="So a full 200 litre bathtub of sea, made drinkable: about 29 fils. Genius or crazy?",
      text="So a full two hundred litre bathtub of sea, made drinkable? About twenty nine fils. Genius, or crazy?",
      head=["A BATHTUB OF SEA", "= ~29 FILS"], img=1, frm=(0.5,0.5,1.0), to=(0.5,0.48,1.12),
      card=dict(rows=[("0.2 m³ x AED 1.43", "~29 fils")], note="our estimate", y=1150)),
]
