"""FREE prototype (PIL + ffmpeg): silent 10 s 'same column, two sands' test. Format card C15, 21 Dec 2026.
Own drawing and topic; only the shell (one test, two halves, no voice, labels at the end) is the proven part.
Year counter is illustrative: Mohamed must check the engineering before anything is published."""
import random, subprocess, os, math
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); W_,H_=1080,1920; FPS=24; DUR=10
F=lambda s:ImageFont.truetype(FONT,s)
FONT=next(p for p in [os.path.join(H,'../fonts',f) for f in sorted(os.listdir(os.path.join(H,'../fonts'))) if 'mal' not in f.lower() and 'arab' not in f.lower() and f.endswith('.ttf') and ('Bold' in f or 'Anton' in f or 'Black' in f)]+['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'])
rnd=random.Random(4)
SPECK=[(rnd.random(),rnd.random(),rnd.randint(3,9),rnd.randint(-14,14)) for _ in range(420)]
def mix(a,b,t): return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def column(d,cx,bad,t):
    w,top,bot=300,470,1500; x0=cx-w//2
    # footing + slab
    d.rectangle((cx-225,bot,cx+225,bot+120),fill=(150,152,155)); d.rectangle((cx-225,bot,cx+225,bot+14),fill=(176,178,180))
    d.rectangle((cx-245,top-90,cx+245,top),fill=(160,162,165)); d.rectangle((cx-245,top-90,cx+245,top-76),fill=(188,190,192))
    base=(184,186,187) if not bad else (190,182,164)
    d.rectangle((x0,top,x0+w,bot),fill=base); d.rectangle((x0+w-34,top,x0+w,bot),fill=mix(base,(0,0,0),.14))
    for u,v,r,s in SPECK:
        X=x0+8+u*(w-50);Y=top+8+v*(bot-top-16);d.ellipse((X,Y,X+r,Y+r),fill=tuple(c+s for c in base))
        if bad and s>9: d.ellipse((X,Y,X+4,Y+4),fill=(255,255,255))
    # x-ray window showing the cage
    wx0,wx1,wy0,wy1=x0+38,x0+w-52,top+130,bot-130
    d.rounded_rectangle((wx0,wy0,wx1,wy1),18,fill=mix(base,(60,64,72),.62),outline=(40,44,50),width=5)
    r=ease((t-.15)/.6) if bad else 0
    steel=mix((112,140,170),(178,74,22),r)
    for y in range(wy0+45,wy1-20,82): d.rectangle((wx0+16,y,wx1-16,y+10),fill=mix(steel,(0,0,0),.2))
    for i in range(4):
        x=wx0+30+i*(wx1-wx0-60)/3; g=9+9*r
        d.rectangle((x-g,wy0+5,x+g,wy1-5),fill=steel); d.rectangle((x-g,wy0+5,x-g+5,wy1-5),fill=mix(steel,(255,255,255),.35))
        if r>.15:
            rr=random.Random(i)
            for k in range(int(26*r)):
                yy=rr.uniform(wy0+15,wy1-30); s=rr.uniform(6,20)*r; d.ellipse((x-g-s/2,yy,x-g+s,yy+s*1.3),fill=(140,52,14) if k%2 else (206,104,38))
    if bad:
        c=ease((t-.38)/.4)
        for j,(sx,sy) in enumerate([(.12,.2),(.9,.32),(.1,.55),(.88,.7),(.14,.82)]):
            rr=random.Random(j+9);x=x0+sx*w;y=top+sy*(bot-top)-70;pts=[(x,y)]
            for _ in range(int(11*c)): x+=rr.uniform(-15,15);y+=rr.uniform(14,26);pts.append((x,y))
            if len(pts)>1: d.line(pts,fill=(28,20,16),width=int(4+6*c),joint='curve')
        s=ease((t-.6)/.2)
        if s>0:   # concrete cover breaks off
            for j,(yy,h) in enumerate([(760,210),(1120,180)]):
                fall=s*s*(1480-yy-h/2)
                P=[(x0,yy),(x0+34,yy+20),(x0+38,yy+h*.6),(x0+20,yy+h),(x0,yy+h-15)]
                d.polygon(P,fill=(112,56,28))
                a=s*1.3+j; mx,my=x0-20*s-40*s*(j+.5),yy+h/2+fall
                Q=[((px-x0-18)*1.5,(py-yy-h/2)*.7) for px,py in P]
                d.polygon([(mx+qx*math.cos(a)-qy*math.sin(a),my+qx*math.sin(a)+qy*math.cos(a)) for qx,qy in Q],fill=mix(base,(0,0,0),.12),outline=(60,52,44))
def ctext(d,x,y,s,size,fill,box=None):
    f=F(size);b=d.textbbox((0,0),s,font=f);w=b[2]-b[0];h=b[3]-b[1]
    if box: d.rounded_rectangle((x-w/2-26,y-18,x+w/2+26,y+h+22),16,fill=box)
    d.text((x-w/2-b[0],y-b[1]),s,font=f,fill=fill)
def frame(t):
    im=Image.new('RGB',(W_,H_),(242,240,234));d=ImageDraw.Draw(im)
    d.rectangle((0,1620,W_,H_),fill=(214,190,146)); d.rectangle((0,1620,W_,1632),fill=(188,162,118))
    d.line((540,370,540,1615),fill=(205,202,194),width=5)
    column(d,280,True,t); column(d,800,False,t)
    ctext(d,540,150,'SAME COLUMN. DIFFERENT SAND.',48,(24,28,34))
    yr=int(round(20*ease(t/.82))); ctext(d,540,250,f'YEAR {yr}',62,(255,255,255),(24,28,34))
    e=t>.82
    ctext(d,280,1665,'BEACH SAND',46,(255,255,255) if e else (40,36,30),(200,44,36) if e else (232,214,178))
    ctext(d,800,1665,'WASHED SAND',46,(255,255,255) if e else (40,36,30),(34,140,76) if e else (232,214,178))
    if e: ctext(d,540,1775,'Salt in the sand rusts the steel. Rust swells.',38,(40,36,30))
    return im
if __name__=='__main__':
    frame(1).save(os.path.join(H,'with_vs_without_sample_2026-12-21.png'))
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-','-c:v','libx264','-crf','24','-pix_fmt','yuv420p',os.path.join(H,'with_vs_without_motion_2026-12-21.mp4')],stdin=subprocess.PIPE)
    n=FPS*DUR
    for i in range(n): p.stdin.write(frame(min(1,i/(n*.9))).resize((720,1280),Image.LANCZOS).tobytes())
    p.stdin.close();p.wait()
