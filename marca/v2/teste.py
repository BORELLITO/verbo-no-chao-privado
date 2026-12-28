# mesmo tratamento do motor (motores/nucleo/render.py linhas 32 a 34 e nucleo.css: 252 px em 414,84, opacidade .8)
from PIL import Image,ImageDraw; import numpy as np
def motor(png,escuro):
    lg=Image.open(png).convert('RGBA')
    if lg.width!=1254: lg=lg.resize((1254,1254),3)
    if escuro: a=np.asarray(lg).copy();a[a[...,:3].max(2)<110,:3]=(236,232,250);lg=Image.fromarray(a)
    n=round(lg.width*.1);c=Image.new('RGBA',(lg.width+2*n,)*2);c.alpha_composite(lg,(n,n));return c.convert('RGBa').resize((252,252),Image.LANCZOS).convert('RGBA')
def poe(q,png,escuro):
    f=Image.open(q).convert('RGBA');l=motor(png,escuro);l.putalpha(l.getchannel('A').point(lambda v:int(v*.8)));f.alpha_composite(l,(414,84));return f.convert('RGB')
def lum(a):
    a=np.asarray(a,float)/255;a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);return a@[.2126,.7152,.0722]
Q=[('q1.png',True,'DORES'),('q2.png',True,'HISTÓRIAS'),('q3.png',True,'FORA escuro'),('q4.png',False,'FORA claro')]
L=[('/home/claude/verbo-no-chao-privado/assets/vnc_logo.png','ATUAL'),('../marca/logo_B.png','VERSÃO 1'),('assinatura.png','VERSÃO 2')]
if __name__=='__main__':
    S=Image.new('RGB',(4*330,3*330),(30,30,30))
    for j,(p,n) in enumerate(L):
        for i,(q,e,m) in enumerate(Q):
            r=poe(q,p,e); S.paste(r.crop((375,45,705,375)),(i*330,j*330))
            base=lum(Image.open(q).convert('RGB'))[84:336,414:666]; now=lum(r)[84:336,414:666]; al=np.asarray(motor(p,e).getchannel('A'))>200
            # contraste da pior quarta parte dos pixels do logo contra o fundo local
            hi=np.maximum(base,now)+.05;lo=np.minimum(base,now)+.05;c=(hi/lo)[al]; print(n,m,'pior quarto',round(float(np.percentile(c,25)),1),'mediana',round(float(np.median(c)),1))
    S.save('teste.png')
