NAME = '065 snow in GTA 6 fake clips real cost'
SOURCE = 'GameBrief (15 Dec 2026) · 6Cheats · NWS Miami · Miami Snow Machine Rental price list'
PROG = 2; SPEED = 1.18
TAG = 'FAKE?'
# Hooks: 1 "Snow in GTA 6? Those clips are modded." 2 "Is there snow in GTA 6? Not yet." 3 "What a white Christmas in Vice City would cost" 4 "It snowed in Miami ONCE" 5 "GTA 6 Christmas event: the truth" -> kept 1 (search phrase + debunk)
LINES = [('hook', 'Snow in GTA 6? Those clips look modded. Rockstar has announced nothing.'),
 ('real', 'Real Miami saw its first snow ever in January nineteen seventy seven. Just flurries.'),
 ('math', 'To buy it there, real snow costs three hundred thirty dollars a ton.'),
 ('end', 'One football field, one foot deep? Three hundred eighty thousand dollars.')]
SHOTS = {'hook': [('@b', 0)], 'real': [('@k', 0)], 'math': [('@b', 0)], 'end': [('@g', 0)]}
CARDS = {'hook': [{'type': 'icon', 'name': 'snow', 'y': 0, 's': 1.0},
          {'type': 'text', 's': 'SNOW IN GTA 6?', 'y': 360, 'size': 150, 'col': 'w', 'pop': False},
          {'type': 'stamp', 'l1': 'NOT ANNOUNCED', 'l2': 'MODDED CLIPS', 'y': 600, 'col': 'r', 'delay': 0.6},
          {'type': 'icon', 'name': 'palm', 'y': 1080, 's': 0.8, 'snow': 1}],
 'real': [{'type': 'icon', 'name': 'snow', 'y': 0, 's': 1.0},
          {'type': 'text', 's': '19 JAN 1977', 'y': 420, 'size': 170, 'col': 'y'},
          {'type': 'text', 's': 'FIRST SNOW EVER RECORDED IN MIAMI', 'y': 560, 'size': 58, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'palm', 'y': 930, 's': 1.1}],
 'math': [{'type': 'text', 's': '$330 / TON', 'y': 430, 'size': 200, 'col': 'g'},
          {'type': 'text', 's': 'REAL SNOW, MIAMI PRICE LIST', 'y': 590, 'size': 66, 'col': 'w', 'delay': 0.3},
          {'type': 'icon', 'name': 'cash', 'y': 900, 's': 1.1, 'n': 3}],
 'end': [{'type': 'text', 's': '$380,000', 'y': 420, 'size': 220, 'col': 'y', 'delay': 1.4},
         {'type': 'text', 's': '1 FOOTBALL FIELD, 1 FT DEEP', 'y': 590, 'size': 68, 'col': 'w'},
         {'type': 'icon', 'name': 'field', 'y': 920, 's': 1.1},
         {'type': 'text', 's': 'ESTIMATE: 50 SQ FT PER TON, DELIVERY EXTRA', 'y': 1230, 'size': 36, 'col': 'gr', 'font': 'i'}]}
IMPACTS = [('hook', 0.3), ('end', 0.15)]
TICKS = []
DROP = 'end'
