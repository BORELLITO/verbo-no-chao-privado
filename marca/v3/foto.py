import cv2,numpy as np
a=cv2.imread('s_25.8.png').astype(np.float32); H,W=a.shape[:2]; f=a.copy()
s=cv2.GaussianBlur(a,(0,0),6); x0,x1=432,652
t=np.linspace(0,1,x1-x0)[None,:,None]
L=s[80:334,x0-14:x0-4].mean(1,keepdims=True);R=s[80:334,x1+4:x1+14].mean(1,keepdims=True); p=L*(1-t)+R*t; p=cv2.GaussianBlur(p,(0,0),5)
hi=(a-cv2.GaussianBlur(a,(0,0),6))[80:334,200:200+x1-x0]; f[80:334,x0:x1]=p+hi*.8
m=np.zeros((H,W),np.float32); m[92:316,444:640]=1; m=cv2.GaussianBlur(m,(0,0),7); m=np.clip(m*1.6,0,1)[...,None]
o=a*(1-m)+f*m
o=np.clip(o,0,255)/255; o=o**.86; o=np.clip(o*1.04,0,1)*255   # levanta meios tons para celular
o=o.astype(np.uint8); b=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.45,b,-.45,0)
cv2.imwrite('saulo.png',o)
r=np.random.default_rng(4); n=cv2.GaussianBlur(r.normal(128,60,(512,512)).astype(np.float32),(0,0),.8); cv2.imwrite('grao.png',np.clip(n,0,255).astype(np.uint8))
