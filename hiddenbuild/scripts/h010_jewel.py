SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h010_hook.png", "assets/h010_cut.png", "assets/h010_numbers.png", "assets/h010_road.png", "assets/h010_map.png", "assets/h010_wreck.png"]
SOURCE = "Sources: AramcoWorld 'Sailing Through Time: The Jewel of Muscat' (May/Jun 2012: 37,000 holes, 130 km coir rope, 17 months, 138 days); Wikipedia 'Jewel of Muscat' (18 m, no pegs or nails, shark-liver oil, ~5,000 km, 16 Feb - 3 Jul 2010, Belitung wreck 1998). Code-drawn."
# Hooks tested (F11), scored on F4 (impossible: no nails + ocean), rule 4 (number on frame 1), F1 cut-open seam by s6, rule 9 (one picturable number), rule 8 verdict:
# 1 "No nails. No metal pegs. This ship was sewn together with coconut rope, and it sailed 5,000 km from Oman to Singapore."  (KEPT)
# 2 "How did a ship with NO nails cross an ocean?"  (2nd best -> YouTube title)
# 3 "37,000 holes and 130 km of rope. That's how you build a ship with zero nails."  (numbers, used in beat 3)
# 4 "Marco Polo called these ships dangerous. In 2010 one proved him wrong."  5 "Sewn like a shirt... and it crossed an ocean."
# Rule 6 note: no honest bill angle for a museum ship, so the viewer hook is a picturable number (rope ~ the Dubai to Abu Dhabi drive, ~140 km by road).
BEATS = [
 dict(cap="No nails. No pegs. This ship was sewn together with coconut rope, and it sailed 5,000 km from Oman to Singapore.",
      text="No nails. No pegs. This ship was sewn together with coconut rope, and it sailed five thousand kilometres, from Oman to Singapore.",
      head=["0 NAILS.", "SAILED 5,000 KM?"], img=0, frm=(0.5,0.6,1.05), to=(0.5,0.58,1.2)),
 dict(cap="Cut open a seam: holes along each plank edge, coconut rope stitched through, fibre soaked in fish oil between.",
      text="Cut open a seam. Holes along each plank edge, coconut rope stitched through, and fibre soaked in fish oil in between.",
      img=1, frm=(0.5,0.5,1.2), to=(0.5,0.55,1.0)),
 dict(cap="The builders drilled 37,000 holes and used 130 km of rope.",
      text="The builders drilled thirty seven thousand holes, and used a hundred and thirty kilometres of rope.",
      head=["37,000 HOLES", "130 KM OF ROPE"], img=2, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.15)),
 dict(cap="That rope would stretch almost the whole drive from Dubai to Abu Dhabi.",
      text="That rope would stretch almost the whole drive, from Dubai to Abu Dhabi.",
      img=3, frm=(0.5,0.55,1.15), to=(0.5,0.5,1.0)),
 dict(cap="In 2010 it left Muscat and reached Singapore 138 days later, via Sri Lanka.",
      text="In twenty ten it left Muscat, and reached Singapore a hundred and thirty eight days later, via Sri Lanka.",
      img=4, frm=(0.4,0.4,1.2), to=(0.55,0.6,1.1)),
 dict(cap="It copies a 9th-century dhow wrecked off Indonesia. Marco Polo called sewn ships weak.",
      text="It copies a ninth century dhow, wrecked off Indonesia. Marco Polo called sewn ships weak.",
      img=5, frm=(0.5,0.5,1.15), to=(0.5,0.55,1.0)),
 dict(cap="Sewn like a shirt, and it crossed an ocean. Genius, or crazy?",
      text="Sewn like a shirt, and it crossed an ocean. Genius, or crazy?",
      head=["SEWN, NOT NAILED.", "GENIUS OR CRAZY?"], img=0, frm=(0.5,0.58,1.2), to=(0.5,0.6,1.05)),
]
