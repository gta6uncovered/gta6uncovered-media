SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g006_house.jpg", "assets/g006_cut.jpg"]
SOURCE = "Sources: History.com 'Derinkuyu' (found 1963 behind a basement wall; ~280 ft, at least 18 levels; up to 20,000 people; 50+ air shafts); EarthDate 'Lost Underground City' (soft volcanic tuff; rolling stone doors up to half a ton; cool lower levels stored food); Big Think (some shafts doubled as wells). AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1: object + number), F4 (impossible), F1 (cut-open by 6 s), rule 6 (viewer stake: YOUR house), rule 8 (verdict):
# 1 "A man knocked down a wall in his house. Behind it: a city for 20,000 people."  (KEPT: everyday object + picturable number + hidden part)
# 2 "18 floors underground, no electricity. How did 20,000 people breathe?"  (2nd best -> YouTube title)
# 3 "Your basement is one floor deep. This one goes eighteen."  4 "Doors made of half-ton stones that only roll from the inside."
# 5 "Genius or terrifying: 20,000 people living under the ground."
BEATS = [
 dict(cap="A man knocked down a wall in his house. Behind it: a city for 20,000 people.",
      text="A man knocked down a wall in his house. Behind it, a city for twenty thousand people.",
      head=["BEHIND HIS WALL:", "A CITY FOR 20,000"], img=0, frm=(0.5,0.3,1.3), to=(0.5,0.45,1.05)),
 dict(cap="Turkey, 1963. Behind the wall: a tunnel. Then rooms. Then MORE rooms.",
      text="Turkey, nineteen sixty three. Behind the wall, a tunnel. Then rooms. Then more rooms.",
      img=0, frm=(0.3,0.5,1.6), to=(0.5,0.65,1.3)),
 dict(cap="Cut it open: at least 18 levels, about 280 feet down. Room for 20,000 people AND their animals.",
      text="Cut it open. At least eighteen levels, about two hundred and eighty feet down. Room for twenty thousand people, and their animals.",
      img=1, frm=(0.5,0.3,1.0), to=(0.5,0.6,1.15),
      card=dict(rows=[("Levels", "18+"), ("People", "up to 20,000")], note="History.com", y=230)),
 dict(cap="But 18 floors under the ground, with NO electricity... how do you breathe?",
      text="But eighteen floors under the ground, with no electricity. How do you breathe?",
      head=["NO ELECTRICITY.", "HOW TO BREATHE?"], img=1, frm=(0.53,0.2,1.6), to=(0.53,0.5,1.4)),
 dict(cap="You see, they carved 50+ air shafts to the surface. Some reached water, and became wells.",
      text="You see, they carved more than fifty air shafts to the surface. Some reached water, and became wells.",
      img=1, frm=(0.55,0.1,1.7), to=(0.55,0.7,1.5),
      card=dict(rows=[("Air shafts", "50+")], note="History.com; Big Think", y=1240)),
 dict(cap="Dug by hand in soft volcanic rock. Deep down it stays cool: a fridge with no power bill.",
      text="Dug by hand, in soft volcanic rock. Deep down it stays cool. A fridge, with no power bill.",
      img=1, frm=(0.25,0.45,1.6), to=(0.75,0.5,1.6)),
 dict(cap="Enemies coming? Roll a stone door, up to HALF A TON, across the tunnel. From the inside.",
      text="Enemies coming? Roll a stone door, up to half a ton, across the tunnel. From the inside.",
      img=1, frm=(0.6,0.85,1.3), to=(0.68,0.88,1.8),
      card=dict(rows=[("Rolling stone door", "up to ~500 kg")], note="EarthDate", y=230)),
 dict(cap="A city for 20,000, hiding under one house. Genius, or terrifying?",
      text="A city for twenty thousand, hiding under one house. Genius, or terrifying?",
      head=["A CITY UNDER", "A HOUSE. GENIUS?"], img=0, frm=(0.5,0.6,1.2), to=(0.5,0.4,1.0)),
]
