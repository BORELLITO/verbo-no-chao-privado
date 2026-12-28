from bb import *
# selo de uma cor para dentro dos videos: tinta da gravura + letras cheias, sem aro
def alfa():
    A=np.zeros((H0,W0),np.float32)
    n=razao(686,1124,170,1086,531,letras=True);l=n.mean(2);m=(cv2.GaussianBlur(np.abs(n-1).max(2),(0,0),1.6)>.42).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);k=np.zeros_like(m)
    for i,q in enumerate(c):
        if h[0][i][3]<0 and cv2.contourArea(q)>350: cv2.drawContours(k,c,i,1,-1)
        elif h[0][i][3]>=0 and cv2.contourArea(q)>420: pass
    for i,q in enumerate(c):
        if h[0][i][3]>=0 and cv2.contourArea(q)>420: cv2.drawContours(k,c,i,0,-1)
    A[686:1124,170:1086]=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.0)
    s=B[70:676,96:1160]/cre;lu=s.mean(2);t=sm((.93-cv2.GaussianBlur(lu,(0,0),.8))/.42)*sm((530-R[70:676,96:1160])/70)
    X,Y=xx[70:676,96:1160],yy[70:676,96:1160]
    t=np.maximum(t,sm((139-np.sqrt((X-634)**2+(Y-334)**2))/3)*(Y<366)*(lu<.97))       # sol cheio
    A[70:676,96:1160]=np.maximum(A[70:676,96:1160],t); return np.clip(A,0,1)
a=alfa();ys,xs=np.where(a>.2);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();c=a[y0:y1+1,x0:x1+1];S=max(c.shape);p=np.zeros((S,S),np.float32);p[(S-c.shape[0])//2:(S-c.shape[0])//2+c.shape[0],(S-c.shape[1])//2:(S-c.shape[1])//2+c.shape[1]]=c
p=cv2.resize(p,(1230,1230),interpolation=cv2.INTER_CUBIC);p=cv2.copyMakeBorder(p,12,12,12,12,cv2.BORDER_CONSTANT);o=np.zeros((1254,1254,4),np.uint8);o[...,:3]=(12,12,28);o[...,3]=np.clip(p*255,0,255);cv2.imwrite('uma_cor.png',o)
from PIL import Image
def motor(q,e,W=252):
    f=Image.open(q).convert('RGBA');z=np.asarray(Image.open('uma_cor.png').convert('RGBA')).copy()
    if e:z[z[...,:3].max(2)<110,:3]=(236,232,250)
    l=Image.fromarray(z);d=Image.new('RGBA',(1504,1504));d.alpha_composite(l,(125,125));l=d.convert('RGBa').resize((252,252),3).convert('RGBA');l.putalpha(l.getchannel('A').point(lambda v:int(v*.8)));f.alpha_composite(l,(414,84));return f.convert('RGB')
T=Image.new('RGB',(4*400,400+711))
for i,(q,e) in enumerate((('q1.png',1),('q2.png',1),('q3.png',1),('q4.png',0))): r=motor(q,e);r.save('v_'+q);T.paste(r.crop((390,60,690,360)).resize((400,400),3),(i*400,0));T.paste(r.resize((400,711),3),(i*400,400))
T.save('t.jpg')
