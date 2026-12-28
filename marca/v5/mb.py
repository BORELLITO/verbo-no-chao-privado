import cv2,numpy as np
A=cv2.imread('A.png').astype(np.float32);B=cv2.imread('B.png').astype(np.float32)
def pluma(h,w,l,t,r,b):
    x=np.arange(w,dtype=np.float32);y=np.arange(h,dtype=np.float32);s=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
    mx=s(x/max(l,1))*s((w-1-x)/max(r,1));my=s(y/max(t,1))*s((h-1-y)/max(b,1));return (my[:,None]*mx[None])[...,None]
def cola(bg,p,x,y,m,modo='n'):
    h,w=p.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(bg.shape[1],x+w),min(bg.shape[0],y+h);p=p[Y0-y:Y1-y,X0-x:X1-x];m=m[Y0-y:Y1-y,X0-x:X1-x];r=bg[Y0:Y1,X0:X1];bg[Y0:Y1,X0:X1]=r*(1-m)+p*m
rs=lambda i,s:cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def papel(W,H,cor):
    q=B[1020:1264,1080:1264];q=B[0:180,0:180];q=q-cv2.GaussianBlur(q,(0,0),30);t=np.concatenate([np.concatenate([q,q[:,::-1]],1),np.concatenate([q[::-1],q[::-1,::-1]],1)],0)
    t=np.tile(t,(H//360+2,W//360+2,1))[:H,:W];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=1.03-.16*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2
    return np.array(cor,np.float32)*v[...,None]+t
def bannerB(W,H,k=1.,tx=575,bx=1455):
    cor=B[1130:1150,560:700].reshape(-1,3).mean(0);bg=papel(W,H,cor);cy=H//2
    # cena: livro, sol, nuvens, sem o aro
    y0,y1,x0,x1=74,676,118,1140;p=B[y0:y1,x0:x1].copy();h,w=p.shape[:2]
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.sqrt((xx-628)**2+(yy-620)**2);m=np.clip((528-d)/26,0,1)[...,None]*pluma(h,w,8,6,8,10)
    s=.68*k;p2=rs(p,s);m2=rs(m,s)[...,None];cola(bg,p2,int(bx*1),cy-p2.shape[0]//2-int(4*k),m2)
    y0,y1,x0,x1=676,1118,170,1084;p=B[y0:y1,x0:x1];h,w=p.shape[:2];yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.sqrt((xx-628)**2+(yy-620)**2);m=np.clip((520-d)/16,0,1)[...,None]*pluma(h,w,8,8,8,8)
    s=.86*k;p2=rs(p,s);m2=rs(m,s)[...,None];cola(bg,p2,tx,cy-p2.shape[0]//2,m2)
    # filetes
    for yy_ in (int(H*.115),int(H*.885)):
        cv2.rectangle(bg,(int(W*.06),yy_-2),(int(W*.94),yy_+2),(60,140,190),-1);cv2.rectangle(bg,(int(W*.06),yy_+9),(int(W*.94),yy_+15),(38,24,96),-1)
    return np.clip(bg,0,255).astype(np.uint8)
def fundoA(W,H):
    b=cv2.GaussianBlur(cv2.resize(A,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),W*.06);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    base=np.array([112,18,66],np.float32);g=np.exp(-(((xx-W*.68)/(W*.30))**2+((yy-H*.47)/(H*.42))**2));c=base*(1-.35*((yy/H-.5)**2*4))[...,None]*np.ones(3)
    return c*(1-g[...,None]*.75)+np.array([90,150,250],np.float32)*g[...,None]*.75
def bannerA(W,H,k=1.,tx=560,bx=1405):
    bg=fundoA(W,H);cy=H//2
    p=A[0:655];h,w=p.shape[:2];s=.70*k;m=pluma(h,w,170,60,170,14);p2=rs(p,s);m2=rs(m,s)[...,None];cola(bg,p2,bx-int(0*k),cy-p2.shape[0]//2+int(6*k),m2)
    p=A[642:1222,96:1166];h,w=p.shape[:2];s=.68*k;m=pluma(h,w,26,10,26,18);p2=rs(p,s);m2=rs(m,s)[...,None];cola(bg,p2,tx,cy-p2.shape[0]//2,m2)
    return np.clip(bg,0,255).astype(np.uint8)
def avB(): 
    c=B[620-588:620+588,628-588:628+588];return cv2.resize(c,(1080,1080),interpolation=cv2.INTER_AREA).astype(np.uint8)
def avA():
    b=cv2.GaussianBlur(cv2.resize(A,(1080,1080)),(0,0),60);s=.735;p=rs(A,s);h=p.shape[0];o=(1080-h)//2;m=pluma(h,h,90,60,90,60);cola(b,p,o,o,m);return np.clip(b,0,255).astype(np.uint8)
if __name__=='__main__':
    for n,f,av in (('A',bannerA,avA),('B',bannerB,avB)):
        cv2.imwrite(f'yt_{n}.png',f(2560,1440));cv2.imwrite(f'av_{n}.png',av())
    out=[]
    for n in 'AB':
        b=cv2.imread(f'yt_{n}.png');out+= [cv2.resize(b,(1200,675)),cv2.resize(b[508:932],(1200,199)),cv2.resize(b[508:932,507:2053],(1200,329))]
    cv2.imwrite('v.jpg',np.concatenate([np.concatenate(out[:3]),np.concatenate(out[3:])],1))
