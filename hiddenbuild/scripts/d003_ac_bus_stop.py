SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d003_shelter.jpg", "assets/d003_cutaway.jpg"]
SOURCE = "Sources: Khaleej Times 30 May 2025 (893 AC shelters); RTA 3 Dec 2018 (8 seats, 13-16 people); Arabian Business (22 C inside); Gulf News 2008 (AED 750M, ~1,000 shelters, ad-funded). Cost = our estimate. AI visuals, not a real photo."
BEATS = [
 dict(cap="Dubai air-conditions its bus stops. Guess what one costs.",
      text="Dubai air conditions its bus stops. Guess what one costs.",
      head=["A BUS STOP", "WITH AC?"], img=0, frm=(0.5,0.55,1.15), to=(0.55,0.45,1.35)),
 dict(cap="893 of them. Inside: about 22 degrees.",
      text="Eight hundred ninety three of them. Inside, about twenty two degrees.",
      img=0, frm=(0.6,0.62,1.6), to=(0.5,0.68,1.3),
      card=dict(rows=[("AC bus stops", "893"), ("Inside", "~22 C")], y=1100)),
 dict(cap="Cut one open: an AC unit hidden in the roof.",
      text="Cut one open. An AC unit, hidden in the roof.",
      img=1, frm=(0.5,0.3,1.7), to=(0.55,0.25,2.0)),
 dict(cap="8 seats, up to 16 people.",
      text="Eight seats, up to sixteen people.",
      img=1, frm=(0.55,0.72,1.8), to=(0.6,0.75,1.5),
      card=dict(rows=[("Seats", "8"), ("People", "13-16")], y=1150)),
 dict(cap="An ad company builds and runs them: over AED 750 million for about 1,000.",
      text="An ad company builds and runs them. Over seven fifty million dirhams, for about a thousand.",
      img=0, frm=(0.4,0.6,1.3), to=(0.5,0.6,1.6),
      card=dict(rows=[("Commitment", "AED 750M+"), ("Shelters", "~1,000")], y=1100)),
 dict(cap="About AED 750,000 each, with ten years of running.",
      text="About seven hundred fifty thousand each, with ten years of running.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.45,1.15),
      card=dict(rows=[("750M / 1,000", "~AED 750K"), ("/ 3,650 days", "~AED 205/day")], note="our estimate, build + 10 yrs running", y=1080)),
 dict(cap="Your bus fare pays none of it. The ads do. AED 205 a day.",
      text="Your bus fare pays none of it. The ads do. Two hundred five dirhams a day.",
      head=["ADS PAY:", "AED 205 A DAY"], img=0, frm=(0.55,0.45,1.4), to=(0.5,0.5,1.1)),
]
