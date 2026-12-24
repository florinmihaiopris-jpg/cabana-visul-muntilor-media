import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='./'
SCRIPT=F+'GreatVibes-Regular.ttf'; SERIF=F+'CormorantGaramond-Italic%5Bwght%5D.ttf'
src,out,W,H,ytop=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
im=Image.open(src).convert('RGB'); s=max(W/im.width,H/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
x=(im.width-W)//2; y=int((im.height-H)*ytop); im=im.crop((x,y,x+W,y+H))
im=ImageEnhance.Color(im).enhance(1.1)
# warm dark gradient top (text area) + bottom
ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov)
for yy in range(H):
    t=max(0,1-yy/(H*0.55)); b=max(0,(yy-H*0.80)/(H*0.20))
    a=int(215*t**1.3+150*b**1.5); d.line([(0,yy),(W,yy)],fill=(28,10,6,a))
im=Image.alpha_composite(im.convert('RGBA'),ov)
def gold(text,font,cx,cy,glow=True):
    m=Image.new('L',(W,H)); md=ImageDraw.Draw(m); bb=md.textbbox((0,0),text,font=font)
    px=cx-(bb[2]-bb[0])//2-bb[0]; py=cy-bb[1]; md.text((px,py),text,font=font,fill=255)
    g=Image.new('RGBA',(W,H)); gd=ImageDraw.Draw(g)
    top,bot=py+bb[1],py+bb[3]
    for yy in range(top,bot+1):
        t=(yy-top)/max(1,bot-top); c=(int(255-30*t),int(226-60*t),int(150-90*t)); gd.line([(0,yy),(W,yy)],fill=c+(255,))
    global im
    if glow:
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.8)))
        im=Image.alpha_composite(im,sh)
    g.putalpha(m); im=Image.alpha_composite(im,g); return bot
def plain(text,font,cx,cy,fill=(250,240,225)):
    global im
    l=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(l); bb=ld.textbbox((0,0),text,font=font)
    px=cx-(bb[2]-bb[0])//2-bb[0]; sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).text((px,cy+3),text,font=font,fill=(0,0,0,200))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(4))); ld.text((px,cy),text,font=font,fill=fill+(255,)); im=Image.alpha_composite(im,l)
    return cy+(bb[3]-bb[1])
k=W/1080; cx=W//2; y0=int(H*float(sys.argv[6]))
bot=gold('Crăciun fericit!',ImageFont.truetype(SCRIPT,int(150*k)),cx,y0)
# ornament line
dd=ImageDraw.Draw(im); yl=bot+int(40*k); col=(232,196,120,255)
dd.line([(cx-int(300*k),yl),(cx-int(40*k),yl)],fill=col,width=max(2,int(3*k))); dd.line([(cx+int(40*k),yl),(cx+int(300*k),yl)],fill=col,width=max(2,int(3*k)))
r=int(16*k)
for a in range(0,180,30):
    import math; dx=r*math.cos(math.radians(a)); dy=r*math.sin(math.radians(a)); dd.line([(cx-dx,yl-dy),(cx+dx,yl+dy)],fill=col,width=max(2,int(3*k)))
fs=ImageFont.truetype(SERIF,int(52*k)); fs.set_variation_by_axes([600])
yy=yl+int(45*k)
for ln in ['Liniște, căldură și oameni dragi','în jurul mesei. Vă mulțumim că','ne-ați fost alături în 2026!']:
    plain(ln,fs,cx,yy); yy+=int(66*k)
gold('Cabana Visul Munților',ImageFont.truetype(SCRIPT,int(84*k)),cx,H-int(170*k))
fb=ImageFont.truetype(SERIF,int(38*k)); fb.set_variation_by_axes([600]); plain('Beliș · Apuseni',fb,cx,H-int(70*k),(240,225,200))
# thin gold frame
ImageDraw.Draw(im).rectangle([int(28*k),int(28*k),W-int(28*k),H-int(28*k)],outline=(232,196,120,200),width=max(2,int(3*k)))
im.convert('RGB').save(out,quality=93)
