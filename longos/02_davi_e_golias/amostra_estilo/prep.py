import numpy as np,cv2
R=cv2.imread
f=R('img/FETTI-NM159249-DAVI.jpg');cv2.imwrite('fetti.jpg',cv2.resize(f[90:2350,90:2540],None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))
e=R('img/ELA-FOTO.jpg');cv2.imwrite('ela.jpg',cv2.resize(e,(1920,1280),interpolation=cv2.INTER_AREA))
c=R('img/CLE-CORINTIO.jpg');cv2.imwrite('elmo.jpg',cv2.resize(c,(1500,1591),interpolation=cv2.INTER_AREA))
g=R('img/FUGEL.jpg');g=cv2.resize(g,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(g,(0,0),2.2);g=cv2.addWeighted(g,1.45,b,-.45,0);cv2.imwrite('fugel.jpg',g,[1,93])
s=R('img/ISAIAS-CH53.jpg');cv2.imwrite('isa.jpg',s[100:1300,60:1960])
L=R('img/LUYKEN-47824.jpg');k=L.shape[1]/900
P=[(625,90),(690,105),(694,185),(670,196),(658,170),(652,200),(645,215),(682,238),(692,262),(740,262),(832,288),(832,302),(745,297),(715,332),(690,322),(674,350),(690,420),(698,465),(720,512),(705,521),(662,484),(657,500),(692,540),(727,590),(724,605),(690,634),(655,628),(688,600),(640,522),(602,472),(582,482),(580,590),(582,606),(515,610),(500,602),(545,580),(525,500),(528,440),(558,395),(553,378),(530,380),(500,332),(492,262),(430,217),(430,206),(492,210),(505,188),(530,173),(562,195),(572,222),(602,210),(595,190),(580,160),(610,138),(640,133),(622,118)]
m=np.zeros(L.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(P)*k).astype(np.int32)],255);m=cv2.dilate(m,np.ones((5,5),np.uint8));m=cv2.GaussianBlur(m,(0,0),7);m=((m>118)*255).astype(np.uint8);m=cv2.GaussianBlur(m,(0,0),1.1)
g=cv2.cvtColor(L,cv2.COLOR_BGR2GRAY).astype(float);a=np.clip((205-g)/125,0,1)*(m/255.)
y0,y1,x0,x1=[int(v*k) for v in(88,636,428,834)]
o=np.zeros((*L.shape[:2],4),np.uint8);o[...,:3]=(26,34,44)
# corpo com base de papel claro, para a figura ter massa
body=m/255.;ink=a;base=np.array((196,218,232.));col=base*(1-ink[...,None])+np.array((22,30,40.))*ink[...,None]
o[...,:3]=col;o[...,3]=(body*255).astype(np.uint8);o=o[y0:y1,x0:x1];o=cv2.resize(o,None,fx=1.4,fy=1.4,interpolation=cv2.INTER_CUBIC);cv2.imwrite('golias.png',o);print(o.shape)
q=R('img/QEIYAFA-FOTO.jpg');print(q.shape);rng=np.random.default_rng(5)
rock=q[1690:2090,1560:2160]
for n in range(5):
    S=420;yy,xx=np.mgrid[-1.15:1.15:S*1j,-1.15:1.15:S*1j];t=rng.uniform(-.5,.5);u=xx*np.cos(t)+yy*np.sin(t);v=(-xx*np.sin(t)+yy*np.cos(t))/rng.uniform(.68,.8);th=np.arctan2(v,u)
    r=np.hypot(u,v)/(1+.045*np.sin(2*th+n)+.03*np.sin(3*th+2*n));al=np.clip((1-r)*S/4,0,1);z=np.sqrt(np.clip(1-r**2.4,0,1))
    x=rng.integers(0,150);tx=cv2.resize(rock[:, x:x+400],(S,S)).astype(float);gr=cv2.cvtColor(tx.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(float);d=(gr-cv2.GaussianBlur(gr,(0,0),25))*.45
    lum=np.clip(.34+.75*np.clip(-.45*u-.6*v+.72*z,0,1.2),0,1.25);C=np.stack([np.clip((b0+d)*lum,0,255) for b0 in((150,166,178) if n%2 else (138,156,172))],-1)
    cv2.imwrite(f'pedra{n+1}.png',np.dstack([C,al*255]).astype(np.uint8))
