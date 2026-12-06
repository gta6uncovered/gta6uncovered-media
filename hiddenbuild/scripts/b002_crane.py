SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b002_storm.png", "assets/b002_locked.png", "assets/b002_free.png"]
SOURCE = "Sources: HSE (UK) tower crane slew brake alert; WorkSafe QLD 2026 tower crane wind alert (AS 1418.4); ANSI Blog / ISO 4302. Code-drawn cartoon, not a real photo."
BEATS = [
 dict(cap="Storm coming? Crane operators UNLOCK the crane... and go home. Guess why.",
      text="Storm coming? Crane operators unlock the crane, and go home. Guess why.",
      head=["STORM COMING?", "THEY UNLOCK", "THE CRANE. WHY?"], img=0, frm=(0.5,0.5,1.0), to=(0.52,0.56,1.1)),
 dict(cap="It gets worse. The whole arm spins free in the wind. All night. Nobody in the cab.",
      text="It gets worse. The whole arm spins free in the wind. All night. Nobody in the cab.",
      img=2, frm=(0.5,0.32,1.6), to=(0.5,0.4,1.35)),
 dict(cap="Our guy calls it the most expensive weathervane in Dubai.",
      text="Our guy calls it the most expensive weathervane in Dubai.",
      img=2, frm=(0.5,0.18,2.2), to=(0.4,0.6,1.5)),
 dict(cap="You see... a LOCKED crane takes the wind on its whole long side.",
      text="You see... a locked crane takes the wind on its whole long side.",
      img=1, frm=(0.45,0.35,1.5), to=(0.62,0.5,1.25)),
 dict(cap="That push goes straight down the mast, into the foundation. Enough of it, and it folds.",
      text="That push goes straight down the mast, into the foundation. Enough of it, and it folds.",
      img=1, frm=(0.4,0.55,1.3), to=(0.5,0.7,1.5)),
 dict(cap="Brake OFF, it swings round like a flag. Back to the wind. Smallest push.",
      text="Brake off, it swings round like a flag. Back to the wind. Smallest push.",
      img=2, frm=(0.75,0.5,1.8), to=(0.6,0.45,1.3)),
 dict(cap="Most cranes stop work near 72 km/h of wind. Then: brake off, everyone down.",
      text="Most cranes stop work near seventy two kilometres an hour of wind. Then: brake off, everyone down.",
      img=0, frm=(0.6,0.4,1.4), to=(0.5,0.45,1.15),
      card=dict(rows=[("Work stops near", "72 km/h")], note="typical limit 20 m/s (AS 1418.4, ISO 4302)", y=1180)),
 dict(cap="To keep a crane standing in a storm... you let it go.",
      text="To keep a crane standing in a storm... you let it go.",
      head=["TO SAVE THE CRANE,", "LET IT GO."], img=2, frm=(0.5,0.5,1.05), to=(0.5,0.5,1.0)),
]
