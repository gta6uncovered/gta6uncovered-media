SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b004_flood.png", "assets/b004_cut.png", "assets/b004_pool.png"]
SOURCE = "Sources: ASTM D5957 flood-testing guide (24 h minimum, max 100 mm water). 5 t = our calc (0.05 m x 100 m2). Code-drawn cartoon."
# Hooks tested (F11): 1 "They flood your new roof. On purpose?" (KEPT: fake-fail + question, object + twist in 3 words)
# 2 "Builders turn your roof into a swimming pool. Why?"  3 "5 tonnes of water on your new roof, on purpose?"
# 4 "New villa, first job: flood the roof."  5 "Why pour water on a roof that has never leaked?"
BEATS = [
 dict(cap="Builders finish your new roof... then FLOOD it. On purpose. Guess why.",
      text="Builders finish your new roof, then flood it. On purpose. Guess why.",
      head=["THEY FLOOD YOUR", "NEW ROOF.", "ON PURPOSE?"], img=0, frm=(0.5,0.55,1.0), to=(0.5,0.62,1.15)),
 dict(cap="It gets worse. Someone stands under it with a torch, watching your ceiling. For 24 hours.",
      text="It gets worse. Someone stands under it with a torch, watching your ceiling. For twenty four hours.",
      img=1, frm=(0.5,0.5,1.0), to=(0.45,0.62,1.25),
      card=dict(rows=[("Flood test", "24 h minimum")], note="ASTM D5957 flood-testing guide", y=1180)),
 dict(cap="Our guy calls it the most boring swimming pool in Dubai.",
      text="Our guy calls it the most boring swimming pool in Dubai.",
      img=2, frm=(0.5,0.7,1.6), to=(0.5,0.68,1.25)),
 dict(cap="Only 5 cm deep. On a 100 m² roof, that's 5 tonnes of water.",
      text="Only five centimetres deep. On a hundred square metre roof, that's five tonnes of water.",
      img=2, frm=(0.8,0.72,1.9), to=(0.6,0.65,1.2),
      card=dict(rows=[("5 cm x 100 m²", "5 m³"), ("Water on roof", "~5 tonnes")], note="our calc; guide max = 100 mm of water", y=1060)),
 dict(cap="You see... under the tiles hides one thin black skin: the waterproofing. One tiny tear, and water finds it.",
      text="You see... under the tiles hides one thin black skin. The waterproofing. One tiny tear, and water finds it.",
      img=1, frm=(0.6,0.36,2.0), to=(0.68,0.42,1.6)),
 dict(cap="Found now? Patch the skin. Found after you move in? Dig up the tiles, and your ceiling is already wet.",
      text="Found now? Patch the skin. Found after you move in? Dig up the tiles, and your ceiling is already wet.",
      img=1, frm=(0.68,0.52,1.8), to=(0.55,0.62,1.3)),
 dict(cap="They flood your roof today... so your bedroom never floods.",
      text="They flood your roof today, so your bedroom never floods.",
      head=["FLOOD THE ROOF,", "DRY BEDROOM."], img=0, frm=(0.5,0.5,1.05), to=(0.5,0.5,1.0)),
]
