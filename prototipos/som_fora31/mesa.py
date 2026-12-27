"""Mesa de som do FORA 31: voz, efeitos reais e trilha em barramentos separados."""
import numpy as np, soundfile as sf, json, subprocess as sp, sys, librosa
from scipy.signal import butter, sosfilt, sosfiltfilt
SR=48000; T=70.37; N=int(T*SR); R='/home/claude/verbo-no-chao-privado/'; V='/tmp/vnc_52156179483/video.mp4'
rms=lambda x:20*np.log10(np.sqrt((np.asarray(x)**2).mean())+1e-9)
F=[0.0,1.88,3.99,8.53,16.86,22.31,26.55,30.33,35.33,40.08,45.94,50.79,56.48,58.85]
t=json.load(open('/tmp/v5/w73m/palavras.json')); W=t['palavras']; fala=np.zeros(N,bool)
for w in W: fala[int(w['ini']*SR):int(w['fim']*SR)]=1
def ff(args): r=sp.run(['ffmpeg','-v','error',*args],capture_output=True); assert r.returncode==0,r.stderr[-400:].decode(); return np.frombuffer(r.stdout,'<f4')
# VOZ: tira ronco e abafado, da presenca, segura picos; sem mexer em tempo nem timbre
EQ="highpass=f=75,equalizer=f=135:t=q:w=1.0:g=-2.0,equalizer=f=280:t=q:w=1.0:g=-2.5,equalizer=f=3000:t=q:w=0.9:g=3.0,highshelf=f=8500:g=2.0,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:makeup=1"
v=ff(['-i',R+'assets/voice/E73.mp3','-af',EQ,'-f','f32le','-ac','1','-ar',str(SR),'-']).copy(); v=np.pad(v,(0,max(0,N-len(v))))[:N]
import pyloudnorm as pl; me=pl.Meter(SR); v*=10**((-16.6-me.integrated_loudness(v[:int(61*SR)]))/20)
def env(x,a,r):   # envelope com ataque e soltura
    h=480; e=np.sqrt(np.convolve(x**2,np.ones(h)/h,'same'))[::h]; o=np.zeros_like(e); ca,cr=np.exp(-h/SR/a),np.exp(-h/SR/r); s=0
    for i,z in enumerate(e): c=ca if z>s else cr; s=c*s+(1-c)*z; o[i]=s
    return np.interp(np.arange(len(x)),np.arange(len(o))*h+h/2,o)
ve=env(np.roll(v,-int(.04*SR)),.03,.18); g=np.clip(ve/10**(-24/20),0,1)   # 0 = silencio, 1 = falando; antecipa 40 ms
# EFEITOS reais
def sfx(i,teto,hpf=120):
    y=ff(['-i',f'/tmp/v5/tr/sfx_{i}.mp3','-f','f32le','-ac','2','-ar',str(SR),'-']).reshape(-1,2).copy(); y=sosfilt(butter(2,hpf,'high',fs=SR,output='sos'),y,axis=0); a=abs(y).max(1); k=int(np.argmax(a>.08*a.max())); y=y[max(0,k-200):]; e=np.sqrt(np.convolve(y.mean(1)**2,np.ones(2400)/2400,'same')); return y/e.max()*10**(teto/20),int(np.argmax(e))
E=np.zeros((N,2)); log=[]
def poe(nome,i,quando,nivel,pan=0,pico=True,vel=1.0,dur=None):
    y,p=sfx(i,nivel)
    if vel!=1: x=np.arange(0,len(y)-1,vel); j=x.astype(int); y=y[j]; p=int(p/vel)
    if dur: n=int(dur*SR); y=y[:n].copy(); k=min(len(y),int(.06*SR)); y[-k:]*=np.linspace(1,0,k)[:,None]
    a=int(quando*SR)-(p if pico else 0); y=y[max(0,-a):]; a=max(0,a); n=min(len(y),N-a); E[a:a+n]+=y[:n]*np.array([min(1,1-pan),min(1,1+pan)]); log.append((round(quando,2),nome))
ev=json.load(open('/tmp/v5/w73m/ev.json')); r=np.random.default_rng(3)
for k,x in enumerate(F[1:]): poe('folha',1105 if k%2==0 else 1530,x-.05,-25,pan=.12*(-1)**k,vel=1+.05*((k*7)%3-1))
ult=-9; k=0
for x in sorted((x for x in ev if x['s']=='papel' and x.get('g',1)!=.28),key=lambda x:x['t']):
    q=x['t']+.12
    if q<.1 or q-ult<.3: continue
    ult=q; k+=1; forte=x['g']>.5; poe('tira',[2380,2384,2386][k%3],q,-28 if forte else -31,pan=(-.25,.2,.05)[k%3],vel=1+.04*((k*5)%3-1),dur=.45)
for x in (x for x in ev if x['s']=='caneta'): poe('caneta',2998,x['t']+x['d']*.5,-28,pan=.1,vel=1.28/max(.45,x['d']+.15))
tr=next((w for w in W if w['cena']=='S06' and w['t'].lower().startswith('escreveu')),None)
if tr: poe('escreve na terra',3195,tr['ini']+.55,-27,pan=.15)
E*=1.35*(1-.3*g)[:,None]   # os efeitos cedem um pouco quando ele fala
def musica(arq,ini=0,alvo=-22):
    y=ff(['-ss',str(ini),'-i',arq,'-f','f32le','-ac','2','-ar',str(SR),'-']).reshape(-1,2)[:N].copy(); y=np.pad(y,((0,N-len(y)),(0,0)))
    y=y*10**((alvo-me.integrated_loudness(y[:int(61*SR)]))/20)
    b=sosfiltfilt(butter(2,[700,4500],'band',fs=SR,output='sos'),y,axis=0); y=y-b*(.45*g)[:,None]   # abre espaco so na faixa da voz, so quando ele fala
    y*=10**((-4.5*g)/20)[:,None]; y[-int(3.2*SR):]*=(np.linspace(1,0,int(3.2*SR))**1.4)[:,None]; return y
def fecha(nome,M):
    X=v[:,None]+E+M; X*=10**((-16.0-me.integrated_loudness(X))/20); X.astype('<f4').tofile('/tmp/v5/tr/_x.f32'); f=fala; p=~fala; p[int(61*SR):]=0
    sp.run(['ffmpeg','-v','error','-y','-i',V,'-f','f32le','-ac','2','-ar',str(SR),'-i','/tmp/v5/tr/_x.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.84:level=0:attack=3:release=60','-c:a','aac','-b:a','192k','-t',str(T),'-movflags','+faststart',f'/tmp/v5/tr/{nome}.mp4'],check=True)
    m=M.mean(1); e=E.mean(1); print(nome,f'voz {rms(v[f]):.1f} | musica sob a voz {rms(m[f]):.1f} (dif {rms(v[f])-rms(m[f]):.1f}) | nas pausas {rms(m[p]):.1f} | 0-1.8 s {rms(m[:int(1.8*SR)]):.1f} | efeitos {rms(e[:int(61*SR)]):.1f} | final {rms(m[int(62*SR):int(67*SR)]):.1f}')
if __name__=='__main__':
    print(W[0]); from collections import Counter; print(Counter(b for a,b in log)); fecha('C',musica('/tmp/v5/tr/composta.wav',0,float(sys.argv[1]) if len(sys.argv)>1 else -23))
