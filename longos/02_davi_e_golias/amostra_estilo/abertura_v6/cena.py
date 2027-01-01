import cv2,numpy as np,subprocess,sys,json,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);f32=np.float32;W,H,FPS=1920,1080,30;J=json.load(open('tempo.json'));T=J['T'];K='/home/claude/longo2/mk/hd/'
yy,xx=np.mgrid[0:H,0:W].astype(f32);LU=f32([.114,.587,.299])
e=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));eio=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(np.clip(x,0,1));mix=lambda a,b,t:a+(b-a)*t
tela=lambda a,b:1-(1-np.clip(a,0,1))*(1-np.clip(b,0,1))
class Obra:
    def __init__(s,n,suave=5,cheia=0):
        a=cv2.imread(f'relevo/{n}.jpg').astype(f32)/255;z=cv2.imread(f'relevo/{n}_z.png',-1).astype(f32)/65535;s.h,s.w=a.shape[:2]
        z=cv2.resize(z,(s.w//3,s.h//3),interpolation=cv2.INTER_AREA);z=cv2.dilate(z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(cheia,cheia))) if cheia else z;s.im=a;s.z=cv2.GaussianBlur(z,(0,0),suave)
        s.py=[a]
        while s.py[-1].shape[1]>700: s.py.append(cv2.pyrDown(s.py[-1]))
    def ver(s,cx,cy,w,dx=0.,dy=0.,dol=0.,z0=.5):
        """camera: centro (0-1), largura vista (fracao da obra), deslocamento lateral do ponto de vista e aproximacao; tudo passa pelo relevo"""
        k=w*s.w/W;X=cx*s.w+(xx-W/2)*k;Y=cy*s.h+(yy-H/2)*k;mx,my=X,Y
        for _ in range(3):
            z=cv2.remap(s.z,(mx/3).astype(f32),(my/3).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-z0
            mx=X-dx*k*z*W+(-(xx-W/2)*k*dol*z);my=Y-dy*k*z*W+(-(yy-H/2)*k*dol*z)
        n=min(len(s.py)-1,max(0,int(np.floor(np.log2(max(k,1e-3))+.35))));g=2**n
        a=cv2.remap(s.py[n],((mx+.5)/g-.5).astype(f32),((my+.5)/g-.5).astype(f32),cv2.INTER_LANCZOS4 if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101);return np.clip(a,0,1).astype(f32),(z+z0).astype(f32)
def relevo_luz(a,z,ang,f=.5,alt=.55,sx=9):
    """luz rasante que revela o volume: normal tirada do relevo"""
    q=cv2.resize(z,(W//2,H//2),interpolation=cv2.INTER_AREA);gx=cv2.GaussianBlur(cv2.Sobel(q,cv2.CV_32F,1,0,ksize=5),(0,0),sx)*3.2;gy=cv2.GaussianBlur(cv2.Sobel(q,cv2.CV_32F,0,1,ksize=5),(0,0),sx)*3.2
    l=(-gx*np.cos(ang)-gy*np.sin(ang))*(1-alt)+alt;l=l/np.sqrt(1+gx*gx+gy*gy);l=cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR);return a*(1-f+f*np.clip(l/alt,0,2.1))[...,None]
def foco(px,py,rx,ry,mn): return (mn+(1-mn)*np.exp(-(((xx-px)/rx)**2+((yy-py)/ry)**2)))[...,None]
class Clip:
    def __init__(s,i,ini=0,vel=1): s.p=f'{K}{i}.mp4';s.ini,s.vel=ini,vel;s.c=None;s.k=-1;s.a=None
    def __call__(s,t):
        if s.c is None: s.c=cv2.VideoCapture(s.p);s.fps=s.c.get(5);s.n=int(s.c.get(7))
        x=(s.ini+t*s.vel)*s.fps;m=s.n-2;k=int(x)%(2*m);k=k if k<m else 2*m-k
        if k!=s.k:
            if not 0<k-s.k<12: s.c.set(1,k);ok,a=s.c.read()
            else:
                for _ in range(k-s.k): ok,a=s.c.read()
            if ok: s.a=a if a.shape[:2]==(H,W) else cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
            s.k=k
        return s.a.astype(f32)/255
c=dict(po1=Clip(50947,4,.55),po2=Clip(50951,3,.5),vale=Clip(1944,8,.7),agua=Clip(51585,14,.5),fio=Clip(1962,3,.6))
def ar(a,z,clip,t,f,tom,lim=.55): # poeira em suspensao, so atras das figuras
    s=cv2.GaussianBlur(cv2.resize(clip(t)@LU,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),3);s=cv2.resize(s,(W,H));m=np.clip((lim-z)/.25,0,1) if z is not None else 1;return tela(a,(s*m*f)[...,None]*f32(tom))
def grad(a,exp=1.,sat=1.,con=.35,fr=.06,q=.05):
    a=np.clip(a*exp,0,1);l=(a@LU)[...,None];a=np.clip(l+(a-l)*sat,0,1);sc=(1-l)**2;a=a*(1+f32([fr,0,-fr])*sc)*(1+f32([-q,0,q])*(1-sc));a=np.clip(a,0,1);return np.clip(a+(a*a*(3-2*a)-a)*con,0,1)
def halo(a,q=.16,lim=.66):
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.clip(s-lim,0,1)/(1-lim);b=.6*cv2.GaussianBlur(b,(0,0),6)+.4*cv2.GaussianBlur(b,(0,0),24);return tela(a,cv2.resize(b,(W,H))*q*f32([.72,.88,1.]))
OB={}
def O(n,s=5,ch=0):
    if n not in OB: OB[n]=Obra(n,s,ch)
    return OB[n]
L=J['planos']
def vg(t,d): return np.clip(t/d,0,1)
# ------------------------------------------------ planos
def s1(t,d): # elmo de bronze: a luz encontra o gigante no escuro
    o=O('ELMO-CLE',4);p=vg(t,d);a,z=o.ver(.50,mix(.50,.475,p),mix(.98,.74,e(p*.9+.05)),dx=mix(-.030,.030,p),dol=mix(.0,.10,p),z0=.7);m=np.clip((z-.36)/.16,0,1);m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]
    a=relevo_luz(a*1.35,z,mix(2.9,.35,e(p)),.85,.42,5);a=a*m*foco(mix(300,1120,e(p)),mix(330,520,p),mix(430,820,p),mix(520,760,p),.02)*e(t/1.3)
    f=cv2.resize(cv2.GaussianBlur(cv2.resize(c['po1'](t)@LU,(W//4,H//4)),(0,0),2.2),(W,H))[...,None]*(1-m*.88)*foco(mix(500,1250,p),560,800,620,0.);return halo(grad(a,1.25,1.05,.45)+f*f32([.20,.24,.27])*e(t/1.0)*.9,.22)
def s2(t,d): # Schindler: o rapaz avanca; a camera corre com ele e so entao descobre o tamanho do outro
    o=O('SCHINDLER');p=vg(t,d);q=eio((t-.15)/(d*.92));a,z=o.ver(mix(.335,.50,q),mix(.455,.255,q),mix(.60,.90,q),dx=mix(-.030,.034,p),dy=mix(.010,-.012,p),dol=mix(.06,-.05,q),z0=.35)
    a=ar(a,z,c['po1'],t+3,.55,(.52,.62,.70),.30);return halo(grad(a,.92,.92,.35)*foco(mix(820,1060,q),470,1500,1000,.55))
def s3(t,d): # Goya: o povo em fuga, e o gigante por cima
    o=O('GOYA');p=vg(t,d);q=eio((t-.5)/(d*.86));a,z=o.ver(mix(.42,.47,q),mix(.795,.355,q),mix(.52,.93,q),dx=mix(.034,-.030,p),dol=mix(.10,-.06,q),z0=.45)
    a=np.clip(a*mix(1.9,1.45,q),0,1)**.90;a=ar(a,z,c['po2'],t,.42,(.45,.56,.66),.50);return halo(grad(a*f32([.86,.99,1.03]),1.,.88,.34)*foco(960,mix(560,420,q),1450,920,.50),.22)
def s4(t,d): # Fugel: do rapaz ao gigante, num movimento so
    o=O('FUGEL',9,31);p=vg(t,d);q=eio((t-.9)/(d*.72));a,z=o.ver(mix(.245,.50,q),mix(.325,.385,q),mix(.46,.90,q),dx=mix(-.016,.013,p),dol=mix(.05,-.02,q),z0=.55)
    a=ar(a,z,c['po1'],t+8,.22,(.50,.62,.74),.20);return halo(grad(a,1.04,1.02,.34)*foco(mix(820,1120,q),460,1600,1050,.62))
LAQ=cv2.imread('../img/LACHISH-FUNDEIROS.jpg').astype(f32)/255;LAQ=cv2.GaussianBlur(cv2.fastNlMeansDenoisingColored((LAQ*255).astype(np.uint8),None,6,8,5,15),(0,0),.9).astype(f32)/255;_b=LAQ@LU;_z=cv2.GaussianBlur(_b,(0,0),5)-cv2.GaussianBlur(_b,(0,0),40)
def s5(t,d): # relevo de Laquis: fundeiros de verdade, em pedra; luz rasante
    p=vg(t,d);h,w=LAQ.shape[:2];ww=mix(.70,.55,e(p))*w;k=W/ww;cx=mix(.37,.285,e(p))*w;cy=mix(.300,.285,e(p))*h;M=f32([[k,0,W/2-cx*k],[0,k,H/2-cy*k]])
    a=cv2.warpAffine(LAQ,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT);z=cv2.warpAffine(_z,M,(W,H),flags=cv2.INTER_CUBIC);l=cv2.GaussianBlur(cv2.Sobel(z,cv2.CV_32F,1,0,ksize=5),(0,0),4)*.22*np.cos(mix(.2,2.7,p))
    a=np.clip(a*(1+np.clip(l,-.35,.45))[...,None],0,1);a=a*foco(mix(1500,520,e(p)),mix(420,480,p),mix(700,980,p),760,.07);return halo(grad(a,1.12,.80,.22,.06,.06)+foco(mix(1500,500,e(p)),300,900,500,0.)*f32([.020,.028,.034]),.2)
def s6(t,d): # Michelangelo: do braco erguido ao gigante no chao
    o=O('MICHELANGELO');p=vg(t,d);q=eio((t-.1)/(d*.80));a,z=o.ver(mix(.42,.52,q),mix(.235,.700,q),mix(.84,.80,q),dx=mix(.020,-.022,p),dy=mix(-.016,.016,q),dol=mix(-.03,.07,q),z0=.45)
    a=relevo_luz(a,z,1.1,.25,.6);a=ar(a,z,c['po2'],t+4,.16,(.46,.60,.74),.30);return halo(grad(a,.86,.96,.36)*foco(960,mix(430,560,q),1150,800,.38))
def s7(t,d): # Tanzio: o olhar
    o=O('TANZIO',7);p=vg(t,d);a,z=o.ver(mix(.445,.405,e(p)),mix(.50,.485,e(p)),mix(.80,.53,e(p*.95)),dx=mix(-.026,.026,e(p)),dol=mix(.0,.09,p),z0=.42)
    a=relevo_luz(a,z,mix(2.6,3.4,p),.28,.6,12);return halo(grad(a,1.04,.98,.30)*foco(mix(1000,900,p),500,1120,800,.34),.14)
def s8(t,d): # Gardner: o cordeiro, o rosto, a mao para o alto
    o=O('GARDNER');p=vg(t,d);q=eio((t-.5)/(d*.88));a,z=o.ver(mix(.455,.60,q),mix(.395,.215,q),mix(.66,.80,q),dx=mix(-.028,.030,p),dy=mix(.010,-.014,q),dol=mix(.07,-.04,q),z0=.45)
    a=ar(a,z,c['po1'],t+12,.16,(.50,.58,.64),.24);return halo(grad(a,1.10,1.0,.32)*foco(mix(820,980,q),mix(560,430,q),1400,960,.50)+foco(1500,-80,900,620,0.)*f32([.10,.15,.19])*e((t-1)/2.5),.2)
def s9(t,d): p=vg(t,d);a=c['vale'](t);M=cv2.getRotationMatrix2D((W/2,H*.35),0,mix(1.03,1.10,p));return halo(grad(cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC),.92,.92,.42,.08,.06),.3)
F=dict(s1=s1,s2=s2,s3=s3,s4=s4,s5=s5,s6=s6,s7=s7,s8=s8,s9=s9)
# ------------------------------------------------ texto
def fonte(n,s,w=None):
    f=ImageFont.truetype({'P':'pf.ttf','A':'/home/claude/longo2/AtkinsonHyperlegibleNext-Bold.ttf','L':'/home/claude/longo2/Lora-Variable.ttf'}[n],s);return f
def letra(ls,fo,y,esp,trk=0):
    im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
    for i,l in enumerate(ls):
        if trk:
            tw=sum(d.textlength(q,font=fo)+trk for q in l)-trk;x=W/2-tw/2
            for q in l: d.text((x,y+i*esp),q,font=fo,fill=255,anchor='lm');x+=d.textlength(q,font=fo)+trk
        else: d.text((W/2,y+i*esp),l,font=fo,fill=255,anchor='mm')
    A=np.asarray(im).astype(f32)/255;S=cv2.GaussianBlur(cv2.dilate(A,np.ones((3,3))),(0,0),5)*.9+cv2.GaussianBlur(A,(0,0),22)*1.5;return A[...,None],np.clip(S,0,.62)[...,None]
def cola(a,X,o,cor=(1,1,1)): m,s=X;m=m*o;return a*(1-s*o)*(1-m)+f32(cor)[::-1]*m
CAP=[(x,y,letra(l,fonte('A',52),984 if len(l)==1 else 952,64)) for x,y,l in J['cap']]
TT=letra(['DAVI E GOLIAS'],fonte('P',124),560,0,30);TS=letra(['Por que só ele correu para o gigante?'],fonte('L',46),672,0,2);TM=letra(['HISTÓRIA NO CHÃO'],fonte('A',25),452,0,11)
gr=[np.random.default_rng(i).normal(0,1,(H,W)).astype(f32) for i in range(10)];gr=[(.72*g+.9*cv2.GaussianBlur(g,(0,0),.9))[...,None]*.0125 for g in gr]
BOR=1-.30*np.clip(np.hypot((xx-W/2)/W*1.15,(yy-H/2)/H*1.0)-.38,0,1)[...,None]*1.6
def quadro(t):
    a=np.zeros((H,W,3),f32)
    for i,(n,x,y,fu) in enumerate(L):
        y2=y+(L[i+1][3] if i+1<len(L) else 0)
        if x<=t<y2:
            b=F[n](t-x,y2-x);a=b if t>=x+fu or fu==0 or i==0 else mix(a,b,e((t-x)/fu))
    a=a*BOR;q=t-J['titulo']
    for x,y,X in CAP:
        if x-.12<=t<y+.30: a=cola(a,X,min(e((t-x+.12)/.28),e((y+.30-t)/.30)),(.985,.975,.955))
    if q>-.8:
        a=a*(1-.22*e((q+.8)/1.2));o=e(q/.9);m,S=TT;M=cv2.getRotationMatrix2D((W/2,560),0,1+.006*max(0,q));m=cv2.warpAffine(m[...,0],M,(W,H))[...,None];S=cv2.warpAffine(S[...,0],M,(W,H))[...,None]
        rv=np.clip((mix(-200,W*.62,eio(q/1.7))-np.abs(xx-W/2))/220,0,1)[...,None];a=cola(a,(m*rv,S*rv),o,(.98,.93,.83));a=cola(a,TM,e((q-.9)/.9),(.90,.80,.60));a=cola(a,TS,e((q-1.3)/.9),(.94,.89,.78))
    a=a*e(t/.35)*(1-e((t-(T-.9))/.85));l=a@LU;return a+gr[int(t*FPS)%10]*(.35+.65*np.sqrt(np.clip(l,0,1)))[...,None]
if __name__=='__main__':
    if sys.argv[1]=='folha':
        h=[cv2.resize((np.clip(quadro(float(t)),0,1)*255).astype(np.uint8),(640,360),interpolation=cv2.INTER_AREA) for t in sys.argv[2].split(',')]
        while len(h)%3:h.append(h[0]*0)
        cv2.imwrite('folha.jpg',np.vstack([np.hstack(h[i:i+3]) for i in range(0,len(h),3)]),[1,92])
    else:
        a,b,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3];p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p tmp_{o}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(round(a*FPS),round(b*FPS)): p.stdin.write((np.clip(quadro(n/FPS)+np.random.random((H,W,1)).astype(f32)/255-.5/255,0,1)*255).astype(np.uint8).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{o}.mp4',f'{o}.mp4');print('ok',o)
