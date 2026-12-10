from PIL import Image,ImageDraw,ImageFont,ImageFilter
FS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; FL="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def soft(out,lines,y,sizes,fonts):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); sh=Image.new("RGBA",(1080,1920),(0,0,0,0))
    d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh); yy=y
    for l,s,f in zip(lines,sizes,fonts):
        ft=ImageFont.truetype(f,s); w=d.textlength(l,font=ft); x=(1080-w)/2
        ds.text((x+2,yy+3),l,font=ft,fill=(0,0,0,200)); d.text((x,yy),l,font=ft,fill="white"); yy+=int(s*1.35)
    sh=sh.filter(ImageFilter.GaussianBlur(8))
    g=Image.new("RGBA",(1080,1920),(0,0,0,0)); gd=ImageDraw.Draw(g)
    top=y-140; bot=yy+120
    for r in range(top,bot):
        e=min(r-top,bot-r)/120; gd.line([(0,r),(1080,r)],fill=(0,0,0,int(120*min(1,e))))
    Image.alpha_composite(Image.alpha_composite(g,sh),im).save(out)
soft("c_hook.png",["A nins la Beliș."],1380,[76],[FS])
soft("c_mid.png",["o cabană întreagă, doar pentru voi"],1420,[50],[FL])
soft("c_dim.png",["dimineața, liniște"],1420,[54],[FL])
soft("c_end.png",["Cabana Visul Munților","Beliș · până la 14 persoane","Scrie-ne pe WhatsApp"],1300,[70,46,46],[FS,FL,FL])
FB="/usr/share/fonts/opentype/inter/Inter-Black.otf"
soft("c_hook2.png",["Nu e Austria.","E Beliș, la 55 km de Cluj."],300,[110,56],[FB,FS])
