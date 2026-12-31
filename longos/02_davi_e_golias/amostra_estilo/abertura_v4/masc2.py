import cv2,numpy as np
D='/home/claude/longo2/img/';F0=cv2.imread(D+'FUGEL.jpg');F=cv2.resize(F0,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);q=886*2/667
mg=np.zeros(F0.shape[:2],np.uint8);md=mg.copy();_s=open("/home/claude/longo2/ab/cena.py").read();exec(_s[_s.index("def P(m,p):"):_s.index("S=3.0;big=")])
big=lambda m:cv2.resize(m,(F.shape[1],F.shape[0]),interpolation=cv2.INTER_NEAREST)
pol=lambda *p:[ (np.float32(a)*q).astype(np.int32) for a in p]
G=cv2.imread('m_g.png',0);A=cv2.imread('m_d.png',0);yy,xx=np.mgrid[0:F.shape[0],0:F.shape[1]]/q
B=cv2.GaussianBlur(F,(0,0),2).astype(int);l=B.mean(2)
sp=(big(mg)>0)&(yy>178)&(xx<372);G[sp]=255
G[(l>112)&(B[...,0]>B[...,2]-28)&(xx>385)&(xx<452)&(yy>140)&(yy<215)]=0
for p in pol([(479,397),(483,310),(499,284),(507,300),(512,332),(519,366),(516,394)],[(543,330),(568,372),(562,388),(551,376),(541,348)]): cv2.fillPoly(G,[p],0)
A[(B[...,0]>B[...,2]-6)&~((yy<185)&(xx>120)&(xx<166)&(yy<160))]=0
for p in pol([(119,350),(136,356),(139,378),(129,410),(116,440),(105,400)],[(166,358),(192,350),(200,380),(165,440),(146,452),(158,405)]): cv2.fillPoly(A,[p],0)
k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
def limpa(m,mn):
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,k(5)),cv2.MORPH_CLOSE,k(7));N,L,s,_=cv2.connectedComponentsWithStats(m);o=np.isin(L,[i for i in range(1,N) if s[i,4]>mn]).astype(np.uint8)*255
    o=cv2.erode(o,k(3));s=cv2.GaussianBlur(o,(0,0),2.2).astype(np.float32)/255;return np.clip((s-.38)/.3,0,1)
o=[]
for n,m in(('g',G),('d',A)):
    a=limpa(m,900);np.save(f'a_{n}.npy',a.astype(np.float32));v=F*a[...,None]+np.float32([200,60,200])*(1-a[...,None]);o+=[v,np.dstack([255*(1-a)]*3)]
v=np.hstack([o[0][:,680:1640],o[2][:,80:860],o[1][:,680:1640],o[3][:,80:860]]);cv2.imwrite('masc.jpg',cv2.resize(v,None,fx=2000/v.shape[1],fy=2000/v.shape[1],interpolation=cv2.INTER_AREA))
