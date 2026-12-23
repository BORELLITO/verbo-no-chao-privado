import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; r=np.random.default_rng(5)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,a:sosfilt(butter(2,a,fs=SR,output='sos'),x)
def vz(f,T):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-t',str(T),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); y=np.zeros(int(T*SR)); y[:len(x)]=x[:len(y)]; e=int(.35*SR); return y
def add(o,x,t,g=1,p=0):
    i=int(t*SR); x=x[:o.shape[0]-i]*g; o[i:i+len(x),0]+=x*(1-max(0,p)); o[i:i+len(x),1]+=x*(1+min(0,p))
def hit(): n=int(.28*SR); t=np.arange(n)/SR; return bp(r.normal(0,1,n),250,3800)*np.exp(-t*38)*.9+np.sin(2*np.pi*95*t*np.exp(-t*3))*np.exp(-t*24)*.8
def pen(d): n=int(d*SR); t=np.arange(n)/SR; return bp(r.normal(0,1,n),2200,7200)*(.35+.65*np.abs(np.sin(t*17+np.sin(t*5))))*np.minimum(1,np.minimum(t*30,(d-t)*20))
def whoosh(d,a=300,b=2600):
    n=int(d*SR); t=np.linspace(0,1,n); x=r.normal(0,1,n); e=np.sin(np.pi*t**1.4)**2; return (bp(x,a,b*.5)*(1-t)+bp(x,a*2,b)*t)*e
def boom(): n=int(2.6*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*6))))*np.exp(-t*1.7)+lp(r.normal(0,1,n),160)*np.exp(-t*3)*1.2
ir=np.stack([lp(r.normal(0,1,int(2.6*SR)),3800)*np.exp(-np.arange(int(2.6*SR))/SR*2.3) for _ in (0,1)],1); ir/=np.sqrt((ir**2).sum(0))
rev=lambda x:np.stack([fftconvolve(x[:,k],ir[:,k])[:len(x)] for k in (0,1)],1)
def pad(notes,d,at=1.6,rel=2):
    n=int(d*SR);t=np.arange(n)/SR;x=np.zeros((n,2))
    for f in notes:
        for c in (0,1):
            for dt in (-.35,.0,.4): x[:,c]+=sum(np.sin(2*np.pi*(f*2**(dt*(1+c*.3)/100))*h*t+r.uniform(0,6))/h**2.1 for h in range(1,6))
    x*=np.minimum(1,np.minimum(t/at,(d-t)/rel)).clip(0)[:,None]*(1+.12*np.sin(2*np.pi*.19*t))[:,None]; return x/len(notes)/3
def mixp(o,x,t,g): i=int(t*SR); x=x[:len(o)-i]; o[i:i+len(x)]+=x*g
def pluck(f,d=3.):
    n=int(d*SR);N=int(SR/f);b=lp(r.uniform(-1,1,N),5200);y=np.empty(n);y[:N]=b
    for i in range(N,n,N):
        m=min(N,n-i);p=y[i-N:i];y[i:i+m]=(.5*(p+np.roll(p,1))*.9965)[:m]
    return y
nt=lambda m:440*2**((m-69)/12)
def out(name,o,vo=None):
    if vo is not None:
        e=np.sqrt(np.maximum(lp(vo**2,4),0)); du=1-.45*np.clip(e/.06,0,1); o=o*du[:,None]+vo[:,None]
    n=len(o);f=np.minimum(1,(n-np.arange(n))/(.7*SR));o*=f[:,None]; o=np.tanh(o/ max(np.abs(o).max(),1e-6)*1.05)*.88
    (o.astype(np.float32)).tofile(name+'.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',name+'.f32','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',name+'.wav'],check=True)
V='/home/claude/verbo-no-chao-privado/assets/voice/'
T=16.2;v=vz(V+'E36.mp3',T);v[int(15.6*SR):]=0;v/=np.abs(v).max()/.8;o=np.zeros((len(v),2)); w=np.stack([lp(r.normal(0,1,len(v)),420) for _ in (0,1)],1);o+=w*.05
mixp(o,rev(pad([nt(38),nt(45),nt(53)],9.6)),0,.2);mixp(o,rev(pad([nt(34),nt(41),nt(50),nt(57)],8,2.2)),8.2,.2);mixp(o,rev(pad([nt(65),nt(69),nt(74)],5,2.4,1.5)),11.2,.12);add(o,boom(),.05,.22);add(o,whoosh(1.6,120,900),3.2,.2);add(o,whoosh(1.8,120,1100),8.1,.2);add(o,boom(),11.8,.2);out('a_d',o,v)
T=18.2;v=vz(V+'E37.mp3',T);v[int(17.75*SR):]=0;v/=np.abs(v).max()/.8;o=np.zeros((len(v),2));o+=np.stack([lp(r.normal(0,1,len(v)),600) for _ in (0,1)],1)*.02
for t,p in ((.05,-.4),(.85,.4),(1.45,-.3),(7.3,.4)): add(o,hit(),t+.12,.34,p)
add(o,hit(),15.1,.6);add(o,boom(),15.1,.24);add(o,pen(.8),2.6,.11);[add(o,pen(.28),5.55+i*.32,.16) for i in range(3)];add(o,pen(.8),10.7,.08)
for t,d in ((4.7,.7),(6.65,.8),(10.1,.75),(13.6,.85)): add(o,whoosh(d),t,.3)
q=60/92 # pulso discreto
for i in range(int(15/q)):
    n=int(.3*SR);t=np.arange(n)/SR
    if i%4 in(0,3): add(o,np.sin(2*np.pi*(52*t+1.5*(1-np.exp(-t*40))))*np.exp(-t*14),i*q,.2)
    add(o,rev(np.stack([pluck(nt([50,57,53,57,50,57,55,57][i%8]),1.2)]*2,1))[:,0],i*q,.10,.3)
out('a_f',o,v)
T=13.4;o=np.zeros((int(T*SR),2));o+=np.stack([lp(r.normal(0,1,len(o)),300) for _ in (0,1)],1)*.05;add(o,boom(),.4,.6);add(o,boom(),2.4,.5);mixp(o,rev(pad([nt(38),nt(45),nt(50)],7.5)),0,.34);x=whoosh(1.7,150,3000);add(o,x,4.7,.55);add(o,boom(),6.1,.6);mixp(o,rev(pad([nt(38),nt(45),nt(53),nt(57)],7.2,1)),6.1,.26)
h=np.zeros_like(o)
for i,m in enumerate([50,57,62,65,69,65,62,57,48,55,60,64,67,64,60,55,46,53,58,62,65]): add(h,pluck(nt(m)),6.7+i*.3,.3,((i%5)-2)*.2)
o+=h*.7+rev(h)*.5;c=np.zeros(len(o));ix=r.integers(int(6*SR),len(o)-200,150);c[ix]=r.uniform(.2,1,150);o+=bp(np.convolve(c,np.exp(-np.arange(150)/18))[:len(o)],1200,6000)[:,None]*.25;out('a_h',o)
