import cv2, numpy as np
from rembg import new_session, remove
from PIL import Image
s=new_session('isnet-general-use')
def mask(im,f): return np.asarray(remove(Image.fromarray(im[...,::-1]),session=s,only_mask=True)).astype(np.float32)
def firm(m,lo,hi,k=9):
    a=np.clip((m-lo)/(hi-lo),0,1); b=cv2.morphologyEx((a>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((k*5,k*5))); 
    cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); o=np.zeros_like(b)
    for c in cs:
        if cv2.contourArea(c)>b.size*.004: cv2.drawContours(o,[c],-1,1,-1)
    return cv2.GaussianBlur(cv2.erode(o,np.ones((3,3))).astype(np.float32),(0,0),1.6)
def limpa(im,y=(1110,1380),cap=True):
    m=np.zeros(im.shape[:2],np.uint8); 
    if cap:
        r=im[y[0]:y[1]].astype(int); g=cv2.morphologyEx(im[y[0]:y[1]],cv2.MORPH_TOPHAT,np.ones((41,41)))
        m[y[0]:y[1]]=cv2.dilate((g.max(2)>70).astype(np.uint8)*255,np.ones((23,23)))
    m[90:335,415:665]=255; q=.4
    sm=cv2.resize(im,None,fx=q,fy=q); o=cv2.resize(cv2.inpaint(sm,cv2.resize(m,(sm.shape[1],sm.shape[0]),interpolation=0),7,cv2.INPAINT_TELEA),(im.shape[1],im.shape[0]))
    a=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.; return (im*(1-a)+o*a).astype(np.uint8)
def fundo(im,a,gr=25):
    q=300/max(im.shape); h=(cv2.dilate((a>.05).astype(np.uint8),np.ones((gr,gr))))*255
    sm=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); hs=cv2.resize(h,(sm.shape[1],sm.shape[0]),interpolation=0)
    o=cv2.GaussianBlur(cv2.resize(cv2.inpaint(sm,hs,5,cv2.INPAINT_TELEA),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),6)
    k=cv2.GaussianBlur(h,(0,0),12)[...,None]/255.; return (im*(1-k)+o*k).astype(np.uint8)
def png(f,im,a): cv2.imwrite(f,np.dstack([im,(np.clip(a,0,1)*255).astype(np.uint8)]))
def bw(im,sh=(20,12,8),hi=(236,222,214),g=1.25,c=(1,99.5)):
    l=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); lo,h=np.percentile(l,c); l=(np.clip((l-lo)/(h-lo),0,1)**g)[...,None]
    return (np.array(sh)*(1-l)+np.array(hi)*l).astype(np.uint8)
R=cv2.imread
# DORES
im=limpa(R('e_0.8.png')); a=firm(mask(im,0),60,140); cv2.imwrite('d1b.jpg',bw(fundo(im,a),g=1.5)); png('d1f.png',bw(im,g=1.35),a)
im=limpa(R('e_7.5.png')); cv2.imwrite('d2.jpg',bw(im,g=.95)); l=im.astype(np.float32).max(2); w=np.zeros(l.shape,np.float32); w[0:900,560:1000]=1; w=cv2.GaussianBlur(w,(0,0),14)*np.clip((l-60)/90,0,1); 
gold=(np.dstack([l*.38,l*.78,l*1.1])*1.25).clip(0,255); png('d2g.png',gold.astype(np.uint8),w)
im=limpa(R('e_10.5.png')); a=firm(mask(im,0),60,140); cv2.imwrite('d3b.jpg',bw(fundo(im,a),g=1.6)); png('d3f.png',bw(im,g=1.5,hi=(150,140,138)),a)
# FORA meio-tom com borda branca
def recorte(src,out,box,a=None,brd=15,g=.8):
    im=limpa(R(src),cap=False); 
    if a is None: a=firm(mask(im,0),50,130)
    x0,y0,x1,y1=box; im=im[y0:y1,x0:x1]; a=a[y0:y1,x0:x1].copy()
    l=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); l=cv2.createCLAHE(3,(6,6)).apply(l); K=2; l=cv2.resize(l,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; a=cv2.resize(a,None,fx=K,fy=K)
    lo,h=np.percentile(l[a>.5],[2,98]); l=np.clip((l-lo)/(h-lo),0,1)**g
    yy,xx=np.mgrid[0:l.shape[0],0:l.shape[1]]; t=np.pi/4; p=9.; u=(xx*np.cos(t)+yy*np.sin(t))*np.pi/p; v=(-xx*np.sin(t)+yy*np.cos(t))*np.pi/p
    ht=np.clip((l-(.5+.25*(np.cos(u)+np.cos(v))*.62))*6+.5,0,1); l=.55*l+.45*ht
    P=brd*K+20; l=np.pad(l,((P,0),(P,P))); a=np.pad(a,((P,0),(P,P))); d=cv2.dilate((a>.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(brd*2*K+1,)*2)); d=cv2.GaussianBlur((cv2.GaussianBlur(d.astype(np.float32),(0,0),9)>.5).astype(np.float32),(0,0),1.3)
    c=a*(22+l*226)+(1-a)*250; png(out,np.dstack([c*.97,c*.985,c]).clip(0,255).astype(np.uint8),d); print(out,l.shape)
recorte('g_0.8.png','f1.png',(0,60,1080,1105)); recorte('/tmp/idv/f_9.png','f2.png',(130,280,1080,1105),g=.6)
# HISTORIAS
im=R('/tmp/idv/h_davi.jpg'); a=firm(np.asarray(Image.open('davi_m.png')).astype(np.float32),25,110,7); cv2.imwrite('h1b.jpg',fundo(im,a,45),[1,93]); png('h1f.png',im,a)
im=R('/tmp/idv/h_saul.jpg'); m=np.asarray(Image.open('saul_m.png')).astype(np.float32); h=m.copy(); h[:,:1800]=0; ah=firm(h,60,150,5); cv2.imwrite('h2b.jpg',fundo(im,ah,35),[1,93]); png('h2f.png',im,ah)
