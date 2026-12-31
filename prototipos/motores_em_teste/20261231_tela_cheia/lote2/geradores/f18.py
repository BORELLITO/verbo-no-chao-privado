import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E41','mesa'); S=h.S; q='mf18'; h.p.pop('montagem')
for n,t,i,tit,aut,k in [('barcos','praia',1,'Barcos de pesca na praia','Abraham Hulk, o Velho',{'caixa':[.02,.02,.98,.97]}),('jerusalem','deserto',4,'Jerusalém vista do monte das Oliveiras, ao nascer do sol','Edward Lear',{}),('babilonia','ruinas',8,'Semíramis e a construção da Babilônia','Louis de Caullery',{'caixa':[0,0,1,.97]}),
 ('tigre','rio',2,'Cena de rio às margens do Tigre','Abdul Qadir al-Rassam',{}),('fazenda','abandono',1,'Uma fazenda abandonada','Ernest Lawson',{'caixa':[.01,.01,.99,.93]}),('acampamento','batalha',10,'Um acampamento militar','Philips Wouwerman',{'caixa':[.02,.02,.98,.97]}),
 ('livros','estudo',1,'Natureza-morta com jarro, vela e livros','John Frederick Peto',{'caixa':[.02,.03,.98,.98]}),('parreiral','vinha',6,'Paisagem com vinhedos','Jean-Baptiste Antoine Guillemet',{'caixa':[.01,.01,.99,.94]}),('noite','noite',10,'Noite de luar no rio','Lev Kamenev',{})]:
    h.ob(n,q,t,i,tit,aut,**k)
def E(s,o,**k): S[s]['elementos'].insert(0,{"e":"estampa","obra":f"E41-{o}",**k})
E('S01','barcos',ponto=[.62,.55]);E('S03','jerusalem',ponto=[.62,.5]);E('S05','babilonia',ponto=[.42,.5]);E('S06','tigre',ponto=[.35,.5]);E('S07','fazenda',ponto=[.45,.5]);E('S08','acampamento',ponto=[.35,.5]);E('S09','livros',ponto=[.62,.5]);E('S10','parreiral',ponto=[.55,.5]);E('S11','noite',ponto=[.5,.5])
us={e['obra'] for c in S.values() for e in c['elementos'] if e.get('obra')}|{h.p['capa']['top']}; h.p['obras']={k:v for k,v in h.p['obras'].items() if k in us}
for f in ('contracts/arte_E41.json','prototipos/melhoria_estoque/arte_E41.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
for s,i,k in (('S06','d2',dict(texto='PRIMEIRO A MÃO',fs=80,y=940)),('S09','g3',dict(y=790,fs=58,x=26,rot=-1.2,de='esq'))):
    for e in S[s]['elementos']:
        if e.get('id')==i: e.update(k)
for f in ('contracts/arte_E41.json','prototipos/melhoria_estoque/arte_E41.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
S['S03']['camera']['foco'][0]['z']=1.02; S['S06']['camera']['foco'][0]['z']=1.36
for f in ('contracts/arte_E41.json','prototipos/melhoria_estoque/arte_E41.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
