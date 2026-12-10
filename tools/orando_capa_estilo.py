import sys,numpy as np,cv2
import os;os.chdir('/tmp/vncp')
from PIL import Image,ImageDraw,ImageFilter,ImageFont
FONT="assets/fonts/AtkinsonHyperlegibleNext-Bold.ttf"
GOLD=(239,205,125);WHITE=(246,246,244)
W,H=1080,1920
def build(png,tag,out):
    bgr=cv2.imread(png);bgr=cv2.resize(bgr,(W,H))
    # remove logo queimado (topo) e desfoca a faixa da legenda
    tm=np.zeros((H,W),np.uint8);tm[70:340,390:690]=255
    bgr=cv2.inpaint(bgr,tm,15,cv2.INPAINT_TELEA)
    bl=cv2.GaussianBlur(bgr,(0,0),40).astype(float)
    yy=np.linspace(0,1,H)[:,None]
    band=np.clip(1-np.abs((yy-0.50)/0.17),0,1);band=np.clip(band*3,0,1)[...,None]
    a=bgr.astype(float)*(1-band)+bl*band
    a=a*(1-0.28*np.exp(-((yy-0.50)/0.16)**2))[...,None]
    a=a*(1-0.45*np.clip(1-yy/0.16,0,1)**1.5)[...,None]
    img=Image.fromarray(cv2.cvtColor(a.clip(0,255).astype('uint8'),cv2.COLOR_BGR2RGB)).convert('RGBA')
    lg=Image.open('assets/vnc_logo.png').convert('RGBA');s=190/lg.width*1.0
    lg=lg.resize((190,int(lg.height*190/lg.width)),Image.LANCZOS)
    img.alpha_composite(lg,((W-lg.width)//2,70))
    d=ImageDraw.Draw(img)
    f1=ImageFont.truetype(FONT,164);f2=ImageFont.truetype(FONT,122);f3=ImageFont.truetype(FONT,68)
    def ctr(t,f,y,c):
        w=d.textlength(t,font=f);d.text(((W-w)/2+3,y+4),t,font=f,fill=(0,0,0,150));d.text(((W-w)/2,y),t,font=f,fill=c)
    ctr("ORANDO",f1,730,GOLD);ctr("COM O VERBO",f2,905,GOLD)
    y=1070
    for ln in tag: ctr(ln,f3,y,WHITE);y+=82
    img.convert('RGB').save(out,quality=93)
build('/tmp/ov/f4_22.jpg',['Para quem carrega','uma mágoa que não passa.'],'/tmp/ov2/capa4.jpg')
build('/tmp/ov/f5_18.jpg',['Para quem tem medo','do amanhã.'],'/tmp/ov2/capa5.jpg')
ims=[Image.open(p).convert('RGB').resize((324,576)) for p in ['publicacao/orando/capa_1.jpg','publicacao/orando/capa_2.jpg','/tmp/ov2/capa4.jpg','/tmp/ov2/capa5.jpg']]
s=Image.new('RGB',(324*4,576));[s.paste(im,(324*i,0)) for i,im in enumerate(ims)];s.save('/tmp/ov2/folha.jpg')
