SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g002_fort_wide.jpg", "assets/g002_fort_top.jpg", "assets/g002_wall.jpg"]
SOURCE = "Sources: The National + Khaleej Times (26 Nov 2026 reopening); Google Arts & Culture / Al Shindagha Museum (coral, Jus Bahar mortar); Monte Cristo Magazine (coral ban 1971). AI visuals, not a real photo."
BEATS = [
 dict(cap="Dubai's oldest building is made from the sea. Guess how.",
      text="Dubai's oldest building is made from the sea. Guess how.",
      head=["DUBAI'S OLDEST", "FROM THE SEA?"], img=0, frm=(0.25,0.5,1.0), to=(0.72,0.5,1.0)),
 dict(cap="Al Fahidi Fort. Built around 1787 to guard Dubai Creek.",
      text="Al Fahidi Fort. Built around seventeen eighty seven, to guard Dubai Creek.",
      img=1, frm=(0.3,0.25,1.75), to=(0.7,0.3,1.9),
      card=dict(rows=[("Al Fahidi Fort", "c. 1787")], y=1150)),
 dict(cap="No quarry. So builders used coral and beach stone from pearl beds and beaches.",
      text="No quarry. So builders used coral and beach stone from pearl beds and beaches.",
      img=2, frm=(0.6,0.84,1.8), to=(0.55,0.62,1.5)),
 dict(cap="Dried, then set in lime and seashell paste: Mortar of the Beach.",
      text="Dried, then set in lime and seashell paste. Mortar of the beach.",
      img=2, frm=(0.5,0.58,1.3), to=(0.6,0.5,1.6)),
 dict(cap="Coral is full of tiny air pockets. Light, and a natural insulator.",
      text="Coral is full of tiny air pockets. Light, and a natural insulator.",
      img=2, frm=(0.75,0.55,2.0), to=(0.7,0.62,2.6)),
 dict(cap="The tower walls? About two metres thick.",
      text="The tower walls? About two metres thick.",
      img=1, frm=(0.78,0.45,1.7), to=(0.8,0.35,2.0),
      card=dict(rows=[("Tower walls", "~2 m thick")], y=1150)),
 dict(cap="Rulers' home, prison, museum. It just reopened after six years.",
      text="Rulers' home. Prison. Museum. It just reopened, after six years.",
      img=0, frm=(0.7,0.5,2.7), to=(0.45,0.5,2.9)),
 dict(cap="The twist? Taking coral was banned in 1971. So Dubai can never build its oldest building again.",
      text="The twist? Taking coral was banned in nineteen seventy one. So Dubai can never build its oldest building again.",
      head=["CORAL BANNED.", "NEVER AGAIN."], img=2, frm=(0.6,0.8,1.5), to=(0.55,0.7,1.2),
      card=dict(rows=[("Coral harvesting", "banned 1971")], y=1150)),
]
