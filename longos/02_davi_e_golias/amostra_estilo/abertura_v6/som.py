import sys,json,wave,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/verbo-no-chao-privado')
from som import compositor as C,mesa as M
from scipy.signal import butter,sosfiltfilt,fftconvolve
SR=C.SR;J=json.load(open('tempo.json'));T=J['T'];N=int(T*SR);t=np.arange(N)/SR;db=lambda x:10**(x/20);rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);F=lambda x,f,k,n=2:sosfiltfilt(butter(n,f,k,fs=SR,output='sos'),x,axis=0)
# ---- voz: a gravacao inteira; so os silencios crescem; a respiracao sobe para se ouvir
y=M.ff('ffmpeg',['-i','../ator/out/estilo_AT2_Enceladus.wav','-af','highpass=f=70','-f','f32le','-ac','1','-ar',str(SR),'-']).astype(float).copy()
ev=np.sqrt(np.convolve(y**2,np.ones(int(.03*SR))/int(.03*SR),'same'));fala=(ev>db(-46)).astype(float);fala=np.convolve(fala,np.ones(int(.10*SR)),'same')>0
g=np.where(fala,1.,np.where(ev>db(-69),db(17),db(6)));g=np.exp(np.convolve(np.log(g),np.hanning(int(.09*SR))/np.hanning(int(.09*SR)).sum(),'same'));y=y*g
sopro=~fala;q=F(y,[350,9000],'band');y=np.where(sopro,q*.9+y*.1,y)   # no sopro fica so o ar, sem grave
v=np.zeros(N)
for a,b,d in J['seg']: p=y[int(a*SR):int(min(b,len(y)/SR)*SR)];k=int(.03*SR);p=p.copy();p[:k]*=np.linspace(0,1,k);p[-k:]*=np.linspace(1,0,k);i=int((a+d)*SR);v[i:i+len(p)]+=p[:N-i]
sf.write('v0.wav',v.astype('float32'),SR);v=M.ff('ffmpeg',['-i','v0.wav','-af','equalizer=f=130:t=q:w=1:g=1.5,equalizer=f=300:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=1.8,highshelf=f=9000:g=1.5,acompressor=threshold=-24dB:ratio=1.8:attack=18:release=220:makeup=1,deesser=i=0.25','-f','f32le','-ac','1','-ar',str(SR),'-']).astype(float).copy();v=np.pad(v,(0,max(0,N-len(v))))[:N];v*=db(-17-M.lufs(v))
r_=np.random.default_rng(3);n=int(1.1*SR);ir=r_.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR*6.5)[:,None];ir[:int(.02*SR)]=0;ir=F(F(ir,240,'high'),3800,'low');ir/=np.sqrt((ir**2).sum(0));VO=np.stack([v+.07*fftconvolve(v,ir[:,k])[:N] for k in(0,1)],1)
# ---- trilha: uma linha so, em re menor, que cresce ate o encontro, pousa na queda e abre no titulo
P={n:(a,b) for n,a,b,_ in J['planos']};E=C.estilos();cen=[('S01',0,'impacto'),('S02',P['s2'][0],'pulso'),('S03',P['s3'][0],'aperto'),('S04',P['s4'][0],'vitoria'),('S05',P['s5'][0],'recolhe'),('S06',P['s7'][0],'quieto'),('S07',P['s8'][0],'calor'),('S08',P['s9'][0]-.1,'abre')]
c={"quadro":"HDB","final":"menor","cenas":{i:{"funcao":f,"porque":""} for i,_,f in cen},"sorteio":{"semente":20261240,"conjunto":"deserto","tom":"D","passo_s":.34,"desenho":[0,2,1,0,3,0,2,1],"motivo":[0,2,1,4,3,1],"ritmo":[1,.5,1.5],"harmonia":{i:E['funcoes'][f]['h'][0] for i,_,f in cen},"tambor":[0,3,6,7]}}
mus,_,_=C.compor(c,{"cenas":[{"id":i,"ini":a} for i,a,_ in cen],"voz":J['titulo']-.12,"fim":J['titulo']+.3},[],T);mus=mus[:N].astype(float);mus=np.pad(mus,((0,N-len(mus)),(0,0)))
bc=C.Banco();cama=np.zeros((N,2))
for nn,gg,pp in((38,.9,0),(45,.7,-.15),(50,.5,.15),(53,.36,-.25),(57,.32,.25)):
    t0=-.8
    while t0<T-1:
        z=bc.nota('cello_sus',nn).copy();k=min(len(z),int(3.6*SR));z=z[:k]*np.sin(np.linspace(0,np.pi,k))[:,None];i=int(max(0,t0)*SR);w=z[int(max(0,-t0)*SR):];m=min(len(w),N-i);cama[i:i+m]+=w[:m]*gg*np.array([min(1,1-pp),min(1,1+pp)]);t0+=1.75
