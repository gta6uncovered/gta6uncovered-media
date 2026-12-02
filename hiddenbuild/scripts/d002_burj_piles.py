SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d002_piles.jpg", "assets/d002_piles2.jpg"]
SOURCE = "Sources: burjkhalifa.ae (Structures); Arabian Business 'How Burj was built'; The Constructor case study; Turner & Townsend UAE 2025 (concrete AED 300/m3). Cost = sourced estimate. AI visuals, not a real photo."
BEATS = [
 dict(cap="The world's tallest tower stands on weak, crumbly rock. So what holds it up?",
      text="The world's tallest tower stands on weak, crumbly rock. So what holds it up?",
      head=["828 METRES", "ON SOFT ROCK?"], img=0, frm=(0.5,0.22,1.9), to=(0.5,0.25,2.1)),
 dict(cap="192 concrete piles, each 1.5 metres wide, over 40 metres deep.",
      text="A hundred and ninety two concrete piles, each one and a half metres wide, over forty metres deep.",
      img=1, frm=(0.5,0.7,1.2), to=(0.5,0.75,1.5),
      card=dict(rows=[("Piles", "192"), ("Width", "1.5 m"), ("Depth", "43 m+")], y=1060)),
 dict(cap="The rock is too weak to stand on, so each pile grips it along its whole length.",
      text="The rock is too weak to stand on, so each pile grips it along its whole length.",
      img=1, frm=(0.35,0.68,2.2), to=(0.6,0.72,2.6)),
 dict(cap="On top sits a concrete raft 3.7 metres thick: 12,500 cubic metres, poured in four goes.",
      text="On top sits a concrete raft three point seven metres thick. Twelve thousand five hundred cubic metres, poured in four goes.",
      img=1, frm=(0.5,0.38,1.6), to=(0.55,0.42,1.3),
      card=dict(rows=[("Raft", "3.7 m thick"), ("Raft concrete", "12,500 m3")], y=1100)),
 dict(cap="Salty ground eats steel, so the foundation gets cathodic protection.",
      text="Salty ground eats steel, so the foundation gets cathodic protection.",
      img=1, frm=(0.4,0.82,1.7), to=(0.5,0.78,1.4)),
 dict(cap="All in: about 45,000 cubic metres of concrete, over 110,000 tonnes.",
      text="All in: about forty five thousand cubic metres of concrete, weighing over a hundred and ten thousand tonnes.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.12),
      card=dict(rows=[("Concrete", "45,000 m3"), ("Weight", "110,000+ t")], y=1100)),
 dict(cap="At a basic Dubai rate of AED 300 per cubic metre, that's about AED 13.5 million. Concrete alone.",
      text="At a basic Dubai rate of three hundred dirhams per cubic metre, that's about thirteen and a half million dirhams. Concrete alone.",
      img=1, frm=(0.6,0.6,1.4), to=(0.45,0.55,1.25),
      card=dict(rows=[("45,000 m3 x AED 300", ""), ("Estimate", "~AED 13.5M")], note="estimate, material only; real mix costs more", y=1080)),
 dict(cap="Would you trust 828 metres to this? Comment DEEP.",
      text="Would you trust eight hundred and twenty eight metres to this? Comment DEEP.",
      head=["WOULD YOU", "TRUST IT?"], img=0, frm=(0.5,0.25,2.2), to=(0.5,0.2,1.9)),
]
