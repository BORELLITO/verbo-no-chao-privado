from m import *
FR='A Bíblia para a vida real'
def cena(W,H,k,fora=True,tv=True,bl=820,dy=0):
    c=W/2; cy=H/2+dy
    def im(f,iw,x,oy,horiz,op=1,ex=''):
        sc=iw*k/1080; return f'<div style="position:absolute;left:{c+x*k}px;top:{cy-oy*sc}px;width:{iw*k}px;height:{1920*sc}px;opacity:{op};background:url({f}) 0 0/100% 100%;{ex};mix-blend-mode:lighten;-webkit-mask-image:linear-gradient(90deg,{horiz}),linear-gradient(transparent 17%,#0006 20%,#000 25%,#000 44%,#0008 50%,transparent 56%);-webkit-mask-composite:source-in"></div>'
    fx=f'''<div style="position:absolute;left:{c-1300*k}px;top:{cy-232*k}px;width:{640*k}px;height:{470*k}px;background:url(homens.png) 0 0/{860*k}px auto;filter:sepia(.3) brightness(.82);mix-blend-mode:lighten;-webkit-mask-image:linear-gradient(90deg,transparent 2%,#000 14%,#000 50%,transparent 66%),linear-gradient(transparent 0,#000 12%,#000 74%,transparent 98%);-webkit-mask-composite:source-in"></div>'''
    dt,r=deitado(); t,tw,th=texto(FR,'ah',w=(bl-20),cor=C)
    bh=bl/r*k; g=''
    if tv:
        y=cy+330*k; q='<span style="opacity:.45;margin:0 34px">|</span>'
        g=f'''<svg style="position:absolute;left:0;top:{y}px" width="{W}" height="{H-y+20}" viewBox="0 0 {W} {H-y+20}"><defs><linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="#7a4d17"/><stop offset=".5" stop-color="{G}"/><stop offset="1" stop-color="#7a4d17"/></linearGradient></defs><defs><linearGradient id="v" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#08070a" stop-opacity="0"/><stop offset=".4" stop-color="#08070a" stop-opacity="0"/><stop offset="1" stop-color="#08070a" stop-opacity=".78"/></linearGradient></defs><path d="{rasga(W,H-y+60,s=4,a=16,passo=17)}" fill="url(#t)"/><path d="{rasga(W,H-y+60,s=4,a=16,passo=17)}" fill="url(#v)"/></svg><div style="position:absolute;left:0;width:100%;top:{y+96*k}px;text-align:center;font:{50*k}px AH;letter-spacing:.06em;color:{T};white-space:nowrap">DORES DA VIDA{q}FORA DO CONTEXTO{q}HISTÓRIAS DA BÍBLIA</div>'''
    return f'''<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#08070a"><div style="position:absolute;inset:0;background:conic-gradient(from 180deg at 50% -12%,transparent 0,transparent 0),radial-gradient(ellipse 15% 95% at 50% -8%,#e0a04a4d 0,#c98a3a26 50%,transparent 100%),radial-gradient(ellipse 34% 50% at 50% 50%,#5a3913 0,#2a1a0d 55%,transparent 100%)"></div>
{fx if fora else ''}{im('paulo.png',760,640,720,'transparent 16%,#000 30%,#000 88%,transparent 100%') if fora else ''}
{im('cristo.png',660,-905,680,'transparent 3%,#000 18%,#000 58%,transparent 88%')}
{im('saulo.png',740,205,630,'transparent 22%,#000 46%,#000 72%,transparent 92%')}
{g}<div style="position:absolute;left:{c-460*k}px;top:{cy-230*k}px;width:{920*k}px;height:{460*k}px;background:radial-gradient(ellipse,#0a070599 0,#0a070566 45%,transparent 72%)"></div>
<div style="position:absolute;left:{c-bl/2*k}px;top:{cy-(bl/r+34+th)/2*k}px;width:{bl*k}px">{dt}<svg style="margin:{34*k}px 0 0 {10*k}px;overflow:visible" width="{(bl-20)*k}" viewBox="0 0 {tw:.0f} {th:.0f}">{t}</svg></div></div>'''
