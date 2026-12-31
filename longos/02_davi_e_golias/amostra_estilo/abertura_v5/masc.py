import cv2,numpy as np
D='/home/claude/longo2/img/';F0=cv2.imread(D+'FUGEL.jpg');mg=np.zeros(F0.shape[:2],np.uint8);md=mg.copy()
_s=open("/home/claude/longo2/ab/cena.py").read();exec(_s[_s.index("def P(m,p):"):_s.index("S=3.0;big=")])
print(F0.shape)
S=2;F=cv2.resize(F0,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);out=[F.copy()]
for n,m in(('g',mg),('d',md)):
    M=cv2.resize(m,None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST);cv2.drawContours(out[0],cv2.findContours(M,0,2)[0],-1,(0,255,0) if n=='g' else (0,0,255),1)
    k=lambda r:np.ones((r,r),np.uint8);g=np.full(M.shape,cv2.GC_BGD,np.uint8);g[cv2.dilate(M,k(9))>0]=cv2.GC_PR_BGD;g[M>0]=cv2.GC_PR_FGD;g[cv2.erode(M,k(41))>0]=cv2.GC_FGD
    cv2.grabCut(F,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);r=((g==1)|(g==3)).astype(np.uint8)*255
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,k(3));N,L,st,_=cv2.connectedComponentsWithStats(r);
    if N>1: r=(L==1+st[1:,4].argmax()).astype(np.uint8)*255
    cv2.imwrite(f'm_{n}.png',r);v=F.copy();v[r==0]=(200,60,200);out.append(v)
v=np.hstack(out);cv2.imwrite('masc.jpg',cv2.resize(v,None,fx=2000/v.shape[1],fy=2000/v.shape[1]))
