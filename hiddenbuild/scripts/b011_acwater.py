SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b011_drip.png", "assets/b011_cut.png", "assets/b011_can.png", "assets/b011_bucket.png"]
SOURCE = "Source: PMC study, 1-ton split AC tested in Chennai (35 C, 65-75% humidity): condensate 0.6-0.92 kg/h, average 0.76. 6 L/day = estimate (0.76 x 8 h). Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (impossible: water from air), rule 6 (viewer's own AC/car by second 3), rule 8 (verdict):
# 1 "Your AC makes WATER. From thin air?"  (KEPT: impossible claim + everyday object in 1 s)
# 2 "One AC unit: about 6 litres of water a day. Free."  (2nd best -> YouTube title)
# 3 "Your neighbour's AC is dripping on your car. Here's why."  4 "What if you caught your AC's drip?"
# 5 "That drip isn't a leak."
# Estimate: 0.76 L/h (study average) x 8 h of cooling = 6.1 L/day. Real amount depends on humidity, setpoint and hours.
BEATS = [
 dict(cap="Your AC makes WATER. From thin air?",
      text="Your A C makes water. From thin air?",
      head=["YOUR AC MAKES", "WATER. FROM AIR?"], img=0, frm=(0.55,0.5,1.3), to=(0.6,0.55,1.5)),
 dict(cap="That drip on YOUR car? Not a leak. It's the air from your room.",
      text="That drip on your car? Not a leak. It's the air from your room.",
      img=0, frm=(0.68,0.62,1.7), to=(0.62,0.7,1.4)),
 dict(cap="Inside, a coil runs ice cold. Warm, humid air blows over it...",
      text="Inside, a coil runs ice cold. Warm, humid air blows over it...",
      img=1, frm=(0.5,0.35,1.5), to=(0.5,0.4,1.2)),
 dict(cap="...and the water vapour turns into drops. Like a cold can on a hot day.",
      text="and the water vapour in it turns into drops. Like a cold can on a hot day.",
      img=2, frm=(0.5,0.42,1.6), to=(0.5,0.5,1.2)),
 dict(cap="Researchers tested one small split AC in hot, humid air: 0.76 litres every hour.",
      text="Researchers tested one small split A C in hot, humid air: zero point seven six litres, every hour.",
      img=1, frm=(0.5,0.42,1.3), to=(0.5,0.4,1.05),
      card=dict(rows=[("1-ton split AC", "0.76 L / hour")], note="PMC study: Chennai, 35 °C, 65-75% humidity", y=1700)),
 dict(cap="8 hours of cooling? About 6 litres. Every single day.",
      text="Eight hours of cooling? About six litres. Every single day.",
      img=3, frm=(0.62,0.72,1.6), to=(0.6,0.62,1.2),
      card=dict(rows=[("0.76 L x 8 hours", "~6 L a day")], note="Estimate: depends on humidity, setting, hours", y=600)),
 dict(cap="Don't drink it, it's not treated. But your plants will love it.",
      text="Don't drink it, it's not treated. But your plants will love it.",
      img=3, frm=(0.75,0.8,1.9), to=(0.7,0.75,1.5)),
 dict(cap="Catch it for free... or let it drip on the car below?",
      text="So, catch it for free, or let it drip on the car below?",
      head=["CATCH IT FREE,", "OR LET IT DRIP?"], img=0, frm=(0.6,0.6,1.5), to=(0.55,0.5,1.1)),
]
