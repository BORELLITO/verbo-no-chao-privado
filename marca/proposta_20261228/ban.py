from lib import *
def banner(s,W,H,k=1.0,fora=True,dy=0):
    cy=H/2+dy; c=W/2
    def im(f,iw,x,oy,rad):   # rad: elipse visivel, em % da largura/altura do quadro
        sc=iw*k/1080; return f'<div style="position:absolute;left:{c+x*k}px;top:{cy-oy*sc}px;width:{iw*k}px;height:{1920*sc}px;background:url({f}) 0 0/100% 100%;-webkit-mask-image:radial-gradient(ellipse {rad},#000 45%,transparent 100%),linear-gradient(transparent 17%,#000 22%,#000 44%,transparent 55%);-webkit-mask-composite:source-in"></div>'
    pw=470*k; sc=pw/900
    foto=f'''<div style="position:absolute;left:{c-1250*k}px;top:{cy-196*k}px;transform:rotate(-2deg);filter:drop-shadow(0 14px 26px #000c)"><div style="width:{pw}px;height:{768*sc}px;background:url(fora.png) {-88*sc}px {-370*sc}px/{1080*sc}px {1920*sc}px;clip-path:polygon(.4% 4.6%,97.2% .4%,100% 94.7%,3% 99%)"></div><svg viewBox="0 0 400 78" style="position:absolute;left:{-10*k}px;top:{256*k}px;width:{428*k}px;transform:rotate(-1.5deg)"><path d="{rasga(400,76,s=9,a=6,n=22)}" fill="{C}"/><text x="200" y="53" font-family="AB" font-size="38" text-anchor="middle" fill="{T}" textLength="372" lengthAdjust="spacingAndGlyphs">O QUE O TEXTO DIZ?</text></svg></div>''' if fora else ''
    return f'''<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(ellipse 46% 62% at 50% 50%,#4a2f12 0,#1a110c 55%,#070609 100%)">
{im('paulo.png',800,560,760,'52% 26% at 56% 40%') if fora else ''}
{im('cristo.png',720,-915,660,'50% 21% at 44% 35%')}
{im('saulo.png',800,130,640,'36% 19% at 60% 33.5%')}{foto}
<div style="position:absolute;left:{c-400*k}px;top:{cy-168*k}px;width:{800*k}px"><div style="filter:drop-shadow(0 6px 24px #000a)">{deitado(s)}</div>
<div style="font:{47*k}px AH;color:{C};text-align:center;margin-top:{16*k}px;white-space:nowrap;text-shadow:0 2px 14px #000">A Bíblia explicada para a vida real</div></div></div>'''
