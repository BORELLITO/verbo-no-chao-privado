from ban import *
import subprocess
def g(n,h,w,H,tr=False):
    open('x.html','w').write(f'<style>{CSS}</style>'+h); subprocess.run(['python3','shot.py','x.html',n,str(int(w)),str(int(H))]+(['t'] if tr else []),check=True)
if __name__=='__main__':
    g('yt.png',cena(2560,1440,1),2560,1440)
    g('fb.png',cena(1640,924,.9,fora=False,tv=False,bl=800),1640,924)
    g('av.png',f'<div style="width:1080px">{avatar()}</div>',1080,1080)
    for n,kw in dict(principal={},claro=dict(cor=T,cruz=D),assinatura=dict(cor=T,cruz=T,mono=True)).items():
        s,H=pilha(**kw); open(f'{n}.svg','w').write(s); m=1254; w=m*600/max(H,600)*.96
        g(f'{n}.png',f'<div style="width:{m}px;height:{m}px;display:grid;place-items:center"><div style="width:{w}px">{s}</div></div>',m,m,True)
    d,r=deitado(); open('deitado.svg','w').write(d); g('deitado.png',f'<div style="width:1800px">{d}</div>',1800,1800/r+2,True)
