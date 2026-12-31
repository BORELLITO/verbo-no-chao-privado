import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import compositor as C,mesa as M
SR=C.SR;E=C.estilos();T=41.0
cen=[('S01',0,'impacto'),('S02',4.5,'pulso'),('S03',6.9,'aperto'),('S04',12.3,'vitoria'),('S05',17.7,'recolhe'),('S06',22.5,'quieto'),('S07',29.4,'calor'),('S08',35.1,'abre')]
h={i:E['funcoes'][f]['h'][0] for i,_,f in cen}
c={"quadro":"HDB","final":"menor","cenas":{i:{"funcao":f,"porque":""} for i,_,f in cen},"sorteio":{"semente":20261232,"conjunto":"deserto","tom":"D","passo_s":.30,"desenho":[0,2,1,0,3,0,2,1],"motivo":[0,2,1,4,3,1],"ritmo":[1,.5,1.5],"harmonia":h,"tambor":[0,3,6,7]}}
mus,_,_=C.compor(c,{"cenas":[{"id":i,"ini":a} for i,a,_ in cen],"voz":36.18,"fim":36.6},[],T);N=len(mus);t=np.arange(N)/SR;env=np.ones(N)
def vale(a,b,g,r=.12):
    global env;env*=1-(1-g)*np.clip(np.minimum((t-a)/r,(b-t)/r),0,1)
vale(17.3,20.68,.35,.4);vale(21.62,23.3,.0,.05);mus=mus*env[:,None]
fx=M.Efeitos('ffmpeg','/tmp/master/efeitos',N);R=np.random.default_rng(7)
def grave(q,g,f=52,d=.5): # passo pesado: queda de tom, sem melodia
    n=int(d*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*(f*u+f*.9*.05*(1-np.exp(-u/.05))))*np.exp(-u/(d*.24));z=np.convolve(R.normal(0,1,n),np.ones(24)/24,'same')*np.exp(-u/.05);y=(y+.9*z)*np.minimum(u/.003,1)*g
    i=int(q*SR);m=min(n,N-i);fx.E[i:i+m]+=y[:m,None]
RE=73.42 # re2: todo grave do desenho de som na tonica da trilha
for k in(0,.9,1.8,2.7): grave(k+.01,.50,RE)
for k in range(8): grave(4.5+.3*k,.15 if k%2 else .20,RE*1.5 if k%2 else RE,.20)
fx.fundo(2658,0,12.3,-34);fx.fundo(1267,12.1,21.7,-33);fx.fundo(1267,29.0,41,-37)
fx.fundo(1330,2.9,4.9,-33);fx.fundo(364,6.8,12.6,-28);fx.fundo(2454,17.4,20.8,-26);fx.fundo(1210,29.5,35.8,-34)
fx.por('trovao',2395,13.95,-12,dur=4.5);fx.por('trovao',2395,.35,-19,dur=3.0)
fx.por('ar',1490,3.0,-17,pan=-.15);fx.por('sopro',1471,4.5,-18,pan=.15);fx.por('ar',2607,6.9,-14,pan=-.2);fx.por('ar',1461,9.0,-15,pan=.2);fx.por('sopro',2604,12.3,-14);fx.por('sopro',2632,14.6,-19,pan=.25)
fx.por('ar',2605,20.7,-12);fx.por('terra',3195,20.25,-22,dur=.45);fx.por('sopro',2604,36.3,-20)
grave(21.60,.80,RE,1.1);grave(21.60,.55,RE/2,1.3)
bc=C.Banco()
def bate(q,g,alvo=73.42): # timpano gravado reafinado para a nota da trilha
    y=bc.batida('timpano','*Timpani1_Hit_v3*');z=alvo*2/138.3;x=np.arange(0,len(y)-1,z);k=x.astype(int);f=(x-k)[:,None];y=y[k]*(1-f)+y[k+1]*f
    i=int(q*SR);n=min(len(y),N-i);fx.E[i:i+n]+=y[:n]/np.abs(y).max()*g
bate(.01,.40);bate(3.0,.36);bate(6.9,.32);bate(12.3,.40);bate(13.95,.42);bate(20.7,.32);bate(36.3,.42)
def sobe(q,g,d=1.6): # prato que cresce e corta no tempo exato
    y=bc.batida('prato_cresc','*Short*').copy();n=min(len(y),int(d*SR));p=int(np.argmax(np.abs(y).max(1)));a=max(0,p-n);y=y[a:p+int(.05*SR)];y=y/np.abs(y).max()*g*np.linspace(0,1,len(y))[:,None]**1.3;b=int(q*SR)-len(y)+int(.05*SR);fx.E[b:b+len(y)]+=y
sobe(12.3,.16);sobe(20.7,.14,1.0);sobe(36.3,.15,2.2)
from scipy.signal import butter,sosfiltfilt
v,_=sf.read('voz.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];g=np.clip(M.envelope(np.roll(v,-int(.05*SR)),.04,.25)/10**(-26/20),0,1);fala=np.abs(g)>.5
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
E_=.42*np.tanh(fx.E/.42)*(1-.38*g)[:,None];U=mus.astype(float);U-=sosfiltfilt(butter(2,[700,4500],'band',fs=SR,output='sos'),U,axis=0)*(.5*g)[:,None];U*=10**((-3.5*g)/20)[:,None]
U*=10**((r(v[fala])-11.5-r(U.mean(1)[fala]))/20);E_*=.80
w,_=sf.read('voz2.wav');w=np.pad(w,((0,max(0,N-len(w))),(0,0)))[:N];O=w+U+E_;z=np.ones(N);p,q=int(21.96*SR),int(22.6*SR);z[p:q]=np.linspace(1,.02,q-p);z[q:int(23.5*SR)]=.02;z[int(23.5*SR):int(23.6*SR)]=np.linspace(.02,1,int(23.6*SR)-int(23.5*SR));O*=z[:,None]
O*=np.clip((T-t)/1.2,0,1)[:,None];O*=10**((-16-M.lufs(O))/20)
print('voz menos musica',round(r(v[fala])-r(U.mean(1)[fala]),1),'voz menos efeitos',round(r(v[fala])-r(E_.mean(1)[fala]),1))
sf.write('som_bruto.wav',O.astype('float32'),SR,subtype='FLOAT')
