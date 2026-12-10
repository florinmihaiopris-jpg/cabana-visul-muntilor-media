import subprocess,os
X="/tmp/claude-0/-home-user-cabana-visul-muntilor-media/c8c2a9a3-2610-58b7-b9b3-0a5b8adc5a3a/scratchpad/wt/x/"
R="/home/user/cabana-visul-muntilor-media/"
M=R+"2026-11/promo/materiale/"
ENC=["-an","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-r","30"]
def run(a): subprocess.run(["ffmpeg","-v","error","-y"]+a,check=True)
def ov(chain,ovs):
    s=chain; last="b"
    for k,o in enumerate(ovs): s+=f";[{last}][{k+1}:v]overlay=0:0[o{k}]"; last=f"o{k}"
    return s,last
def vid(out,src,ss,d,speed=1.0,cf="scale=1080:1920",ovs=[],extra=""):
    chain=f"[0:v]trim=0:{d*speed},setpts=PTS/{speed},{cf},fps=30,setsar=1{extra}[b]"
    s,last=ov(chain,ovs); a=["-ss",str(ss),"-i",src]
    for o in ovs: a+=["-i",o]
    run(a+["-filter_complex",s,"-map",f"[{last}]","-t",str(d)]+ENC+[out])
def img(out,src,d,ovs=[],zoom=0.07,fx=0.5,fy=0.5,extra=""):
    n=round(d*30)
    chain=f"[0:v]scale=-2:3840,crop=2160:3840:(iw-2160)*{fx}:(ih-3840)*{fy},zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,setsar=1{extra}[b]"
    s,last=ov(chain,ovs); a=["-loop","1","-t",str(d),"-i",src]
    for o in ovs: a+=["-i",o]
    run(a+["-filter_complex",s,"-map",f"[{last}]","-frames:v",str(n)]+ENC+[out])
os.makedirs("seg",exist_ok=True); segs=[]
def add(fn,*a,**k):
    o=f"seg/{len(segs):02d}.mp4"; fn(o,*a,**k); segs.append(o)
plasa=R+"2026-11/poze-reale/plasa/plasa_c.mp4"
add(vid,plasa,0.0,1.7,ovs=["h1.png"])
add(vid,plasa,3.5,1.7,speed=1.6,ovs=["h2.png"])
add(vid,X+"19784309-uhd_2160_3836_24fps.mp4",0,1.3,speed=1.5,ovs=["t_noapte.png"])
add(vid,X+"3878212-uhd_3840_2160_30fps.mp4",0,1.0,speed=2.0,cf="scale=-2:1920,crop=1080:1920:350:0")
add(vid,X+"17111784_2794_1440_30fps.mp4",2,1.0,speed=4.0,cf="scale=-2:1920,crop=1080:1920")
add(vid,M+"dimineata_cabana.mp4",1.5,1.3,speed=1.5,ovs=["t_dim.png"])
add(img,R+"listari/poze/04-bucatarie-sufragerie.jpg",1.2,ovs=["t_14.png"],fx=0.6)
add(img,R+"2026-11/poze-reale/iulia/iulia_1.jpg",1.0,fy=0.3)
add(vid,M+"terasa_soare.mp4",3,1.0,speed=1.5)
add(vid,M+"cascada_valul_miresei.mp4",0,1.5,ovs=["t_casc.png"])
add(img,M+"pietrele_albe_1.jpg",1.0,ovs=["t_piet.png"])
add(img,M+"pietrele_albe_2.jpg",0.9,ovs=["t_piet.png"])
add(img,R+"2026-11/poze-reale/toamna/drona-verticala.jpg",1.2,zoom=0.1)
add(img,R+"2026-11/poze-reale/toamna/cabana-intre-brazi.jpg",2.8,ovs=["end.png","end2.png"],zoom=0.04,fy=0.35,extra=",eq=brightness=-0.1")
open("list.txt","w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
