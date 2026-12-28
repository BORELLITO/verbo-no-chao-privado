from bb import *
# selo de uma cor para dentro dos videos: tinta da gravura + letras cheias, sem aro
def alfa():
    A=np.zeros((H0,W0),np.float32)
    # letras: so a face dourada (sem a sombra vinho), mais NO e o til, que sao vinho; vaos internos preservados
    p=B[686:1124,170:1086];z=3;P=cv2.resize(p.clip(0,255).astype(np.uint8),None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC);h=cv2.cvtColor(cv2.GaussianBlur(P,(0,0),1.6),cv2.COLOR_BGR2HSV).astype(int);H,S,V=h[...,0],h[...,1],h[...,2]
    sat=S>92;ouro=sat&(H>=10)&(H<=40);vinho=sat&((H<10)|(H>165));Y,X=np.mgrid[0:P.shape[0],0:P.shape[1]]/z
    m=ouro&~((X>362)&(X<556)&(Y>174)&(Y<260))|(vinho&(((X>366)&(X<553)&(Y>176)&(Y<259))|((X>506)&(X<592)&(Y>254)&(Y<289))))
    m&=np.sqrt((X+170-628)**2+(Y+686-620)**2)<536
    m=m.astype(np.uint8);k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(9)),cv2.MORPH_OPEN,k(7))
    c,hh=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);k_=np.zeros_like(m)
    for i,q in enumerate(c):
        if hh[0][i][3]<0 and cv2.contourArea(q)>900 and cv2.contourArea(q)>.27*cv2.minAreaRect(q)[1][0]*cv2.minAreaRect(q)[1][1] and not (min(cv2.boundingRect(q)[2:])>60 and cv2.contourArea(q)<.2*cv2.boundingRect(q)[2]*cv2.boundingRect(q)[3]): cv2.drawContours(k_,c,i,1,-1)
    for i,q in enumerate(c):
        if hh[0][i][3]>=0 and cv2.contourArea(q)>1500: cv2.drawContours(k_,c,i,0,-1)
    g=np.clip((cv2.GaussianBlur(k_.astype(np.float32),(0,0),4)-.5)*3+.5,0,1);A[686:1124,170:1086]=cv2.resize(g,(916,438),interpolation=cv2.INTER_AREA)
    s=B[70:676,96:1160]/cre;lu=s.mean(2);t=sm((.93-cv2.GaussianBlur(lu,(0,0),.8))/.42)*sm((530-R[70:676,96:1160])/70)
    X,Y=xx[70:676,96:1160],yy[70:676,96:1160]
    t=np.maximum(t,sm((139-np.sqrt((X-634)**2+(Y-334)**2))/3)*(Y<366)*(lu<.97))       # sol cheio
    A[70:676,96:1160]=np.maximum(A[70:676,96:1160],t); return np.clip(A,0,1)
a=alfa();ys,xs=np.where(a>.2);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();c=a[y0:y1+1,x0:x1+1];S=max(c.shape);p=np.zeros((S,S),np.float32);p[(S-c.shape[0])//2:(S-c.shape[0])//2+c.shape[0],(S-c.shape[1])//2:(S-c.shape[1])//2+c.shape[1]]=c
p=cv2.resize(p,(1230,1230),interpolation=cv2.INTER_CUBIC);p=cv2.copyMakeBorder(p,12,12,12,12,cv2.BORDER_CONSTANT);o=np.zeros((1254,1254,4),np.uint8);o[...,:3]=(12,12,28);o[...,3]=np.clip(p*255,0,255);cv2.imwrite('uma_cor.png',o)
