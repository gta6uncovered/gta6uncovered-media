SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d008_gate.jpg", "assets/d008_tag.jpg"]
SOURCE = "Sources: The National, 30 Jan 2025 (Salik AED 6 peak 6-10 am + 4-8 pm, AED 4 other times, free 1-6 am, Sundays AED 4; 10 gates; no-tag fines AED 100/200/400); Emirates 24|7 Salik guide 2026 (RFID sticker tag, no booths or barriers; 5% VAT from 1 Jun 2026). Costs = estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible), rule 6 (viewer's own money by s3), F1 cut-open by s6, rule 8 verdict:
# 1 "No barrier. No booth. You don't even slow down. So how does this road charge you 6 dirhams?"  (KEPT: impossible + own money in 1 line)
# 2 "A sticker with no battery takes AED 6 from you at 100 km/h. How?"  (2nd best -> YouTube title)
# 3 "How Salik works: what's inside the sticker on your windscreen."  (search phrase -> description line 1)
# 4 "Same road, same trip: AED 6 or zero. It depends on your clock."  5 "This sticker costs Dubai drivers hundreds a month. Genius or sneaky?"
# Estimate: one gate, to work and back = 2 crossings/day x 22 workdays = 44 crossings/month: rush hour 44 x AED 6 = AED 264; off-peak 44 x AED 4 = AED 176 (before 5% VAT).
BEATS = [
 dict(cap="No barrier. No booth. You don't even slow down. So how does this road charge you 6 dirhams?",
      text="No barrier. No booth. You don't even slow down. So how does this road charge you six dirhams?",
      head=["NO BARRIER.", "STILL AED 6?"], img=0, frm=(0.5,0.35,1.25), to=(0.5,0.45,1.0)),
 dict(cap="Cut open the sticker on your windscreen: a tiny chip, a coil of antenna... and no battery.",
      text="Cut open the sticker on your windscreen. A tiny chip, a coil of antenna, and no battery.",
      img=1, frm=(0.62,0.7,1.6), to=(0.62,0.72,2.1)),
 dict(cap="The gantry fires a radio wave. The coil catches it, and that wave alone wakes the chip up.",
      text="The gantry fires a radio wave. The coil catches it, and that wave alone wakes the chip up.",
      img=1, frm=(0.6,0.35,1.5), to=(0.6,0.6,1.3)),
 dict(cap="The chip answers with its ID, and the toll leaves your account. At full speed.",
      text="The chip answers with its I D, and the toll leaves your account. At full speed.",
      img=0, frm=(0.4,0.25,1.8), to=(0.5,0.3,1.4)),
 dict(cap="Rush hour, 6-10 am and 4-8 pm: AED 6. Other times: AED 4. From 1 to 6 am: free.",
      text="Rush hour, six to ten in the morning and four to eight at night, six dirhams. Other times, four. From one to six A M, free.",
      img=0, frm=(0.5,0.6,1.3), to=(0.5,0.55,1.05),
      card=dict(rows=[("Rush hour", "AED 6"), ("1-6 am", "FREE")], note="Salik rates since 31 Jan 2025 (The National)", y=1050)),
 dict(cap="One gate to work and back at rush hour: about AED 264 a month. Off-peak: about AED 176.",
      text="One gate, to work and back, at rush hour? About two hundred and sixty four dirhams a month. Off peak, about one seventy six.",
      img=1, frm=(0.5,0.4,1.0), to=(0.5,0.45,1.2),
      card=dict(rows=[("Rush hour", "~AED 264/mo"), ("Off-peak", "~AED 176/mo")], note="Estimate: 44 crossings x AED 6 or 4, before 5% VAT", y=1050)),
 dict(cap="A sticker with no battery, collecting dirhams at full speed. Genius, or just sneaky?",
      text="A sticker with no battery, collecting dirhams at full speed. Genius, or just sneaky?",
      head=["GENIUS, OR", "JUST SNEAKY?"], img=0, frm=(0.5,0.45,1.0), to=(0.5,0.35,1.25)),
]
