import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS,T=1920,1080,30,42.5;D='/home/claude/longo2/img/';K='/home/claude/longo2/mk/hd/'
f32=np.float32
def le(n): return cv2.imread(D+n+'.jpg').astype(f32)/255
def e(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def e5(x): x=np.clip(x,0,1);return x**3*(x*(6*x-15)+10)
def eo(x): x=np.clip(x,0,1);return 1-(1-x)**3
mix=lambda a,b,t:a+(b-a)*t
yy,xx=np.mgrid[0:H,0:W].astype(f32)
class Clip:
    def __init__(s,i,ini=0,vel=1,flip=False): s.c=None;s.p=f'{K}{i}.mp4';s.ini,s.vel,s.flip=ini,vel,flip;s.k=-1;s.a=None
    def __call__(s,t):
        if s.c is None: s.c=cv2.VideoCapture(s.p);s.fps=s.c.get(5);s.n=int(s.c.get(7))
        x=(s.ini+t*s.vel)*s.fps;m=s.n-2;k=int(x)%(2*m);k=k if k<m else 2*m-k   # vai e volta, sem salto
        if k!=s.k:
            if not(0<k-s.k<12): s.c.set(1,k);ok,a=s.c.read()
            else:
                for _ in range(k-s.k): ok,a=s.c.read()
            if ok:
                if a.shape[0]>a.shape[1]: h=int(a.shape[1]*9/16);y=(a.shape[0]-h)//2;a=a[y:y+h]
                s.a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA if a.shape[1]>W else cv2.INTER_CUBIC) if a.shape[1]!=W or a.shape[0]!=H else a
                if s.flip:s.a=s.a[:,::-1].copy()
            s.k=k
        return s.a.astype(f32)/255
