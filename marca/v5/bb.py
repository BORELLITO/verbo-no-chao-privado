import cv2,numpy as np
B=cv2.imread('B.png').astype(np.float32);H0,W0=B.shape[:2];yy,xx=np.mgrid[0:H0,0:W0].astype(np.float32);R=np.sqrt((xx-628)**2+(yy-620)**2)
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
# papel local (creme) estimado: alto percentil suavizado, so dentro do circulo
cre=np.array([190.,216.,232.],np.float32)
def razao(y0,y1,x0,x1,r,f=5,letras=False):
    p=B[y0:y1,x0:x1]/cre; m=sm((r-R[y0:y1,x0:x1])/f)
    if letras:  # C e O encostam no aro: contorno proprio
        X,Y=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]
        for a,b,ra,rb in ((406,1030,79,76),(861,1029,83,76)): m=np.maximum(m,sm((1.035-np.sqrt(((X-a)/ra)**2+((Y-b)/rb)**2))/.03)*(R[y0:y1,x0:x1]<556))
        q=p.mean(2);b=cv2.GaussianBlur((np.abs(q-1)>.13).astype(np.float32),(0,0),9);m=m*sm(b/.12)   # fundo liso vira papel puro
    m=m[...,None]; return p*m+(1-m)
def papel(W,H,seed=3):
    g=np.random.default_rng(seed);n=lambda s,a:(lambda q:a*q/q.std())(cv2.GaussianBlur(g.normal(0,1,(H//2+8,W//2+8)).astype(np.float32),(0,0),s))
    f=n(1.1,.5)+n(3.5,1.)+n(11,1.1);e=f[1:,1:]-f[:-1,:-1];e=e/e.std();e=cv2.resize(e,(W,H),interpolation=cv2.INTER_CUBIC)
    y,x=np.mgrid[0:H,0:W].astype(np.float32);v=1.02-.17*np.clip(((x-W/2)/(W*.62))**2+((y-H/2)/(H*.75))**2,0,1.4)
    return cre*(v*(1+.013*e))[...,None]
rs=lambda i,s:cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def mult(bg,p,x,y,al=None):
    if al is not None:p=1+(p-1)*al
    h,w=p.shape[:2];X0,Y0,X1,Y1=max(0,x),max(0,y),min(bg.shape[1],x+w),min(bg.shape[0],y+h);bg[Y0:Y1,X0:X1]*=p[Y0-y:Y1-y,X0-x:X1-x]
def raios(bg,cx,cy,r0,r1,cor,al):
    """raios finos de gravura saindo do sol"""
    L=np.zeros(bg.shape[:2],np.uint8)
    for i in range(4,177):
        a=np.pi*(i/180)+.0001; k=[1.,.62,.8][i%3]; t=[7,3,4][i%3]
        p0=(int((cx+np.cos(a)*r0)*8),int((cy-np.sin(a)*r0)*8));p1=(int((cx+np.cos(a)*(r0+(r1-r0)*k))*8),int((cy-np.sin(a)*(r0+(r1-r0)*k))*8))
        if i%3==0 or i%2==0: cv2.line(L,p0,p1,255,2 if i%6 else 3,cv2.LINE_AA,3)
    y,x=np.mgrid[0:bg.shape[0],0:bg.shape[1]].astype(np.float32);d=np.sqrt((x-cx)**2+(y-cy)**2);f=np.clip(1-(d-r0)/(r1-r0),0,1)**1.3*(1-.8*sm((cx-r0*1.25-x)/(r0*1.2)))
    m=(L/255.*f*al)[...,None];bg[:]=bg*(1-m)+np.array(cor,np.float32)*m
def frase(bg,x,y,larg):
    import subprocess,os
    if not os.path.exists('fr.png'):
        import sys;sys.path.insert(0,'../m3');os.chdir('../m3')
        from k import txt,CAR,CAS
        t,w=txt('A Bíblia para a vida real',CAS,60,.01,'#6B0F1C');os.chdir('../m5')
        open('x.html','w').write(f'<style>*{{margin:0}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1600" viewBox="0 -8 {w:.0f} 86">{t}</svg>');subprocess.run(['python3','shot.py','x.html','fr.png','1600',str(int(1600*86/w)+1),'t'],check=True)
    f=cv2.imread('fr.png',-1).astype(np.float32);f=rs(f,larg/f.shape[1]);h,w=f.shape[:2];a=f[...,3:]/255;bg[y:y+h,x:x+w]=bg[y:y+h,x:x+w]*(1-a)+f[...,:3]*a;return h
def banner(W,H,k,tx,cxs,dy=0,wl=None):
    """tx = esquerda do nome; cxs = centro da cena"""
    bg=papel(W,H);cy=H//2+dy
    s=.70*k; y0,y1,x0,x1=64,678,96,1160; c=razao(y0,y1,x0,x1,530,95); h,w=c.shape[:2]
    # painel continuo de nuvens: espelha as laterais da gravura
    lat=c[:, :300]; d=c[:, -300:]; 
    top=cy-int(h*s/2)-int(2*k)
    sol=(cxs,top+int((318-y0)*s))
    raios(bg,sol[0],sol[1],250*s,1500*k,(70,140,190),.42)
    yv=sm((np.arange(h)/40.))*sm((h-1-np.arange(h))/46.); xh=np.arange(w);xv=sm((xh-0)/120.)*sm((w-1-xh)/120.)
    al=(yv[:,None]*np.ones(w)[None])[...,None].astype(np.float32)
    mult(bg,rs(c,s),cxs-int((628-x0)*s),top,rs(al,s)[...,None])
    # nome
    y0,y1,x0,x1=686,1124,170,1086;n=razao(y0,y1,x0,x1,531,letras=True);sn=.725*k;nh=int(n.shape[0]*sn);fw=int((x1-x0)*sn*.84);fh=int(fw*.052*1.35)
    tot=nh+int(24*k)+fh;t=cy-tot//2
    mult(bg,rs(n,sn),tx,t);frase(bg,tx+int(((x1-x0)*sn-fw)/2),t+nh+int(12*k),fw)
    if W>2000:
        import subprocess
        q='<span style="color:#B07A1E;margin:0 44px;font-size:34px;vertical-align:6px">&#9670;</span>'
        open('x.html','w').write(f'<meta charset=utf-8><style>@font-face{{font-family:K;src:url(node_modules/@fontsource/libre-caslon-text/files/libre-caslon-text-latin-700-normal.woff2)}}*{{margin:0}}div{{font:46px K;letter-spacing:.05em;color:#6B0F1C;text-align:center;white-space:nowrap;padding-top:20px}}</style><div>DORES DA VIDA{q}FORA DO CONTEXTO{q}HISTÓRIAS DA BÍBLIA</div>');subprocess.run(['python3','shot.py','x.html','qd.png','2000','110','t'],check=True)
        f=cv2.imread('qd.png',-1).astype(np.float32);h,w=f.shape[:2];y=1075;x=(W-w)//2;a=f[...,3:]/255;bg[y:y+h,x:x+w]=bg[y:y+h,x:x+w]*(1-a)+f[...,:3]*a
    return np.clip(bg,0,255).astype(np.uint8)
if __name__=='__main__':
    b=banner(2560,1440,.84,640,1690);cv2.imwrite('yt.png',b);f=banner(1640,924,.82,150,1190);cv2.imwrite('fb.png',f)
    v=np.full((900+265+424+510,1600,3),60,np.uint8);v[:900]=cv2.resize(b,(1600,900),interpolation=3);v[905:1170]=cv2.resize(b[508:932],(1600,265),interpolation=3);v[1175:1599,:1546]=b[508:932,507:2053];v[1604:2105-6,:880]=cv2.resize(f,(880,495),interpolation=3);cv2.imwrite('v.jpg',v)
