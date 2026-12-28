from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import glob,subprocess
N='#2A1A4F'; BR='#FFFDF7'; AM='#FFD24A'; LA='#FF9A2E'; TE='#F26B1D'
def fonte(n,w): return TTFont(glob.glob(f'node_modules/@fontsource/{n}/files/{n}-latin-{w}-normal.woff2')[0])
def txt(s,t,capa=None,larg=None,esp=0,cor=N):
    gs=t.getGlyphSet();cm=t.getBestCmap();u=t['head'].unitsPerEm;b=BoundsPen(gs);gs[cm[ord('H')]].draw(b);H=b.bounds[3];x=0;o=[];x0=None;X=0
    for ch in s:
        g=gs[cm[ord(ch)]];p=SVGPathPen(gs);g.draw(p);q=BoundsPen(gs);g.draw(q)
        if q.bounds: x0=x+q.bounds[0] if x0 is None else x0;X=x+q.bounds[2];o.append(f'<path transform="translate({x:.1f} 0)" d="{p.getCommands()}"/>')
        x+=g.width+esp*u
    k=larg/(X-x0) if larg else capa/H
    return f'<g fill="{cor}" transform="translate({-x0*k:.2f} {H*k:.2f}) scale({k:.5f} {-k:.5f})">{"".join(o)}</g>',(X-x0)*k,H*k
PAG='M200 224 C172 194 112 182 40 194 L28 270 C98 256 168 262 200 294Z'
FOL='M28 270 C98 256 168 262 200 294 L200 308 C168 277 98 271 25 285Z'
CAM='M197 303 C198 318 236 322 248 334 C262 350 226 362 190 372 C160 381 132 392 122 420 L262 420 C268 398 306 384 310 354 C313 322 216 318 203 303Z'
def espelho(d,f): return f'<path d="{d}" fill="{f}"/><path d="{d}" fill="{f}" transform="translate(400 0) scale(-1 1)"/>'
DEF=f'''<defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC23D"/><stop offset=".6" stop-color="#FF9A2E"/><stop offset="1" stop-color="#F9741F"/></linearGradient><linearGradient id="chao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F9821F"/><stop offset="1" stop-color="#E4550F"/></linearGradient><linearGradient id="pg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".72" stop-color="#FFF6E2"/><stop offset="1" stop-color="#FFD9A0"/></linearGradient><linearGradient id="cam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9C2"/><stop offset=".35" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient></defs>'''
def cena():  # emblema colorido, caixa 400x400
    return f'''<rect width="400" height="400" fill="url(#ceu)"/><circle cx="200" cy="158" r="150" fill="#FFE27A" opacity=".28"/><circle cx="200" cy="158" r="108" fill="#FFE27A" opacity=".42"/><circle cx="200" cy="158" r="70" fill="#FFF3B8"/>
<path d="M0 262 C90 232 150 250 200 262 C260 246 330 232 400 258 V400 H0Z" fill="url(#chao)"/>{espelho(FOL,"#C9480C")}{espelho(PAG,"url(#pg)")}<path d="{CAM}" fill="url(#cam)"/>'''
def icone(r=88,w=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" {f"width={w}" if w else ""} style="display:block">{DEF}<clipPath id="c"><rect width="400" height="400" rx="{r}"/></clipPath><g clip-path="url(#c)">{cena()}</g></svg>'
def mono(cor): # uma cor: sol, livro e caminho; caixa 344 x 330 em (28,70)
    return f'<g fill="{cor}"><path d="M200 208 C184 190 160 180 132 176 A69 69 0 0 1 268 176 C240 180 216 190 200 208Z"/>{espelho(PAG,cor)}<path d="M196 313 C198 324 236 327 246 338 C258 352 226 362 192 371 C166 378 146 386 138 402 L256 402 C262 388 300 378 304 352 C306 326 216 326 205 313Z"/></g>'
def g(n,h,w,H,tr=0):
    open('x.html','w').write('<meta charset=utf-8><style>*{margin:0}</style>'+h);subprocess.run(['python3','shot.py','x.html',n,str(int(w)),str(int(H))]+(['t'] if tr else []),check=True)
