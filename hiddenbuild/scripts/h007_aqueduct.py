SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h007_bridge.jpg", "assets/h007_cut.jpg"]
SOURCE = "Sources: Wikipedia 'Pont du Gard' (Nimes aqueduct ~50 km, total fall ~17 m; bridge section 2.5 cm in 456 m; ~40,000 m3/day; blocks up to 6 t, largely without mortar; built c. 40-60 AD); DEWA slab tariff (lowest water slab + fuel surcharge). ~34 cm/km and AED value = our estimates. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible: no pump, no power), rule 6 (money by ~s20), F1 (cut-open by ~10 s):
# 1 "This water slid 50 km to a city. No pump. No electricity."  (KEPT: impossible claim in 1 s)
# 2 "50 km of water channel, and it drops just 17 metres. Built 2,000 years ago."  (2nd best -> YouTube title)
# 3 "Romans moved 40 million litres a day without one pump."  4 "What if your water came 50 km with no pump?"
# 5 "Six-tonne stones, no cement, still standing after 2,000 years."
# Estimates: 17 m / 50 km = 0.34 m per km. 40,000 m3 x (AED 7.70 lowest DEWA water slab + AED 1.10 fuel surcharge, per m3, before VAT)
# = ~AED 352,000 -> "about AED 350,000 a day".
BEATS = [
 dict(cap="This water slid 50 km to a city. No pump. No electricity.",
      text="This water slid fifty kilometres to a city. No pump. No electricity.",
      head=["50 KM. NO PUMP.", "NO ELECTRICITY?"], img=0, frm=(0.5,0.5,1.0), to=(0.48,0.45,1.2)),
 dict(cap="Romans built it in France almost 2,000 years ago. Over all 50 km, the total drop is just 17 metres.",
      text="Romans built it in France, almost two thousand years ago. The total drop over fifty kilometres? Just seventeen metres.",
      img=0, frm=(0.4,0.3,1.4), to=(0.6,0.6,1.3),
      card=dict(rows=[("Distance", "~50 km"), ("Total drop", "~17 m")], note="Nimes aqueduct (Pont du Gard), Wikipedia", y=230)),
 dict(cap="That's about one ruler of height lost per kilometre.",
      text="That's about one ruler of height, lost per kilometre.",
      img=0, frm=(0.55,0.55,1.3), to=(0.5,0.4,1.0),
      card=dict(rows=[("Drop per km", "~34 cm")], note="Our estimate: 17 m / 50 km", y=1300)),
 dict(cap="Cut it open: a stone channel on top, roofed against sun and dirt. Gravity does all the work.",
      text="Cut it open. A stone channel on top, roofed against sun and dirt. Gravity does all the work.",
      img=1, frm=(0.5,0.35,1.0), to=(0.5,0.6,1.3)),
 dict(cap="On the bridge, the water falls just 2.5 cm in 456 metres. A thumb's width.",
      text="On the bridge, it falls two and a half centimetres in four hundred and fifty six metres. A thumb's width.",
      img=1, frm=(0.5,0.7,1.5), to=(0.5,0.75,1.1),
      card=dict(rows=[("Fall on the bridge", "2.5 cm in 456 m")], note="Wikipedia 'Pont du Gard'", y=230)),
 dict(cap="About 40 million litres a day. At Dubai's lowest home water rate: about AED 350,000. Every day.",
      text="About forty million litres a day. At Dubai's lowest home water rate? About three hundred and fifty thousand dirhams. Every day.",
      img=1, frm=(0.5,0.6,1.2), to=(0.5,0.5,1.0),
      card=dict(rows=[("Water per day", "~40,000 m3"), ("At Dubai's rate", "~AED 350,000")], note="Estimate: 40,000 m3 x AED 8.80 (slab + fuel, before VAT)", y=1250)),
 dict(cap="50 km, one ruler per kilometre, zero pumps. Genius, or just lucky?",
      text="Fifty kilometres, one ruler per kilometre, zero pumps. Genius, or just lucky?",
      head=["GENIUS,", "OR JUST LUCKY?"], img=0, frm=(0.48,0.45,1.2), to=(0.5,0.5,1.0)),
]
