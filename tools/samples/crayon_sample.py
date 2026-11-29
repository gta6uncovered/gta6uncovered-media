import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
random.seed(3)
W,H=1920,1080
img=Image.new('RGB',(W,H),(246,240,226))
# paper grain
px=img.load()
for _ in range(220000):
    x,y=random.randrange(W),random.randrange(H); v=random.randint(-14,6); r,g,b=px[x,y]; px[x,y]=(r+v,g+v,b+v)
d=ImageDraw.Draw(img)
def crayon_line(p1,p2,col,w=7,n=4):
    for i in range(n):
        j=lambda: random.uniform(-2.5,2.5)
        steps=int(math.dist(p1,p2)/6)+2
        pts=[(p1[0]+(p2[0]-p1[0])*t/steps+j(),p1[1]+(p2[1]-p1[1])*t/steps+j()) for t in range(steps+1)]
        d.line(pts,fill=tuple(max(0,c-random.randint(0,25)) for c in col),width=max(2,w-i*2),joint='curve')
def crayon_circle(c,r,col,w=6):
    for k in range(3):
        pts=[(c[0]+(r+random.uniform(-2,2))*math.cos(a/40*2*math.pi),c[1]+(r+random.uniform(-2,2))*math.sin(a/40*2*math.pi)) for a in range(42)]
        d.line(pts,fill=col,width=w-k)
def stickman(x,y,col=(40,40,45),s=1.0,arm_up=False):
    crayon_circle((x,y-170*s),38*s,col)
    crayon_line((x,y-132*s),(x,y-20*s),col)
    crayon_line((x,y-20*s),(x-40*s,y+70*s),col); crayon_line((x,y-20*s),(x+40*s,y+70*s),col)
    crayon_line((x,y-100*s),(x-55*s,y-(150 if arm_up else 50)*s),col); crayon_line((x,y-100*s),(x+60*s,y-160*s if arm_up else y-55*s),col)
    d.ellipse([x-12*s,y-180*s,x-4*s,y-172*s],fill=col); d.ellipse([x+6*s,y-180*s,x+14*s,y-172*s],fill=col)
# tower (Burj-like generic stepped tower)
base=(1450,900)
for i,(w,h) in enumerate([(260,150),(200,140),(150,130),(100,120),(60,110),(24,90)]):
    top=base[1]-sum(hh for _,hh in [(260,150),(200,140),(150,130),(100,120),(60,110),(24,90)][:i+1])
    bot=top+h
    col=(70,110,170)
    crayon_line((base[0]-w/2,bot),(base[0]-w/2,top),col); crayon_line((base[0]+w/2,bot),(base[0]+w/2,top),col); crayon_line((base[0]-w/2,top),(base[0]+w/2,top),col)
crayon_line((150,900),(1800,900),(110,150,80),9)
stickman(520,800,s=1.4,arm_up=True)
f=ImageFont.truetype('/home/claude/gta6uncovered-media/tools/fonts/'+__import__('os').listdir('/home/claude/gta6uncovered-media/tools/fonts')[0],78)
d.text((120,90),"How much did it REALLY cost",font=f,fill=(30,30,35))
d.text((120,185),"to build the world's tallest tower?",font=f,fill=(30,30,35))
f2=ImageFont.truetype('/home/claude/gta6uncovered-media/tools/fonts/'+__import__('os').listdir('/home/claude/gta6uncovered-media/tools/fonts')[0],120)
d.text((640,420),"$1.5B?",font=f2,fill=(200,60,50))
img=img.filter(ImageFilter.SMOOTH)
img.save('/home/claude/crayontest/sample.png')
