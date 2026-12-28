from ava import *
from PIL import Image
import numpy as np
def motor(q,esc,W=300,y=112):
    f=Image.open(q).convert('RGBA'); l=Image.open('uma_cor.png').convert('RGBA'); a=np.asarray(l).copy()
    if esc: a[...,:3]=(236,232,250)
    l=Image.fromarray(a).convert('RGBa').resize((W,round(l.height*W/l.width)),3).convert('RGBA'); l.putalpha(l.getchannel('A').point(lambda v:int(v*.85))); base=f.copy(); f.alpha_composite(l,((1080-W)//2,y)); return f.convert('RGB'),l,base
def lum(a):
    a=np.asarray(a.convert('RGB'),float)/255;a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);return a@[.2126,.7152,.0722]
for q,e in (('q1.png',1),('q2.png',1),('q3.png',1),('q4.png',0)):
    r,l,b=motor(q,e); r.save('v_'+q); s=(slice(112,112+l.height),slice(390,690)); A=lum(b)[s];N=lum(r)[s];m=np.asarray(l.getchannel('A'))>190
    c=((np.maximum(A,N)+.05)/(np.minimum(A,N)+.05))[m]; print(q,'pior quarto',round(float(np.percentile(c,25)),1))
b=Image.open('yt.png').convert('RGB'); b.crop((0,508,2560,932)).save('desk.png'); b.crop((507,508,2053,932)).save('mob.png')
m,(w,h)=marca(); mc,_=marca(cor='#1A110C',luz='#C27A14')
font="@font-face{font-family:C;src:url(node_modules/@fontsource/libre-caslon-text/files/libre-caslon-text-latin-400-normal.woff2)}"
perfil=lambda d,f:f'<div style="display:flex;gap:18px;margin-top:16px;align-items:center"><img src=av.png style="width:{d}px;border-radius:50%"><div style="font:700 {f}px Arial">VERBO NO CHÃO<div style="font:{f*.5}px Arial;color:#aaa;margin-top:7px">@verbonochao</div></div></div>'
dk='background:#0f0f0f;border-radius:14px;padding:18px;color:#fff'
H=f'''<style>{font}*{{margin:0;box-sizing:border-box}}body{{width:1600px;background:#E9E3D8;padding:36px;font:23px C;color:#1A110C}}.l{{display:flex;gap:22px;align-items:flex-start}}p{{margin:12px 0 26px}}.v{{width:286px;border-radius:10px;display:block}}</style>
<div class=l><div><img src=yt.png style="width:1528px;display:block;border-radius:14px"><p>Banner inteiro, como aparece na TV</p></div></div>
<div class=l><div><div style="{dk};width:1060px"><img src=desk.png style="width:1024px;border-radius:12px;display:block">{perfil(124,36)}</div><p>YouTube no computador</p></div><div><div style="{dk};width:446px"><img src=mob.png style="width:410px;border-radius:10px;display:block">{perfil(86,26)}</div><p>YouTube no celular</p></div></div>
<div class=l><div style="background:{B};border-radius:14px;width:600px;height:330px;display:grid;place-items:center">{svg(m,w,h,470)}</div><div style="background:#F4EBDB;border-radius:14px;width:480px;height:330px;display:grid;place-items:center">{svg(mc,w,h,370)}</div><div style="{dk};width:404px;height:330px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:center"><img src=av.png style="width:210px;border-radius:50%"><div style="display:flex;flex-direction:column;gap:16px;align-items:center"><img src=av.png style="width:98px;border-radius:50%"><img src=av.png style="width:48px;border-radius:50%"><img src=av.png style="width:28px;border-radius:50%"></div></div></div><p>Logo em fundo escuro, em fundo claro, e a foto de perfil nos tamanhos reais</p>
<div class=l><img class=v src=v_q1.png><img class=v src=v_q2.png><img class=v src=v_q3.png><img class=v src=v_q4.png><img src=fb.png style="width:296px;border-radius:10px;display:block"></div><p style="margin-bottom:0">Dentro dos vídeos, em uma cor só (simulação). À direita, a capa do Facebook</p>'''
g('board.png',H,1600,2500)
