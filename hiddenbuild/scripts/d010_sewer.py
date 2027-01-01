SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d010_hook.png", "assets/d010_cut.png", "assets/d010_gravity.png", "assets/d010_pump.png", "assets/d010_cost.png", "assets/d010_fee.png"]
SOURCE = "Sources: Dubai Municipality (WETEX 2025: 75 km, 100+ pump stations, 119 m pump station, AED 80 bn); Parsons (30 to 100+ m deep, up to 6.5 m); Khaleej Times (4.74 M residents); Gulf News (sewer fee). Per-resident = estimate. Code-drawn."
# Hooks tested (F11), scored on F4 impossible physics ("no pumps - so how?"), rule 4 (number on frame 1), rule 6 (YOUR bill), F1 cut-open by s6, rule 8 verdict:
# 1 "Dubai is sending your flush 100 metres underground. With almost no pumps."  (KEPT: number + 'impossible' + own toilet)
# 2 "Where does your toilet water go in Dubai?"  (2nd best: search phrase -> YouTube title)
# 3 "An AED 80 billion tunnel, just for your flush."  4 "Dubai is switching off 100 pump stations. So how does sewage move?"
# 5 "Your sewer fee nearly tripled. Here's what's under your street."
# Estimate (ours): AED 80 bn / 4.74 M residents = ~AED 16,900 -> "~AED 17,000 per resident".
BEATS = [
 dict(cap="Dubai is sending your flush up to 100 metres underground. With almost no pumps.",
      text="Dubai is sending your flush up to a hundred metres underground. With almost no pumps.",
      head=["YOUR FLUSH:", "100 M DOWN"], img=0, frm=(0.5,0.55,1.15), to=(0.5,0.62,1.3)),
 dict(cap="Cut it open: a deep tunnel up to 6.5 metres wide. A bus would fit inside.",
      text="Cut it open. A deep tunnel, up to six and a half metres wide. A bus would fit inside.",
      img=1, frm=(0.5,0.55,1.25), to=(0.5,0.55,1.0)),
 dict(cap="75 km of tunnel sloping gently downhill. Gravity does the pumping. More than 100 pump stations can switch off.",
      text="Seventy five kilometres of tunnel, sloping gently downhill. Gravity does the pumping. More than a hundred pump stations can switch off.",
      img=2, frm=(0.4,0.6,1.2), to=(0.6,0.7,1.05),
      card=dict(rows=[("Deep tunnels", "75 km"), ("Pump stations", "100+ removed")], note="Dubai Municipality, WETEX 2025", y=1150)),
 dict(cap="At the end, one giant lift: a pump station 119 metres deep, the world's deepest.",
      text="At the end, one giant lift. A pump station a hundred and nineteen metres deep. The world's deepest.",
      img=3, frm=(0.5,0.85,1.3), to=(0.5,0.35,1.1)),
 dict(cap="The price: AED 80 billion. That's about AED 17,000 for every person in Dubai.",
      text="The price, eighty billion dirhams. That's about seventeen thousand for every person in Dubai.",
      head=["AED 80 BILLION", "~17,000 EACH"], img=4, frm=(0.5,0.5,1.0), to=(0.5,0.55,1.15),
      card=dict(rows=[("AED 80 bn / 4.74 M", "~AED 17,000")], note="estimate: DM cost / Khaleej Times population", y=1300)),
 dict(cap="And your bill? Dubai's sewer fee was 1 fils a gallon. In 2027 it's 2.8.",
      text="And your bill? Dubai's sewer fee was one fils a gallon. In twenty twenty seven, it's two point eight.",
      img=5, frm=(0.5,0.55,1.0), to=(0.6,0.5,1.2),
      card=dict(rows=[("2015", "1 fils/gal"), ("2027", "2.8 fils/gal")], note="Gulf News, Dubai Municipality phases", y=900)),
 dict(cap="80 billion dirhams, all so your flush can fall 100 metres. Genius, or crazy?",
      text="Eighty billion dirhams, all so your flush can fall a hundred metres. Genius, or crazy?",
      head=["AED 80 BN FLUSH:", "GENIUS OR CRAZY?"], img=0, frm=(0.5,0.62,1.3), to=(0.5,0.55,1.1)),
]
