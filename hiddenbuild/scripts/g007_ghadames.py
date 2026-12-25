SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g007_cut.jpg", "assets/g007_alley.jpg"]
SOURCE = "Sources: Alabid, Taki & Painter, JIC 2015 'Daylight and Natural Ventilation in Traditional Architecture of Ghadames' (~44 C outside vs 28-31 C in shaded paths; covered streets, linked roofs; gravity spring canals); Wikipedia 'Old town of Ghadames' (UNESCO 1986; women's roof terraces); Atlas Obscura. AED 124 = our estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1: object + number), F4 (impossible), F1 (cut-open by 6 s), rule 6 (YOUR AC bill by s6), rule 8 (verdict):
# 1 "44 degrees outside. Step into this street: 28. No AC, no electricity."  (KEPT: picturable number pair + impossible + everyday object: a street)
# 2 "A desert town that put a ROOF on every street. 16 degrees cooler, no AC."  (2nd best -> YouTube title)
# 3 "Your AC fights 44 degrees all summer. This town just covered the street."  4 "A city with two street maps: one for men below, one for women on the roof."
# 5 "Genius or claustrophobic: a whole town with a roof over every street?"
# Estimate reused from h002: one room AC ~1.5 kWh x 12 h x 30 days = 540 kWh x 23 fils (DEWA lowest slab, before surcharges) = ~AED 124/month.
BEATS = [
 dict(cap="44 degrees outside. Step into this street: 28. No AC. No electricity.",
      text="Forty four degrees outside. Step into this street. Twenty eight. No A C. No electricity.",
      head=["44°C OUTSIDE.", "28°C IN HERE. NO AC?"], img=1, frm=(0.5,0.62,1.0), to=(0.5,0.6,1.25),
      card=dict(rows=[("Sun", "~44°C"), ("Covered street", "28-31°C")], note="JIC 2015 study", y=1240)),
 dict(cap="Cut it open: Ghadames, Libya. A desert town that put a ROOF over every street.",
      text="Cut it open. Ghadames, Libya. A desert town that put a roof over every street.",
      img=0, frm=(0.5,0.75,1.4), to=(0.5,0.6,1.0)),
 dict(cap="Your one-room AC in Dubai: about AED 124 a month. This street's bill: zero.",
      text="Your one room A C in Dubai? About a hundred and twenty four dirhams a month. This street's bill? Zero.",
      img=1, frm=(0.4,0.7,1.3), to=(0.5,0.55,1.05),
      card=dict(rows=[("540 kWh x 23 fils", ""), ("Estimate", "~AED 124/mo")], note="1 room AC, DEWA lowest slab", y=230)),
 dict(cap="Thick walls of mud, lime and palm trunks. Small roof holes let in light, not heat.",
      text="Thick walls of mud, lime and palm trunks. Small roof holes let in light, not heat.",
      img=1, frm=(0.5,0.25,1.5), to=(0.5,0.35,1.15)),
 dict(cap="So where do you walk in the sun? On the roof: a second town, roof to roof. The women's town.",
      text="So where do you walk in the sun? On the roof. A second town, roof to roof. The women's town.",
      head=["A SECOND TOWN", "ON THE ROOF"], img=0, frm=(0.45,0.3,1.5), to=(0.5,0.2,1.15)),
 dict(cap="And a spring feeds canals through the town by gravity. The water cools the air too.",
      text="And a spring feeds canals through the town, by gravity. The water cools the air too.",
      img=0, frm=(0.5,0.85,1.6), to=(0.5,0.75,1.25)),
 dict(cap="Up to 16 degrees cooler, zero bill. Genius, or claustrophobic?",
      text="Up to sixteen degrees cooler, with a zero bill. Genius, or claustrophobic?",
      head=["16°C COOLER.", "GENIUS?"], img=1, frm=(0.5,0.6,1.2), to=(0.5,0.62,1.0)),
]
