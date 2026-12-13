SERIES = "HISTORY OF PLACES"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/g003_town.jpg", "assets/g003_cutaway.jpg"]
SOURCE = "Sources: Wikipedia 'Shibam' (town from 1533, ~500 tower houses, 5-11 storeys, 30 m+, mud upkeep, 2008 floods); UNESCO WHC 192; BS EN 1990 design life 50 yrs (Designing Buildings Wiki). AI visuals, not a real photo."
# Hooks tested (F11): 1 "Mud skyscrapers. No steel. ~500 years?" (KEPT: impossible-physics + number by second 2)
# 2 "11 storeys of mud? Why hasn't it melted?"  3 "Your building is designed for 50 years. This mud one: nearly 500." (FB/2nd)
# 4 "The first skyscraper city wasn't New York."  5 "Mud towers taller than a 10-storey block, no cement."
BEATS = [
 dict(cap="Skyscrapers made of MUD. No steel, no concrete. And nearly 500 years old.",
      text="Skyscrapers made of mud. No steel, no concrete. And nearly five hundred years old.",
      head=["MUD SKYSCRAPERS.", "NO STEEL.", "500 YEARS?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.42,1.15)),
 dict(cap="Shibam, Yemen. About 500 mud towers, up to 11 storeys. Some over 30 metres.",
      text="Shibam, Yemen. About five hundred mud towers, up to eleven storeys. Some over thirty metres.",
      img=0, frm=(0.6,0.3,1.6), to=(0.55,0.4,1.25),
      card=dict(rows=[("Tower houses", "~500"), ("Tallest", "30 m+")], y=1080)),
 dict(cap="Cut one open: sun-dried mud bricks, floor on floor. One or two rooms each.",
      text="Cut one open. Sun dried mud bricks, floor on floor. One or two rooms each.",
      img=1, frm=(0.5,0.5,1.0), to=(0.62,0.42,1.35)),
 dict(cap="Today's codes design a normal concrete building to last 50 years.",
      text="Today's codes design a normal concrete building to last fifty years.",
      img=0, frm=(0.4,0.6,1.3), to=(0.45,0.55,1.1),
      card=dict(rows=[("Design life (EN 1990)", "50 yrs"), ("Shibam town, 1533", "~490 yrs")], y=1080)),
 dict(cap="The catch? Rain eats mud, so families keep adding fresh mud. In 2008 floods hit, and some towers later fell.",
      text="The catch? Rain eats mud, so families keep adding fresh mud. In two thousand and eight floods hit, and some towers later fell.",
      img=1, frm=(0.3,0.7,1.9), to=(0.5,0.8,1.3)),
 dict(cap="Concrete: designed for 50 years. Mud, cared for: nearly 500. Would you live 11 floors up in mud?",
      text="Concrete? Designed for fifty years. Mud, cared for? Nearly five hundred. Would you live eleven floors up, in mud?",
      head=["CONCRETE: 50 YRS.", "MUD: ~500."], img=0, frm=(0.5,0.5,1.05), to=(0.5,0.5,1.0)),
]
