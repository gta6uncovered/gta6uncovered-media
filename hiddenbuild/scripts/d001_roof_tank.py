SERIES = "HOW IT'S BUILT"
IMAGES = ["assets/d001_tank.jpg"]
SOURCE = "Sources: Enduramaxx 5,000 L tank (ex VAT); MyJobQuote Jul 2026 (installed). Our math: 1 mm x 1 m2 = 1 L. AI visuals."
BEATS = [
 dict(text="What if your roof filled a tank, hidden under your lawn?", head=["WHAT IF YOUR ROOF", "FILLED A TANK?"], frm=(0.5,0.35,1.0), to=(0.5,0.45,1.15)),
 dict(text="Here's the trick. One millimetre of rain on one square metre of roof is exactly one litre.", frm=(0.5,0.3,1.3), to=(0.55,0.25,1.6),
      card=dict(rows=[("1 mm rain x 1 m2 roof", "= 1 L")], y=1150)),
 dict(cap="A 100 m2 roof in a 50 mm storm? 5,000 litres.", text="A hundred square metre roof in a fifty millimetre storm? Five thousand litres.", frm=(0.5,0.4,1.2), to=(0.5,0.55,1.4),
      card=dict(rows=[("Roof", "100 m2"), ("Storm", "50 mm"), ("Water", "5,000 L")], y=1080)),
 dict(text="It runs down the gutter, through a filter, and into a tank buried under the grass.", frm=(0.55,0.55,1.3), to=(0.5,0.78,1.7)),
 dict(cap="A 5,000 litre underground tank costs about £1,400 before tax.", text="A five thousand litre underground tank costs about fourteen hundred pounds before tax.", frm=(0.5,0.78,1.7), to=(0.5,0.8,1.9),
      card=dict(rows=[("5,000 L tank (UK)", "~GBP 1,400")], note="ex VAT, tank only", y=1150)),
 dict(cap="A full installed system: about £2,500 to £6,000, or more.", text="A full installed system: about twenty five hundred to six thousand pounds, or more.", frm=(0.5,0.6,1.3), to=(0.5,0.5,1.0),
      card=dict(rows=[("Tank only", "~GBP 1.4K"), ("Installed system", "GBP 2.5K-6K+")], y=1080)),
 dict(text="Would you dig up your garden for free water? Comment WATER.", head=["FREE WATER", "UNDER YOUR LAWN?"], frm=(0.5,0.5,1.0), to=(0.5,0.4,1.05)),
]
