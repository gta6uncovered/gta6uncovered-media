SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h006_wheel.jpg", "assets/h006_cut.jpg"]
SOURCE = "Sources: ASME Landmark #241 (built 1361, 21 m wheel; Hama norias measured at 50-200 m3 per hour, this one at the high end); Wikipedia (120 boxes); ingenieur.de (main timber renewed ~every 15 yrs); DEWA tariff. Lift ~18 m = our assumption. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible physics), rule 6 (viewer's bill by second 3-5), F1 (cut-open by ~8 s):
# 1 "This river climbs six floors. No pump. No electricity."  (KEPT: impossible claim in 1 s)
# 2 "This 1361 wheel lifts 200 roof tanks of water an hour. Electricity bill: zero."  (2nd best -> YouTube title)
# 3 "Water can't flow uphill. This river did."  4 "Your building's pump costs money. This one ran free for centuries."
# 5 "A 7-storey wheel, and the river turns it by itself."
# Estimate: 200 m3/h x 1000 x 9.81 x 18 m / 3.6e6 = 9.8 kWh/h; / 65% pump+motor efficiency = 15.1 kWh/h x 24 h = 362 kWh/day
# x AED 0.29 (DEWA lowest residential slab 0.23 + fuel surcharge 0.06, Dec 2026, before VAT) = ~AED 105/day -> "about AED 100 a day".
BEATS = [
 dict(cap="This river climbs six floors. No pump. No electricity.",
      text="This river climbs six floors. No pump. No electricity.",
      head=["RIVER CLIMBS 6", "FLOORS. NO PUMP?"], img=0, frm=(0.5,0.5,1.0), to=(0.48,0.48,1.2)),
 dict(cap="The pump filling YOUR roof tank adds to your bill. This one, in Hama, Syria, used only the river.",
      text="The pump filling your roof tank adds to your bill. This one, in Hama, Syria, used only the river.",
      img=0, frm=(0.6,0.75,1.5), to=(0.55,0.4,1.35)),
 dict(cap="Inside the rim: 120 wooden boxes. The river turns the wheel, and they carry water to the top.",
      text="Inside the rim, a hundred and twenty wooden boxes. The river turns the wheel, and they carry water to the top.",
      img=1, frm=(0.6,0.85,1.6), to=(0.6,0.25,1.4)),
 dict(cap="Then gravity takes it to the mosque, the baths and the gardens.",
      text="Then gravity takes it to the mosque, the baths, and the gardens.",
      img=0, frm=(0.45,0.42,1.6), to=(0.75,0.4,1.4)),
 dict(cap="Measured flow: up to 200,000 litres an hour. That's 200 roof tanks.",
      text="Measured flow? Up to two hundred thousand litres, an hour. That's two hundred roof tanks.",
      img=1, frm=(0.6,0.2,1.6), to=(0.5,0.4,1.0),
      card=dict(rows=[("Every hour, up to", "200,000 L"), ("1,000 L roof tanks", "200")], note="ASME: Hama wheels measured at 50-200 m³ per hour", y=1200)),
 dict(cap="A pump doing that today? About 100 dirhams of electricity a day. The river's bill? Zero.",
      text="A pump doing that today? About a hundred dirhams of electricity, a day. The river's bill? Zero.",
      img=0, frm=(0.5,0.6,1.3), to=(0.5,0.5,1.05),
      card=dict(rows=[("Electric pump", "~AED 100 / day"), ("River", "AED 0")], note="Estimate: 362 kWh x AED 0.29 (18 m lift, 65% efficiency)", y=1200)),
 dict(cap="The catch: it's wood. The main timbers were renewed about every 15 years. Genius, or too much work?",
      text="The catch? It's wood. The main timbers were renewed about every fifteen years. Genius, or too much work?",
      head=["GENIUS, OR TOO", "MUCH WORK?"], img=0, frm=(0.55,0.4,1.5), to=(0.5,0.5,1.0)),
]
