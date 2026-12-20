SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d006_tower.jpg", "assets/d006_plant.jpg"]
SOURCE = "Sources: Dubai Media Office (Empower, Feb 2026: 201 buildings, 53 km+ pipes, 276,545 RT, Guinness); PwC Strategy& district cooling report (40-50% less energy per RTh); Empower demand charge AED 750/RT/yr (Gulf News). Costs = estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), 6 (impossible + money), 8 (verdict), F4 (impossible), F1 (cut-open by s6):
# 1 "This tower has NO AC on the roof. So who cools it?"  (KEPT: impossible + everyday tower, pipes cut open by ~3 s)
# 2 "In Dubai you can pay for AC... with it switched OFF."  (2nd best -> YouTube title, money angle)
# 3 "Ice-cold water runs under Dubai's streets."  4 "One plant cools 201 towers. A world record."
# 5 "Your AC bill when your AC is off: AED 4,500."
# Cost: Empower demand (capacity) charge AED 750 per RT per year x 6 RT (Gulf News example flat) = AED 4,500/yr, before VAT;
#       consumption, meter fees and VAT are extra. Billed monthly in advance whether or not cooling is used.
BEATS = [
 dict(cap="This tower has NO AC on the roof. So who cools it?",
      text="This tower has no A C on the roof. So who cools it?",
      head=["NO AC ON THE ROOF.", "WHO COOLS IT?"], img=0, frm=(0.5,0.18,1.7), to=(0.5,0.26,1.35)),
 dict(cap="Ice-cold water, piped under the street. And you can pay for it with your AC OFF.",
      text="Ice cold water, piped under the street. And you can pay for it, with your A C switched off.",
      img=0, frm=(0.3,0.84,1.9), to=(0.35,0.8,1.4)),
 dict(cap="It comes from a plant like this. One system in Business Bay cools 201 buildings.",
      text="It comes from a plant like this. One system in Business Bay cools two hundred and one buildings.",
      img=1, frm=(0.6,0.62,1.5), to=(0.6,0.7,1.2),
      card=dict(rows=[("Buildings cooled", "201"), ("Pipes under streets", "53 km+")], note="Dubai Media Office (Empower), Feb 2026", y=600)),
 dict(cap="276,545 tons of cooling. A Guinness world record.",
      text="Two hundred seventy six thousand tons of cooling. A Guinness world record.",
      img=1, frm=(0.6,0.75,1.8), to=(0.65,0.6,1.3),
      card=dict(rows=[("Cooling capacity", "276,545 RT")], note="Guinness: highest-capacity district cooling plant", y=600)),
 dict(cap="Cold water chills the air in your building, comes back warm, and goes round again.",
      text="The cold water chills the air in your building, comes back warm, and goes round again.",
      img=0, frm=(0.35,0.82,1.6), to=(0.45,0.68,1.3)),
 dict(cap="Per ton of cooling: 40-50% less energy than AC units on every roof.",
      text="Per ton of cooling, it uses forty to fifty percent less energy than A C units on every roof.",
      img=1, frm=(0.5,0.5,1.0), to=(0.55,0.55,1.25),
      card=dict(rows=[("Energy vs building AC", "40-50% less")], note="PwC Strategy&, district cooling report", y=600)),
 dict(cap="The catch: AED 750 per ton, per year. A 6-ton flat? AED 4,500, before you switch it on.",
      text="The catch? A fixed charge of seven hundred fifty dirhams per ton, per year. A six ton flat? Four thousand five hundred dirhams, before you even switch it on.",
      img=0, frm=(0.45,0.5,1.2), to=(0.45,0.45,1.5),
      card=dict(rows=[("AED 750 x 6 tons", "AED 4,500 / yr")], note="Estimate: Empower demand charge; usage + VAT extra", y=1250)),
 dict(cap="Genius... or a bill you can't escape?",
      text="Genius, or a bill you can't escape?",
      head=["GENIUS, OR A BILL", "YOU CAN'T ESCAPE?"], img=0, frm=(0.5,0.4,1.3), to=(0.5,0.45,1.0)),
]
