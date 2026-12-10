import os
from build_lib import *
W="/home/user/cabana-visul-muntilor-media/2026-12/viral/materiale-iarna/"
up="scale=1080:1920:flags=lanczos,unsharp=5:5:0.6"
segs=[]
def add(fn,*a,**k):
    o=f"seg2/{len(segs):02d}.mp4"; fn(o,*a,**k); segs.append(o)
os.makedirs("seg2",exist_ok=True)
add(vid,W+"noapte_lumini_brazi.mp4",0,2.2,cf=up,ovs=["w_h1.png"])
add(vid,W+"noapte_fatada_ninsoare.mp4",1.2,1.6,cf=up,ovs=["w_h2.png"])
add(vid,plasa,0.0,1.6,ovs=["w_h3.png"])
add(vid,plasa,3.5,1.4,speed=1.6)
add(vid,W+"noapte_terasa_foisor.mp4",1.0,2.0,speed=1.3,cf=up,ovs=["w_foisor.png"])
add(vid,W+"noapte_lumini_brazi.mp4",6.5,1.4,speed=1.3,cf=up)
add(vid,W+"zi_panorama.mp4",6,1.8,speed=1.5,cf=up,ovs=["w_dim.png"])
add(vid,W+"zi_pan_1.mp4",2,1.3,speed=1.3,cf=up)
add(img,R+"listari/poze/04-bucatarie-sufragerie.jpg",1.1,ovs=["w_14.png"],fx=0.6)
add(img,R+"2026-11/poze-reale/iulia/iulia_1.jpg",1.0,fy=0.3)
add(vid,W+"noapte_fatada_ninsoare.mp4",4.3,2.7,cf=up,ovs=["w_end.png","w_end2.png"],extra=",eq=brightness=-0.06")
open("list2.txt","w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
