from ban import *
from PIL import Image;import numpy as np
s,r=pilha('#17102B'); g('uma_cor.png',f'<div style="width:1254px;height:1254px;display:grid;place-items:center"><div style="width:{1230*min(1,r)}px">{s}</div></div>',1254,1254,1); open('uma_cor.svg','w').write(s)
for n,c in (('claro',N),('escuro',BR)):
    l,q=logo(c); open(f'logo_{n}.svg','w').write(l); g(f'logo_{n}.png',f'<div style="width:1800px">{l}</div>',1800,1800/q+1,1)
def motor(q,esc):
    f=Image.open(q).convert('RGBA');a=np.asarray(Image.open('uma_cor.png').convert('RGBA')).copy()
    if esc:a[a[...,:3].max(2)<110,:3]=(236,232,250)
    l=Image.fromarray(a);n=125;c=Image.new('RGBA',(1504,1504));c.alpha_composite(l,(n,n));l=c.convert('RGBa').resize((252,252),3).convert('RGBA');l.putalpha(l.getchannel('A').point(lambda v:int(v*.8)));f.alpha_composite(l,(414,84));return f.convert('RGB')
for q,e in (('q1.png',1),('q2.png',1),('q3.png',1),('q4.png',0)): motor(q,e).save('v_'+q)
b=Image.open('yt.png').convert('RGB');b.crop((0,508,2560,932)).save('desk.png');b.crop((507,508,2053,932)).save('mob.png')
O="@font-face{font-family:O;font-weight:600;src:url(node_modules/@fontsource/outfit/files/outfit-latin-600-normal.woff2)}"
pf=lambda d,f:f'<div style="display:flex;gap:18px;margin-top:16px;align-items:center"><img src=av.png style="width:{d}px;border-radius:50%"><div style="font:600 {f}px O">VERBO NO CHÃO<div style="font-size:{f*.5}px;color:#aaa;margin-top:5px">@verbonochao</div></div></div>'
dk='background:#0f0f0f;border-radius:16px;padding:18px;color:#fff'
H=f'''<style>{O}*{{margin:0;box-sizing:border-box}}body{{width:1600px;background:#F1EEF6;padding:36px;font:600 22px O;color:{N}}}.l{{display:flex;gap:22px;align-items:flex-start}}p{{margin:12px 0 26px}}.v{{width:365px;border-radius:12px;display:block}}</style>
<div class=l><div style="background:#fff;border-radius:16px;width:640px;height:330px;display:grid;place-items:center"><img src=logo_claro.png style="width:540px"></div><div style="background:#17102B;border-radius:16px;width:440px;height:330px;display:grid;place-items:center"><img src=logo_escuro.png style="width:370px"></div><div style="{dk};width:404px;height:330px;display:flex;gap:24px;align-items:center;justify-content:center"><img src=av.png style="width:210px;border-radius:50%"><div style="display:flex;flex-direction:column;gap:16px;align-items:center"><img src=av.png style="width:98px;border-radius:50%"><img src=av.png style="width:48px;border-radius:50%"><img src=av.png style="width:28px;border-radius:50%"></div></div></div><p>Logo em fundo claro, em fundo escuro, e a foto de perfil nos tamanhos reais</p>
<div class=l><div><div style="{dk};width:1060px"><img src=desk.png style="width:1024px;border-radius:12px;display:block">{pf(124,36)}</div><p>YouTube no computador</p></div><div><div style="{dk};width:446px"><img src=mob.png style="width:410px;border-radius:10px;display:block">{pf(86,26)}</div><p>YouTube no celular</p></div></div>
<div class=l><div><img src=yt.png style="width:753px;border-radius:14px;display:block"><p>YouTube na TV</p></div><div><img src=fb.png style="width:753px;border-radius:14px;display:block"><p>Capa do Facebook</p></div></div>
<div class=l><img class=v src=v_q1.png><img class=v src=v_q2.png><img class=v src=v_q3.png><img class=v src=v_q4.png></div><p style="margin-bottom:0">Dentro dos vídeos, em uma cor só (simulação com o tratamento do motor)</p>'''
g('board.png',H,1600,2600)
b=Image.open('board.png').convert('RGB');a=np.asarray(b).astype(int);r=np.where((abs(a-a[-1,0]).max(2)>12).any(1))[0].max();b.crop((0,0,1600,r+36)).save('board.png');print(b.size,r)
