SERIES = "ANCIENT ENGINEERING"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/h009_hook.png", "assets/h009_cut.png", "assets/h009_bang.png", "assets/h009_numbers.png", "assets/h009_history.png", "assets/h009_tanks.png"]
SOURCE = "Sources: NC State Extension 'Hydraulic Ram Pumps' (4 ft fall, 24 ft lift, 20 gpm in = 2 gpm up, 20-100 cycles/min); Wikipedia 'Hydraulic ram' (Montgolfier 1796, Voiron paper mill; Priestly's ram, Idaho 1890). Code-drawn."
# Hooks tested (F11), scored on F4 (impossible: no motor + water goes UP), rule 4 (number on frame 1), F1 cut-open by s6, rule 6/9 (no honest bill -> picturable number), rule 8 verdict:
# 1 "No motor. No fuel. No electricity. Yet this pump pushes a stream uphill, 6 times higher than it falls."  (KEPT: impossible + number in line 1)
# 2 "How does water climb a hill with no pump power?"  (2nd best -> YouTube title)
# 3 "It uses the bang in your pipes to lift water."  4 "230 years old and the power bill is still zero."
# 5 "Genius or magic: water that pumps itself?"
BEATS = [
 dict(cap="No motor. No fuel. No electricity. Yet this pump pushes a stream uphill, 6x higher than it falls.",
      text="No motor. No fuel. No electricity. Yet this pump pushes a stream uphill, six times higher than it falls.",
      head=["NO POWER.", "WATER GOES UP 6x?"], img=0, frm=(0.5,0.55,1.1), to=(0.5,0.5,1.0)),
 dict(cap="Cut it open: just a pipe, two valves and a bubble of air.",
      text="Cut it open. Just a pipe, two valves, and a bubble of air.",
      img=1, frm=(0.5,0.55,1.15), to=(0.5,0.5,1.0)),
 dict(cap="The stream rushes in and slams the waste valve shut. BANG. That's water hammer.",
      text="The stream rushes in, and slams the waste valve shut. Bang. That's water hammer.",
      img=2, frm=(0.55,0.55,1.1), to=(0.55,0.5,1.0)),
 dict(cap="The shock forces a gulp of water up the second pipe. Then it resets, 20 to 100 times a minute.",
      text="The shock forces a gulp of water up the second pipe. Then it resets, twenty to a hundred times a minute.",
      img=2, frm=(0.5,0.45,1.0), to=(0.5,0.5,1.1),
      ),
 dict(cap="A 1.2 m fall lifts water 7.3 m. The catch: only a tenth goes up.",
      text="A one point two metre fall lifts water seven point three metres. The catch? Only a tenth goes up.",
      img=3, frm=(0.5,0.5,1.0), to=(0.45,0.55,1.2),
      card=dict(rows=[("Fall", "1.2 m"), ("Lift", "7.3 m")], note="NC State Extension example (4 ft fall, 24 ft lift)", y=1120)),
 dict(cap="Still: about 11,000 litres a day. Eleven 1,000-litre tanks, uphill, for zero power.",
      text="Still, about eleven thousand litres a day. That is eleven tanks of a thousand litres, uphill, for zero power.",
      img=5, frm=(0.5,0.4,1.0), to=(0.5,0.45,1.15),
      ),
 dict(cap="The first self-running one pumped at a French paper mill in 1796. English farms used them until the 1950s.",
      text="The first self running one pumped at a French paper mill, in seventeen ninety six. English farms used them until the 1950s.",
      img=4, frm=(0.5,0.35,1.2), to=(0.5,0.5,1.0)),
 dict(cap="No motor, no bill, just the bang. Genius, or magic?",
      text="No motor. No bill. Just the bang. Genius, or magic?",
      head=["ZERO POWER.", "GENIUS OR MAGIC?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.6,1.1)),
]
