# Prototype frame (Discovery 2026-11-29): faceless "Most expensive ___ in Dubai" ranking with OUR cost math.
# Values are PLACEHOLDERS (TBC) until researched; format test only. Free: PIL only.
import os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; HERE=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(HERE,'..','fonts','ab.ttf')
img=Image.new('RGB',(W,H),(12,14,20)); d=ImageDraw.Draw(img)
for y in range(H): d.line([(0,y),(W,y)],fill=(12+int(20*y/H),14+int(10*y/H),20+int(30*y/H)))
gold=(232,190,90); f1=ImageFont.truetype(F,72); f2=ImageFont.truetype(F,50); f3=ImageFont.truetype(F,40); f4=ImageFont.truetype(F,150)
for i,l in enumerate(["What 1 sq ft COSTS","in Dubai's priciest spots"]):
    tw=d.textlength(l,font=f1); d.text(((W-tw)/2,130+i*90),l,font=f1,fill=(255,255,255) if i==0 else gold)
rows=[("Spot A (TBC)",1.00),("Spot B (TBC)",0.78),("Spot C (TBC)",0.61),("Spot D (TBC)",0.44),("Build cost (OUR MATH)",0.12)]
y0=470
for i,(n,v) in enumerate(rows):
    y=y0+i*210; col=gold if i<4 else (90,200,140)
    d.text((70,y),f"#{i+1}  {n}",font=f2,fill=(235,235,235))
    d.rounded_rectangle([70,y+70,70+int(900*v),y+140],18,fill=col)
    d.text((90+int(900*v) if v<0.6 else 90,y+78),"AED ?,??? / sq ft",font=f3,fill=(20,20,20) if v>=0.6 else (235,235,235))
w="PROFIT?"; tw=d.textlength(w,font=f4); d.text(((W-tw)/2+6,1556),w,font=f4,fill=(0,0,0)); d.text(((W-tw)/2,1550),w,font=f4,fill=gold)
img.save(os.path.join(HERE,'dubai_cost_ranking_sample_2026-11-29.png')); print('ok')
