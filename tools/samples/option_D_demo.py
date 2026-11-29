from PIL import Image, ImageDraw, ImageFont
import subprocess, math
src=Image.open('/home/claude/imagine_test.jpg').convert('RGB')
W,H=1080,1920; F=30; N=8*F
font='/home/claude/gta6uncovered-media/tools/fonts/ab.ttf'
big=ImageFont.truetype(font,92); mid=ImageFont.truetype(font,64)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','demo.mp4'],stdin=subprocess.PIPE)
def ease(t): return 1-(1-t)**3
sw,sh=src.size
for i in range(N):
    t=i/N; e=ease(min(1,t*1.2))
    # zoom from full frame to lower tank region
    z=1+0.55*e; cw,ch=sw/z,sh/z
    cx=sw/2+ (sw*0.02)*e; cy=sh/2+(sh*0.22)*e
    cx=min(max(cx,cw/2),sw-cw/2); cy=min(max(cy,ch/2),sh-ch/2)
    box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
    fr=src.crop(tuple(int(b) for b in box)).resize((W,H),Image.LANCZOS)
    d=ImageDraw.Draw(fr)
    def word(s,y,f,col,t0):
        if t*8<t0: return
        a=min(1,(t*8-t0)/0.25)
        tw=d.textlength(s,font=f); x=(W-tw)/2
        d.text((x,y),s,font=f,fill=col,stroke_width=10,stroke_fill='black')
    word('WHAT IF',260,big,'white',0.2)
    word('YOUR ROOF',370,big,'#FFE135',0.7)
    word('FILLED A TANK',480,big,'white',1.2)
    if t*8>3.5:
        word('UNDERGROUND?',590,big,'#FFE135',3.5)
    if t*8>5.2:
        word('5,000 L  =  $ ?',1500,mid,'white',5.2)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
