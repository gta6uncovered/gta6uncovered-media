SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b001_night.png", "assets/b001_tower.png", "assets/b001_heat.png"]
SOURCE = "Sources: Khaleej Times; Concrete Products (Jan 2010); ACI 301-20 / 305.1-14 via concrete.org FAQ. Code-drawn cartoon, not a real photo."
BEATS = [
 dict(cap="Dubai builders throw ICE into concrete. Then pour it at 2 a.m. Guess why.",
      text="Dubai builders throw ice into concrete. Then pour it at two in the morning. Guess why.",
      head=["ICE IN CONCRETE", "AT 2 A.M.?", "GUESS WHY"], img=0, frm=(0.5,0.5,1.0), to=(0.55,0.6,1.12)),
 dict(cap="It gets worse. The Burj Khalifa's summer pours? Ice in the mix. Night only.",
      text="It gets worse. The Burj Khalifa's summer pours? Ice in the mix. Night only.",
      img=1, frm=(0.5,0.3,1.5), to=(0.62,0.7,1.25)),
 dict(cap="Our guy asked for an iced coffee. They sent a mixer truck.",
      text="Our guy asked for an iced coffee. They sent a mixer truck.",
      img=0, frm=(0.25,0.68,1.9), to=(0.55,0.7,1.5)),
 dict(cap="You see... concrete makes its own heat as it hardens.",
      text="You see... concrete makes its own heat as it hardens.",
      img=2, frm=(0.2,0.42,1.6), to=(0.3,0.5,1.3)),
 dict(cap="Add a Dubai summer of 50 degrees, and it sets too fast and cracks.",
      text="Add a Dubai summer of fifty degrees, and it sets too fast, and cracks.",
      img=2, frm=(0.6,0.7,1.3), to=(0.45,0.82,1.5),
      card=dict(rows=[("Dubai summer", "50°C+")], y=1180)),
 dict(cap="The standard rule: fresh concrete no hotter than 35 degrees.",
      text="The standard rule: fresh concrete, no hotter than thirty five degrees.",
      img=2, frm=(0.2,0.28,1.7), to=(0.22,0.3,1.55),
      card=dict(rows=[("Max at the pour", "35°C")], note="ACI 301 / 305.1 default limit; project specs vary", y=1330)),
 dict(cap="So: ice in the mix, and the pour waits for the coolest hour.",
      text="So, ice in the mix, and the pour waits for the coolest hour.",
      img=0, frm=(0.75,0.4,1.8), to=(0.85,0.72,1.6)),
 dict(cap="In a 50-degree city, the coolest thing on site... is the concrete.",
      text="In a fifty degree city, the coolest thing on site... is the concrete.",
      head=["50°C CITY.", "ICE-COLD MIX."], img=0, frm=(0.5,0.62,1.05), to=(0.5,0.6,1.0)),
]
