SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g009_hook.png", "assets/g009_cut.png", "assets/g009_wells.png", "assets/g009_time.png"]
SOURCE = "Sources: National Geographic 'Mohenjo Daro' (heyday ~2500-1900 BC; nearly every house a bathing area + drainage; baked brick; ~250 acres; dug up 1921); harappa.com 'Mohenjo-daro street drains' (covered baked-brick drains, wall chutes, ~2 m deep in places, Possehl); Wikipedia 'Sanitation of the Indus Valley Civilisation' (700+ wells). Code-drawn illustration."
# Hooks tested (F11), scored on rule 4 (frame 1: object + number), F4 (impossible), F1 (cut-open by 6 s), rule 6 (benefit), rule 8 (verdict):
# 1 "4,500 years ago, nearly every house in this city had its own bathroom drain. No pumps. No electricity. So how?"  (KEPT: number + everyday object + impossible)
# 2 "This city had drains in every house 4,500 years ago. How?"  (2nd best -> YouTube title)
# 3 "Your flat's drain is a 4,500-year-old idea."  4 "700 wells and a sewer, in 2500 BC."
# 5 "Genius or common sense: a covered sewer 4,500 years ago?"
# 4,500 years = ~2500 BC (NatGeo heyday 2500-1900 BC; Wikipedia 'existed 4,500 years ago').
BEATS = [
 dict(cap="4,500 years ago, nearly every house in this city had its own bathing area and drain. No pumps. No electricity.",
      text="Four thousand five hundred years ago, nearly every house in this city had its own bathing area, and a drain. No pumps. No electricity.",
      head=["4,500 YEARS AGO:", "A DRAIN PER HOUSE"], img=0, frm=(0.5,0.55,1.0), to=(0.5,0.62,1.2)),
 dict(cap="Cut it open: Mohenjo-daro, in today's Pakistan. Under the street runs a covered drain of baked brick.",
      text="Cut it open. Mohenjo daro, in today's Pakistan. Under the street runs a covered drain, made of baked brick.",
      img=0, frm=(0.5,0.68,1.4), to=(0.4,0.7,1.7)),
 dict(cap="Each house sent its wastewater down a chute in the wall, into the street drain. Some were 2 metres deep.",
      text="Each house sent its wastewater down a chute in the wall, into the street drain. Some were two metres deep.",
      img=1, frm=(0.5,0.6,1.0), to=(0.5,0.6,1.06),
      card=dict(rows=[("Drains", "covered brick"), ("Depth", "~2 m in places")], note="harappa.com (Possehl)", y=230)),
 dict(cap="Stone slabs on top kept the smell in and the street clean. Same idea as the pipe under your flat.",
      text="Stone slabs on top kept the smell in, and the street clean. Same idea as the pipe under your flat.",
      img=1, frm=(0.6,0.8,1.45), to=(0.6,0.78,1.2)),
 dict(cap="Clean water came in too: more than 700 wells, in one city.",
      text="Clean water came in too. More than seven hundred wells, in one city.",
      img=2, frm=(0.5,0.6,1.0), to=(0.5,0.55,1.15)),
 dict(cap="Built around 2500 BC, about 250 acres of it. Then lost, and only dug up in 1921.",
      text="Built around twenty five hundred B C. About two hundred and fifty acres of it. Then lost, and only dug up in nineteen twenty one.",
      img=3, frm=(0.5,0.55,1.0), to=(0.5,0.6,1.1),
      card=dict(rows=[("Heyday", "~2500-1900 BC"), ("Size", "~250 acres")], note="National Geographic", y=1180)),
 dict(cap="A drain in every house, 4,500 years ago. Genius, or just common sense?",
      text="A drain in every house, four thousand five hundred years ago. Genius, or just common sense?",
      head=["GENIUS, OR", "COMMON SENSE?"], img=0, frm=(0.5,0.62,1.2), to=(0.5,0.55,1.0)),
]
