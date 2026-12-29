SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d009_pump.jpg", "assets/d009_tanks.jpg"]
SOURCE = "Sources: Khaleej Times, 30 Nov 2026 (UAE fuel prices); Consumer Reports test via The Star, 9 Jul 2026. Costs = estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (28 Dec: number on a recognisable object, frame 1), F5 (you were told wrong), rule 6 (YOUR money by s3), F1 cut-open by s6, rule 8 verdict:
# 1 "Fill up at 6 AM and get more petrol for your 164 dirhams? Look under the pump."  (KEPT: own money + number + hidden part in line 1)
# 2 "Is petrol cheaper in the morning? The tank under the pump says no."  (2nd best, search phrase -> YouTube title)
# 3 "The petrol under your car never feels the Dubai heat."  4 "Morning fill-up: genius or myth?"
# 5 "Your fuel sleeps 17 degrees cool, even in August."
# Estimates (ours): full 50 L tank Super 98 Dec 2026 = 50 x AED 3.28 = AED 164; Nov = 50 x 4.16 = AED 208 -> AED 44 less.
# Morning trick: even if the fuel warmed by the full ~7 C air swing, ~0.9% x AED 164 = ~AED 1.4; underground it barely changes, so close to zero.
BEATS = [
 dict(cap="Fill up at 6 AM and get more petrol for your AED 164? Look under the pump.",
      text="Fill up at six A M and get more petrol for your one sixty four dirhams? Look under the pump.",
      head=["AED 164 TANK:", "MORE AT 6 AM?"], img=0, frm=(0.6,0.62,1.5), to=(0.55,0.58,1.15)),
 dict(cap="Cut it open: your petrol sleeps in big steel tanks, buried deep underground.",
      text="Cut it open. Your petrol sleeps in big steel tanks, buried deep underground.",
      img=1, frm=(0.5,0.25,1.3), to=(0.5,0.7,1.15)),
 dict(cap="Up top, the air swings between morning and afternoon. Down there, tests found the fuel stays near 17°C.",
      text="Up top, the air swings between morning and afternoon. Down there, tests found the fuel stays near seventeen degrees.",
      img=1, frm=(0.62,0.72,1.6), to=(0.6,0.72,1.25),
      card=dict(rows=[("Fuel underground", "~17°C all day")], note="Consumer Reports test, via The Star QuickCheck 2026", y=1050)),
 dict(cap="Petrol grows only about 1% per 8 degrees. So the 6 AM trick saves you... about nothing.",
      text="Petrol grows only about one percent for every eight degrees. So the six A M trick saves you, about nothing.",
      img=0, frm=(0.5,0.45,1.0), to=(0.6,0.6,1.3),
      card=dict(rows=[("6 AM saving", "under AED 1.5")], note="Estimate: max ~0.9% x AED 164; really closer to zero", y=1050)),
 dict(cap="What really moves your bill is the DATE. UAE fuel prices change on the 1st of every month.",
      text="What really moves your bill is the date. U A E fuel prices change on the first of every month.",
      img=0, frm=(0.4,0.3,1.3), to=(0.5,0.35,1.05)),
 dict(cap="On 1 December, Super 98 fell from AED 4.16 to 3.28. A 50 L tank: AED 208 became AED 164.",
      text="On the first of December, Super ninety eight fell from four sixteen to three twenty eight. A fifty litre tank: two oh eight became one sixty four.",
      img=1, frm=(0.5,0.45,1.0), to=(0.5,0.4,1.2),
      card=dict(rows=[("Nov, 50 L", "AED 208"), ("Dec, 50 L", "AED 164")], note="Estimate: 50 L x official price (Khaleej Times)", y=1050)),
 dict(cap="6 AM: under 1 dirham. The right date: 44. Morning fill-up: genius, or myth?",
      text="Six A M, under one dirham. The right date, forty four. Morning fill up: genius, or myth?",
      head=["6 AM: ~AED 0", "DATE: AED 44"], img=0, frm=(0.55,0.58,1.15), to=(0.6,0.62,1.45)),
]
