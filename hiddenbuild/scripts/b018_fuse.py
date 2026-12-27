SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b018_hook.png", "assets/b018_cut.png", "assets/b018_colours.png", "assets/b018_shutter.png", "assets/b018_wrong.png", "assets/b018_fix.png"]
SOURCE = "Sources: BS 1363 / BS 1362 (Wikipedia 'BS 1363': fuse protects the flexible cord; preferred 3 A red and 13 A brown; earth pin longer, connects first, opens socket shutters; used in the UAE). Code-drawn cartoon. Not electrical advice: if a new fuse blows again, stop and call an electrician."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible/hidden), rule 6 (own money by s3), rule 8 verdict, F1 cut-open by s6:
# 1 "Your kettle died? Before you throw it out, there's a fuse hidden inside the plug."  (KEPT: own object + money stake + hidden part in line 1)
# 2 "There's a fuse hiding inside your plug. Most people never find it."  (2nd best -> YouTube title)
# 3 "Why is the top pin of your plug longer?"  (search phrase -> description line 1)
# 4 "This tiny tube saves your kettle and your cable."  5 "3 amps or 13? The wrong fuse can cook a cable."
BEATS = [
 dict(cap="Your kettle died? Before you throw it out: there's a fuse hidden inside the plug.",
      text="Your kettle died? Before you throw it out, there's a fuse hidden inside the plug.",
      head=["KETTLE DEAD?", "CHECK THE PLUG"], img=0, frm=(0.5,0.55,1.0), to=(0.45,0.5,1.2)),
 dict(cap="Cut it open: by the live pin hides a little fuse. Too much current, and its wire melts.",
      text="Cut it open. By the live pin hides a little fuse. Too much current, and its wire melts.",
      img=1, frm=(0.5,0.45,1.0), to=(0.62,0.35,1.35)),
 dict(cap="It doesn't guard the kettle. It guards the thin cable. The wall can push more than that cable takes.",
      text="It doesn't guard the kettle. It guards the thin cable. The wall can push more than that cable takes.",
      img=1, frm=(0.5,0.65,1.35), to=(0.5,0.55,1.05)),
 dict(cap="Red 3 amp for lamps and chargers. Brown 13 amp for kettles and heaters.",
      text="Red, three amp, for lamps and chargers. Brown, thirteen amp, for kettles and heaters.",
      img=2, frm=(0.5,0.4,1.0), to=(0.5,0.45,1.15),
      card=dict(rows=[("Lamps, chargers", "3 A red"), ("Kettles, heaters", "13 A brown")], note="BS 1362 preferred ratings", y=1220)),
 dict(cap="13 amp fuse on a thin lamp cable? The cable can cook first.",
      text="Thirteen amp fuse on a thin lamp cable? The cable can cook first.",
      img=4, frm=(0.5,0.47,1.0), to=(0.52,0.5,1.08)),
 dict(cap="The long top pin is earth: in first, out last, and it opens the shutters.",
      text="The long top pin is earth. In first, out last, and it opens the shutters.",
      img=3, frm=(0.5,0.45,1.0), to=(0.5,0.55,1.1)),
 dict(cap="You see, the fix costs a few coins: unplug, swap the same rating. Blows again? Call an electrician.",
      text="You see, the fix costs a few coins. Unplug, swap the same rating. Blows again? Call an electrician.",
      img=5, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.12)),
 dict(cap="A fuse inside every plug, just for the cable. Genius, or overkill?",
      text="A fuse inside every plug, just to guard the cable. Genius, or overkill?",
      head=["GENIUS,", "OR OVERKILL?"], img=0, frm=(0.5,0.5,1.2), to=(0.5,0.55,1.0)),
]
