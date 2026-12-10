import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/florinmihaiopris-jpg/cabana-visul-muntilor-media/'
W,H=1080,1920; FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GOLD=(240,196,92)
def run(c): subprocess.run(c,check=True)
def cover(src,out,crop_top=0.0,scale=1.25,fit=False):
    im=Image.open(R+src).convert('RGB'); w,h=im.size
    if fit:
        tw,th=int(W*scale),int(H*scale)
        r=max(tw/w,th/h); bg=im.resize((int(w*r)+1,int(h*r)+1)).filter(ImageFilter.GaussianBlur(40)); bw,bh=bg.size
        bg=bg.crop(((bw-tw)//2,(bh-th)//2,(bw-tw)//2+tw,(bh-th)//2+th))
        r2=(tw*1.35)/w; fg=im.resize((int(w*r2),int(h*r2)),Image.LANCZOS); fw,fh=fg.size
        fg=fg.crop(((fw-tw)//2,0,(fw-tw)//2+tw,fh)); bg.paste(fg,(0,int(th*0.30)-fh//2+int(th*0.08))); bg.save(out,quality=95); return
    im=im.crop((0,int(h*crop_top),w,h)); w,h=im.size
    tw,th=int(W*scale),int(H*scale); r=max(tw/w,th/h)
    im=im.resize((int(w*r)+1,int(h*r)+1),Image.LANCZOS); w,h=im.size
    l=(w-tw)//2; t=(h-th)//2; im.crop((l,t,l+tw,t+th)).save(out,quality=95)
def text_png(out,lines):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(g)
    dg.rectangle((0,int(H*0.55),W,H),fill=(0,0,0,0))
    # gradient bottom
    grad=Image.new('L',(1,H)); 
    for y in range(H): grad.putpixel((0,y),int(max(0,(y-H*0.55)/(H*0.45))*170))
    shade=Image.new('RGBA',(W,H),(0,0,0,255)); shade.putalpha(grad.resize((W,H)))
    im=Image.alpha_composite(im,shade); d=ImageDraw.Draw(im)
    y=int(H*0.70)
    for t,s,c,f in lines:
        fo=ImageFont.truetype(f,s); d.text((96,y+4),t,font=fo,fill=(0,0,0,120)); d.text((96,y),t,font=fo,fill=c+(255,)); y+=int(s*1.25)
    im.save(out)
segs=[]
def still(i,src,dur,lines,crop_top=0.0,zin=True,fit=False):
    img=f'img{i}.jpg'; txt=f'txt{i}.png'; cover(src,img,crop_top,fit=fit); text_png(txt,lines)
    n=int(dur*30); z=f"'1+0.18*on/{n}'" if zin else f"'1.18-0.18*on/{n}'"
    out=f'seg{i}.mp4'
    run(['ffmpeg','-v','error','-y','-loop','1','-i',img,'-loop','1','-i',txt,'-filter_complex',
      f"[0]scale={int(W*1.25)*2}:-1,zoompan=z={z}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30[b];[b][1]overlay,format=yuv420p",
      '-t',str(dur),'-r','30','-c:v','libx264','-crf','18','-preset','medium',out]); segs.append((out,dur))
def clip(i,src,ss,dur,lines):
    txt=f'txt{i}.png'; text_png(txt,lines); out=f'seg{i}.mp4'
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(dur),'-i',R+src,'-loop','1','-i',txt,'-filter_complex',
      f"[0]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30[b];[b][1]overlay=shortest=1,format=yuv420p",
      '-t',str(dur),'-an','-c:v','libx264','-crf','18','-preset','medium',out]); segs.append((out,dur))
still(1,'poze-editate/original/cabana-iarna-exterior.jpg',3.2,[("Iarna în Apuseni,",88,(255,255,255),FB),("doar a voastră",88,GOLD,FB),("Cabana Visul Munților · Beliș",44,(255,255,255),FS)],fit=True)
still(2,'listari/poze/12-curte-iarna-seara.jpg',2.8,[("Toată cabana",80,(255,255,255),FB),("pentru gașca ta",80,GOLD,FB),("până la 14 persoane · 5 dormitoare",44,(255,255,255),FS)],zin=False)
clip(3,'2026-11/poze-reale/plasa/plasa_c.mp4',6.5,4.2,[("Șemineu, saună",80,(255,255,255),FB),("și ciubăr cald",80,GOLD,FB),("după o zi în zăpadă",44,(255,255,255),FS)])
still(4,'poze-editate/original/iarna-brad-luminat.jpg',2.6,[("Valentine's,",80,(255,255,255),FB),("aniversări, ieșiri cu gașca",64,GOLD,FB),("ianuarie – februarie",44,(255,255,255),FS)])
still(5,'poze-editate/original/iarna-vedere-terasa.jpg',3.2,[("Beliș, Apuseni",80,(255,255,255),FB),("1h30 de Cluj",80,GOLD,FB),("Scrie-ne pe WhatsApp",48,(255,255,255),FS)],crop_top=0.07,zin=False)
# xfade chain
X=0.4; inputs=[]; 
for s,_ in segs: inputs+=['-i',s]
fc=''; prev='[0]'; off=0
for k in range(1,len(segs)):
    off+=segs[k-1][1]-X; o=f'[x{k}]'; fc+=f"{prev}[{k}]xfade=transition=fade:duration={X}:offset={off:.2f}{o};"; prev=o
total=sum(d for _,d in segs)-X*(len(segs)-1)
fc+=f"{prev}fade=t=out:st={total-0.6:.2f}:d=0.6[v]"
run(['ffmpeg','-v','error','-y',*inputs,'-i',R+'2026-11/promo/promo_v6_A.mp4','-filter_complex',fc+f";[{len(segs)}:a]atrim=0:{total:.2f},afade=t=out:st={total-1.2:.2f}:d=1.2[a]",
     '-map','[v]','-map','[a]','-c:v','libx264','-crf','20','-preset','medium','-c:a','aac','-movflags','+faststart','reclama_zapada.mp4'])
print(total)
