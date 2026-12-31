import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import compositor as C,mesa as M
SR=C.SR;E=C.estilos();T=42.5
cen=[('S01',0,'impacto'),('S02',4.5,'pulso'),('S03',6.9,'aperto'),('S04',12.3,'vitoria'),('S05',17.7,'recolhe'),('S06',22.8,'quieto'),('S07',30.9,'calor'),('S08',36.6,'abre')]
h={i:E['funcoes'][f]['h'][0] for i,_,f in cen}
c={"quadro":"HDB","final":"menor","cenas":{i:{"funcao":f,"porque":""} for i,_,f in cen},"sorteio":{"semente":20261232,"conjunto":"deserto","tom":"D","passo_s":.30,"desenho":[0,2,1,0,3,0,2,1],"motivo":[0,2,1,4,3,1],"ritmo":[1,.5,1.5],"harmonia":h,"tambor":[0,3,6,7]}}
mus,_,_=C.compor(c,{"cenas":[{"id":i,"ini":a} for i,a,_ in cen],"voz":37.68,"fim":38.1},[],T);N=len(mus);t=np.arange(N)/SR;env=np.ones(N)
def vale(a,b,g,r=.12):
    global env;env*=1-(1-g)*np.clip(np.minimum((t-a)/r,(b-t)/r),0,1)
vale(17.3,21.0,.55,.8);mus=mus*env[:,None]
fx=M.Efeitos('ffmpeg','/tmp/master/efeitos',N);R=np.random.default_rng(7)
def grave(q,g,f=52,d=.5): # passo pesado: queda de tom, sem melodia
    n=int(d*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*(f*u+f*.9*.05*(1-np.exp(-u/.05))))*np.exp(-u/(d*.24));z=np.convolve(R.normal(0,1,n),np.ones(24)/24,'same')*np.exp(-u/.05);y=(y+.9*z)*np.minimum(u/.003,1)*g
    i=int(q*SR);m=min(n,N-i);fx.E[i:i+m]+=y[:m,None]
RE=73.42 # re2: todo grave do desenho de som na tonica da trilha
for k in(0,.9,1.8,2.7): grave(k+.01,.50,RE)
for k in range(8): grave(4.5+.3*k,.15 if k%2 else .20,RE*1.5 if k%2 else RE,.20)
fx.fundo(2658,0,12.3,-34);fx.fundo(1267,12.1,42.5,-35)
fx.fundo(1330,2.9,4.9,-33);fx.fundo(364,6.8,12.6,-28);fx.fundo(2454,17.4,20.8,-26);fx.fundo(1210,31.0,37.3,-34)
fx.por('trovao',2395,13.95,-12,dur=4.5);fx.por('trovao',2395,.35,-19,dur=3.0)
fx.por('ar',1490,3.0,-17,pan=-.15);fx.por('sopro',1471,4.5,-18,pan=.15);fx.por('ar',2607,6.9,-14,pan=-.2);fx.por('ar',1461,9.0,-15,pan=.2);fx.por('sopro',2604,12.3,-14);fx.por('sopro',2632,14.6,-19,pan=.25)
fx.por('ar',2605,20.7,-15);fx.por('terra',3195,20.25,-22,dur=.45);fx.por('sopro',2604,37.8,-20)
# ---- a queda: golpe seco e pequeno, joelhos, corpo que assenta na terra, tudo com cauda longa
from scipy.signal import fftconvolve,butter,sosfiltfilt
Z=np.zeros(N);RR=np.random.default_rng(11)
def baque(q,g,f=RE,ata=.014,cauda=.45,terra=.5,brilho=900): # ataque macio: corpo no chao, nao tambor
    n=int(3*cauda*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*f*u+.9*np.exp(-u/.05))*np.exp(-u/cauda)+.55*np.sin(2*np.pi*f/2*u)*np.exp(-u/(cauda*1.3))
    z=sosfiltfilt(butter(2,brilho,'low',fs=SR,output='sos'),RR.normal(0,1,n));z=z/np.abs(z).max()*np.exp(-u/(cauda*.55))*terra;y=(y/1.4+z)*np.sin(np.clip(u/ata,0,1)*np.pi/2)**2*g;i=int(q*SR);k=min(n,N-i);Z[i:i+k]+=y[:k]
def bronze(q,g,d=.5): # armadura e escudo, abafados
    n=int(4*d*SR);u=np.arange(n)/SR;y=sum(a*np.sin(2*np.pi*f*u+p)*np.exp(-u/(d*k)) for f,a,p,k in((293.7,1,0,1),(441,.6,1,.8),(698,.45,2,.6),(1046,.25,.5,.4),(1567,.12,1.4,.25)));y*=np.sin(np.clip(u/.006,0,1)*np.pi/2)*g/2.4;i=int(q*SR);Z[i:i+n]+=y[:min(n,N-i)]
