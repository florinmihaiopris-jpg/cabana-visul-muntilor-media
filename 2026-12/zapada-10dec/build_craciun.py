import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GOLD=(240,196,92); WH=(255,255,255); MUS='../../2026-11/promo/promo_v6_A.mp4'
def run(c): subprocess.run(c,check=True)
def text_png(out,lines):
    grad=Image.new('L',(1,H))
    for y in range(H): grad.putpixel((0,y),int(max(0,(y-H*0.55)/(H*0.45))*175))
    im=Image.new('RGBA',(W,H),(0,0,0,255)); im.putalpha(grad.resize((W,H))); d=ImageDraw.Draw(im); y=int(H*0.70)
    for t,s,c,f in lines:
        fo=ImageFont.truetype(f,s); d.text((90,y+4),t,font=fo,fill=(0,0,0,130)); d.text((90,y),t,font=fo,fill=c+(255,)); y+=int(s*1.25)
    im.save(out)
def seg(name,i,src,ss,dur,lines):
    t=f'tmp_{name}_t{i}.png'; o=f'tmp_{name}_s{i}.mp4'; text_png(t,lines)
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(dur),'-i','surse/'+src,'-loop','1','-i',t,'-filter_complex',
     f"[0]scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.08,fps=30,setsar=1[b];[b][1]overlay=shortest=1,format=yuv420p",
     '-t',str(dur),'-an','-c:v','libx264','-crf','18','-preset','medium',o]); return (o,dur)
def build(name,segs,X=0.4):
    ins=[]; [ins.extend(['-i',s]) for s,_ in segs]; fc=''; prev='[0]'; off=0
    for k in range(1,len(segs)):
        off+=segs[k-1][1]-X; fc+=f"{prev}[{k}]xfade=transition=fade:duration={X}:offset={off:.2f}[x{k}];"; prev=f'[x{k}]'
    T=sum(d for _,d in segs)-X*(len(segs)-1)
    fc+=f"{prev}fade=t=in:d=0.3,fade=t=out:st={T-0.6:.2f}:d=0.6[v];[{len(segs)}:a]atrim=0:{T:.2f},afade=t=out:st={T-1.2:.2f}:d=1.2[a]"
    run(['ffmpeg','-v','error','-y',*ins,'-i',MUS,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','20','-preset','medium','-c:a','aac','-movflags','+faststart',name+'.mp4'])
    print(name,T)



P='../../2026-11/poze-reale/iarna/'
def pseg(name,i,img,dur,lines):
    t=f'tmp_{name}_t{i}.png'; o=f'tmp_{name}_s{i}.mp4'; text_png(t,lines); n=int(dur*30)
    run(['ffmpeg','-v','error','-y','-loop','1','-i',P+img,'-loop','1','-i',t,'-filter_complex',
     f"[0]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='1+0.07*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,eq=contrast=1.04:saturation=1.08,setsar=1[b];[b][1]overlay=shortest=1,format=yuv420p",
     '-t',str(dur),'-an','-c:v','libx264','-crf','18','-preset','medium',o]); return (o,dur)
C1=[("Moșul a găsit drumul",80,WH,FB),("spre Beliș",80,GOLD,FB)]
C2=[("Luminile sunt aprinse,",78,WH,FB),("focul arde",78,GOLD,FB)]
C3=[("Brazii s-au îmbrăcat",78,WH,FB),("singuri în alb",78,GOLD,FB),("zăpadă adevărată, filmată la noi",42,WH,FS)]
C4=[("Crăciun fericit",92,GOLD,FB),("din Apuseni!",92,WH,FB),("Sărbători liniștite, cu cei dragi",44,WH,FS)]
build('story_craciun_1',[seg('c',1,'noapte_ninsoare_lumini.mp4',0.5,3.0,C1),seg('c',2,'noapte_intrare.mp4',0.5,2.6,C2),
  seg('c',3,'zi_brazi.mp4',0.5,2.8,C3),seg('c',4,'noapte_ninsoare_brazi.mp4',2.0,3.6,C4)])
D1=[("Noi am pus",80,WH,FB),("lemne pe foc",80,GOLD,FB)]
D2=[("Voi puneți-vă",80,WH,FB),("o dorință",80,GOLD,FB)]
D3=[("Crăciun fericit",92,GOLD,FB),("și un an bun!",92,WH,FB),("cu drag, de la Visul Munților",42,WH,FS)]
build('story_craciun_2',[pseg('d',1,'semineu_craciun.jpg',3.2,D1),pseg('d',2,'cabana_noaptea.jpg',3.0,D2),pseg('d',3,'curte_noaptea.jpg',3.8,D3)])
