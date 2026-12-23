SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b014_toilet.png", "assets/b014_litres.png", "assets/b014_cut.png", "assets/b014_smart.png", "assets/b014_leak.png", "assets/b014_test.png"]
SOURCE = "Sources: Wikipedia 'Dual flush toilet' (1994 design 6 L full / 3 L half); Thames Water via CBC (5-8% of UK toilets leak, most dual-flush; worn rubber seal; check for a ripple at the back of the bowl); Northumbrian Water (a leaking toilet can waste up to 400 L a day). ~50 L/day = our estimate. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks wrong), rule 6 (viewer's own home + benefit by s3-4), rule 8 verdict:
# 1 "Your toilet has TWO buttons. Most people press the wrong one."  (KEPT: everyday object in the viewer's own home + 'you do it wrong')
# 2 "The small button on your toilet saves 3 litres. Every time."  (2nd best -> YouTube title)
# 3 "What if your toilet was flushing all day... and you never heard it?"  4 "One rubber plug, two buttons. Genius?"
# 5 "Your toilet can waste 400 litres a day. Silently."
# Estimate: family of 4, ~4 'small' flushes each a day = 16 x 3 L saved = ~48 L/day (our estimate, not a measured figure).
BEATS = [
 dict(cap="Your toilet has TWO buttons. Most people press the wrong one.",
      text="Your toilet has two buttons. Most people press the wrong one.",
      head=["TWO BUTTONS.", "WHICH ONE?"], img=0, frm=(0.42,0.42,1.0), to=(0.42,0.4,1.35)),
 dict(cap="Big button: 6 litres. Small button: just 3.",
      text="Big button. Six litres. Small button. Just three.",
      img=1, frm=(0.5,0.55,1.0), to=(0.5,0.62,1.2),
      card=dict(rows=[("Big button", "6 L"), ("Small button", "3 L")], note="Standard dual-flush design (1994, Wikipedia)", y=230)),
 dict(cap="Cut it open: both buttons lift the SAME rubber plug. The small one drops it back at half the tank.",
      text="Cut it open. Both buttons lift the same rubber plug. The small one lets it drop back at half the tank.",
      img=2, frm=(0.5,0.45,1.0), to=(0.45,0.6,1.35)),
 dict(cap="Small button for most flushes? A family of four saves around 50 litres a day.",
      text="Small button for most flushes? A family of four saves around fifty litres a day.",
      img=3, frm=(0.5,0.6,1.0), to=(0.6,0.62,1.25),
      card=dict(rows=[("Family of 4, per day", "~50 L")], note="Our estimate: 16 small flushes x 3 L saved", y=230)),
 dict(cap="But here's the trap: that rubber plug wears out. Then water trickles in... all day.",
      text="But here's the trap. That rubber plug wears out. Then water trickles in, all day.",
      img=4, frm=(0.4,0.55,1.0), to=(0.45,0.68,1.4)),
 dict(cap="A leaking toilet can waste up to 400 litres a day. A big UK water company says most leakers are dual-flush.",
      text="A leaking toilet can waste up to four hundred litres a day. And a big U K water company says most leakers are dual flush.",
      img=4, frm=(0.5,0.45,1.3), to=(0.5,0.5,1.0),
      card=dict(rows=[("Leaking toilet", "up to 400 L/day")], note="Northumbrian Water; Thames Water via CBC", y=1300)),
 dict(cap="Test yours: after it fills, look at the back of the bowl. A ripple that never stops? That's the leak.",
      text="Test yours. After it fills, look at the back of the bowl. A ripple that never stops? That's the leak.",
      img=5, frm=(0.5,0.4,1.0), to=(0.5,0.35,1.4)),
 dict(cap="Two buttons that save water... or one plug that leaks it. Genius or a waste?",
      text="Two buttons that save water, or one plug that leaks it. Genius, or a waste?",
      head=["GENIUS,", "OR A WASTE?"], img=0, frm=(0.42,0.4,1.35), to=(0.42,0.42,1.0)),
]
