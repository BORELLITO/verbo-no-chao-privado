import json,urllib.parse,glob,os
R='/home/claude/verbo-no-chao-privado/'; C={}
for q in sorted(glob.glob('/tmp/v5/m*/log.txt')):
    k=q.split('/')[-2]
    for l in open(q):
        if l.startswith('VNC_ACERVO {'): d=json.loads(l[11:]); C[(k,d['tema'],d['n'])]=d
class H:
    def __init__(s,ep,mont):
        s.ep=ep; f=R+f'prototipos/melhoria_estoque/originais/arte_{ep}.json'; os.makedirs(os.path.dirname(f),exist_ok=True)
        if not os.path.exists(f): open(f,'w').write(open(R+f'contracts/arte_{ep}.json').read())
        s.p=json.load(open(f)); s.S=s.p['cenas']; s.p['montagem']=mont
    def ob(s,n,q,t,i,tit,aut,**k):
        d=C[(q,t,i)]; s.p['obras'][f'{s.ep}-{n}']={"fonte":"commons","url":"https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(d['arquivo'].replace(' ','_'))+("?width=3000" if d['w']>3000 else ""),"titulo":tit,"autor":aut,"lic":d['lic'],**k}
    def c(s,o,*pts,**k): return {"tipo":"passeio","obra":f"{s.ep}-{o}","pontos":[list(x) for x in pts],**k}
    def P(s,o,pt,l,z0,z1,**k): return {"tipo":"paisagem","obra":f"{s.ep}-{o}","ponto":pt,"larg":l,"z0":z0,"z1":z1,"base":1,**k}
    def J(s,o,pt,l,z0,z1,f=None,**k):
        x,y=pt; return {**s.P(o,pt,l,z0,z1,**k),"tipo":"janela","fonte":f or [x-.01,y-.01,x+.01,y+.01],"halo":1,"corte":k.get("corte",150)}
    def v(s,o,**k): s.p['variacao']=dict(objeto_simbolo=o,**k)
    def grava(s,cenas):
        s.p['cenas']=cenas; us={c['obra'] for c in cenas.values()}|{s.p['capa']['top']}|({s.p['pessoa']['obra']} if s.p.get('pessoa') else set()); s.p['obras']={k:v for k,v in s.p['obras'].items() if k in us}
        for f in (f'contracts/arte_{s.ep}.json',f'prototipos/melhoria_estoque/arte_{s.ep}.json'): json.dump(s.p,open(R+f,'w'),ensure_ascii=False,indent=1)
        print(s.ep,len(cenas),'cenas',len(s.p['obras']),'obras')
def som(ep,ideia,final,cenas,amb=None,conj=None):
    import subprocess
    f=R+f'contracts/som_{ep}.json'
    if not os.path.exists(f): subprocess.run(['python','tools/vnc_som.py','criar',ep]+(['--conjunto',conj] if conj else []),cwd=R,env={**os.environ,'PYTHONPATH':R},check=True,stdout=subprocess.DEVNULL)
    d=json.load(open(f)); d['ideia']=ideia; d['final']=final; d['cenas']={f'S{i+1:02d}':{"funcao":a,"porque":b} for i,(a,b) in enumerate(cenas)}
    if amb: d['ambientes']=amb
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
    E={**os.environ,'PYTHONPATH':R}; t=lambda *a: (lambda r:(r.stdout+r.stderr).strip())(subprocess.run(['python','tools/vnc_som.py',*a],cwd=R,env=E,capture_output=True,text=True))
    for n in ('',*'bcdefghijkmnpqr'):
        if n: t('sortear',ep,'--nonce',n)
        t('assinar',ep); v=t('validar',ep)
        if 'SOM_OK' in v: break
    print(v[-300:],'nonce',n or '-')
    open(R+f'prototipos/melhoria_estoque/som_{ep}.json','w').write(open(f).read())
