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

A1=[("Faci anii",92,WH,FB),("anul ăsta?",92,GOLD,FB),("Sărbătorește-i altfel",48,WH,FS)]
A2=[("Toată cabana,",84,WH,FB),("doar pentru gașca ta",76,GOLD,FB),("până la 14 persoane",46,WH,FS)]
A3=[("Ziua: zăpadă",84,WH,FB),("și aer de munte",84,GOLD,FB),("Beliș, Apuseni",46,WH,FS)]
A4=[("Seara: ciubăr cald,",78,WH,FB),("saună și șemineu",78,GOLD,FB),("tortul îl aduceți voi",46,WH,FS)]
A5=[("Scrie-ne în DM",84,WH,FB),("„ANIVERSARE”",84,GOLD,FB),("1h30 de Cluj · Cabana Visul Munților",42,WH,FS)]
build('reel_aniversare_15dec',[seg('a',1,'noapte_ninsoare_lumini.mp4',3.0,3.0,A1),seg('a',2,'noapte_intrare.mp4',1.0,2.6,A2),
  seg('a',3,'zi_brazi.mp4',0.5,2.8,A3),seg('a',4,'zi_scari_terasa.mp4',1.8,2.8,A4),seg('a',5,'noapte_ninsoare_brazi.mp4',3.5,3.2,A5)])
