SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b009_spray.png", "assets/b009_inside.png", "assets/b009_cracked.png", "assets/b009_covered.png"]
SOURCE = "Sources: Penn State CE 584 'Curing Concrete' (air-dried = only 50% of moist-cured strength; min. 7 days above 5 C); NRMCA Concrete in Practice 11 (up to 50% strength lost; cure 3 to 7 days; shrinkage cracking). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), rule 6 (fake-fail + viewer's loss by second 3-4), rule 8 (verdict):
# 1 "Why spray water on concrete that's meant to DRY?"  (KEPT: fake-fail, object + action seen in 1 s)
# 2 "Skip this and your new floor can lose up to half its strength."  (2nd best -> YouTube title)
# 3 "Concrete doesn't dry. It drinks."  4 "What if builders let the slab dry in the sun?"
# 5 "The 7 days nobody sees on your building site."
BEATS = [
 dict(cap="Why spray water on concrete that's meant to DRY?",
      text="Why spray water on concrete that's meant to dry?",
      head=["WHY WET IT", "IF IT MUST DRY?"], img=0, frm=(0.4,0.62,1.3), to=(0.38,0.6,1.5)),
 dict(cap="Skip it, and the slab can lose up to HALF its strength.",
      text="Skip it, and the slab can lose up to half its strength.",
      head=["UP TO HALF THE", "STRENGTH, GONE"], img=2, frm=(0.5,0.62,1.2), to=(0.45,0.68,1.5)),
 dict(cap="Our guy thinks he's wasting water. He's not.",
      text="Our guy thinks he's wasting water. He's not.",
      img=0, frm=(0.25,0.6,1.9), to=(0.3,0.62,1.6)),
 dict(cap="You see, concrete doesn't dry hard. It DRINKS. Water + cement grow crystals that glue the stones.",
      text="You see, concrete doesn't dry hard. It drinks. Water and cement grow crystals that glue the stones together.",
      img=1, frm=(0.5,0.55,1.0), to=(0.45,0.5,1.5)),
 dict(cap="No water, no crystals. In hot sun the water escapes fast... the surface shrinks and cracks.",
      text="No water, no crystals. In hot sun, the water escapes fast. The surface shrinks, and cracks.",
      img=2, frm=(0.4,0.65,1.6), to=(0.55,0.7,1.9)),
 dict(cap="Concrete left to dry in air gains only about half the strength of concrete kept wet.",
      text="Concrete left to dry in air gains only about half the strength of concrete kept wet.",
      img=2, frm=(0.5,0.6,1.0), to=(0.5,0.62,1.2),
      card=dict(rows=[("Kept wet", "100%"), ("Left to dry in air", "~50%")], note="Penn State CE 584 / NRMCA CIP 11", y=1180)),
 dict(cap="So builders keep it wet, or covered, for 3 to 7 days. Longer is better.",
      text="So builders keep it wet, or covered, for three to seven days. Longer is better.",
      img=3, frm=(0.5,0.45,1.3), to=(0.6,0.6,1.5),
      card=dict(rows=[("Keep it wet", "3 to 7 days")], note="NRMCA; 7 days min. above 5 °C (Penn State)", y=1180)),
 dict(cap="That water isn't waste. It's half your floor. Genius, or overkill?",
      text="That water isn't waste. It's half your floor. Genius, or overkill?",
      head=["THE WATER =", "HALF YOUR FLOOR"], img=0, frm=(0.4,0.6,1.5), to=(0.5,0.55,1.0)),
]
