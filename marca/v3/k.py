from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import glob
I='#F4EBDB'; O='#E9A63C'; B='#0B0807'
def fonte(n,w=400): return TTFont(glob.glob(f'node_modules/@fontsource/{n}/files/{n}-latin-{w}-normal.woff2')[0])
def txt(s,t,capa,esp=0,cor=I):
    """curvas; altura da maiuscula = capa; origem no topo da maiuscula, borda esquerda da tinta"""
    gs=t.getGlyphSet();cm=t.getBestCmap();u=t['head'].unitsPerEm;b=BoundsPen(gs);gs[cm[ord('H')]].draw(b);k=capa/b.bounds[3];x=0;o=[];x0=None;X=0
    for i,ch in enumerate(s):
        g=gs[cm[ord(ch)]];p=SVGPathPen(gs);g.draw(p);q=BoundsPen(gs);g.draw(q)
        if q.bounds:
            x0=x+q.bounds[0] if x0 is None else x0;X=x+q.bounds[2];o.append(f'<path transform="translate({x:.1f} 0)" d="{p.getCommands()}"/>')
        x+=g.width+esp*u
    return f'<g fill="{cor}" transform="translate({-x0*k:.2f} {capa:.2f}) scale({k:.5f} {-k:.5f})">{"".join(o)}</g>',(X-x0)*k
def V(h=300,pg=I,luz=None,chao=None,w=None):
    """V = Biblia aberta em pe; o vazio entre as folhas e um facho que desce ate o chao."""
    s=h/300
    a=f'<path d="M0 10 C34 -6 70 -4 100 14 C122 96 140 190 150 300 C120 190 70 90 0 10Z" fill="{pg}"/><path d="M300 10 C266 -6 230 -4 200 14 C178 96 160 190 150 300 C180 190 230 90 300 10Z" fill="{pg}"/>'
    l=f'<path d="M116 18 L184 18 C170 90 156 190 150 268 C144 190 130 90 116 18Z" fill="{luz}"/>' if luz else ''
    c=f'<rect x="0" y="314" width="300" height="14" fill="{chao}"/>' if chao else ''
    return f'<g transform="scale({s})">{l}{a}{c}</g>'
def V2(h=300,pg=I,luz=O,folhas=1,alto=0,larg=30):
    """caixa 300x300; alto = quanto o facho passa acima das folhas"""
    s=h/300
    # folhas externas (capa) e internas, com fresta entre elas
    if folhas:
        e='<path d="M0 26 C20 6 44 0 68 4 C108 88 136 188 148 300 C112 188 64 92 0 26Z"/><path d="M80 7 C94 10 106 16 116 26 C132 106 144 200 149 292 C138 184 114 84 80 7Z"/>'
    else:
        e='<path d="M0 26 C34 -4 82 -6 116 26 C132 106 144 200 150 300 C112 188 64 92 0 26Z"/>'
    y=-alto
    l=f'<path d="M{150-larg} {26 if not alto else y} L{150+larg} {26 if not alto else y} C{150+larg*.62} 110 156 210 150 300 C144 210 {150-larg*.62} 110 {150-larg} {26 if not alto else y}Z" fill="{luz}"/>' if luz else ''
    return f'<g transform="scale({s})"><g fill="{pg}">{e}</g><g fill="{pg}" transform="translate(300 0) scale(-1 1)">{e}</g>{l}</g>'
CAS=fonte('libre-caslon-text',700); CAR=fonte('libre-caslon-text',400)
def marca(cor=I,luz=O,folhas=1):
    """V capitular + ERBO / NO CHAO. Devolve svg interno e (largura, altura)"""
    c=100;v=246;a,wa=txt('ERBO',CAS,c,.012,cor);b,wb=txt('NO CHÃO',CAS,c,.012,cor);xb=v*.815
    return f'{V2(v,pg=cor,luz=luz,folhas=folhas,larg=24)}<g transform="translate({v+10} {v*.03:.1f})">{a}</g><g transform="translate({xb:.1f} {v-c})">{b}</g>',(xb+wb,v)
def svg(inner,w,h,W,ex=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 {w+8:.0f} {h+8:.0f}" width="{W}" style="display:block;{ex}">{inner}</svg>'
