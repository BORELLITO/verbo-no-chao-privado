from ban import *
import subprocess,base64
def g(n,h,w,H,tr=False): 
    open('x.html','w').write(f'<style>{CSS}</style>'+h); subprocess.run(['python3','shot.py','x.html',n,str(w),str(H)]+(['t'] if tr else []),check=True)
for n,S in (('A',sA),('B',sB)):
    g(f'yt_{n}.png',banner(S(),2560,1440),2560,1440)
    g(f'fb_{n}.png',banner(S(),1640,720,.96,fora=False),1640,720)
    g(f'av_{n}.png',f'<div style="width:1080px">{avatar(S())}</div>',1080,1080)
    g(f'logo_{n}.png',f'<div style="width:1200px;padding:0">{pilha(S())}</div>',1200,1200,True)
    g(f'logoclaro_{n}.png',f'<div style="width:1200px">{pilha(S(**CLARO),cor=T)}</div>',1200,1200,True)
    g(f'deitado_{n}.png',f'<div style="width:1920px">{deitado(S())}</div>',1920,600,True)
