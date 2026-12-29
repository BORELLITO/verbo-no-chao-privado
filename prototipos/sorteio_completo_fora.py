"""Prototipo do sorteio completo do FORA: montagem + cor + desenho das 12 cenas + entrada do versiculo. Proposta de 29/12/2026, aguarda o ok do dono. Nao liga na producao."""
import sys,random,hashlib,collections,difflib
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import vnc_montagem as V, vnc_cores as C
GR={'papel':4,'barro':4,'cafe':4,'areia':4,'noite':4,'vinho':4,'petroleo':1.6,'ameixa':1.6,'musgo':1.6,'salvia':1.6,'nevoa':1.6,'grafite':.4,'rosa':.4}
AT={**{k:v['atmosferas'] for k,v in C.direcao(C.R)['cores'].items()},'barro':['reflexao','intimidade','superacao']}
CLARA={'papel','areia','salvia','nevoa','rosa'}
D=["imagem no centro","imagem à esquerda, palavras ao lado","imagem à direita, palavras ao lado","close no rosto","cena larga, a câmera caminha","uma palavra gigante","palavras em cima, imagem embaixo","começa perto e abre","uma palavra só","sem palavra nenhuma"]
VE=["referência gigante, depois a página","imagem com a referência, depois a página","página e câmera no trecho esquecido"]
R=lambda s:random.Random(int(hashlib.sha256(s.encode()).hexdigest(),16))
def cor(ep,at,h):
    s=[k for k in GR if set(at)&set(AT[k])]; l=[k for k in s if k not in h[:3]] or [k for k in GR if k not in h[:3]]
    ig=len(h)>2 and len({x in CLARA for x in h[:3]})==1
    if ig: l=[k for k in l if (k in CLARA)!=(h[0] in CLARA)] or [k for k in GR if k not in h[:3] and (k in CLARA)!=(h[0] in CLARA)]
    w=[GR[k]*(1+len(set(at)&set(AT[k])))/(1+h[:12].count(k)) for k in l]; return R('cor2|'+ep).choices(l,w)[0]
def cenas(ep,ant):
    r=R('cenas|'+ep)
    for _ in range(6000):
        s=[]
        for k in range(10): s.append(r.choice([d for d in D if (not s or d!=s[-1]) and s.count(d)<(1 if d==D[-1] else 2)]))
        if len(set(s))>=7 and all(sum(x==y for x,y in zip(s,a))<=2 and difflib.SequenceMatcher(None,s,a).ratio()<=.5 for a in ant[:3]): return s
    raise SystemExit('sem saida')
T=[["reflexao","investigacao"],["tensao","drama"],["esperanca","tranquilidade"],["intimidade","reflexao"],["superacao","esperanca"],["misterio","tensao"],["tristeza","reflexao"],["grandiosidade","drama"]]
if __name__=='__main__':
    cc=collections.Counter();mm=collections.Counter();dd=collections.Counter();rep=0;tri=0;top=0;N=0
    for h in range(150):
        hm=[('x','mural'),('x','julgamento'),('x','mesa')];hc=['papel','ameixa','areia'];hd=[];r=random.Random(h)
        for k in range(24):
            ep=f'E{100+h*40+k}';m=V.escolher(ep,hist=hm,motor='fora_mesa')['nome'];c=cor(ep,r.choice(T),hc);s=cenas(ep,hd)
            rep+=c in hc[:3] or m in [x for _,x in hm[:3]]; tri+=len({x in CLARA for x in [c]+hc[:3]})==1
            top=max([top]+[sum(a==b for a,b in zip(s,z)) for z in hd[:3]]);hm.insert(0,(ep,m));hc.insert(0,c);hd.insert(0,s);cc[c]+=1;mm[m]+=1;dd.update(s);N+=1
    print(N,'episodios; cor ou montagem repetida dentro das 3 ultimas:',rep,'; 4 seguidos so claros ou so escuros:',tri,'; max cenas no mesmo desenho e lugar:',top,'de 10')
    for x in (cc,mm,dd): print({k:f'{v/sum(x.values())*100:.0f}%' for k,v in x.most_common()})
    hm=V.historico('E85',motor='fora_mesa');hc=[c for _,c in C.historico('E85')];print('historico',hm[:3],hc[:4]);hd=[]
    for n,at in zip(range(33,39),(T[0],T[1],T[2],T[3],T[5],T[4])):
        ep=f'E{n+52}';m=V.escolher(ep,hist=hm,motor='fora_mesa')['nome'];c=cor(ep,at,hc);s=cenas(ep,hd);print(n,at,m,c,R('v|'+ep).choice(VE),s);hm.insert(0,(ep,m));hc.insert(0,c);hd.insert(0,s)