def cam(im,cx,cy,w,rot=0,interp=cv2.INTER_CUBIC,borda=cv2.BORDER_REPLICATE,cor=0):
    k=W/w;c,s=np.cos(rot)*k,np.sin(rot)*k;M=f32([[c,-s,W/2-cx*c+cy*s],[s,c,H/2-cx*s-cy*c]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.6 else interp,borderMode=borda,borderValue=cor)
def mao(t,a=1.): return a*(3.1*np.sin(t*1.13)+1.9*np.sin(t*2.71+1)+.7*np.sin(t*5.3)),a*(2.3*np.sin(t*1.37+2)+1.4*np.sin(t*3.1)+.6*np.sin(t*6.1+1))
def luz(px,py,r,mn): d=np.hypot((xx-px)/W,(yy-py)/H*.62)/r;return (mn+(1-mn)*np.exp(-d**2*1.1))[...,None]
VIN=1-.55*np.clip(np.hypot((xx-W/2)/W*1.25,(yy-H/2)/H*1.05)-.33,0,1)[...,None]
gr=[cv2.resize(np.random.default_rng(i).normal(0,1,(H*2//3,W*2//3)).astype(f32),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]*.017 for i in range(8)]
LU=f32([.114,.587,.299])
def tela(a,b): return 1-(1-np.clip(a,0,1))*(1-np.clip(b,0,1))
def halo(a,q=.35,lim=.62):
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.clip(s-lim,0,1)/(1-lim);b=cv2.GaussianBlur(b,(0,0),7)+.7*cv2.GaussianBlur(b,(0,0),26);b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)
    return tela(a,b*q*f32([.62,.82,1.]))
def cor(a,exp=1.,sat=.8,cont=1.12): # um so olhar para filme e pintura: sombra fria, luz ambar
    a=np.clip(a*exp,0,1.3);l=(a@LU)[...,None];a=l+(a-l)*sat;l=np.clip(l,0,1);sh=(1-l)**2.2;a=a*(sh*f32([1.12,1.0,.80])+(1-sh)*f32([.80,.96,1.10]))
    a=np.clip(a,0,1);a[...,1]=np.minimum(a[...,1],np.maximum(a[...,2]*.93,a[...,0]));k=a*a*(3-2*a);return np.clip(a+(k-a)*(cont-1)*3.2-.012,0,1)
def poeira(clip,t,forca,tom=(.40,.58,.76),y0=.2,lim=.05):
    s=clip(t)@LU;s=np.clip((s-lim)/(1-lim),0,1);g=np.clip((yy/H-y0)/(1-y0),0,1)**1.1;return (s*g*forca)[...,None]*f32(tom)
def amb(x): return (x.max(2,keepdims=True)**1.1)*f32([.20,.52,.98])
def gravura(a,l,ganho=1.,pt=.08,gm=1.1): g=a.mean(2,keepdims=True);g=np.clip((g-pt)/(.90-pt),0,1)**gm;return g*f32([.50,.72,.94])*ganho*l
# ---------- silhuetas tiradas de Luyken
def sil(pts,linhas,wh,esc=2):
    m=np.zeros((wh[1]*esc,wh[0]*esc),np.uint8);cv2.fillPoly(m,[(f32(pts)*esc).astype(np.int32)],255)
    for a,b,g in linhas: cv2.line(m,tuple((f32(a)*esc).astype(int).tolist()),tuple((f32(b)*esc).astype(int).tolist()),255,int(g*esc),cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),2.2*esc);return np.clip((m.astype(f32)/255-.42)/.16,0,1)
GP=[(625,90),(690,105),(694,185),(670,196),(658,170),(652,200),(645,215),(682,238),(692,262),(740,266),(745,290),(715,332),(690,322),(674,350),(690,420),(698,465),(720,512),(705,521),(662,484),(657,500),(692,540),(727,590),(724,605),(690,634),(655,628),(688,600),(640,522),(602,472),(582,482),(580,590),(582,606),(515,610),(500,602),(545,580),(525,500),(528,440),(558,395),(553,378),(530,380),(500,332),(492,262),(495,215),(505,188),(530,173),(562,195),(572,222),(602,210),(595,190),(580,160),(610,138),(640,133),(622,118)]
GP=[((x-420)*2,(y-70)*2) for x,y in GP];GL=[((30,276),(960,470),9)];GT=[(2,268),(60,262),(140,292),(60,290)]
G=np.maximum(sil(GP,GL,(980,1150)),sil(GT,[],(980,1150)))
DP=[(615,90),(650,80),(685,95),(696,125),(686,165),(676,185),(692,205),(697,290),(692,330),(712,380),(727,410),(750,428),(748,455),(738,473),(715,471),(700,435),(670,395),(650,350),(645,310),(625,350),(608,385),(615,410),(632,455),(645,500),(663,540),(655,560),(640,580),(630,630),(600,700),(582,750),(587,770),(606,786),(535,781),(532,765),(553,745),(573,660),(580,600),(595,560),(560,566),(520,566),(485,560),(480,580),(450,600),(430,630),(400,680),(370,715),(345,747),(300,747),(305,728),(350,705),(370,650),(385,610),(420,570),(430,540),(400,546),(370,525),(360,490),(340,480),(372,440),(340,420),(330,400),(350,370),(268,366),(265,350),(340,355),(385,330),(400,305),(450,310),(480,290),(530,285),(575,260),(565,227),(500,228),(430,235),(340,240),(303,236)]+[(265,287),(210,342),(150,387),(125,407),(50,405),(42,387),(90,377),(150,370),(200,325),(250,275),(297,225),(308,203),(345,203),(440,188),(530,169),(600,164),(630,158),(614,130)]
_a=np.load('a_g.npy');_ys,_xs=np.where(_a>.5);G=np.pad(_a[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1],((8,0),(8,8)))
DV=sil(DP,[((185,535),(968,405),8)],(1080,850))
def poe(bg,m,cx,pe,alt,rot=0,fog=.0,borrao=0,pivo=None):
    h,w=m.shape;k=alt/h;c,s=np.cos(rot)*k,np.sin(rot)*k;px,py=pivo or (w/2,h);M=f32([[c,-s,cx-px*c+py*s],[s,c,pe-px*s-py*c]])
    a=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR)
    if borrao>1: n=int(borrao)|1;a=cv2.blur(a,(n,1))
    a=a[...,None];_w=cv2.resize(cv2.GaussianBlur(cv2.resize(bg*(1-a),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4),(W,H));return bg*(1-a)+_w*a*(1-cv2.GaussianBlur(a[...,0],(0,0),9)[...,None])*.62+a*(f32([.030,.028,.034])+fog*f32([.30,.45,.62]))
# ---------- Fugel vivo
F0=cv2.imread(D+'FUGEL.jpg');mg=np.zeros(F0.shape[:2],np.uint8);md=mg.copy()
_s=open("/home/claude/longo2/ab/cena.py").read();exec(_s[_s.index("def P(m,p):"):_s.index("S=3.0;big=")])
S=3.0;big=lambda a,i=cv2.INTER_LANCZOS4:cv2.resize(a,None,fx=S,fy=S,interpolation=i)
u=cv2.dilate(cv2.max(mg,md),np.ones((7,7),np.uint8));bg=cv2.inpaint(F0,u,5,cv2.INPAINT_TELEA);b2=cv2.GaussianBlur(bg,(0,0),4);q=(cv2.GaussianBlur(u,(0,0),3)/255.)[...,None];bg=(bg*(1-q)+b2*q).astype(np.uint8)
def nit(a): b=cv2.GaussianBlur(a,(0,0),2.4);return np.clip(cv2.addWeighted(a,1.22,b,-.22,0),0,255).astype(np.uint8)
_n=cv2.imread('nitidez/FUGEL.jpg').astype(f32)*.78+cv2.resize(F0,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).astype(f32)*.22;FF=cv2.resize(_n,(int(F0.shape[1]*S),int(F0.shape[0]*S)),interpolation=cv2.INTER_AREA)/255;_q=np.clip(cv2.GaussianBlur(big(u).astype(f32)/255,(0,0),7)*1.6,0,1)[...,None];FB=FF*(1-_q)+big(bg).astype(f32)/255*_q;al=lambda m:np.clip(cv2.GaussianBlur(big(m,cv2.INTER_CUBIC).astype(f32)/255,(0,0),2.2),0,1);AG,AD=[np.clip(cv2.resize(np.load(f'a_{n}.npy'),(FF.shape[1],FF.shape[0]),interpolation=cv2.INTER_LINEAR),0,1) for n in 'gd']
_l=cv2.GaussianBlur(FB@LU,(0,0),5);_y=np.mgrid[0:FB.shape[0],0:FB.shape[1]][0]/S;CEU=np.clip((_l-.24)/.12,0,1)*np.clip((345-_y)/40,0,1);CEU=cv2.GaussianBlur(CEU.astype(f32),(0,0),5)
HM=le('NGA-54340-HEEMSKERCK-CAO');FR=le('FRANCKEN-1579-DAVI-GOLIAS');RI=cv2.imread('nitidez/RIACHO.jpg').astype(f32)/255;FE=le('FETTI-NM159249-DAVI')
c={n:Clip(*a) for n,a in dict(sol=(5026,13,.9),sol2=(5026,17,.7),pog=(50947,3,1.5),pog2=(50947,8,1.9,True),fum=(1962,2,1.0),fin=(50951,5,.8),cap2=(5028,6,.7,True),fin2=(50951,3,1.3),pog4=(50947,6,1.7),bra=(4426,3.4,.9),vale=(1944,6,1.0),capim=(5028,2,.8),nuv=(4059,2,2.2),nuv2=(4059,9,1.6),agua=(51585,14,.6),vel=(1968,4,.9),pog3=(50947,14,2.2)).items()}
HZ=np.clip((430-yy)/70,0,1)[...,None]
def palco(b,t,q=1.):
    n=cor(cam(c['nuv2'](t),W/2,H*.44,W*.86),1.25,.9,1.25);b=b*.62*(1-HZ)+n*HZ
    g=np.exp(-(((xx-1020)/520)**2+((yy-420)/190)**2))[...,None]*(1-.35*(yy>430)[...,None]);return tela(b,g*q*f32([.16,.42,.78]))
def sA(t): # o gigante vem do sol
    dx,dy=mao(t,1.2);dy+=np.exp(-((t%.9)/.10))*(5+2*t)*np.cos((t%.9)*60);b=palco(cam(cor(c['sol'](t),.8,.7,1.25),W/2+dx,H/2+dy-30,W*(.90-.012*t)),t,1+.12*np.sin(t*9))
    b=b+poeira(c['pog'],t,.55,y0=.36);p=t/3.2;ph=t*np.pi*2/.9
    b=poe(b,G,mix(1120,985,p)+dx,H*1.10-abs(np.sin(ph/2))*16,mix(930,1230,e(p)),.016*np.sin(ph/2),.05)
    b=b+poeira(c['pog2'],t,.95,y0=.52);return halo(b,.55)*e(t/.5)
def sB(t): # os olhos, luz de fogo
    fl=.86+.10*np.sin(t*17)+.08*np.sin(t*29+1);dx,dy=mao(t,.8);a=cam(HM,722+dx*.2+t*5,378+dy*.2,300-24*t,interp=cv2.INTER_LANCZOS4)
    a=gravura(a,luz(1010,560,.30,.02)*fl,1.30,.16,1.35)*f32([.86,.94,1.02]);a=tela(a,amb(c['bra'](t))*.80);return halo(tela(a,poeira(c['fin'],t,.20,(.4,.5,.6),y0=-.6)),.3)
def _capim(sem,n,alt,larg=9000):
    g=np.random.default_rng(sem);m=np.zeros((H,larg),np.uint8)
    for _ in range(n):
        x=g.integers(0,larg);h=alt*g.uniform(.35,1);v=g.uniform(-.38,.25)*h;w=g.integers(3,9);u=np.linspace(0,1,14);p=np.stack([x+v*u**2,H+20-h*u],1);q=w*(1-u)[:,None]*f32([[1,0]]);cv2.fillPoly(m,[np.concatenate([p-q,(p+q)[::-1]]).astype(np.int32)],255)
    return m
CP=[cv2.blur(_capim(5,1500,430),(13,3)).astype(f32)/255,cv2.GaussianBlur(_capim(9,420,820),(0,0),9).astype(f32)/255];CP[1]=cv2.blur(CP[1],(61,1))
# pernas articuladas: corpo parado na pose de Luyken, cada perna gira no quadril em contratempo
_Y=np.mgrid[0:DV.shape[0],0:DV.shape[1]].astype(f32);_c=np.clip((_Y[0]-1112)/26,0,1);_e=np.clip((1012-_Y[1])/16,0,1)
_corpo=DV*(1-_c);_ptras=DV*np.clip((_Y[0]-1060)/20,0,1)*_e;_ptras[:1150,:900]=0;_pfren=DV*np.clip((_Y[0]-1060)/20,0,1)*(1-_e)
def corredor(ph):
    h,w=DV.shape;o=_corpo.copy();s=np.sin(ph)
    for m,(px,py),g in((_ptras,(1010,1090),-4+24*s),(_pfren,(1120,1090),6-24*s)):
        R=cv2.getRotationMatrix2D((px,py),g,1);R[1,2]-=10*max(0,s if m is _ptras else -s);o=np.maximum(o,cv2.warpAffine(m,R,(w,h)))
    return o
def sC(t): # a camera corre junto com ele
    p=t/2.45;dx,dy=mao(t*2.2,2.4);ph=t*2*np.pi/.6;b=cor(c['capim'](t),.80,.95,1.32);b=cam(b,mix(640,1270,p)+dx,H*.50+dy,W*.62);bl=cv2.blur(b,(47,1));k=np.clip((yy/H-.30)/.35,0,1)[...,None];b=b*(1-k)+bl*k
    b=b+poeira(c['pog3'],t,.45,y0=.35);x=mix(820,1010,e(p))+14*np.sin(ph/4)
    b=poe(b,corredor(ph),x,H*1.03-abs(np.sin(ph))*30,mix(820,900,p),.035*np.sin(ph)+.07,.03,9)
    x0=int(300+1500*t);a=CP[0][:,x0:x0+W][...,None]*.96;b=b*(1-a)+a*f32([.030,.045,.060]);b=b+poeira(c['pog2'],t+2,.9,y0=.50)
    x0=int(200+2700*t);a=CP[1][:,x0:x0+W][...,None]*.93;b=b*(1-a)+a*f32([.018,.024,.032]);return halo(b,.5)
def trilho(im,cx,cy,w,v): # chao corre mais que o fundo
    k=w/W;mx=cx+(xx-W/2)*k+v*(.35+1.1*yy/H);my=cy+(yy-H/2)*k;return cv2.remap(im,mx.astype(f32),my.astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def sD1(t): dx,dy=mao(t*2.4,1.6);a=trilho(FR,560+dx,935+dy,600,mix(-75,75,t/2.2));a=gravura(a,luz(960,500,.44,.05),1.12,.17,1.35);return halo(tela(a+poeira(c['pog'],t+4,.85,(.52,.60,.70),y0=.25),amb(c['bra'](t+1.2))*.38),.3)
def sD2(t): dx,dy=mao(t*1.6,1.4);a=trilho(FR,698+dx,960+dy,mix(960,1010,t/3.2),mix(100,-20,t/3.2));a=gravura(a,luz(960,450,.46,.05),1.12,.17,1.35);return halo(tela(a,amb(c['bra'](t+2.5))*.30)+poeira(c['pog2'],t+5,.95,(.52,.60,.70),y0=.32),.3)
def sE(t):
    p=e5((t-1.35)/1.9);z=mix(0,1,t/5.6);cx=mix(205,468,p)*S;cy=mix(236,262,p)*S;w=mix(372,800,p)*S*(1-.012*t);hx,hy=mao(t,2.2);cx+=hx;cy+=hy;des=(z-.5)*34*S/3
    a=cam(FB,cx-des*.2,cy,w*1.03);m=cam(CEU,cx-des*.2,cy,w*1.03)[...,None];n=cam(c['nuv'](t),W/2+30*t,H*.34,W*.64);n=n*f32([1.25,1.02,.95])*1.02+.03
    rel=np.exp(-((t-1.55)/.05)**2)+.7*np.exp(-((t-1.78)/.10)**2);ceu=a*.42+n*.72;a=a*(1-m)*.80+ceu*m*(1+1.1*rel)
    a=a+poeira(c['fum'],t+3,.20,(.52,.56,.62),y0=.45)
    for A,k,q in((AG,.7,1.0),(AD,1.35,.975)):
        f=cam(FF,cx+des*k,cy,w*q);mm=cam(A,cx+des*k,cy,w*q)[...,None];a=a*(1-mm)+f*mm*(1+.35*rel)
    a=cor(a,.98,.92,1.16)*luz(mix(980,960,p),470,mix(.55,.8,p),.25);return halo(a+poeira(c['pog'],t+9,.42,(.42,.55,.70),y0=.62),.35)
def sF(t): # a mao na agua viva
    p=e(t/2.6);dx,dy=mao(t,.8);x,y,w=mix(940,875,p)+dx*.6,mix(620,715,p)+dy*.6,mix(1500,1130,p);a=gravura(cam(RI,x,y,w),luz(960,470,.52,.10),1.08,.10,1.15)
    g=c['agua'](t);g=np.repeat((g@LU)[...,None],3,2);g=np.clip(cam(g,1050,805,880)-.42,0,1)*1.5;mk=np.clip((yy/H-.60)/.22,0,1)[...,None];return halo(tela(a,g*mk*f32([.75,.88,1.])),.5)
# ---------- a queda: boneco articulado, tempos de um corpo de verdade
def _pol(p): m=np.zeros(G.shape,np.uint8);cv2.fillPoly(m,[np.int32(p)],255);return cv2.GaussianBlur(m,(0,0),1.2).astype(f32)/255
_gy,_gx=np.mgrid[0:G.shape[0],0:G.shape[1]].astype(f32);_fx=lambda v,a,b,s=5:np.clip((v-a)/s+.5,0,1)*np.clip((b-v)/s+.5,0,1)
_cir=lambda x,y,R:np.clip((R-np.hypot(_gx-x,_gy-y))/2+.5,0,1)
LAN=G*_pol([(340,15),(376,22),(354,112),(308,222),(266,312),(243,398),(207,512),(88,872),(26,975),(2,952),(163,492),(186,415),(214,392),(300,150)])
TRO=np.maximum(G*_fx(_gy,-9,745)*(1-_pol([(330,0),(380,0),(356,112),(311,222),(268,312),(238,396),(188,418),(168,470),(190,520),(80,900),(0,990),(0,0)])),0)
TRO[500:,:238]=0;TRO=np.where((_gx<215)&(_gy>470),TRO*np.clip((505-_gy)/12,0,1),TRO).astype(f32)
COF=np.maximum(G*_fx(_gx,380,535)*_fx(_gy,640,835),_cir(450,830,54));COT=np.maximum(G*_fx(_gx,520,690)*_fx(_gy,640,835),_cir(628,830,46))
CAF=np.maximum(G*_fx(_gx,380,516)*_fx(_gy,828,1200),_cir(450,830,54));CAT=np.maximum(G*_fx(_gx,580,740)*_fx(_gy,828,1200),_cir(628,830,46))
def _T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def _R(a,x,y): c_,s_=np.cos(a),np.sin(a);return _T(x,y)@np.array([[c_,-s_,0],[s_,c_,0],[0,0,1.]])@_T(-x,-y)
TI=2.1;gr_=np.pi/180
def pose(t):
    v=max(0,t-.02);rec=11*gr_*(v/.11)*np.exp(1-v/.11)                       # a pedra acerta: a cabeca vai para tras
    psi=87*gr_*np.clip((t-.42)/.78,0,1)**1.9;psi2=87*gr_*np.clip((t-.50)/.78,0,1)**1.9   # os joelhos cedem, um depois do outro
    tau=26*gr_*np.sin(np.pi*np.clip((t-.42)/.78,0,1))
    u=np.clip((t-1.02)/(TI-1.02),0,1);th=84*gr_*(np.exp(3.1*u)-1)/(np.exp(3.1)-1);q=max(0,t-TI);th-=2.6*gr_*np.exp(-q/.13)*abs(np.sin(q*13))*(q>0)   # tomba como pendulo e assenta
    cur=15*gr_*float(e((t-.45)/.85))-9*gr_*float(e((t-TI)/.22));cam_=float(e(t/.5))*16*(1-float(e((t-.9)/.8)))
    KG=1092.;ky=KG-262*np.cos(psi)-4;hy=ky-170*np.cos(tau);hx=530+cam_-34*np.clip((t-.42)/.78,0,1)
    A=_R(-th,hx-70,KG-6)
    P=[(TRO,A@_T(hx-530,hy-660)@_R(rec-cur,530,660))]
    for C_,B_,hx0,k0,ps in((COF,CAF,455,450,psi),(COT,CAT,612,628,psi2)):
        hX=hx0+hx-530;tt_=tau*.9;kx=hX+(k0-hx0)-170*np.sin(tt_);kyy=hy+170*np.cos(tt_)
        P.append((C_,A@_T(hX-hx0,hy-660)@_R(tt_,hx0,660)));base=A if C_ is COF else A
        kp=base@np.array([kx,kyy,1.]);P.append((B_,_T(kp[0]-k0,min(kp[1],KG-12)-830)@_R(-ps,k0,830)))
    l=np.clip((t-.32)/1.05,0,1);an=66*gr_*(np.exp(2.6*l)-1)/(np.exp(2.6)-1);P.append((LAN,_T(cam_*.3,0)@_R(an,26,966)))
    return P
def corpo(b,t,cx,yg,k,fog=.03):
    a=np.zeros((H,W),f32)
    for m,M in pose(t):
        N=_T(cx,yg)@np.diag([k,k,1.])@_T(-530,-1092.)@M;a=np.maximum(a,cv2.warpAffine(m,f32(N[:2]),(W,H),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR))
    a=(a*(1-np.clip((yy-yg-4)/26,0,1)))[...,None];w=cv2.resize(cv2.GaussianBlur(cv2.resize(b*(1-a),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4),(W,H))
    return b*(1-a)+w*a*(1-cv2.GaussianBlur(a[...,0],(0,0),8)[...,None])*.62+a*(f32([.030,.028,.034])+fog*f32([.30,.45,.62]))
CP3=cv2.GaussianBlur(_capim(33,1300,250,5000),(0,0),1.6).astype(f32)/255
def sG(t):
    im=max(0,t-TI);jo=max(0,t-1.2);dx,dy=mao(t,1.3);dy+=(np.exp(-im/.17)*(im>0)*np.cos(im*48)*9+np.exp(-jo/.10)*(jo>0)*np.cos(jo*55)*3.5)
    z=mix(.90,.80,e(t/3.6));cyy=H/2-30+34*float(e((t-.9)/1.6));k0=.90/z
    b=palco(cam(cor(c['sol2'](t),.8,.7,1.25),W/2+dx,cyy+dy,W*z),t+4,1-.35*float(e((t-2.3)/1.6)))
    b=b+poeira(c['pog'],t+6,.42,y0=.36);yg=938-40*float(e((t-.9)/1.6))-dy*.7;b=corpo(b,t,1060-dx*.6,yg,.735*k0)
    x0=int(700+dx*1.5);ba=CP3[:,x0:x0+W][...,None]*.95;b=b*(1-ba)+ba*f32([.020,.028,.040])
    return halo(b+poeira(c['pog2'],t+1,.55,y0=.50),.5)
GRD=[np.clip(.5+cv2.resize(np.random.default_rng(50+i).normal(0,.5,(H//5,W//5)).astype(f32),(W,H),interpolation=cv2.INTER_CUBIC)*.35,0,1) for i in range(3)]
def nuvem(a,t): # poeira do tombo: nasce no chao, sobe, enche o quadro e vira a passagem para o rosto de Davi
    q=t-(20.7+1.2)
    if 0<q<1.6: m=np.exp(-((xx-1040)/(120+260*eo(q/1.2)))**2-((yy-930)/(40+70*eo(q/1.2)))**2)*np.exp(-q/.6)*np.clip(q/.10,0,1);a=tela(a,poeira(c['fin2'],q,1.,(.40,.58,.76),y0=-.8)*m[...,None]*.9)
    q=t-(20.7+TI)
    if 0<q<4.6:
        g=eo(q/2.2);m=np.exp(-((xx-mix(700,900,g))/(220+1500*g))**2-((yy-mix(950,620,g))/(70+760*g))**2);n=np.clip(q/.16,0,1)*(1-e((q-1.5)/3.0))
        f_=(c['pog4'](q)@LU)*.85+(c['fin2'](q+2)@LU)*.75;f_=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(f_,0,1),(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),5.5),(W,H),interpolation=cv2.INTER_CUBIC);f_=np.clip(f_*(.80+.40*GRD[int(q*FPS*.5)%3]),0,1);a=tela(a,(f_*m*n)[...,None]*f32([.21,.35,.50]))
    return a
def sH(t):
    p=e(t/7.2);dx,dy=mao(t,.9);a=cam(FE,mix(1600,1450,p)+dx,mix(930,925,p)+dy,mix(1560,1010,p));lx=mix(1500,760,eo(t/3.2));a=np.clip(a*1.12,0,1)**1.06*luz(lx,470,.52,.045)*e((t+.9)/1.5)
    a=cor(a,1.04,.96,1.08);b=cv2.GaussianBlur(cv2.resize(c['bra'](t*.35+3),(W//2,H//2)),(0,0),1.6);return halo(tela(tela(a,cv2.resize(b,(W,H))*.16*f32([.9,1.5,1.2])),poeira(c['vel'],t,.17,(.6,.62,.66),y0=-.7)),.3)
def sH2(t):
    p=eo(t/3.6);dx,dy=mao(t,.7);a=cam(FE,mix(1345,1325,p)+dx*.5,mix(905,898,p)+dy*.5,mix(770,690,p));a=np.clip(a*1.10,0,1)**1.08*luz(mix(820,700,p),mix(520,500,p),.46,.05)
    a=cor(a,1.02,.94,1.08);b=cv2.GaussianBlur(cv2.resize(amb(c['bra'](t*.35+5)),(W//2,H//2)),(0,0),2.2);return halo(tela(a,cv2.resize(b,(W,H))*.20),.3)
_ad=np.load('a_d.npy');_y,_x=np.where(_ad>.5);DP2=np.pad(_ad[_y.min():_y.max()+1,_x.min():_x.max()+1],((8,0),(8,8)))
CP2=cv2.GaussianBlur(_capim(21,900,300,5000),(0,0),2.2).astype(f32)/255
def sI(t): # Davi parado, contra o sol, antes da luta
    p=t/6.4;dx,dy=mao(t,.9);b=cor(c['cap2'](t),.84,1.,1.28);z=mix(.95,.84,e(p));b=cam(b,mix(W/2,W/2+60,p)+dx,H/2+dy-15,W*z);k=.95/z
    b=poe(b,DP2,mix(1175,1165,p)-dx*.6,H*mix(.93,.98,p)-dy*.6,600*k,.004*np.sin(t*1.1),.02);x0=int(400+22*t);a=CP2[:,x0:x0+W][...,None]*.94;b=b*(1-a)+a*f32([.022,.032,.045]);return halo(b+poeira(c['fin'],t+2,.22,(.35,.52,.70),y0=.3),.6)
HOR=int(H*.292)
def sJ(t):
    dx,dy=mao(t,.6);k=1/(.97-.006*t);b=cam(cor(c['vale'](t),1.0,.95,1.22),W/2+dx,H/2+dy,W/k);y=(HOR-H/2-dy)*k+H/2;b=poe(b,G,W/2+(1330-W/2)*k,y+4,215*k,0,.05);b=poe(b,DP2,W/2+(560-W/2)*k,y+4,96*k,0,.05);return halo(b,.55)
f=lambda n,s:ImageFont.truetype({'P':'pf.ttf','A':'/home/claude/longo2/AtkinsonHyperlegibleNext-Bold.ttf','L':'/home/claude/longo2/Lora-Variable.ttf'}[n],s)
def texto(ls,fo,y,esp,cor=(255,255,255),som=.8,trk=0):
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
    for i,l in enumerate(ls):
        if trk:
            tw=sum(d.textlength(z,font=fo)+trk for z in l)-trk;x=W/2-tw/2
            for z in l: d.text((x,y+i*esp),z,font=fo,fill=255,anchor='lm');x+=d.textlength(z,font=fo)+trk
        else: d.text((W/2,y+i*esp),l,font=fo,fill=255,anchor='mm')
    A=np.asarray(im).astype(f32)/255;s=cv2.GaussianBlur(cv2.dilate(A,np.ones((5,5))),(0,0),10);return f32(cor)[::-1]/255,A[...,None],(np.clip(s*1.3,0,som)[...,None])
import json;CAP=[(x,y,l) for x,y,l in json.load(open('cap.json'))]
C=[(a,b,texto(l,f('A',58),972 if len(l)==1 else 938,70)) for a,b,l in CAP]
TT=texto(['DAVI E GOLIAS'],f('P',118),505,0,(250,240,220),.35,26);TS=texto(['Por que só ele correu para o gigante?'],f('L',50),628,0,(236,214,170),.5,2);TM=texto(['VERBO NO CHÃO  ·  HISTÓRIA NO CHÃO'],f('A',27),405,0,(236,214,170),.4,7)
def cola(a,X,o): co,m,s=X;m=m*o;return a*(1-s*o)*(1-m)+co*m
Q=[(0,3.0,sA),(3.0,4.5,sB),(4.5,6.9,sC),(6.9,9.0,sD1),(9.0,12.3,sD2),(12.3,17.7,sE),(17.7,20.7,sF),(20.7,24.0,sG),(24.0,27.3,sH),(27.3,30.9,sH2),(30.9,36.6,sI),(36.6,42.5,sJ)]
FUS={6:.36,8:1.7,10:.9,11:1.2}
CH={3.0:(.55,.16),4.5:(.45,.16),12.3:(.50,.18),20.7:(.34,.10)}      # clarao quente no corte
VR=[(6.9,1),(9.0,-1)]                                             # chicote: borrao dos dois lados do corte
def passagem(a,t):
    for q,(g,d) in CH.items():
        if t>=q and t<q+5*d: a=tela(a,f32([.45,.75,1.])*g*np.exp(-(t-q)/d)*(.55+.45*np.exp(-(((xx-W*.5)/900)**2+((yy-H*.42)/520)**2))[...,None]))
    for q,_ in VR:
        u=t-q;n=0
        if -.13<u<0: n=(u+.13)/.13
        elif 0<=u<.20: n=(1-u/.20)**1.6
        if n>.02: a=cv2.blur(a,(int(240*n)|1,1))
    return a
def quadro(t):
    a=np.zeros((H,W,3),f32)
    for i,(x,y,fn) in enumerate(Q):
        if x<=t<y:
            a=fn(t-x)
            if i in FUS and t<x+FUS[i]: z=Q[i-1];a=mix(z[2](t-z[0]),a,e((t-x)/FUS[i]))
    a=nuvem(passagem(a,t),t)*(1+.012*np.sin(t*23)*np.sin(t*7.1))*VIN
    for x,y,X in C:
        if x-.1<=t<y+.25: a=cola(a,X,min(e((t-x+.1)/.22),e((y+.25-t)/.25)))
    if t>=37.4:
        a=a*(1-.30*e((t-1.5-35.9)/1.0)*np.clip((yy/H-.30)/.12,0,1)[...,None]);co,m,so=TT;o=e((t-1.5-36.3)/.55);q=max(0,t-37.8);k=1+.010*q
        M=cv2.getRotationMatrix2D((W/2,505),0,k);m2=cv2.warpAffine(m[...,0],M,(W,H),flags=cv2.INTER_LINEAR)[...,None];s2=cv2.warpAffine(so[...,0],M,(W,H))[...,None]
        br=np.exp(-((xx+.35*yy-mix(100,2300,eo((q-.25)/1.9)))/130)**2)[...,None]*(1-e((q-1.4)/.6));ouro=co*(1-.30*np.clip((yy-450)/110,0,1)[...,None]*f32([1.,.55,.25]))
        a=a*(1-s2*o)*(1-m2*o)+np.clip(ouro+br*.6,0,1.25)*m2*o;a=tela(a,cv2.GaussianBlur(m2[...,0],(0,0),16)[...,None]*o*f32([.05,.12,.20])*(1+3*np.exp(-q/.35)))
        ln=np.exp(-((yy-578)/1.3)**2)*np.clip((mix(0,330,eo((q-.5)/1.2))-np.abs(xx-W/2))/60,0,1);a=tela(a,ln[...,None]*f32([.42,.66,.86])*.85)
        a=cola(a,TM,e((t-1.5-36.7)/.9));a=cola(a,TS,e((t-1.5-37.3)/.9));a=a*(1-e((t-1.5-40.1)/.8))
    return a+gr[int(t*FPS)%8]*(.4+.6*np.clip(a@LU*3,0,1))[...,None]
if __name__=='__main__':
    if sys.argv[1]=='folha':
        ts=[float(x) for x in sys.argv[2].split(',')];h=[cv2.resize((np.clip(quadro(t),0,1)*255).astype(np.uint8),(640,360),interpolation=cv2.INTER_AREA) for t in ts]
        while len(h)%3:h.append(h[0]*0)
        cv2.imwrite('folha.jpg',np.vstack([np.hstack(h[i:i+3]) for i in range(0,len(h),3)]),[1,90])
    else:
        a,b,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p tmp_{o}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(round(a*FPS),round(b*FPS)): p.stdin.write((np.clip(quadro(n/FPS),0,1)*255).astype(np.uint8).tobytes())
        p.stdin.close();assert p.wait()==0;import os;os.rename(f'tmp_{o}.mp4',f'{o}.mp4');print('ok',o)
