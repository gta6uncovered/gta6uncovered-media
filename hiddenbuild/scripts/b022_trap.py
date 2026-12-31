SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b022_hook.png", "assets/b022_cut.png", "assets/b022_gas.png", "assets/b022_evap.png", "assets/b022_trip.png", "assets/b022_fix.png"]
SOURCE = "Sources: plumbing study guide, open-exam-prep.com (2-inch seal; ~3.2 mm a week; dry in ~16 weeks); Univ. of Pittsburgh EH&S (hydrogen sulfide; a quart of water weekly or monthly); Roto-Rooter (oil slows evaporation). 2-month figure = estimate. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (28 Dec: NUMBER on an object the viewer owns, frame 1), rule 6 (fake-fail + what it costs/saves YOU by s4),
# F1 cut-open by s6, F5 hidden truth, rule 8 verdict:
# 1 "There's dirty water sitting under your sink. On purpose. Just 5 cm of it keeps the sewer out of your home."  (KEPT: object + number + fake-fail)
# 2 "Why does your flat smell like sewage after a holiday?"  (2nd best: the exact search phrase + pravasi moment -> YouTube title)
# 3 "Never empty this pipe. 5 cm of water is your sewer door."  4 "Your sink pipe is bent for a reason."
# 5 "Back from 2 months home and the bathroom stinks? It's not a leak."
# Seal 2 in = 50.8 mm (~5 cm). 3.2 mm/week x 8 weeks = ~26 mm = about half (estimate). 16 weeks = fully dry (study guide).
BEATS = [
 dict(cap="There's water sitting under your sink. On purpose. Just 5 cm of it keeps the sewer out of your home.",
      text="There's water sitting under your sink. On purpose. Just five centimetres of it keeps the sewer out of your home.",
      head=["5 CM OF WATER", "UNDER YOUR SINK?"], img=0, frm=(0.5,0.6,1.15), to=(0.55,0.62,1.35)),
 dict(cap="Cut it open: the U-bend traps a plug of water. Sewer gas from below can't get past it.",
      text="Cut it open. The U bend traps a plug of water. Sewer gas from below can't get past it.",
      img=1, frm=(0.5,0.55,1.0), to=(0.5,0.62,1.2)),
 dict(cap="That gas is the rotten-egg smell: hydrogen sulfide, straight from the drain.",
      text="That gas is the rotten egg smell. Hydrogen sulfide, straight from the drain.",
      img=2, frm=(0.5,0.5,1.0), to=(0.55,0.5,1.15),
      card=dict(rows=[("Smell", "rotten eggs"), ("Gas", "hydrogen sulfide")], note="Univ. of Pittsburgh EH&S", y=1150)),
 dict(cap="But nobody uses the drain, and the water slowly evaporates. About 3 mm a week.",
      text="But when nobody uses the drain, the water slowly evaporates. About three millimetres a week.",
      img=3, frm=(0.5,0.55,1.0), to=(0.5,0.6,1.1),
      card=dict(rows=[("Seal", "~5 cm"), ("Loss", "~3 mm / week"), ("Fully dry", "~16 weeks")], note="plumbing study guide (open-exam-prep)", y=1200)),
 dict(cap="Two months home on holiday? About half the seal is gone. The guest bathroom you never use, too.",
      text="Two months home on holiday? About half the seal is gone. The guest bathroom you never use, too.",
      head=["2 MONTHS AWAY", "= HALF GONE"], img=4, frm=(0.5,0.6,1.0), to=(0.45,0.62,1.2),
      card=dict(rows=[("8 weeks x 3 mm", "~2.6 cm gone")], note="estimate (8 x 3.2 mm)", y=1150)),
 dict(cap="The fix costs nothing: run every tap a minute, pour a jug of water in each floor drain. A spoon of oil on top slows it.",
      text="The fix costs nothing. Run every tap for a minute, and pour a jug of water into each floor drain. A spoon of oil on top slows it down.",
      img=5, frm=(0.5,0.65,1.2), to=(0.5,0.6,1.0)),
 dict(cap="5 cm of water is your sewer door. Smelly drain: blocked, or just dry?",
      text="Five centimetres of water is your sewer door. Smelly drain. Blocked, or just dry?",
      head=["BLOCKED,", "OR JUST DRY?"], img=0, frm=(0.55,0.62,1.35), to=(0.5,0.6,1.1)),
]
