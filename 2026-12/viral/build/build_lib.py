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
plasa=R+"2026-11/poze-reale/plasa/plasa_c.mp4"
