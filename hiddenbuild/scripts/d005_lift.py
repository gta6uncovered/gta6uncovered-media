SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d005_shaft.jpg", "assets/d005_balance.jpg"]
SOURCE = "Sources: Elevator World; Scientific American (counterweight); Tukia et al., Aalto Univ. (measured lift: 140 Wh, 5,795 kWh/yr); DEWA slab tariff, Dec 2026. Costs = estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), 6 (impossible + benefit), 8 (verdict), F4 (impossible physics):
# 1 "Release the brake on an empty lift... and it falls UP."  (KEPT: impossible physics, everyday object, cut-open by 3 s)
# 2 "Your lift ride costs about 6 fils. Here's the trick."  (2nd best -> YouTube title)
# 3 "Your lift hides a steel block heavier than the cabin."  4 "16 floors up, 16 floors down, under 2 US cents. How?"
# 5 "The motor in your lift is not lifting you."
# Cost: 0.140 kWh (full 59 m shaft up + down, 16 floors, measured) x 44 fils (38 top slab + 6 fuel surcharge, before VAT) = 6.2 fils.
#       5,795 kWh/yr x AED 0.44 = AED 2,550. AED 0.062 / 3.6725 = US$0.017.
BEATS = [
 dict(cap="Release the brake on an empty lift, and it falls... UP.",
      text="Release the brake on an empty lift, and it falls... up.",
      head=["AN EMPTY LIFT", "FALLS UP.", "HOW?"], img=0, frm=(0.6,0.34,1.75), to=(0.6,0.49,1.75)),
 dict(cap="Because this hidden steel block is heavier than the cabin.",
      text="Because this hidden steel block is heavier than the cabin.",
      img=1, frm=(0.5,0.6,1.0), to=(0.82,0.78,1.8)),
 dict(cap="It weighs the same as the cabin, plus about half of a full load of people.",
      text="It weighs the same as the cabin, plus about half of a full load of people.",
      img=1, frm=(0.3,0.78,1.7), to=(0.5,0.62,1.1),
      card=dict(rows=[("Counterweight =", "cabin"), ("plus", "~half a full load")], note="Elevator World (50%); Scientific American (40-45%)", y=1200)),
 dict(cap="Like a seesaw. So the motor never lifts the whole cabin. Only the difference.",
      text="Like a seesaw. So the motor never lifts the whole cabin. Only the difference.",
      img=1, frm=(0.6,0.2,1.7), to=(0.5,0.4,1.15)),
 dict(cap="Scared? A brake holds it, and a speed governor watches it, even with no power.",
      text="Scared? A brake holds it, and a speed governor watches it, even with no power.",
      img=1, frm=(0.75,0.08,2.4), to=(0.7,0.14,1.8)),
 dict(cap="Researchers measured a 16-floor lift. All the way up and down: 0.14 units of electricity.",
      text="Researchers measured a sixteen floor lift. All the way up and down: zero point one four units of electricity.",
      img=0, frm=(0.58,0.85,1.9), to=(0.6,0.4,1.7),
      card=dict(rows=[("16 floors, up + down", "0.14 kWh")], note="Tukia et al., Aalto University: office lift, 59 m shaft", y=1220)),
 dict(cap="At Dubai's top power rate, that's about 6 fils. Under 2 US cents.",
      text="At Dubai's top power rate, that's about six fils. Under two U S cents.",
      img=0, frm=(0.6,0.45,1.5), to=(0.6,0.42,1.9),
      card=dict(rows=[("0.14 kWh x 44 fils", "~6 fils"), ("In US money", "~1.7 cents")], note="Estimate: DEWA 38 + 6 fuel fils, before VAT", y=1200)),
 dict(cap="A whole year, 421 starts a day? About 2,550 dirhams.",
      text="A whole year, at four hundred twenty one starts a day? About two thousand five hundred fifty dirhams.",
      img=0, frm=(0.5,0.5,1.0), to=(0.56,0.46,1.3),
      card=dict(rows=[("Power per year", "5,795 kWh"), ("x AED 0.44", "~AED 2,550")], note="Electricity only, estimate. Maintenance not included", y=1200)),
 dict(cap="So... lift for 6 fils, or the stairs for free?",
      text="So... the lift for six fils, or the stairs for free?",
      head=["LIFT: 6 FILS", "STAIRS: FREE"], img=0, frm=(0.6,0.4,1.6), to=(0.5,0.45,1.0)),
]
