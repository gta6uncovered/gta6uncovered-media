SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b019_hook.png", "assets/b019_cut.png", "assets/b019_overflow.png", "assets/b019_air.png", "assets/b019_gunk.png", "assets/b019_fix.png"]
SOURCE = "Sources: House Digest 'What Is The Hole At The Top Of Your Bathroom Sink For?' (Mar 2025: overflow stops spills when the plug is in, adds air so the sink drains faster, gunk blocks it and smells; clean with pipe cleaner, baking soda + vinegar 15 min, hot water through a funnel); Bob Vila 'How to Clean a Sink Overflow Hole'. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1 object + question), F4 (looks pointless/impossible), rule 6 (YOUR problem by s3), F1 cut-open by s6, rule 8 verdict:
# 1 "Your sink smells? Before you buy a cleaner, check this little hole at the top."  (KEPT: own problem + money stake + hidden part in line 1)
# 2 "Why is there a hole at the top of your sink?"  (2nd best, search phrase -> YouTube title)
# 3 "This tiny hole saves your bathroom floor."  4 "Plug in, tap on, walk away. Why doesn't it flood?"
# 5 "Genius or useless: the hole in your sink?"
BEATS = [
 dict(cap="Your sink smells? Before you buy a cleaner: check this little hole at the top.",
      text="Your sink smells? Before you buy a cleaner, check this little hole at the top.",
      head=["SINK SMELLS?", "CHECK THIS HOLE"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.25)),
 dict(cap="Cut it open: a hidden channel runs inside the bowl, down to the same drain.",
      text="Cut it open. A hidden channel runs inside the bowl, down to the same drain.",
      img=1, frm=(0.5,0.45,1.0), to=(0.62,0.4,1.3)),
 dict(cap="It's the overflow. Plug in, tap on, forget it? Water escapes here, not onto your floor.",
      text="It's the overflow. Plug in, tap on, forget it? Water escapes here, not onto your floor.",
      img=2, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.15)),
 dict(cap="Job two: it lets air in, so the sink drains faster.",
      text="Job two. It lets air in, so the sink drains faster.",
      img=3, frm=(0.5,0.45,1.05), to=(0.55,0.5,1.25)),
 dict(cap="But soap and hair build up inside. Then it smells, and it can't stop a flood.",
      text="But soap and hair build up inside. Then it smells, and it can't stop a flood.",
      img=4, frm=(0.5,0.5,1.0), to=(0.5,0.48,1.15)),
 dict(cap="The fix costs almost nothing: baking soda, vinegar, 15 minutes, then hot water through a funnel.",
      text="The fix costs almost nothing. Baking soda, vinegar, fifteen minutes, then hot water through a funnel.",
      img=5, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.12)),
 dict(cap="One little hole: anti-flood and faster drain. Genius, or useless?",
      text="One little hole. Anti flood, and faster drain. Genius, or useless?",
      head=["GENIUS,", "OR USELESS?"], img=0, frm=(0.5,0.5,1.2), to=(0.5,0.5,1.0)),
]