baque(20.70,.20,110,.004,.07,.9,1800);bronze(20.72,.035,.25)
baque(21.82,.22,RE,.012,.20,.6);baque(21.92,.15,RE,.012,.18,.6);bronze(21.86,.030,.30)
bronze(22.12,.028,.35);baque(22.12,.07,147,.006,.08,.8,1500)
baque(22.78,.62,RE,.016,.62,.55,700);baque(22.94,.20,RE,.016,.35,.7,600);bronze(22.83,.045,.55)
n=int(2.6*SR);u=np.arange(n)/SR;po=sosfiltfilt(butter(2,[180,1500],'band',fs=SR,output='sos'),RR.normal(0,1,n));po=po/np.abs(po).max()*np.sin(np.clip(u/.25,0,1)*np.pi/2)**2*np.exp(-u/.75)*.085;i=int(22.80*SR);Z[i:i+n]+=po   # terra e capim assentando
n=int(3.4*SR);u=np.arange(n)/SR;ir=np.stack([sosfiltfilt(butter(2,[60,2600],'band',fs=SR,output='sos'),RR.normal(0,1,n)) for _ in(0,1)],1)*(np.exp(-u/.85)*np.clip(u/.03,0,1))[:,None];ir/=np.sqrt((ir**2).sum(0))
fx.E+=Z[:,None]+.42*np.stack([fftconvolve(Z,ir[:,k])[:N] for k in(0,1)],1)
bc=C.Banco()
def bate(q,g,alvo=73.42): # timpano gravado reafinado para a nota da trilha
    y=bc.batida('timpano','*Timpani1_Hit_v3*');z=alvo*2/138.3;x=np.arange(0,len(y)-1,z);k=x.astype(int);f=(x-k)[:,None];y=y[k]*(1-f)+y[k+1]*f
    i=int(q*SR);n=min(len(y),N-i);fx.E[i:i+n]+=y[:n]/np.abs(y).max()*g
bate(.01,.40);bate(3.0,.36);bate(6.9,.32);bate(12.3,.40);bate(13.95,.42);bate(20.7,.22);bate(37.8,.42)
def sobe(q,g,d=1.6): # prato que cresce e corta no tempo exato
    y=bc.batida('prato_cresc','*Short*').copy();n=min(len(y),int(d*SR));p=int(np.argmax(np.abs(y).max(1)));a=max(0,p-n);y=y[a:p+int(.05*SR)];y=y/np.abs(y).max()*g*np.linspace(0,1,len(y))[:,None]**1.3;b=int(q*SR)-len(y)+int(.05*SR);fx.E[b:b+len(y)]+=y
sobe(12.3,.16);sobe(20.7,.10,1.0);sobe(37.8,.15,2.2)
cama=np.zeros((N,2))
def fio(inst,nota,a,b,g,pan=0.,ata=1.2,sol=1.8):
    t0=a
    while t0<b:
        y=bc.nota(inst,nota).copy();n=min(len(y),int(3.4*SR));y=y[:n]*(np.sin(np.linspace(0,np.pi,n))**1.0)[:,None];i=int(t0*SR);k=min(n,N-i);cama[i:i+k]+=y[:k]*g*np.array([min(1,1-pan),min(1,1+pan)]);t0+=n/SR*.5
    z=np.clip((t-a)/ata,0,1)*np.clip((b+3.4-t)/sol,0,1);return z
E_c=np.clip((t-20.4)/1.6,0,1)*np.clip((33.0-t)/3.0,0,1)
for nn,g,p in((38,.9,0),(45,.7,-.15),(50,.55,.15),(53,.38,-.25),(57,.34,.25)): fio("cello_sus",nn,20.0,31.0,g,p)
cama*=(np.sin(E_c*np.pi/2)**2)[:,None];cama/=np.sqrt((cama[int(23*SR):int(26*SR)]**2).mean())
from scipy.signal import butter,sosfiltfilt
v,_=sf.read('voz.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];g=np.clip(M.envelope(np.roll(v,-int(.05*SR)),.04,.25)/10**(-26/20),0,1);fala=np.abs(g)>.5
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
E_=.42*np.tanh(fx.E/.42)*(1-.38*g)[:,None];U=mus.astype(float);rm=np.sqrt((U[int(7*SR):int(17*SR)]**2).mean());U*=(1-.45*np.clip((t-22.7)/.5,0,1)*np.clip((25.6-t)/1.8,0,1))[:,None];U+=cama*rm*1.0;U-=sosfiltfilt(butter(2,[700,4500],'band',fs=SR,output='sos'),U,axis=0)*(.5*g)[:,None];U*=10**((-3.5*g)/20)[:,None]
U*=10**((r(v[fala])-11.5-r(U.mean(1)[fala]))/20);E_*=.80
w,_=sf.read('voz2.wav');w=np.pad(w,((0,max(0,N-len(w))),(0,0)))[:N];O=w+U+E_;
O*=np.clip((T-t)/1.2,0,1)[:,None];O*=10**((-16-M.lufs(O))/20)
print('voz menos musica',round(r(v[fala])-r(U.mean(1)[fala]),1),'voz menos efeitos',round(r(v[fala])-r(E_.mean(1)[fala]),1))
sf.write('som_bruto.wav',O.astype('float32'),SR,subtype='FLOAT')
