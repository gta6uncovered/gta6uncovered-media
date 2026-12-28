SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g008_cut.jpg", "assets/g008_rain.jpg"]
SOURCE = "Sources: Lonely Planet 'Fortress of Shali' (kershef = chunks of salt from the lake outside town, rock, clay plaster; 4-5 storeys, hundreds of people; 3 days of rain in 1926); Al-Monitor 2018 (13th century; kershef = salt, rock and clay; three-day heavy rain 1926); ancient-history-sites.com (~1203, up to 5 storeys); NASA Earth Observatory (Siwa ~10 mm rain a year). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1: object + number), F4 (impossible), F1 (cut-open by 6 s), rule 6 (benefit/money), rule 8 (verdict):
# 1 "This town is built from SALT. It stood 700 years. Then 3 days of rain melted it."  (KEPT: impossible material + picturable number pair + twist)
# 2 "A 5-storey town built from salt blocks. So how did it last 700 years?"  (2nd best -> YouTube title)
# 3 "Your house needs cement. This town dug its walls out of a salt lake."  4 "10 mm of rain a year. Then in 1926 it rained for 3 days."
# 5 "Genius or doomed: a city made of salt?"
# ~700 years = ~1203 to 1926 (ancient-history-sites + Al-Monitor).
BEATS = [
 dict(cap="This town is built from SALT. It stood for 700 years. Then 3 days of rain melted it.",
      text="This town is built from salt. It stood for seven hundred years. Then three days of rain melted it.",
      head=["BUILT FROM SALT.", "MELTED IN 3 DAYS?"], img=0, frm=(0.5,0.55,1.0), to=(0.48,0.6,1.2)),
 dict(cap="Cut it open: Shali, in Egypt's Siwa oasis. Walls of kershef: salt chunks, rock and clay.",
      text="Cut it open. Shali, in Egypt's Siwa oasis. Walls of kershef. Salt chunks, rock, and clay.",
      img=0, frm=(0.47,0.6,1.3), to=(0.47,0.5,1.7)),
 dict(cap="The material bill? The salt came from the lake just outside town. No cement. No kiln.",
      text="The material bill? The salt came from the lake just outside town. No cement. No kiln.",
      img=0, frm=(0.2,0.55,1.6), to=(0.3,0.55,1.25),
      card=dict(rows=[("Salt", "lake outside town"), ("Plaster", "local clay")], note="Lonely Planet", y=230)),
 dict(cap="4 or 5 storeys high, hundreds of people, on one rock, from about 1203.",
      text="Four or five storeys high. Hundreds of people, on one rock, from about twelve oh three.",
      img=0, frm=(0.55,0.3,1.5), to=(0.5,0.4,1.1),
      card=dict(rows=[("Built", "~1203"), ("Height", "4-5 storeys")], note="Lonely Planet / ancient-history-sites", y=1240)),
 dict(cap="So how does salt survive? Siwa gets about 10 millimetres of rain a year. Almost nothing.",
      text="So how does salt survive? Siwa gets about ten millimetres of rain a year. Almost nothing.",
      head=["~10 MM OF RAIN", "A YEAR"], img=0, frm=(0.5,0.45,1.1), to=(0.5,0.5,1.3)),
 dict(cap="Then in 1926, it rained for 3 days. The salt dissolved, and the town slumped.",
      text="Then in nineteen twenty six, it rained for three days. The salt dissolved, and the town slumped.",
      head=["1926:", "3 DAYS OF RAIN"], img=1, frm=(0.5,0.5,1.0), to=(0.55,0.6,1.3)),
 dict(cap="700 years of salt, gone in 3 days. Genius, or doomed from day one?",
      text="Seven hundred years of salt, undone in three days. Genius, or doomed from day one?",
      head=["GENIUS,", "OR DOOMED?"], img=1, frm=(0.5,0.6,1.25), to=(0.5,0.5,1.0)),
]
