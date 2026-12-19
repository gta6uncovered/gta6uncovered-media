SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g005_piles.jpg", "assets/g005_close.jpg"]
SOURCE = "Sources: Canadian Consulting Engineer 'Venice' (Salute church, 1663: 1,106,657 piles of oak, alder and larch, ~4 m long, driving took ~2 yrs 2 months); idealista 'How Venice was built' (2025: oxygen-free mud stops decay fungi/bacteria; minerals = partial petrification; founded 421 AD). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1: object + number), F4 (impossible), F1 (cut-open by 6 s), rule 6 (viewer stake), rule 8 (verdict):
# 1 "A forest of 1.1 million tree trunks is hiding under this church."  (KEPT: picturable number + hidden part, cut-open next beat)
# 2 "Wood rots. So why is Venice still standing on it after 1,600 years?"  (2nd best -> YouTube title)
# 3 "Venice isn't floating. It's standing on trees."  4 "Your fence rots in years. These logs: centuries. How?"
# 5 "Pull the water out of Venice and it could fall."
BEATS = [
 dict(cap="A forest of 1.1 MILLION tree trunks is hiding under this church.",
      text="A forest of one point one million tree trunks is hiding under this church.",
      head=["1.1 MILLION TREES", "UNDER ONE CHURCH"], img=0, frm=(0.5,0.4,1.25), to=(0.5,0.55,1.05)),
 dict(cap="Cut it open: Venice isn't floating. It stands on wooden piles in the mud.",
      text="Cut it open. Venice isn't floating. It stands on wooden piles in the mud.",
      img=0, frm=(0.5,0.72,1.5), to=(0.45,0.78,1.8)),
 dict(cap="Under the Salute church alone: 1,106,657 piles of oak, alder and larch. ~4 m each.",
      text="Under the Salute church alone: one point one million piles of oak, alder and larch. Four metres each.",
      img=0, frm=(0.5,0.75,1.3), to=(0.5,0.7,1.1),
      card=dict(rows=[("Wooden piles", "1,106,657"), ("Length, each", "~4 m")], note="Canadian Consulting Engineer", y=600)),
 dict(cap="But wood ROTS. A wooden fence in your garden can be gone in years. So how?",
      text="But wood rots. A wooden fence in your garden can be gone in years. So how?",
      head=["WOOD ROTS.", "SO HOW?"], img=1, frm=(0.6,0.5,1.0), to=(0.6,0.45,1.2)),
 dict(cap="You see, rot needs OXYGEN. Packed in mud under water, there's almost none. The fungi can't eat the wood.",
      text="You see, rot needs oxygen. Packed in mud, under water, there's almost none. The fungi can't eat the wood.",
      img=1, frm=(0.5,0.75,1.3), to=(0.55,0.7,1.5)),
 dict(cap="And minerals from the lagoon seep into the fibres... partly turning wood toward stone.",
      text="And minerals from the lagoon seep into the fibres, partly turning wood toward stone.",
      img=1, frm=(0.8,0.3,1.8), to=(0.75,0.4,1.5)),
 dict(cap="Venice has stood on wooden piles for over 1,600 years.",
      text="Venice has stood on wooden piles for over sixteen hundred years.",
      img=0, frm=(0.5,0.3,1.4), to=(0.5,0.5,1.0),
      card=dict(rows=[("Venice on wooden piles", "1,600+ yrs")], note="idealista; founded 421 AD", y=600)),
 dict(cap="An upside-down forest, holding up a city. Genius, or crazy?",
      text="An upside down forest, holding up a city. Genius, or crazy?",
      head=["A FOREST UNDER", "A CITY. GENIUS?"], img=0, frm=(0.5,0.65,1.2), to=(0.5,0.5,1.0)),
]
