SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h005_crack.jpg", "assets/h005_dome.jpg"]
SOURCE = "Sources: MIT News + Science Advances (Seymour, Masic et al., 2023: lime clasts, crack sealed within 2 weeks, no-lime sample never healed); Wikipedia 'Pantheon, Rome' (dedicated c.128 AD, largest unreinforced concrete dome); BS EN 1990 design life 50 yrs (Designing Buildings Wiki). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible physics), rule 6 (viewer's stake by second 3-4), F1 (cut-open by 6 s):
# 1 "Concrete that heals its own cracks? The Romans did it 2,000 years ago."  (KEPT: impossible claim + object in 1 s)
# 2 "Your building is designed for 50 years. This Roman dome: nearly 1,900."  (2nd best -> YouTube title)
# 3 "Cracks in your wall? The Romans had a fix we forgot."  4 "No steel. No repairs. 1,900 years. How?"
# 5 "Why modern concrete dies young."
BEATS = [
 dict(cap="Concrete that heals its own cracks? The Romans did it 2,000 years ago.",
      text="Concrete that heals its own cracks? The Romans did it two thousand years ago.",
      head=["CONCRETE THAT", "HEALS ITSELF?"], img=0, frm=(0.5,0.5,1.0), to=(0.45,0.45,1.15)),
 dict(cap="A normal building today is designed for 50 years. This Roman dome? Nearly 1,900.",
      text="A normal building today is designed for fifty years. This Roman dome? Nearly nineteen hundred.",
      img=1, frm=(0.6,0.4,1.25), to=(0.55,0.5,1.0),
      card=dict(rows=[("Design life today", "50 yrs"), ("Pantheon, c.128 AD", "~1,900 yrs")], note="EN 1990 / Pantheon, Rome", y=1180)),
 dict(cap="Cut it open: tiny white lumps of lime. For years, people thought they were mistakes.",
      text="Cut it open. Tiny white lumps of lime. For years, people thought they were mistakes.",
      img=0, frm=(0.45,0.4,1.6), to=(0.45,0.5,1.9)),
 dict(cap="MIT found the Romans mixed in quicklime HOT. The lumps were left on purpose.",
      text="M I T found the Romans mixed in quicklime, hot. The lumps were left on purpose.",
      img=0, frm=(0.4,0.35,1.8), to=(0.5,0.45,1.5)),
 dict(cap="When a crack lets water in, the lime dissolves... and grows new crystals that seal it.",
      text="When a crack lets water in, the lime dissolves, and grows new crystals that seal it.",
      img=0, frm=(0.6,0.55,1.4), to=(0.62,0.58,1.9)),
 dict(cap="They cracked a sample and ran water through it. Within two weeks: sealed. Without the lime? Never.",
      text="They cracked a sample, and ran water through it. Within two weeks, sealed. Without the lime? Never.",
      img=0, frm=(0.5,0.5,1.2), to=(0.5,0.5,1.0),
      card=dict(rows=[("With lime lumps", "sealed, 2 wks"), ("Without lime", "never healed")], note="MIT / Science Advances, 2023", y=1180)),
 dict(cap="And the Pantheon's dome has no steel inside. Nothing to rust.",
      text="And the Pantheon's dome has no steel inside. Nothing to rust.",
      head=["NO STEEL.", "NOTHING TO RUST."], img=1, frm=(0.3,0.5,1.5), to=(0.7,0.3,1.4)),
 dict(cap="50 years versus 1,900. Genius, or just luck?",
      text="Fifty years, versus nineteen hundred. Genius, or just luck?",
      head=["50 YRS vs 1,900", "GENIUS OR LUCK?"], img=1, frm=(0.6,0.35,1.3), to=(0.5,0.5,1.0)),
]
