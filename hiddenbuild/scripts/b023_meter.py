SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b023_hook.png", "assets/b023_cut.png", "assets/b023_test.png", "assets/b023_drip.png", "assets/b023_toilet.png"]
SOURCE = "Sources: US EPA WaterSense, Fix a Leak Week (3,000 gal/yr per drip a second; 2-hour meter test; dye test 10 min); DEWA slab tariff (AED 7.70 + 1.10 fuel per m3). Cost = estimate. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (NUMBER on an object the viewer owns, frame 1), rule 6 (what it costs YOU by s4), F1 cut-open by s6, F5 hidden truth, rule 8 verdict:
# 1 "One drip a second wastes over 3,000 gallons a year. Your water meter can catch it in 2 hours."  (KEPT: number + object + viewer benefit)
# 2 "How to check for a hidden water leak in 2 hours (free)"  (2nd best: search phrase -> YouTube title)
# 3 "Your water meter has a secret spy."  4 "Taps off... so why is your meter still spinning?"  (fake-fail, used as closer)
# 5 "The little red star on your water meter is watching your bill."
# Estimate (ours): 3,000 US gal = 11.4 m3 x (AED 7.70 + 1.10) = ~AED 100 a year, before sewer fee and VAT.
BEATS = [
 dict(cap="One drip a second wastes over 3,000 gallons a year. Your water meter can catch it in 2 hours.",
      text="One drip a second wastes over three thousand gallons a year. Your water meter can catch it in two hours.",
      head=["1 DRIP A SECOND", "= 3,000 GALLONS?"], img=0, frm=(0.5,0.55,1.15), to=(0.5,0.58,1.35)),
 dict(cap="Cut it open: next to the numbers sits a tiny red star. The leak dial. It spins on even a trickle.",
      text="Cut it open. Next to the numbers sits a tiny red star. The leak dial. It spins on even a trickle.",
      img=1, frm=(0.5,0.52,1.0), to=(0.5,0.6,1.25)),
 dict(cap="The test: close every tap, note the reading, and use no water for 2 hours.",
      text="The test. Close every tap, note the reading, and use no water for two hours.",
      img=2, frm=(0.5,0.45,1.15), to=(0.5,0.55,1.0),
      ),
 dict(cap="If the number moved at all, water is escaping somewhere you can't see.",
      text="If the number moved at all, water is escaping somewhere you can't see.",
      img=1, frm=(0.5,0.45,1.3), to=(0.5,0.5,1.05)),
 dict(cap="One dripping tap, over 3,000 gallons a year. On a Dubai water bill, that's about AED 100 gone.",
      text="One dripping tap, over three thousand gallons a year. On a Dubai water bill, that's about a hundred dirhams, gone.",
      head=["1 DRIPPING TAP", "~AED 100 A YEAR"], img=3, frm=(0.5,0.5,1.0), to=(0.5,0.55,1.15),
      card=dict(rows=[("3,000 gal", "~11.4 m3"), ("x AED 8.80/m3", "~AED 100")], note="estimate, before sewer fee + VAT", y=1250)),
 dict(cap="Top suspect: the toilet. A few drops of food colour in the tank. Colour in the bowl after 10 minutes? Leak.",
      text="Top suspect, the toilet. A few drops of food colour in the tank. Colour in the bowl after ten minutes? Leak.",
      img=4, frm=(0.5,0.55,1.15), to=(0.5,0.5,1.0)),
 dict(cap="Every tap is off. Is your meter still moving?",
      text="Every tap is off. Is your meter still moving?",
      head=["TAPS OFF.", "STILL SPINNING?"], img=0, frm=(0.5,0.58,1.35), to=(0.5,0.55,1.1)),
]
