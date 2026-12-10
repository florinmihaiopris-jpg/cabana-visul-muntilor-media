import numpy as np, wave
sr=44100; bpm=66; beat=60/bpm; T=24
out=np.zeros(int(sr*(T+4)))
def note(f,t,d=3.5,v=0.25):
    n=int(sr*d); x=np.arange(n)/sr
    env=np.exp(-x*1.6)*(1-np.exp(-x*200))
    s=sum(a*np.sin(2*np.pi*f*k*x+0.3*k) for k,a in [(1,1),(2,.42),(3,.18),(4,.08),(5,.04)])
    s+=0.3*np.sin(2*np.pi*f*1.003*x)
    i=int(t*sr); out[i:i+n]+=v*env*s[:len(out)-i]
def hz(m): return 440*2**((m-69)/12)
# Am  F  C  G  (low triads + gentle arpeggio)
prog=[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]]
mel=[76,72,69,71, 72,69,65,67, 67,64,60,62, 71,67,62,64]
t=0;bar=4*beat;k=0
while t<T:
    ch=prog[k%4]
    note(hz(ch[0]-12),t,5,0.22)
    for j,m in enumerate(ch[1:]): note(hz(m),t+j*beat*0.5,4,0.10)
    for j in range(4):
        if k>=1: note(hz(mel[(k%4)*4+j]),t+j*beat,3,0.13 if j==0 else 0.09)
    t+=bar;k+=1
# pad
x=np.arange(len(out))/sr
out+=0.015*np.sin(2*np.pi*hz(57)*x)*(0.6+0.4*np.sin(2*np.pi*0.1*x))
out/=np.max(np.abs(out))*1.15
w=wave.open("piano_raw.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
