from k import *
F8=fonte('outfit',800);F6=fonte('outfit',600)
def nome(cor=N,cap=100,esp=-.008):
    a,aw,ah=txt('VERBO',F8,capa=cap,esp=esp,cor=cor);b,bw,bh=txt('NO CHÃO',F8,capa=cap,esp=esp,cor=cor)
    return f'{a}<g transform="translate(0 {cap*1.36:.0f})">{b}</g>',bw,cap*2.36
def frase(l,cor=N): return txt('A Bíblia para a vida real',F6,larg=l,cor=cor)
def logo(cor=N,mono_=None):
    """icone + nome, deitado; caixa altura 300"""
    n,w,h=nome(cor,127);
    ic=f'<g transform="scale(.75)"><clipPath id="c"><rect width="400" height="400" rx="88"/></clipPath><g clip-path="url(#c)">{cena()}</g></g>' if not mono_ else f'<g transform="translate(-14 -64) scale(.92)">{mono(cor)}</g>'
    x=344
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {x+w+12:.0f} 312" width="100%" style="display:block">{DEF}{ic}<g transform="translate({x} 0)">{n}</g></svg>',(x+w+12)/312
def pilha(cor):  # uma cor, em pe, para os videos: caixa quadrada
    a,aw,ah=txt('VERBO',F8,larg=344,cor=cor);b,bw,bh=txt('NO CHÃO',F8,larg=344,cor=cor)
    q=.60;t=332*q+20;H=t+ah+32+bh
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 352 {H+8:.0f}" width="100%" style="display:block"><g transform="translate({172-200*q} {-76*q}) scale({q})">{mono(cor)}</g><g transform="translate(0 {t})">{a}</g><g transform="translate(0 {t+ah+32:.1f})">{b}</g></svg>',352/(H+8)
def banner(W,H,sc,cx,by,tx,lw):
    """cx,by = centro do livro (x) e vinco (y); sc = escala do emblema; tx,lw = texto"""
    X=lambda u:cx+(u-200)*sc; Y=lambda v:by+(v-224)*sc
    n,w,h=nome();k=lw/w;f,fw,fh=frase(lw)
    th=h*k+44*k*1.25+fh; ty=H/2-th/2
    hz=Y(262)
    sx,sy=X(200),Y(152)
    hal=''.join(f'<circle cx="{sx}" cy="{sy}" r="{r*sc}" fill="#FFF0A8" opacity="{o}"/>' for r,o in ((330,.16),(230,.22),(155,.34),(105,.5)))
    nuv=lambda x,y,s,o:f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity="{o}"><rect x="0" y="20" width="420" height="26" rx="13"/><rect x="90" y="0" width="230" height="30" rx="15"/><rect x="180" y="42" width="330" height="20" rx="10"/></g>'
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="display:block">{DEF}<defs>
<linearGradient id="sk" x1="0" y1="0" x2="1" y2=".55"><stop offset="0" stop-color="#FFF9EA"/><stop offset=".42" stop-color="#FFEFC6"/><stop offset=".72" stop-color="#FFD067"/><stop offset="1" stop-color="#FFB13B"/></linearGradient>
<linearGradient id="h1" x1="0" x2="1"><stop offset="0" stop-color="#FFDDA0"/><stop offset="1" stop-color="#FF9E37"/></linearGradient><linearGradient id="h2" x1="0" x2="1"><stop offset="0" stop-color="#FFBE66"/><stop offset="1" stop-color="#F67C1D"/></linearGradient>
<linearGradient id="h3" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#FA8A25"/><stop offset="1" stop-color="#D94A0C"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#sk)"/>{hal}<circle cx="{sx}" cy="{sy}" r="{70*sc}" fill="#FFFBE0"/>
<path d="M0 {hz+122*sc} C{W*.18} {hz+92*sc} {W*.34} {hz+112*sc} {W*.50} {hz+52*sc} S{W*.80} {hz-58*sc} {W} {hz-26*sc} V{H} H0Z" fill="url(#h1)"/>
<path d="M0 {hz+142*sc} C{W*.16} {hz+126*sc} {W*.38} {hz+132*sc} {W*.54} {hz+62*sc} S{W*.86} {hz-24*sc} {W} {hz+4*sc} V{H} H0Z" fill="url(#h2)"/>
<path d="M0 {hz+168*sc} C{W*.20} {hz+158*sc} {W*.42} {hz+150*sc} {W*.57} {hz+82*sc} S{W*.88} {hz+6*sc} {W} {hz+34*sc} V{H} H0Z" fill="url(#h3)"/>
<g transform="translate({cx-200*sc} {by-224*sc}) scale({sc})"><path d="M197 303 C198 318 242 322 256 336 C274 356 220 370 178 390 C110 422 20 520 -40 960 L330 960 C286 560 334 430 332 366 C330 322 216 318 203 303Z" fill="url(#cam)"/>{espelho(FOL,"#BF430A")}{espelho(PAG,"url(#pg)")}</g>
<g transform="translate({tx} {ty}) scale({k})">{n}</g><g transform="translate({tx} {ty+h*k+44*k*1.25})">{f}</g></svg>'''
    return s
if __name__=='__main__':
    from PIL import Image
    g('yt.png',banner(2560,1440,1.42,1765,742,600,660),2560,1440)
    g('fb.png',banner(1640,924,1.12,1190,470,150,560),1640,924)
    g('av.png',f'<div style="width:1080px">{icone(0)}</div>',1080,1080)
    b=Image.open('yt.png').convert('RGB');S=Image.new('RGB',(1600,2115),(60,60,60))
    S.paste(b.resize((1600,900)),(0,0));S.paste(b.crop((0,508,2560,932)).resize((1600,265)),(0,905));S.paste(b.crop((507,508,2053,932)),(0,1175))
    f=Image.open('fb.png').convert('RGB');S.paste(f.resize((890,501)),(0,1608));S.paste(f.crop((0,158,1640,766)).resize((700,259)),(900,1608))
    a=Image.open('av.png').convert('RGB')
    for x,n in ((920,210),(1150,98),(1270,48),(1340,28)): S.paste(a.resize((n,n),3),(x,1890))
    S.save('v.jpg')
