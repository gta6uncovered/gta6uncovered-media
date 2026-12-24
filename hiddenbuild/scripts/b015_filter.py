SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b015_hook.png", "assets/b015_cut.png", "assets/b015_blanket.png", "assets/b015_bill.png", "assets/b015_rinse.png"]
SOURCE = "Sources: U.S. Dept. of Energy 'Home Cooling 101' (replacing or cleaning filters can lower AC energy use by 5-15%); ENERGY STAR maintenance checklist (inspect/clean filters monthly; a dirty filter raises energy costs). AED 800 bill = example, saving = our estimate. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible), rule 6 (viewer's own bill by s3-4), rule 8 verdict:
# 1 "Rinse this with tap water, and your AC bill drops? Sounds fake."  (KEPT: impossible claim + the viewer's own bill in line 1)
# 2 "A 5-minute rinse can cut your AC's power use by up to 15%."  (2nd best -> YouTube title)
# 3 "What if your AC was breathing through a blanket?" (F12 what-if)  4 "Free to clean, lowers your bill. Why does nobody do it?"
# 5 "Your AC filter: white or grey? Your bill knows."
# Estimate: example summer AC bill AED 800/month x 15% (DOE upper bound) = up to AED 120/month (example, not a measured figure).
BEATS = [
 dict(cap="Rinse this with tap water, and your AC bill drops? Sounds fake.",
      text="Rinse this with tap water, and your A C bill drops? Sounds fake.",
      head=["RINSE THIS.", "BILL DROPS?"], img=0, frm=(0.42,0.6,1.0), to=(0.35,0.62,1.3)),
 dict(cap="Cut your AC open: every breath of room air goes through this thin mesh filter first.",
      text="Cut your A C open. Every breath of room air goes through this thin mesh filter first.",
      img=1, frm=(0.5,0.4,1.0), to=(0.5,0.3,1.3)),
 dict(cap="With our dust, it turns grey fast. Now your AC is breathing through a blanket.",
      text="With our dust, it turns grey fast. Now your A C is breathing through a blanket.",
      img=2, frm=(0.5,0.3,1.2), to=(0.5,0.45,1.0)),
 dict(cap="Less air reaches the cold coil, so it runs longer to cool the same room.",
      text="Less air reaches the cold coil, so it runs longer to cool the same room.",
      img=1, frm=(0.5,0.45,1.4), to=(0.5,0.4,1.1)),
 dict(cap="The US Department of Energy: a clean filter can cut AC power use by 5 to 15%.",
      text="The U S Department of Energy says a clean filter can cut A C power use by five to fifteen percent.",
      img=3, frm=(0.6,0.45,1.0), to=(0.65,0.45,1.3),
      card=dict(rows=[("Clean filter", "5-15% less power")], note="U.S. Dept. of Energy, Home Cooling 101", y=230)),
 dict(cap="On an AED 800 summer cooling bill, that's up to AED 120 a month.",
      text="On an eight hundred dirham summer cooling bill, that's up to a hundred and twenty dirhams a month.",
      img=3, frm=(0.5,0.5,1.3), to=(0.5,0.45,1.0),
      card=dict(rows=[("Example bill", "AED 800/mo"), ("Saved", "up to AED 120")], note="Our example: 800 x 15%", y=1300)),
 dict(cap="You see, it's a 5-minute job: pop it out, rinse, dry in the shade, slide it back. Check it every month.",
      text="You see, it's a five minute job. Pop it out, rinse, dry it in the shade, slide it back. Check it every month.",
      img=4, frm=(0.45,0.55,1.0), to=(0.4,0.55,1.35)),
 dict(cap="Sounds fake? It's the cheapest AC upgrade there is. Genius, or too simple?",
      text="Sounds fake? It's the cheapest A C upgrade there is. Genius, or too simple?",
      head=["GENIUS,", "OR TOO SIMPLE?"], img=0, frm=(0.35,0.62,1.3), to=(0.42,0.6,1.0)),
]
