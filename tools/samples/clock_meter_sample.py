"""FREE prototype still (PIL): 'the clock + the meter' shell. Format card C16, 21 Dec 2026.
Own villain and topic (a contractor's shortcut), no torture, no copied character. Numbers illustrative: Mohamed checks."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from with_vs_without_sample import FONT, H
S=2; im=Image.new('RGB',(1080*S,1920*S),(233,222,196)); d=ImageDraw.Draw(im); K=(26,22,20)
q=lambda *a:[v*S for v in a]
def R(a,b,c,e,f,w=7,r=0): d.rounded_rectangle(q(a,b,c,e),r*S,fill=f,outline=K,width=w*S)
def P(pts,f,w=7): d.polygon([(x*S,y*S) for x,y in pts],fill=f); d.line([(x*S,y*S) for x,y in pts+[pts[0]]],fill=K,width=w*S,joint='curve')
def L(pts,w=6,f=K): d.line([(x*S,y*S) for x,y in pts],fill=f,width=w*S,joint='curve')
def E(a,b,c,e,f,w=7): d.ellipse(q(a,b,c,e),fill=f,outline=K,width=w*S)
def T(x,y,s,z,f,st=0):
    F=ImageFont.truetype(FONT,z*S);b=d.textbbox((0,0),s,font=F);d.text((x*S-(b[2]+b[0])/2,y*S-b[1]),s,font=F,fill=f,stroke_width=st*S,stroke_fill=K)
# villa wall behind
R(-20,430,1100,1500,(240,232,212)); d.rectangle(q(0,1500,1080,1920),fill=(208,178,124)); L([(0,1500),(1080,1500)])
for y in range(1540,1900,46):
    for x in range((y//46%2)*40,1080,90): L([(x,y),(x+16,y+5)],3,(150,120,76))
# damaged column, right
R(720,430,960,1500,(196,190,176)); P([(720,700),(800,740),(835,900),(790,1090),(720,1120)],(122,60,30))
for x in (745,785): L([(x,725),(x,1100)],14,(196,92,34))
for y in range(760,1090,60): L([(724,y),(806,y)],8,(150,62,20))
for c in ([(850,430),(830,560),(870,640),(835,740)],[(835,900),(900,1010),(868,1130),(915,1290),(890,1420)]): L(c,9)
for x in range(905,960,12): L([(x,450),(x-20,1480)],2,(120,112,98))
for a,b in ((660,1450),(735,1465),(600,1480)): P([(a,b),(a+62,b-26),(a+84,b+18),(a+40,b+46),(a+6,b+34)],(184,176,160),5)
# Mr Shortcut
P([(150,1500),(170,1080),(255,985),(445,985),(530,1080),(555,1500)],(38,120,126))
P([(300,985),(400,985),(352,1090)],(250,246,236),5); P([(338,1010),(366,1010),(376,1180),(352,1215),(328,1180)],(200,52,40),5)
for i in range(16): L([(470+i*4,1090+i*24),(535+i,1070+i*26)],3)
R(318,890,384,1000,(222,170,126)); E(222,610,480,935,(232,182,138)); E(200,740,240,820,(232,182,138),5); E(462,740,502,820,(232,182,138),5)
P([(205,690),(225,585),(300,520),(405,520),(480,585),(498,690)],(246,196,40)); R(180,682,522,716,(246,196,40),7,14); L([(350,522),(350,682)],6)
for x in (298,404): E(x-30,745,x+30,790,(255,255,255),5); E(x-4,756,x+16,778,K,1)
L([(262,735),(330,722)],10); L([(372,722),(440,742)],10); L([(352,775),(338,832),(362,838)],6)
P([(288,862),(345,874),(425,846),(400,896),(340,908)],(255,255,255),5); L([(345,874),(343,906)],3); L([(385,862),(380,900)],3)
P([(285,846),(350,836),(415,842),(350,856)],(60,40,30),3)
# bucket of beach sand
P([(500,1290),(690,1290),(665,1480),(525,1480)],(70,120,190)); P([(508,1290),(560,1235),(620,1222),(682,1290)],(238,208,146)); T(595,1360,'BEACH',38,(255,255,255),3)
P([(455,1110),(540,1130),(600,1240),(560,1262),(470,1200)],(38,120,126)); E(555,1225,615,1285,(232,182,138),6)
# clock + meter
E(110,110,330,330,(252,246,228),9); d.pieslice(q(130,130,310,310),-90,150,fill=(206,46,38)); R(200,82,240,112,K,1)
for a in range(0,360,30): L([(220+84*math.cos(math.radians(a)),220+84*math.sin(math.radians(a))),(220+98*math.cos(math.radians(a)),220+98*math.sin(math.radians(a)))],5)
L([(220,220),(220+72*math.cos(math.radians(150)),220+72*math.sin(math.radians(150)))],9); R(100,345,340,410,K,1,8); T(220,360,'YEAR 12',42,(255,255,255))
for i,c in enumerate([(92,160,92),(190,190,80),(240,190,50),(232,120,44),(206,46,38)]): d.pieslice(q(690,120,970,400),180+36*i,216+36*i,fill=c,outline=K,width=5*S)
d.pieslice(q(770,200,890,320),180,360,fill=(233,222,196),outline=K,width=5*S); a=math.radians(-28); L([(830,260),(830+118*math.cos(a),260+118*math.sin(a))],10); E(814,244,846,276,K,1)
R(690,345,970,410,(200,44,36),1,8); T(830,360,'DAMAGE 8',42,(255,255,255))
T(540,1580,'HE USED BEACH SAND',74,(255,255,255),8); T(540,1675,'IN YOUR VILLA.',74,(250,206,52),8)
im.resize((1080,1920),Image.LANCZOS).save(os.path.join(H,'clock_meter_sample_2026-12-21.png'))
