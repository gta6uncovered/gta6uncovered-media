SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g004_town.jpg", "assets/g004_cutaway.jpg"]
SOURCE = "Sources: NASA Earth Observatory (52 C, 23 C, ~2,000 people); Smithsonian; The Week ($10,000 opal); Domain, Mar 2025 (A$99,500). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), 6 (impossible + benefit early), F1 (cut-open by 3 s), F4:
# 1 "Up to 52 C outside. 23 C inside. So where's the AC?"  (KEPT: impossible numbers + everybody's AC bill, cut-open at ~2 s)
# 2 "She dug her own home and found $10,000 in the rock."  (2nd best -> YouTube title)
# 3 "Half of this town is missing. Look under the ground."  4 "A town with bedrooms but almost no houses."
# 5 "This desert town hid from the sun for 100 years."
BEATS = [
 dict(cap="Up to 52 degrees outside.",
      text="Up to fifty two degrees outside.",
      head=["52 C OUTSIDE.", "23 C INSIDE.", "WHERE'S THE AC?"], img=0, frm=(0.55,0.5,1.0), to=(0.55,0.48,1.12)),
 dict(cap="23 inside, almost constant. So where's the AC?",
      text="Twenty three inside, almost constant. So where's the A C?",
      head=["52 C OUTSIDE.", "23 C INSIDE.", "WHERE'S THE AC?"], img=1, frm=(0.5,0.6,1.0), to=(0.5,0.72,1.35)),
 dict(cap="The rock does that job. These homes are dug into the ground.",
      text="The rock does that job. These homes are dug into the ground.",
      img=1, frm=(0.28,0.76,1.9), to=(0.72,0.76,1.9)),
 dict(cap="This is Coober Pedy, Australia. About 2,000 people. Around half live underground.",
      text="This is Coober Pedy, Australia. About two thousand people. Around half live underground.",
      img=0, frm=(0.7,0.46,2.0), to=(0.3,0.47,1.7),
      card=dict(rows=[("Population", "~2,000"), ("Live underground", "about half")], note="NASA Earth Observatory", y=1180)),
 dict(cap="Miners came for opal, about 100 years ago. They had the tools to dig, so they dug homes too.",
      text="Miners came for opal, about a hundred years ago. They had the tools to dig, so they dug homes too.",
      img=0, frm=(0.25,0.68,1.8), to=(0.4,0.6,1.4)),
 dict(cap="Thick rock heats up very slowly. And these pipes bring fresh air down.",
      text="Thick rock heats up very slowly. And these pipes bring fresh air down.",
      img=1, frm=(0.4,0.46,2.2), to=(0.44,0.72,2.0)),
 dict(cap="The median house price here? Under A$100,000.",
      text="The median house price here? Under a hundred thousand Australian dollars.",
      img=0, frm=(0.8,0.43,2.2), to=(0.7,0.45,1.7),
      card=dict(rows=[("Median house", "A$99,500")], note="Domain, March quarter 2025 (all houses)", y=1180)),
 dict(cap="And one woman digging her own home found 10,000 dollars of opal. Would you live down here?",
      text="And one woman, digging her own home, found ten thousand dollars of opal. Would you live down here?",
      head=["DUG A HOME.", "FOUND $10,000."], img=1, frm=(0.7,0.76,1.7), to=(0.5,0.6,1.0)),
]
