SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h003_yakhchal.jpg", "assets/h003_cutaway.jpg"]
SOURCE = "Sources: Wikipedia 'Yakhchal' (400 BC, 2 m walls, 5,000 m3); Max Fordham 'Physics of Freezing at the Iranian Yakhchal'; NRCan freezer data (275 kWh/yr); Currys 198 L freezers; DEWA 23 fils. Cost = our estimate. AI visuals, not a real photo."
BEATS = [
 dict(cap="Ice in a 40 degree desert, no electricity? Guess its power bill today.",
      text="Ice, in a forty degree desert, with no electricity? Guess its power bill today.",
      head=["ICE IN 40°C", "NO ELECTRICITY?"], img=0, frm=(0.62,0.45,1.2), to=(0.62,0.4,1.4)),
 dict(cap="A yakhchal: Persian ice house, from as far back as 400 BC.",
      text="A yakhchal. Persian ice house, from as far back as four hundred B C.",
      img=0, frm=(0.5,0.5,1.0), to=(0.6,0.45,1.15),
      card=dict(rows=[("Yakhchal, Persia", "~400 BC")], y=1150)),
 dict(cap="Winter nights freeze shallow pools. A tall wall shades them by day.",
      text="Winter nights freeze shallow pools. A tall wall shades them by day.",
      img=0, frm=(0.4,0.82,1.6), to=(0.28,0.64,1.6)),
 dict(cap="Cut it open: the ice goes into a deep pit, in layers of straw.",
      text="Cut it open. The ice goes into a deep pit, in layers of straw.",
      img=1, frm=(0.5,0.6,1.5), to=(0.5,0.55,1.8)),
 dict(cap="Mud walls 2 metres thick. Hot air out the top, meltwater out the bottom.",
      text="Mud walls two metres thick. Hot air out the top, meltwater out the bottom.",
      img=1, frm=(0.5,0.15,1.7), to=(0.5,0.75,1.5),
      card=dict(rows=[("Walls at base", "~2 m")], y=1150)),
 dict(cap="The biggest held 5,000 cubic metres: about 25,000 home freezers.",
      text="The biggest held five thousand cubic metres. About twenty five thousand home freezers.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.2),
      card=dict(rows=[("Storage", "5,000 m³"), ("= 198 L freezers", "~25,000")], y=1080)),
 dict(cap="Running them on Dubai power: about AED 1.6 million a year.",
      text="Running them on Dubai power? About one point six million dirhams a year.",
      img=0, frm=(0.6,0.5,1.3), to=(0.6,0.45,1.1),
      card=dict(rows=[("25,000 x 275 kWh", "x 23 fils"), ("Estimate", "~AED 1.6M/yr")], note="lowest DEWA slab, before fuel surcharge", y=1080)),
 dict(cap="The yakhchal's bill? Zero. Would you trust it with your ice?",
      text="The yakhchal's bill? Zero. Would you trust it with your ice?",
      head=["AED 1.6M A YEAR.", "ITS BILL: ZERO."], img=1, frm=(0.5,0.5,1.0), to=(0.5,0.48,1.1)),
]
