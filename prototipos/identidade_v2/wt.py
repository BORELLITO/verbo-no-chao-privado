# tempos reais das palavras: le a palavra colorida (karaoke alinhado) nos videos prontos
import subprocess,numpy as np
from scipy.ndimage import label
def run(f,T,cor):
    w,h=540,170
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-t',str(T),'-vf','crop=1080:340:0:1080,scale=540:170,fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(-1,h,w,3).astype(int); out=[];last=None
    for i,x in enumerate(a):
        r,g,b=x[...,0],x[...,1],x[...,2]
        m=((abs(r-242)<26)&(abs(g-176)<34)&(abs(b-196)<200)&(r-b>90)) if cor=='l' else ((b>215)&(b-g>35)&(r-g>5)&(r<225))
        if m.sum()<25: k=None
        else:
            ys,xs=np.where(m); k=(int(np.median(ys))//24,int(np.percentile(xs,4))//8,int(np.percentile(xs,96))//8)
        if k!=last and (k is None or last is None or abs(k[1]-last[1])+abs(k[2]-last[2])>2 or k[0]!=last[0]): out.append((round(i/30,2),k)); last=k
    return out
print('E36',run('/tmp/e36c/video.mp4',16.5,'r')); print('E37',run('/tmp/o37/video.mp4',19.5,'l'))
