import subprocess
W="/home/user/cabana-visul-muntilor-media/2026-12/viral/materiale-iarna/"
shots=[("noapte_lumini_brazi.mp4",0.0,3.4,"c_hook2.png",-1),
       ("noapte_fatada_ninsoare.mp4",1.3,3.6,None,0),
       ("noapte_terasa_foisor.mp4",0.8,3.8,"c_mid.png",0.6),
       ("noapte_lumini_brazi.mp4",6.3,3.2,None,0),
       ("zi_panorama.mp4",5.0,4.2,"c_dim.png",0.6),
       ("zi_pan_1.mp4",1.5,3.6,None,0),
       ("noapte_terasa_foisor.mp4",8.9,3.3,"c_end.png",0.5)]
X=0.6
a=[];f=[];n=0
for i,(src,ss,d,ov,ts) in enumerate(shots):
    a+=["-ss",str(ss),"-t",str(d),"-i",W+src]
    f.append(f"[{n}:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,fps=30,setsar=1,trim=0:{d},setpts=PTS-STARTPTS[v{i}]"); n+=1
    if ov:
        a+=["-loop","1","-t",str(d),"-i",ov]
        f.append(f"[{n}:v]format=rgba"+("" if ts<0 else f",fade=t=in:st={ts}:d=0.6:alpha=1")+f"[t{i}];[v{i}][t{i}]overlay=0:0:shortest=1[w{i}]"); n+=1
    else: f.append(f"[v{i}]null[w{i}]")
cur="w0"; off=0
for i in range(1,len(shots)):
    off+=shots[i-1][2]-X
    f.append(f"[{cur}][w{i}]xfade=transition=fade:duration={X}:offset={off:.2f}[x{i}]"); cur=f"x{i}"
total=off+shots[-1][2]
f.append(f"[{cur}]fade=t=out:st={total-0.8:.2f}:d=0.8,format=yuv420p[vout]")
a+=["-i","piano.wav"]
f.append(f"[{n}:a]atrim=0:{total},afade=t=in:d=0.3,afade=t=out:st={total-1.5:.2f}:d=1.5,loudnorm=I=-16[aout]")
subprocess.run(["ffmpeg","-v","error","-y"]+a+["-filter_complex",";".join(f),"-map","[vout]","-map","[aout]","-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-movflags","+faststart","../viral_iarna_v3.mp4"],check=True)
print(total)