def curva(pts): return np.interp(t,[a for a,_ in pts],[b for _,b in pts])
cq=curva([(0,.0),(1.2,.9),(P['s2'][0]+1,1.15),(P['s3'][0]+3,1.0),(P['s4'][0],1.25),(P['s4'][0]+3,.9),(P['s5'][0],1.0),(P['s5'][0]+2.5,1.5),(P['s6'][0],1.5),(P['s7'][0]+1,1.8),(P['s7'][0]+5,2.4),(P['s8'][0]+.3,1.9),(P['s8'][0]+2,1.3),(P['s9'][0],.5),(T,.3)]);mq=curva([(0,.8),(P['s3'][0],.95),(P['s4'][0]+3,1.1),(P['s5'][0]+.8,.7),(P['s6'][0]+.3,.75),(P['s6'][0]+1.2,.42),(P['s7'][0]+2,.55),(P['s8'][0]+1,.85),(P['s9'][0]+1,1.1),(T,1)])
rm=np.sqrt((mus**2).mean());U=mus*mq[:,None]+cama/np.sqrt((cama**2).mean())*rm*.72*cq[:,None]
f_=np.clip(M.envelope(np.roll(v,-int(.06*SR)),.05,.35)/db(-27),0,1);U-=F(U,[600,4200],'band')*(.5*f_)[:,None];U*=db(-3.0*f_)[:,None];fa=f_>.5;U*=db(rms(v[fa])-11.0-rms(U.mean(1)[fa]))
# ---- efeitos: poucos e macios
fx=M.Efeitos('ffmpeg','/tmp/master/efeitos',N);fx.fundo(2658,0,P['s4'][0],-37);fx.fundo(1267,P['s4'][0]-.6,T,-38);fx.fundo(364,P['s3'][0]-.2,P['s4'][0]+.5,-33)
fx.por('sopro',1471,P['s2'][0]+.15,-21,pan=-.15);fx.por('sopro',2604,P['s4'][0]+.9,-21,pan=.15);fx.por('trovao',2395,P['s3'][0]+2.6,-20,dur=5);fx.por('terra',3195,P['s5'][0]+1.2,-27,dur=.7)
Z=np.zeros(N)
def baque(q,g_,f=73.42,ata=.022,ca=.55,te=.35,br=600):
    n=int(3*ca*SR);u=np.arange(n)/SR;s=np.sin(2*np.pi*f*u)*np.exp(-u/ca)+.6*np.sin(np.pi*f*u)*np.exp(-u/(ca*1.3));z=F(r_.normal(0,1,n),br,'low');s=(s/1.5+z/np.abs(z).max()*np.exp(-u/(ca*.5))*te)*np.sin(np.clip(u/ata,0,1)*np.pi/2)**2*g_;i=int(q*SR);k=min(n,N-i);Z[i:i+k]+=s[:k]
for q,g_ in((.45,.22),(1.50,.28),(2.55,.34),(P['s2'][0]+.05,.30)): baque(q,g_,ca=.35)
baque(P['s6'][0]+1.15,.20,ca=.9,te=.6);baque(J['titulo'],.17,ca=.9,te=.15)
n=int(3.2*SR);u=np.arange(n)/SR;ir=np.stack([F(r_.normal(0,1,n),[50,2200],'band') for _ in(0,1)],1)*(np.exp(-u/.8)*np.clip(u/.03,0,1))[:,None];ir/=np.sqrt((ir**2).sum(0));X=fx.E*.85+Z[:,None]+.45*np.stack([fftconvolve(Z,ir[:,k])[:N] for k in(0,1)],1);X*=(1-.3*f_)[:,None]
O=VO+U+X;O*=(np.clip((T-t)/1.6,0,1)*np.clip(t/.05,0,1))[:,None];O*=db(-16-M.lufs(O));sf.write('bruto.wav',O.astype('float32'),SR,subtype='FLOAT')
print('voz-musica',round(rms(v[fa])-rms(U.mean(1)[fa]),1),'sopro ouvido dB',round(rms(v[(~fa)&(np.abs(v)>1e-4)]),1),'fala',round(rms(v[fa]),1),'pico',np.abs(O).max());print([round(rms(O[int(i*SR/2):int((i+1)*SR/2)])) for i in range(int(T*2))])
