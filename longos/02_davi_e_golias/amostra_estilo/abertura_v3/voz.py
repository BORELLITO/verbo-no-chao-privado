import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import mesa as M
SR=48000 if not hasattr(M,'SR') else M.SR;T=41.0;D='/home/claude/longo2/voz/tomadas/'
# arquivo, inicio, fim (s, no arquivo), entrada no video, legenda
P=[('L1_C2',.05,1.60,.95,'O gigante avança'),('L1_C2',2.02,3.36,4.95,'E o rapaz corre'),('L2_B1',.05,1.30,7.30,'Qualquer um correria'),('L2_B1',2.40,5.0,9.40,'Um exército inteiro já tinha corrido'),
('L3_A1',.05,3.0,12.85,None),('L4_B1',.05,1.48,18.05,'Você conhece o final'),('L4_B1',1.88,2.80,19.85,None),('L4_B1',2.80,3.45,20.82,None),('L5_C0',.05,4.16,23.75,None),('L6_C1',.05,2.40,30.0,'Davi deu a razão antes da luta'),('L6_C1',2.45,4.68,32.95,'E não falou da própria coragem')]
v=np.zeros(int(T*SR))
for a,i,f,q,_ in P:
    y=M.ff('ffmpeg',['-i',D+a+'.wav','-af',M.VOZ_EQ,'-f','f32le','-ac','1','-ar',str(SR),'-']).copy()[int(i*SR):int(f*SR)];k=int(.02*SR);y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k);e=np.abs(y)>.05*np.abs(y).max();on=np.argmax(e);off=len(y)-np.argmax(e[::-1]);z=int(q*SR)-on;v[z:z+len(y)]+=y;print(a,'fala',round(q,2),'a',round(q+(off-on)/SR,2))
v*=10**((-17-M.lufs(v))/20);sf.write('voz.wav',v.astype('float32'),SR)
