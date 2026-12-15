SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b006_sink.png", "assets/b006_dry.png", "assets/b006_fix.png"]
SOURCE = "Sources: International Code Council (IPC trap rules: 2 to 4 inch water seal, sewer gas); This Old House 'How a Trap Can Lose Water'. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (object + twist frame 1), rule 6 (fake-fail + benefit), rule 8 (verdict):
# 1 "Your sink keeps old water in its pipe. On purpose. Genius or gross?"  (KEPT: object you own + fake-fail + one-word verdict)
# 2 "Back from holiday and the bathroom stinks? One glass of water fixes it."  3 "Why is the pipe under every sink bent?"
# 4 "Only 5 cm of water stands between you and the sewer."  5 "Never leave a drain unused all summer."
# 2nd best (2, pure benefit F6) used in the YouTube title.
BEATS = [
 dict(cap="Your sink keeps old water in its pipe. On purpose. Genius or gross?",
      text="Your sink keeps old water in its pipe. On purpose. Genius, or gross?",
      head=["OLD WATER IN", "YOUR SINK PIPE?", "GENIUS OR GROSS?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.52,1.12)),
 dict(cap="It gets worse. Your shower does it too. Even your toilet.",
      text="It gets worse. Your shower does it too. Even your toilet.",
      img=0, frm=(0.5,0.5,1.7), to=(0.52,0.52,2.1)),
 dict(cap="Our guy thought the plumber bent the pipe by accident.",
      text="Our guy thought the plumber bent the pipe by accident.",
      img=0, frm=(0.3,0.6,1.9), to=(0.32,0.6,1.6)),
 dict(cap="You see... the other end of that pipe is the sewer. And sewer gas wants to come up.",
      text="You see... the other end of that pipe is the sewer. And sewer gas wants to come up.",
      img=0, frm=(0.8,0.75,1.7), to=(0.8,0.5,1.5)),
 dict(cap="So 5 cm of water sits in the bend, like a plug. Water gets out. Gas can't get in.",
      text="So five centimetres of water sits in the bend, like a plug. Water gets out. Gas can't get in.",
      img=0, frm=(0.55,0.56,1.8), to=(0.55,0.58,2.2),
      card=dict(rows=[("Water plug", "5 to 10 cm")], note="International Plumbing Code trap seal", y=1280)),
 dict(cap="But leave a drain unused for long, and the plug dries up. Now your home smells like a sewer.",
      text="But leave a drain unused for long, and the plug dries up. Now your home smells like a sewer.",
      head=["BACK FROM", "HOLIDAY?"], img=1, frm=(0.5,0.5,1.0), to=(0.48,0.46,1.12)),
 dict(cap="The fix? Run water into every drain you never use. The plug is back.",
      text="The fix? Run water into every drain you never use. The plug is back.",
      img=2, frm=(0.48,0.45,1.5), to=(0.5,0.5,1.25),
      card=dict(rows=[("First fix to try", "just water")], y=1330)),
 dict(cap="That old water isn't gross... it's what keeps the sewer out of your home.",
      text="That old water isn't gross. It's what keeps the sewer out of your home.",
      head=["5 CM OF WATER", "VS THE SEWER"], img=0, frm=(0.5,0.52,1.15), to=(0.5,0.5,1.0)),
]
