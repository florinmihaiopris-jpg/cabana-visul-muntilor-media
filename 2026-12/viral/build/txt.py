from PIL import Image,ImageDraw,ImageFont
F="/usr/share/fonts/opentype/inter/Inter-Black.otf"
FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
def card(out,lines,y=300,size=88,font=F,box=False,sub=None):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(font,size)
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); x=(1080-w)/2; yy=y+i*int(size*1.18)
        if box:
            d.rounded_rectangle([x-28,yy-10,x+w+28,yy+size+18],18,fill=(255,255,255,240))
            d.text((x,yy),l,font=f,fill=(20,20,20))
        else:
            d.text((x,yy),l,font=f,fill="white",stroke_width=9,stroke_fill="black")
    im.save(out)
#card("h1.png",["O plasă DEASUPRA","șemineului"],y=330,size=92)
#card("h2.png",["și toată cabana","e doar a voastră"],y=330,size=84)
#card("t_noapte.png",["noaptea, stele","printre brazi"],y=330,size=80)
#card("t_dim.png",["dimineața, la cafea"],y=330,size=80)
#card("t_14.png",["până la 14 prieteni"],y=330,size=80)
#card("t_casc.png",["Cascada Vălul Miresei","în apropiere"],y=330,size=74)
#card("t_piet.png",["Pietrele Albe","în apropiere"],y=330,size=80)
#card("t_sauna.png",["saună + ciubăr","incluse o zi"],y=330,size=80)
#card("end.png",["Cabana Visul Munților","Beliș · 55 km de Cluj"],y=560,size=72)
#card("end2.png",["Scrie-ne pe WhatsApp"],y=1250,size=70,font=FB,box=True)
