import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import mesa as M
SR=48000 if not hasattr(M,'SR') else M.SR;T=41.0;D='/home/claude/longo2/voz/tomadas/'
# arquivo, inicio, fim (s, no arquivo), entrada no video, legenda
P=[('L1_C2',.05,1.60,.95,'O gigante avança'),('L1_C2',2.02,3.36,4.80,'E o rapaz corre'),('L2_B1',.05,1.30,7.20,'Qualquer um correria'),('L2_B1',2.40,5.0,9.30,'Um exército inteiro já tinha corrido'),
('L3_A1',.05,3.0,12.75,None),('L4_B1',.05,1.48,18.0,'Você conhece o final'),('L4_B1',1.88,2.80,19.80,None),('L4_B1',2.80,3.45,20.80,None),('L5_C0',.05,4.16,23.75,None),('L6_C1',.05,2.40,30.0,'Davi deu a razão antes da luta'),('L6_C1',2.45,4.68,33.0,'E não falou da própria coragem')]
v=np.zeros(int(T*SR))
for a,i,f,q,_ in P:
    y=M.ff('ffmpeg',['-i',D+a+'.wav','-af',M.VOZ_EQ,'-f','f32le','-ac','1','-ar',str(SR),'-']).copy()[int(i*SR):int(f*SR)];k=int(.02*SR);y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k);e=np.abs(y)>.05*np.abs(y).max();on=np.argmax(e);off=len(y)-np.argmax(e[::-1]);z=int(q*SR)-on;v[z:z+len(y)]+=y;print(a,'fala',round(q,2),'a',round(q+(off-on)/SR,2))
v*=10**((-17-M.lufs(v))/20);sf.write('voz.wav',v.astype('float32'),SR)

C=[(.95,2.22,['O gigante avança']),(4.80,5.96,['E o rapaz corre']),(7.2,8.33,['Qualquer um correria']),(9.3,11.53,['Um exército inteiro já tinha corrido']),(12.75,14.33,['Mas Davi corre']),(14.41,15.37,['na direção dele']),(18.0,19.25,['Você conhece o final']),(19.8,20.60,['A pedra']),(20.8,21.36,['a queda']),(23.75,27.7,['E por que um rapaz sem espada','correu para onde ninguém queria ir?']),(30.0,31.8,['Davi deu a razão antes da luta']),(33.0,34.66,['E não falou da própria coragem'])]
json.dump([[a-.07,(b+.32 if i==len(C)-1 or C[i+1][0]-b>.5 else C[i+1][0]-.10),l] for i,(a,b,l) in enumerate(C)],open('cap.json','w'),ensure_ascii=False)
from scipy.signal import fftconvolve   # sala curta e quente: tira a voz do seco
g=np.random.default_rng(3);n=int(.9*SR);ir=g.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR*7.5)[:,None];ir[:int(.022*SR)]=0
for k in(0,1): ir[:,k]=M.sos(M.sos(ir[:,k:k+1],260,'high'),4200,'low')[:,0]
ir/=np.sqrt((ir**2).sum(0));w=np.stack([v+.085*fftconvolve(v,ir[:,k])[:len(v)] for k in(0,1)],1);sf.write('voz2.wav',w.astype('float32'),SR)
