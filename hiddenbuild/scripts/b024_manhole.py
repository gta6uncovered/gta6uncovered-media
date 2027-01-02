SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b024_hook.png", "assets/b024_cut.png", "assets/b024_square.png", "assets/b024_round.png", "assets/b024_weight.png", "assets/b024_bonus.png"]
SOURCE = "Sources: Wikipedia 'Manhole cover' (round can't fall through; square can on its diagonal; cast iron 45-135 kg; less material than a square; rolls, no aligning). Code-drawn cartoon."
# Hooks tested (F11), scored on F4 (impossible/how), rule 4 (object + claim on frame 1), F1 cut-open by s6, rule 6 (safety + cost), rule 8 verdict:
# 1 "A square lid can fall into its own hole. A round manhole cover never can."  (KEPT: fake-fail + object, frame 1 = SQUARE X / ROUND tick)
# 2 "Why are manhole covers round?"  (2nd best: the search phrase -> YouTube title)
# 3 "This 135 kg lid can never fall on the worker below. Here's the trick."  (weight + safety, used in beat 5)
# 4 "Engineers made manhole covers round for one deadly reason."  5 "Round lid or square lid: which one kills?"
BEATS = [
 dict(cap="A square lid can fall into its own hole. A round manhole cover never can.",
      text="A square lid can fall into its own hole. A round manhole cover, never can.",
      head=["SQUARE? FALLS IN.", "ROUND? NEVER."], img=0, frm=(0.5,0.6,1.1), to=(0.5,0.62,1.25)),
 dict(cap="Cut it open: the iron lid sits on a thin lip, over a deep round shaft.",
      text="Cut it open. The iron lid sits on a thin lip, over a deep, round shaft.",
      img=1, frm=(0.5,0.35,1.25), to=(0.5,0.45,1.0)),
 dict(cap="Tilt a square lid on its edge. The diagonal is about 1.4 times the side, so it slips straight in.",
      text="Tilt a square lid on its edge. The diagonal is about one point four times the side, so it slips straight in.",
      img=2, frm=(0.5,0.45,1.05), to=(0.5,0.5,1.2)),
 dict(cap="A circle is the same width every way you turn it. No angle fits through.",
      text="A circle is the same width every way you turn it. There is no angle that fits through.",
      img=3, frm=(0.5,0.45,1.2), to=(0.5,0.5,1.0)),
 dict(cap="And these lids weigh 45 to 135 kg. One falling down a shaft onto a worker? Deadly.",
      text="And these lids weigh forty five to a hundred and thirty five kilos. One falling down a shaft onto a worker? Deadly.",
      img=4, frm=(0.5,0.5,1.0), to=(0.5,0.55,1.15)),
 dict(cap="Bonus: no lining it up, you can roll it, and it needs less metal than a square one the same width.",
      text="Bonus. No lining it up, you can roll it, and it needs less metal than a square one the same width.",
      img=5, frm=(0.5,0.45,1.15), to=(0.5,0.5,1.0)),
 dict(cap="Round, for a reason. Genius, or just lucky?",
      text="Round, for a reason. Genius, or just lucky?",
      head=["ROUND ON PURPOSE", "GENIUS OR LUCKY?"], img=0, frm=(0.5,0.62,1.25), to=(0.5,0.6,1.05)),
]
