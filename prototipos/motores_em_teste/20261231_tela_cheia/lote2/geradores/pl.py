import sys;sys.path.insert(0,'/tmp/v5/lote')
from base import *
import base,re
def le(e):
    p=json.load(open(f'/home/claude/verbo-no-chao-privado/contracts/arte_{e}.json'));p['tela_cheia']=1;return p
def ob(p,n,q,t,i,tit,aut,**k):
    h=object.__new__(H);h.ep=p['episode'];h.p=p;H.ob(h,n,q,t,i,tit,aut,**k)
def pas(e,o,*pts,**k): return {"tipo":"passeio","obra":f"{e}-{o}","pontos":[list(x) for x in pts],**k}
def fim(p):
    cs=p['cenas'];p['cenas']={k:cs[k] for k in sorted(cs)}
    us={c['obra'] for c in cs.values() if c.get('obra')}|{x['obra'] for c in cs.values() for x in c.get('elementos',[]) if x.get('obra')}|{p['capa']['top']}|({p['pessoa']['obra']} if p.get('pessoa') else set())
    p['obras']={k:v for k,v in p['obras'].items() if k in us}
    json.dump(p,open(R+f"contracts/arte_{p['episode']}.json",'w'),ensure_ascii=False,indent=1)
    import subprocess;r=subprocess.run(['python3','-m','motores.travas','plano',f"contracts/arte_{p['episode']}.json"],cwd=R,env={**os.environ,'PYTHONPATH':R},capture_output=True,text=True);print(p['episode'],len(cs),'cenas |',(r.stdout+r.stderr).strip()[-700:])
