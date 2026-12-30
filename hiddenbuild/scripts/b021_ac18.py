SERIES = "SITE FACTS"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/b021_hook.png", "assets/b021_cut.png", "assets/b021_race.png", "assets/b021_bill.png", "assets/b021_fix.png", "assets/b021_end.png"]
SOURCE = "Sources: US Dept. of Energy (Energy Saver, thermostats); DEWA via Gulf News (up to 9% per degree; 24 C). Bill example = estimate. Code-drawn cartoon."
# Hooks tested (F11), scored on rule 4 (28 Dec: NUMBER on an object the viewer owns, frame 1), rule 6 ('you're doing it wrong' + monthly money by s4), F1 cut-open by s6, rule 8 verdict:
# 1 "Setting your AC to 18 to cool the room faster? It doesn't. And every degree can cost you up to 9% more."  (KEPT: object + 2 numbers + viewer mistake in line 1)
# 2 "Does setting your AC to 18 cool the room faster?"  (2nd best: the exact search phrase -> YouTube title)
# 3 "18 or 24: one of these quietly eats your DEWA bill."  4 "The 18 button is lying to you."
# 5 "Your AC remote has a fake fast button."
BEATS = [
 dict(cap="Setting your AC to 18°C to cool the room faster? It doesn't. And every degree can cost up to 9% more.",
      text="Setting your A C to eighteen, to cool the room faster? It doesn't. And every degree can cost you up to nine percent more.",
      head=["AC ON 18°C?", "UP TO +9% PER °C"], img=0, frm=(0.5,0.45,1.15), to=(0.5,0.5,1.0)),
 dict(cap="Cut it open: the remote is not a speed button. It only sets where the cooling stops.",
      text="Cut it open. The remote is not a speed button. It only sets where the cooling stops.",
      img=1, frm=(0.5,0.4,1.0), to=(0.5,0.55,1.15)),
 dict(cap="The US Department of Energy says a colder setting will not cool your home any faster.",
      text="The U S Department of Energy says a colder setting will not cool your home any faster.",
      img=2, frm=(0.5,0.45,1.0), to=(0.5,0.5,1.05),
      card=dict(rows=[("Set colder", "NOT faster")], note="US DOE Energy Saver", y=1150)),
 dict(cap="It falls to 24 at the same pace. Then, on 18, it just keeps running, past what you needed.",
      text="It falls to twenty four at the same pace. Then, on eighteen, it just keeps running, past what you needed.",
      img=2, frm=(0.5,0.5,1.0), to=(0.55,0.5,1.1)),
 dict(cap="DEWA says each degree can mean up to 9% on cooling. On a AED 500 cooling month, that's up to AED 45. One degree.",
      text="Dewa says each degree can mean up to nine percent on cooling. On a five hundred dirham cooling month, that's up to forty five dirhams. One degree.",
      img=3, frm=(0.5,0.45,1.0), to=(0.6,0.45,1.2),
      card=dict(rows=[("Per degree", "up to 9%"), ("AED 500 month", "up to AED 45")], note="DEWA via Gulf News; bill example = estimate (500 x 9%)", y=1450)),
 dict(cap="The fix: 24°C, fan on AUTO. That's DEWA's own advice.",
      text="The fix. Twenty four degrees, fan on auto. That's Dewa's own advice.",
      img=4, frm=(0.5,0.5,1.2), to=(0.5,0.45,1.0)),
 dict(cap="18 is not faster. 24 saves up to 9% a degree. Your remote: habit, or waste?",
      text="Eighteen is not faster. Twenty four saves up to nine percent a degree. Your remote. Habit, or waste?",
      head=["18 IS NOT FASTER.", "HABIT OR WASTE?"], img=5, frm=(0.5,0.4,1.0), to=(0.5,0.35,1.2)),
]
