import random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
G='#FFB84D'; C='#F6EEDD'; P='#0A090D'; T='#15110D'; D='#B25E0C'   # D = ouro escuro, para fundo claro
F={k:TTFont(f) for k,f in dict(pf='PlayfairDisplay-Bold.woff2',ab='ArchivoBlack-Regular.ttf',ah='AtkinsonHyperlegibleNext-Bold.ttf').items()}
def texto(s,f,w=None,h=None,esp=0,cor=C):
    """Texto em CURVAS, na proporcao da fonte (sem esticar). Devolve svg com o canto da tinta em 0,0 e (largura, altura)."""
    t=F[f];gs=t.getGlyphSet();cm=t.getBestCmap();x=0;out=[];u=t['head'].unitsPerEm;x0=y1=None;X1=0;y0=0;caps=None
    kern={}
    for ch in s:
        g=gs[cm[ord(ch)]];p=SVGPathPen(gs);g.draw(p);b=BoundsPen(gs);g.draw(b)
        if b.bounds:
            a=b.bounds; x0=x+a[0] if x0 is None else x0; X1=x+a[2]; y1=max(y1 or -9e9,a[3]); y0=min(y0,a[1]); out.append(f'<path transform="translate({x:.0f} 0)" d="{p.getCommands()}"/>')
        x+=g.width+esp*u
    capa=t['OS/2'].sCapHeight or 700; W=X1-x0; k=(w/W) if w else h/capa
    return f'<g fill="{cor}" transform="translate({-x0*k:.2f} {capa*k:.2f}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>',W*k,capa*k
def rasga(w,h,s=3,a=5,passo=9):
    r=random.Random(s);n=int(w/passo);y=0;top=[];bot=[]
    def lado(base,sg):
        o=[];v=0
        for i in range(n+1): v=max(-1,min(1,v*.72+r.uniform(-.75,.75)));o.append((i*w/n,base+sg*(a/2+v*a/2)))
        return o
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in lado(0,1)+lado(h,-1)[::-1])+'Z'
def simbolo(pg=C,cruz=G,som=None,base=200):
    """Biblia aberta de frente; a haste da cruz e o vinco do livro e desce ATE O CHAO (o Verbo no chao). Caixa 240 x 200."""
    som=som or pg
    e=lambda sx:f'<g transform="translate(120 0) scale({sx} 1)"><path d="M14 92 C36 66 72 62 116 70 L116 158 C74 150 38 154 14 180Z" fill="{pg}"/><path d="M14 188 C38 163 74 159 116 167 L116 177 C74 169 38 173 14 199Z" fill="{som}"/></g>'
    return e(1)+e(-1)+f'<path d="M113 0h14v36h32v14h-32V{base}h-14V50H81V36h32z" fill="{cruz}"/>'
def nome(cor=C,tira=G,ink=T,mono=False):
    """VERBO + NO CHAO, mesma largura (600), proporcao natural das letras."""
    v,w,h=texto('VERBO','pf',w=600,esp=.012,cor=cor)
    if mono:
        n,nw,nh=texto('NO CHÃO','ab',w=600,esp=.05,cor=cor); return f'{v}<g transform="translate(0 {h+52:.1f})">{n}</g>',h+52+nh
    n,nw,nh=texto('NO CHÃO','ab',w=520,esp=.02,cor=ink); H=nh+58
    return f'{v}<g transform="translate(0 {h+20:.1f})"><path d="{rasga(600,H)}" fill="{tira}"/><g transform="translate(40 {36})">{n}</g></g>',h+20+H
def pilha(cor=C,cruz=G,tira=G,ink=T,mono=False,som=None):
    n,h=nome(cor,tira,ink,mono); k=1.62; sh=200*k; H=sh+26+h
    return f'<svg viewBox="-6 -4 612 {H+12:.0f}" xmlns="http://www.w3.org/2000/svg"><g transform="translate({300-120*k} 0) scale({k})">{simbolo(cor,cruz,som)}</g><g transform="translate(0 {sh+26})">{n}</g></svg>',H
def deitado(cor=C,cruz=G,tira=G,ink=T):
    n,h=nome(cor,tira,ink); k=h/200
    return f'<svg viewBox="-4 -6 {240*k+656:.0f} {h+12:.0f}" xmlns="http://www.w3.org/2000/svg"><g transform="scale({k:.4f})">{simbolo(cor,cruz)}</g><g transform="translate({240*k+48:.1f} 0)">{n}</g></svg>',(240*k+656)/(h+12)
def avatar():
    k=1.27; y=300-200*k
    return f'''<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="g" cx=".5" cy=".3" r=".62"><stop offset="0" stop-color="#9a6322"/><stop offset=".38" stop-color="#3a2413"/><stop offset=".75" stop-color="#120c0c"/><stop offset="1" stop-color="#08070b"/></radialGradient></defs><rect width="400" height="400" fill="url(#g)"/><g transform="translate({200-120*k} {y}) scale({k})">{simbolo(base=212)}</g><g transform="translate(0 304)"><path d="{rasga(400,120,s=8,a=7,passo=11)}" fill="{G}"/></g></svg>'''
CSS='@font-face{font-family:AH;src:url(AtkinsonHyperlegibleNext-Bold.ttf)}@font-face{font-family:PF;src:url(PlayfairDisplay-Bold.woff2)}*{margin:0;box-sizing:border-box}svg{display:block}'
