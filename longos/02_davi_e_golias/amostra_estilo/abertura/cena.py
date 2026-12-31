import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,T=1920,1080,30,37.0;D='/home/claude/longo2/img/'
def le(n): return cv2.imread(D+n+'.jpg').astype(np.float32)/255
def e(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def e5(x): x=np.clip(x,0,1);return x**3*(x*(6*x-15)+10)
def cam(im,cx,cy,w,interp=cv2.INTER_CUBIC):
    k=W/w;M=np.float32([[k,0,W/2-cx*k],[0,k,H/2-cy*k]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.6 else interp,borderMode=cv2.BORDER_REPLICATE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def luz(px,py,r,mn): d=np.hypot((xx-px)/W,(yy-py)/H*.62)/r;return (mn+(1-mn)*np.exp(-d**2*1.1))[...,None]
gr=[np.random.default_rng(i).normal(0,.016,(H,W,1)).astype(np.float32) for i in range(6)]
def gravura(a,l,ganho=.98,pt=.10,gm=1.25): # papel vira luz quente, tinta fica
    g=a.mean(2,keepdims=True);g=np.clip((g-pt)/(.90-pt),0,1)**gm;return g*np.float32([.55,.74,.92])*ganho*l
# --- Fugel em camadas
F0=cv2.imread(D+'FUGEL.jpg');mg=np.zeros(F0.shape[:2],np.uint8);md=mg.copy()
def P(m,p): cv2.fillPoly(m,[np.array(p,np.int32)],255)
P(mg,[(553,12),(571,15),(425,440),(395,487),(389,480),(405,430)]);P(mg,[(470,215),(500,205),(560,165),(592,230),(545,228),(490,258),(468,245)])
P(mg,[(553,85),(560,58),(592,50),(590,8),(622,14),(617,60),(626,105),(645,116),(665,95),(700,92),(750,125),(792,200),(799,260),(780,300),(740,312),(712,322),(718,380),(715,440),(740,490),(758,522),(735,535),(690,512),(675,430),(665,420),(655,480),(636,540),(632,562),(584,562),(583,545),(605,530),(585,440),(580,395),(585,300),(580,235),(545,190),(542,140)])
P(md,[(153,200),(155,165),(170,148),(198,140),(222,155),(226,195),(216,214),(240,225),(287,260),(295,292),(275,322),(357,360),(352,369),(292,347),(302,380),(317,396),(310,411),(286,401),(297,440),(282,446),(332,530),(342,575),(407,612),(396,624),(330,612),(310,570),(240,466),(222,520),(192,590),(182,642),(143,642),(150,600),(163,550),(168,470),(158,430),(163,330),(150,290),(146,252),(112,350),(97,390),(122,430),(120,455),(112,517),(94,512),(58,440),(53,410),(74,385),(108,290),(123,240),(145,215)])
P(md,[(228,238),(240,232),(300,276),(362,356),(356,374),(345,370),(285,308)]);P(md,[(150,196),(128,232),(104,292),(72,382),(50,408),(54,444),(92,518),(118,520),(128,452),(124,424),(100,388),(118,350),(156,256)])
md=cv2.dilate(md,np.ones((5,5),np.uint8));mg=cv2.dilate(mg,np.ones((3,3),np.uint8))
S=3.0;big=lambda a,i=cv2.INTER_LANCZOS4:cv2.resize(a,None,fx=S,fy=S,interpolation=i)
u=cv2.dilate(cv2.max(mg,md),np.ones((7,7),np.uint8));bg=cv2.inpaint(F0,u,5,cv2.INPAINT_TELEA);b2=cv2.GaussianBlur(bg,(0,0),4);q=(cv2.GaussianBlur(u,(0,0),3)/255.)[...,None];bg=(bg*(1-q)+b2*q).astype(np.uint8)
def nit(a): b=cv2.GaussianBlur(a,(0,0),2.4);return np.clip(cv2.addWeighted(a,1.5,b,-.5,0),0,255).astype(np.uint8)
FB=nit(big(bg)).astype(np.float32)/255;FF=nit(big(F0)).astype(np.float32)/255
al=lambda m:np.clip(cv2.GaussianBlur(big(m,cv2.INTER_CUBIC).astype(np.float32)/255,(0,0),2.2),0,1)
AG,AD=al(mg),al(md)
HM=le('NGA-54340-HEEMSKERCK-CAO');FR=le('FRANCKEN-1579-DAVI-GOLIAS');RI=le('ARTBIBLE-DAVI-RIACHO__a1') if not __import__('os').path.exists(D+'ARTBIBLE-DAVI-RIACHO.jpg') else le('ARTBIBLE-DAVI-RIACHO')
PA=le('ARTBIBLE-PASTOR__a1');FE=le('FETTI-NM159249-DAVI')
mix=lambda a,b,t:a+(b-a)*t
def s1(t):
    p=e5((t-2.05)/.85);x=mix(704+14*t/2,2470-10*(t-2.9),p);y=mix(330,1010,p);w=mix(800-26*t,1020-22*(t-2.9),p)
    a=cam(HM,x,y,w);v=abs(np.sin(np.pi*np.clip((t-2.05)/.85,0,1)))
    if v>.05: n=int(3+150*v)|1;a=cv2.blur(a,(n,max(1,n//3)|1))
    return gravura(a,luz(960,470,.42,.10))
def s2(t): k=t/5.4;return gravura(cam(FR,mix(690,640,e(k)),mix(1010,955,k),mix(780,960,k)),luz(960,520,.55,.14),.95)
def s3(t):
    p=e5((t-1.1)/2.1);cx=mix(200,470,p)*S;cy=mix(236,262,p)*S;w=mix(380,800,p)*S;w*=1-.006*t
    dx=lambda z:z*(np.sin(t*.55)*5+mix(-9,9,t/5.8))*S
    a=cam(FB,cx+dx(.0),cy,w*1.012)
    for A,z,kk in((AG,.55,1.0),(AD,1.0,.985)):
        f=cam(FF,cx+dx(z)*.55,cy,w*kk);m=cam(A,cx+dx(z)*.55,cy,w*kk)[...,None];a=a*(1-m)+f*m
    return np.clip((a-.03)*1.1,0,1)**1.12*luz(mix(980,960,p),500,mix(.5,.72,p),.28)
def s4(t): p=e((t-.9)/2.6);return gravura(cam(RI,mix(850,960,p),mix(1735,1010,p),mix(600,1060,p)-10*t),luz(960,480,.62,.16),1.15,.05,.85)
def s5(t): p=e(t/7.0);a=cam(FE,mix(1590,1440,p),mix(930,925,p),mix(1560,1000,p));return np.clip(a*1.05,0,1)**1.1*luz(760,480,.62,.2)
def s6(t): p=e(t/4.6);return gravura(cam(PA,mix(1510,1010,p),mix(1240,1105,p),mix(640,1380,p)),luz(mix(1000,760,p),500,.7,.18),1.15,.05,.85)
f=lambda n,s:ImageFont.truetype({'P':'/home/claude/longo2/ab/pf.ttf','A':'/home/claude/longo2/AtkinsonHyperlegibleNext-Bold.ttf','L':'/home/claude/longo2/Lora-Variable.ttf'}[n],s)
def texto(ls,fo,y,esp,cor=(255,255,255),som=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);sh=Image.new('L',(W,H),0);ds=ImageDraw.Draw(sh)
    for i,l in enumerate(ls): d.text((W/2,y+i*esp),l,font=fo,fill=cor+(255,),anchor='mm');ds.text((W/2,y+i*esp+2),l,font=fo,fill=255,anchor='mm',stroke_width=3)
    A=np.asarray(im).astype(np.float32)/255;s=cv2.GaussianBlur(np.asarray(sh).astype(np.float32)/255,(0,0),9)
    return A[...,2::-1].copy(),A[...,3:],(np.clip(s*1.25,0,.8)[...,None] if som else 0*A[...,3:])
CAP=[(.45,2.15,['O gigante avança']),(2.65,4.6,['E o rapaz corre']),(5.25,6.85,['Qualquer um correria']),(7.2,10.0,['Um exército inteiro já tinha corrido']),(10.8,13.5,['Mas Davi corre para o outro lado']),(14.0,15.7,['Na direção dele']),(16.6,18.2,['Você conhece o final']),(18.45,20.2,['A pedra, a queda']),(21.1,26.5,['Então o que faz um rapaz sem espada','correr para onde ninguém quer ir?']),(27.2,29.6,['Davi respondeu antes da luta']),(30.0,31.9,['E não falou de coragem'])]
import json,os
if os.path.exists('cap.json'): CAP=[tuple(x) for x in json.load(open('cap.json'))]
C=[(a,b,texto(l,f('A',64),968 if len(l)==1 else 930,76)) for a,b,l in CAP]
TT=texto(['Davi e Golias'],f('P',150),470,0,(246,238,222),False);TS=texto(['Por que só ele correu para o gigante?'],f('L',54),610,0,(214,190,140),False)
lg=cv2.imread('/home/claude/verbo-no-chao-privado/marca/v6/medalhao.png',-1);print('logo',lg.shape)
LG=cv2.resize(lg,(120,120),interpolation=cv2.INTER_AREA).astype(np.float32)/255;LG[...,:3]*=LG[...,3:]
def cola(a,X,o):
    c,m,s=X;a=a*(1-s*o);m=m*o;return a*(1-m)+c*m
Q=[(0,5.0,s1),(5.0,10.2,s2),(10.2,15.2,s3),(15.2,19.3,s4),(19.9,26.2,s5),(26.2,32.3,s6)]
def quadro(t):
    a=np.zeros((H,W,3),np.float32)
    for i,(x,y,fn) in enumerate(Q):
        if x<=t<y: a=fn(t-x);a=a*e((t-x)/.35 if i==0 else (t-x)/.7 if i==4 else 1)
        if i in(1,5) and x-.0<=t<x+.55: z=Q[i-1];a=mix(z[2](t-z[0]),fn(t-x),e((t-x)/.55))
    if 31.5<t<32.3: a=a*(1-e((t-31.5)/.75))
    for x,y,X in C:
        if x-.1<=t<y+.2: a=cola(a,X,min(e((t-x+.1)/.18),e((y+.2-t)/.2)))
    if t>=32.4: o=e((t-32.6)/.7);a=cola(a,TT,o);z=LG*o;a[250:370,900:1020]=a[250:370,900:1020]*(1-z[...,3:])+z[...,:3];a=cola(a,TS,e((t-33.5)/.7));a=a*(1-e((t-36.2)/.7))
    return a+gr[int(t*FPS)%6]*(.55 if t<32.3 else .3)
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1].split(',')];h=[cv2.resize((np.clip(quadro(t),0,1)*255).astype(np.uint8),(640,360),interpolation=cv2.INTER_AREA) for t in ts]
        while len(h)%3:h.append(h[0]*0)
        cv2.imwrite('folha.jpg',np.vstack([np.hstack(h[i:i+3]) for i in range(0,len(h),3)]),[1,90]);sys.exit()
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p mudo.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(int(T*FPS)): p.stdin.write((np.clip(quadro(n/FPS),0,1)*255).astype(np.uint8).tobytes())
    p.stdin.close();print('ok',p.wait())
