SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b017_hook.png", "assets/b017_cut.png", "assets/b017_valve.png", "assets/b017_plug.png", "assets/b017_test.png"]
SOURCE = "Sources: This Old House (T&P valve opens at 150 psi or 210 F; test every 6-12 months); Watts 100XL T&P valve spec (150 psi / 210 F). Code-drawn cartoon. Not plumbing advice: a constant leak = call a plumber."
# Hooks tested (F11), scored on rule 4 (frame 1), F4 (looks impossible), rule 6 (the viewer's own geyser / safety by s3), rule 8 verdict, F1 cut-open by s6:
# 1 "Your geyser has a pipe that drips on purpose. Plug it, and the tank can become a bomb."  (KEPT: own object + looks wrong + safety stake in line 1)
# 2 "That dripping pipe on your geyser? Never plug it."  (2nd best -> YouTube title)
# 3 "Why your water heater has a pipe going nowhere."  (search phrase -> description line 1)
# 4 "One brass valve stops your bathroom from exploding. Here's the free test."  5 "Plug it, or leave it? The geyser drip, in 30 seconds."
BEATS = [
 dict(cap="Your geyser has a pipe that drips on purpose. Plug it, and the tank can become a bomb.",
      text="Your geyser has a pipe that drips on purpose. Plug it, and the tank can become a bomb.",
      head=["THIS PIPE DRIPS", "ON PURPOSE?"], img=0, frm=(0.5,0.55,1.0), to=(0.45,0.5,1.2)),
 dict(cap="Cut it open: on top sits a brass safety valve, with a probe dipped in the hot water.",
      text="Cut it open. On top sits a brass safety valve, with a probe dipped in the hot water.",
      img=1, frm=(0.5,0.45,1.0), to=(0.6,0.3,1.35)),
 dict(cap="Water grows when it heats. In a sealed tank, that pressure has nowhere to go.",
      text="Water grows when it heats. In a sealed tank, that pressure has nowhere to go.",
      img=1, frm=(0.45,0.6,1.35), to=(0.45,0.55,1.1)),
 dict(cap="So a spring holds the valve shut... until 150 psi, or 99 C. Then it opens and lets a little out.",
      text="So a spring holds the valve shut, until a hundred and fifty P S I, or ninety nine degrees. Then it opens, and lets a little out.",
      img=2, frm=(0.5,0.45,1.0), to=(0.5,0.55,1.25),
      card=dict(rows=[("Opens at", "150 psi"), ("Or", "99 C / 210 F")], note="T&P valve rating (Watts; This Old House)", y=1120)),
 dict(cap="That's the drip. Block the pipe, and the tank's last escape route is gone.",
      text="That's the drip. Block the pipe, and the tank's last escape route is gone.",
      img=3, frm=(0.5,0.5,1.0), to=(0.45,0.5,1.15)),
 dict(cap="You see, the check is free: bucket under the pipe, lift the lever every 6-12 months. It should snap shut.",
      text="You see, the check is free. Bucket under the pipe, lift the lever every six to twelve months. It should snap shut.",
      img=4, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.0),
      card=dict(rows=[("Test", "every 6-12 months")], note="This Old House", y=1150)),
 dict(cap="A constant stream, or no water at all? Call a plumber.",
      text="A constant stream, or no water at all? Call a plumber.",
      img=4, frm=(0.4,0.6,1.3), to=(0.45,0.55,1.1)),
 dict(cap="The drip you wanted to plug keeps the tank in one piece. Plug it, or leave it?",
      text="The drip you wanted to plug keeps the tank in one piece. Plug it, or leave it?",
      head=["PLUG IT,", "OR LEAVE IT?"], img=0, frm=(0.5,0.5,1.2), to=(0.5,0.55,1.0)),
]
