import sys,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import compositor as C,mesa as M
SR=C.SR;E=C.estilos();T=41.0
cen=[('S01',0,'impacto'),('S02',4.55,'pulso'),('S03',7.0,'aperto'),('S04',12.4,'vitoria'),('S05',17.8,'recolhe'),('S06',22.5,'quieto'),('S07',29.3,'calor'),('S08',35.2,'abre')]
h={i:E['funcoes'][f]['h'][0] for i,_,f in cen}
c={"quadro":"HDB","final":"menor","cenas":{i:{"funcao":f,"porque":""} for i,_,f in cen},"sorteio":{"semente":20261232,"conjunto":"deserto","tom":"D","passo_s":.30,"desenho":[0,2,1,0,3,0,2,1],"motivo":[0,2,1,4,3,1],"ritmo":[1,.5,1.5],"harmonia":h,"tambor":[0,3,6,7]}}
mus,_,_=C.compor(c,{"cenas":[{"id":i,"ini":a} for i,a,_ in cen],"voz":36.0,"fim":36.4},[],T);N=len(mus);t=np.arange(N)/SR;env=np.ones(N)
def vale(a,b,g,r=.12):
    global env;env*=1-(1-g)*np.clip(np.minimum((t-a)/r,(b-t)/r),0,1)
vale(3.02,3.14,.1,.05);vale(17.3,20.72,.35,.4);vale(21.68,23.3,.0,.05);mus=mus*env[:,None]
fx=M.Efeitos('ffmpeg','/tmp/master/efeitos',N);R=np.random.default_rng(7)
def grave(q,g,f=52,d=.5): # passo pesado: queda de tom, sem melodia
    n=int(d*SR);u=np.arange(n)/SR;y=np.sin(2*np.pi*(f*u+f*.9*.05*(1-np.exp(-u/.05))))*np.exp(-u/(d*.24));z=np.convolve(R.normal(0,1,n),np.ones(24)/24,'same')*np.exp(-u/.05);y=(y+.9*z)*np.minimum(u/.003,1)*g
    i=int(q*SR);m=min(n,N-i);fx.E[i:i+m]+=y[:m,None]
for k in(.0,1.05,2.10): grave(k+.02,.50)
for k in range(1,6): grave(4.55+.46*k,.17,78,.22)
fx.fundo(2658,0,12.4,-34);fx.fundo(1267,12.2,21.7,-33);fx.fundo(1267,29.0,41,-37)
fx.fundo(1330,3.05,5.0,-25);fx.fundo(364,7.0,12.6,-28);fx.fundo(2454,17.7,20.8,-26);fx.fundo(1210,29.6,35.8,-34)
fx.por('trovao',2395,13.98,-11,dur=4.5);fx.por('trovao',2395,.35,-19,dur=3.0)
fx.por('ar',1490,3.1,-15);fx.por('sopro',1471,4.55,-18);fx.por('ar',2607,7.0,-16);fx.por('ar',1461,9.15,-19);fx.por('sopro',2604,12.4,-14);fx.por('sopro',2632,14.6,-18)
fx.por('ar',2605,20.72,-13);fx.por('terra',3195,20.3,-22,dur=.5)
grave(21.55,.85,44,1.1)
bc=C.Banco()
def bate(q,g):
    y=bc.batida('timpano','*Timpani1_Hit_v3*');i=int(q*SR);n=min(len(y),N-i);fx.E[i:i+n]+=y[:n]/np.abs(y).max()*g
bate(.02,.40);bate(3.1,.36);bate(7.0,.34);bate(12.4,.40);bate(13.98,.46);bate(20.76,.36);bate(37.0,.46)
r=lambda x:np.sqrt((x[np.abs(x).max(1)>1e-4]**2).mean())
O=mus/r(mus)*10**(-20.5/20)+fx.E;O[int(21.98*SR):int(22.9*SR)]*=np.linspace(1,.05,int(22.9*SR)-int(21.98*SR))[:,None] if 0 else 1
O*=np.clip((T-t)/1.2,0,1)[:,None];O=np.tanh(O*1.1)/1.1;sf.write('som_bruto.wav',O,SR)
