import numpy as np, glob, re, json, librosa, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; L='/home/claude/sgossner/vsco-2-ce/'; T=70.37; N=int((T+3)*SR); rng=np.random.default_rng(31)
NT={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def midi(s): m=re.match(r'([A-G]#?)(-?\d)',s); return 12*(int(m[2])+1)+NT[m[1]]
_c={}
def abrir(p):
    if p not in _c:
        y,sr=sf.read(p,always_2d=True,dtype='float32'); y=y[:,:2] if y.shape[1]>1 else np.repeat(y,2,1)
        if sr!=SR: y=np.stack([librosa.resample(y[:,k],orig_sr=sr,target_sr=SR) for k in(0,1)],1)
        a=abs(y).max(1); i=int(np.argmax(a>.12*a.max())); y=y[max(0,i-240):].copy(); y[:120]*=np.linspace(0,1,120)[:,None]; _c[p]=y/(np.sqrt((y[:int(.5*SR)]**2).mean())+1e-9)*.1
    return _c[p]
class Inst:
    def __init__(s,g):   # g: pasta; nome tem _<nota>_v<k>_
        s.z={}
        for p in sorted(glob.glob(L+g+'/*.wav')):
            m=re.search(r'_([A-G]#?-?\d)_v(\d)',p)
            if m: s.z.setdefault(midi(m[1])+12,{}).setdefault(int(m[2]),[]).append(p)
        s.k=0
    def nota(s,n,forte=True):
        b=min(s.z,key=lambda x:abs(x-n)); v=s.z[b]; vs=v[max(v) if forte else min(v)]; s.k+=1; y=abrir(vs[s.k%len(vs)]); r=2**((n-b)/12)
        if abs(r-1)>1e-6: x=np.arange(0,len(y)-1,r); i=x.astype(int); f=(x-i)[:,None]; y=y[i]*(1-f)+y[i+1]*f
        return y
class Piano:
    def __init__(s):
        s.z={}
        mp={int(a):int(b) for a,b in re.findall(r'(\d{3})=(\d+)',open(L+'Keys/Upright Piano/MappingChart.txt').read())}
        for p in glob.glob(L+'Keys/Upright Piano/*.wav'):
            m=re.search(r'dyn(\d)_rr(\d)_(\d{3})',p)
            if m and int(m[3]) in mp: s.z.setdefault(mp[int(m[3])],{}).setdefault(int(m[1]),[]).append(p)
        s.k=0
    nota=Inst.nota
bas,cel,vla,piz,csu,vsu,wsu,bsu=[Inst('Strings/'+x) for x in('Solo Contrabass/Spic','Cello Section/spic','Viola Section/spic','Cello Section/pizzT','Cello Section/susvib','Viola Section/susvib','Violin Section/susVib','Solo Contrabass/SusNV')]; pia=Piano()
B={k:np.zeros((N,2),'f4') for k in('pulso','leito','piano','perc')}
def por(b,t,y,g,dur=None,pan=0,ata=0,sol=.12):
    y=y.copy()
    if dur: n=min(len(y),int((dur+sol)*SR)); y=y[:n]; k=min(n,int(sol*SR)); y[-k:]*=np.linspace(1,0,k)[:,None]**1.5
    if ata: k=min(len(y),int(ata*SR)); y[:k]*=(np.sin(np.linspace(0,np.pi/2,k))**2)[:,None]
    i=int(round(max(0,t)*SR)); n=min(len(y),N-i); 
    if n>0: B[b][i:i+n]+=y[:n]*g*np.array([min(1,1-pan),min(1,1+pan)],'f4')
def tim(t,forte,g): p=TI[0 if forte else 1]; por('perc',t,abrir(p),g)
def bumbo(t,v,g): por('perc',t,abrir(L+f'Percussion/BDrumNewhit_v{v}_rr{1+int(rng.integers(2))}_Sum.wav'),g)
def fpico(p): y,sr=librosa.load(p,sr=SR,duration=3); y=y[int(.3*sr):]; F=abs(np.fft.rfft(y*np.hanning(len(y)),2**18)); f=np.fft.rfftfreq(2**18,1/sr); k=(f>60)&(f<190); return f[k][np.argmax(F[k])]
tp={1:87.3,2:123.5,3:138.6,4:164.8,5:185.0}
def timp(t,n,g,v=3):   # timpano afinado na nota pedida
    alvo=librosa.midi_to_hz(n); i=min(tp,key=lambda k:abs(np.log2(tp[k]/alvo))); y=abrir(L+f'Percussion/Timpani/Timpani{i}_Hit_v{v}_rr{1+int(rng.integers(2))}_Sum.wav'); r=alvo/tp[i]; x=np.arange(0,len(y)-1,r); j=x.astype(int); f=(x-j)[:,None]; por('perc',t,y[j]*(1-f)+y[j+1]*f,g,3.5,sol=1.5)
D=lambda s:midi(s)
def acorde(t,d,ns,g,inst='c',ata=.5,forte=False,sol=.9):
    for n in ns: por('leito',t,{'c':csu,'v':vsu,'w':wsu,'b':bsu}[inst].nota(n,forte),g,d,pan={'c':.12,'v':-.1,'w':-.2,'b':0}[inst],ata=ata,sol=sol)
def grade(a,b,alvo=.302): n=max(2,round((b-a)/alvo)); return np.linspace(a,b,n+1)[:-1]
def ostinato(a,b,raiz,des,g,cres=(1,1),violas=None,baixo=True):
    """colcheias: a 1a de cada grupo de 4 acentua; o ultimo compasso antes da folha empurra"""
    q=grade(a,b); n=len(q)
    for i,t in enumerate(q):
        u=cres[0]+(cres[1]-cres[0])*i/max(1,n-1); ac=1.0 if i==0 else .8 if i%4==0 else .5 if i%2==0 else .42; h=t+rng.normal(0,.004)*(i>0)
        por('pulso',h,cel.nota(raiz+des[i%len(des)],ac>.7),g*ac*u,.5,pan=.15,sol=.25)
        if baixo and i%4==0: por('pulso',h,bas.nota(raiz-12,ac>.7),g*1.15*ac*u,.9,sol=.3)
        if violas is not None and i%2==1: por('pulso',h,vla.nota(raiz+violas,False),g*.38*u,.4,pan=-.25,sol=.2)
def pn(t,ns,g,d=3.2,forte=False):
    for n in ns: por('piano',t+rng.normal(0,.003),pia.nota(n,forte),g,d,pan=-.05,sol=1.2)
# --- folhas do video (segundos em que cada folha assenta)
F=[0.0,1.88,3.99,8.53,16.86,22.31,26.55,30.33,35.33,40.08,45.94,50.79,56.48,58.85,60.95]
Dm,Bb,Gm,Fa,C,A,Eb=D('D3'),D('A#2'),D('G2'),D('F2'),D('C3'),D('A2'),D('D#3')
# S01: impacto e pulso ja no 1o quadro
timp(0,D('D2'),1.0,4 if 0 else 3); bumbo(0,5,.8); pn(0,[D('D1'),D('D2'),D('A2')],.55,2.6,True); ostinato(0,F[1],Dm,[0,0,7,0,3,0],.62,(1,1),7)
timp(F[1],D('D2'),.8); bumbo(F[1],4,.55); pn(F[1],[D('D2'),D('F3'),D('A3')],.38,2.2,True); ostinato(F[1],F[2],Dm,[0,0,7,0,8,0,7],.62,(1,.85),7)
# S02
timp(F[2],D('A#1'),.55); ostinato(F[2],F[3]-.3,Bb,[0,0,7,0,4,0,7,0],.5,(1,1),4); acorde(F[2],F[3]-F[2],[D('F3'),D('A#3')],.20)
# S03 versiculo: o pulso para; leito e notas soltas
timp(F[3],D('D2'),.6); pn(F[3],[D('D2'),D('A2')],.34,4)
acorde(F[3],4.1,[D('D2'),D('A2'),D('F3')],.30,ata=.5); acorde(F[3],4.1,[D('D4')],.13,'v',.8); acorde(F[3]+4.1,2.2,[D('G2'),D('D3'),D('A#3')],.30); acorde(F[3]+4.1,2.2,[D('D4')],.13,'v',.5); acorde(F[3]+6.2,2.2,[D('A2'),D('E3'),D('A3')],.32); acorde(F[3]+6.2,2.2,[D('C#4')],.15,'v',.5)
for t,n in((2.1,'A3'),(4.1,'A#3'),(6.2,'C#4'),(7.2,'E4')): pn(F[3]+t,[D(n)],.26,2.6)
# S04
timp(F[4],D('D2'),.65); bumbo(F[4],3,.4); pn(F[4],[D('D2'),D('D3')],.34,2.5,True); ostinato(F[4],F[5],Dm,[0,0,7,0,3,0,7,0],.5,(.85,1.1),7); acorde(F[4],F[5]-F[4],[D('A3')],.12,'v',1.2)
# S05 armadilha: segunda bemol, aperta
timp(F[5],D('D#2'),.8); bumbo(F[5],5,.6); pn(F[5],[D('D#2'),D('A#2'),D('D#3')],.38,2.2,True); m=(F[5]+F[6])/2; ostinato(F[5],m,Eb,[0,0,7,0,4,0,7],.55,(1,1),7); ostinato(m,F[6],A,[0,0,7,0,4,0,10],.58,(1,1.15),7); acorde(m,F[6]-m,[D('C#3'),D('E3')],.2,ata=.3)
# S06 escreve na terra: pizzicato, quase silencio
for i,t in enumerate(grade(F[6],F[7],.604)): por('pulso',t,piz.nota([D('G2'),D('D3'),D('A#3'),D('D3')][i%4],i==0),.5,1.2,pan=.1,sol=.4)
acorde(F[6],F[7]-F[6],[D('G3'),D('A#3')],.12,'v',.8); pn(F[6]+1.2,[D('D4')],.22); pn(F[6]+2.4,[D('A#3')],.2)
# S07 um por um: o baixo desce um degrau a cada passo
q=np.linspace(F[7],F[8],9)[:-1]; ds=['D3','C3','A#2','A2','G2','F2','E2','A2']
for i,(t,n) in enumerate(zip(q,ds)):
    por('pulso',t,piz.nota(D(n),True),.62,1.1,sol=.4); por('pulso',t,bas.nota(D(n)-12,i==0),.42,.7,sol=.3); pn(t,[D(n)],.2,1.6); 
    por('pulso',(t+(q[1]-q[0])/2),cel.nota(D('A3') if i<6 else D('C#3'),False),.2,.4,sol=.2)
acorde(F[7],F[8]-F[7],[D('D4')],.1,'v',1.5)
# S08 so Jesus e ela: calor, sem pulso
acorde(F[8],2.4,[D('F2'),D('C3'),D('A3')],.32,ata=.6); acorde(F[8],4.75,[D('C4')],.14,'v',.8); acorde(F[8]+2.38,2.4,[D('A#1')+12,D('F3'),D('D4')],.32,ata=.5); pn(F[8],[D('F2'),D('C3')],.28,3.5); pn(F[8]+1.2,[D('A3')],.24); pn(F[8]+2.38,[D('A#2'),D('D4')],.24,3); pn(F[8]+3.6,[D('F4')],.2)
# S09 nem eu te condeno; vai: abre
h=[(0,[D('G2'),D('D3'),D('A#3')],'D4'),(1.95,[D('C3'),D('G3'),D('E4')-12],'G4'),(3.85,[D('F2'),D('C3'),D('A3')],'A4')]
for i,(o,ns,mel) in enumerate(h): du=(h[i+1][0] if i<2 else F[10]-F[9])-o; acorde(F[9]+o,du,ns,.34,ata=.4); acorde(F[9]+o,du,[D(mel)],.17,'w',.4); pn(F[9]+o,[ns[0],D(mel)],.27,2.6)
# S10 firme
timp(F[10],D('D2'),.65); bumbo(F[10],3,.4); pn(F[10],[D('D2'),D('A2')],.32,2,True); m=F[10]+(F[11]-F[10])/2; ostinato(F[10],m,Dm,[0,0,7,0,3,0,7,0],.5,(1,1),7); ostinato(m,F[11],Bb,[0,0,7,0,4,0,7,0],.5,(1,.8),4); acorde(m,F[11]-m,[D('D3'),D('F3')],.18)
# S11 quem foi ferido: recolhe
acorde(F[11],2.9,[D('G2'),D('D3'),D('A#3')],.32,ata=.6); acorde(F[11]+2.85,2.85,[D('A2'),D('E3'),D('A3')],.32,ata=.5); acorde(F[11],5.7,[D('D4')],.12,'v',1)
for t,n in((0,'G2'),(1.2,'D4'),(2.85,'A2'),(4.05,'C#4')): pn(F[11]+t,[D(n)],.25,2.6)
por('perc',F[12]-1.9,abrir(L+'Percussion/susCymb1-cresc-Short_v1.wav'),.035,1.9,sol=.2)
# S12 a pedra volta; depois o caminho
timp(F[12],D('D2'),.95); bumbo(F[12],5,.7); pn(F[12],[D('D1'),D('D2'),D('A2')],.5,2.2,True); ostinato(F[12],F[13],Dm,[0,0,7,0,3,0,7,0],.62,(1,1),7)
timp(F[13],D('A#1'),.6); acorde(F[13],1.1,[D('A#2'),D('F3'),D('D4')],.36,ata=.12); acorde(F[13]+1.05,1.05,[D('C3'),D('G3'),D('E4')],.36,ata=.12); pn(F[13],[D('A#2'),D('D4')],.32,1.4); pn(F[13]+1.05,[D('C3'),D('E4')],.32,1.4); ostinato(F[13],F[14],D('A#2'),[0,0,7,0],.35,(1,1),None,False)
# logo: re maior, resolve
f=F[14]; timp(f,D('D2'),.9); bumbo(f,4,.5); acorde(f,6.6,[D('D2'),D('A2'),D('D3'),D('F#3')],.36,ata=.25,sol=2.5); acorde(f,6.6,[D('A3'),D('D4')],.2,'v',.5,sol=2.5); acorde(f+.6,6,[D('F#4')],.15,'w',1.2,sol=2.5); pn(f,[D('D2'),D('A2'),D('F#3')],.42,5,True)
for t,n in((1.2,'A3'),(2.4,'D4'),(3.6,'F#4'),(5.0,'A4')): pn(f+t,[D(n)],.24,3.5)
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x,axis=0)
n=int(2.0*SR); ir=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR*3.4)[:,None]; ir[:int(.018*SR)]=0; ir=lp(hp(ir,220),5200); ir/=np.sqrt((ir**2).sum(0))
S=0
for k,(g,w) in {'pulso':(1.9,.15),'leito':(.68,.32),'piano':(1.5,.22),'perc':(2.0,.16)}.items():
    x=B[k]; print(k,round(20*np.log10(np.sqrt((x[:int(61*SR)]**2).mean())+1e-9),1)); S=S+g*x+w*g*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
S=hp(S,38)[:int(T*SR)]; S=np.tanh(S/(np.sqrt((S[:int(61*SR)]**2).mean())*7))*.7; sf.write('/tmp/v5/tr/composta.wav',S,SR); print('timpanos',{k:librosa.hz_to_note(v) for k,v in tp.items()})
s=S.mean(1); print([round(20*np.log10(np.sqrt((s[int(a*SR):int(b*SR)]**2).mean()))) for a,b in zip(F,F[1:]+[T])])
