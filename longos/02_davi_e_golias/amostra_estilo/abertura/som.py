import sys,json,numpy as np,subprocess
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import compositor as C,mesa as M
SR=C.SR;E=C.estilos();T=37.0
cen=[('S01',0,'impacto'),('S02',5.0,'aperto'),('S03',10.2,'vitoria'),('S04',15.2,'pulso'),('S05',19.9,'quieto'),('S06',26.2,'calor')]
h={i:(E['funcoes'][f]['h'][0]) for i,_,f in cen};print(h)
c={"quadro":"HDB","final":"menor","cenas":{i:{"funcao":f,"porque":""} for i,_,f in cen},"sorteio":{"semente":20261231,"conjunto":"deserto","tom":"D","passo_s":.31,"desenho":[0,2,1,0,3,0,2,1],"motivo":[0,2,1,4,3,1],"ritmo":[1,.5,1.5],"harmonia":h,"tambor":[0,3,6,7]}}
tp={"cenas":[{"id":i,"ini":a} for i,a,_ in cen],"voz":32.0,"fim":32.2}
mus,_,_=C.compor(c,tp,[],T);N=len(mus);print(mus.shape,np.abs(mus).max())
t=np.arange(N)/SR
# respiros da montagem: silencio na queda e antes da pergunta
env=np.ones(N)
def vale(a,b,g,r=.12): 
    global env;env*=1-(1-g)*np.clip(np.minimum((t-a)/r,(b-t)/r),0,1)
vale(19.32,20.3,.04,.06)
mus=mus*env[:,None]
fx=M.Efeitos('ffmpeg','/tmp/master/efeitos',N)
fx.por('ar',1490,2.45,-15);fx.por('sopro',1471,5.05,-19);fx.por('sopro',2604,12.6,-15);fx.por('sopro',2604,15.25,-20)
for i in(1267,2658):
    try: fx.fundo(i,0,10.2,-37);fx.fundo(i,20.2,33,-40);print('vento',i);break
    except Exception as x: print('vento falhou',i,repr(x)[:80])
bc=C.Banco()
def bate(q,g): 
    y=bc.batida('timpano','*Timpani1_Hit_v3*');i=int(q*SR);n=min(len(y),N-i);fx.E[i:i+n]+=y[:n]/np.abs(y).max()*g
bate(.05,.42);bate(5.0,.3);bate(12.75,.5);bate(19.3,.62);bate(32.45,.42)
r=lambda x:np.sqrt((x[np.abs(x).max(1)>1e-4]**2).mean())
O=mus/r(mus)*10**(-21/20)+fx.E;O=np.tanh(O*1.1)/1.1
import soundfile as sf;sf.write('som_bruto.wav',O,SR)
