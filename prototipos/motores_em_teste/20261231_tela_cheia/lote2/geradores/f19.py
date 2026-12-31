import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E44','mesa'); S=h.S; h.p.pop('montagem')
for n,q,t,i,tit,aut,k in [('incendio','mf19','fogo',5,'Um incêndio à noite','Egbert van der Poel',{'caixa':[.02,.02,.98,.98]}),('vale','mf18','rio',8,'Capricho: vale e rio','John Laporte',{}),('sinai','mf18','deserto',5,'No deserto do Sinai','Eugen Bracht',{}),('palacio','mf19','palacio',1,'Interior de um palácio','Dirck van Delen e Anthonie Palamedesz.',{'caixa':[.01,.01,.99,.99]}),
 ('celeiro','mf18','abandono',3,'Interior de um celeiro','Isaac van Ostade',{}),('patio','mf19','patio',3,'Capricho: o pátio de um palácio','Francesco Guardi',{'caixa':[.03,.02,.97,.98]}),('olival','mf19','oliveiras',11,'Olival no lago de Garda','Carlo Brioschi',{}),('caminho','mf18','deserto',2,'Jerusalém vista do sudeste','Hans Andersen Brendekilde',{'caixa':[0,0,1,.93]}),
 ('lago','mf18','rio',9,'Rio Merced, vale de Yosemite','Albert Bierstadt',{'caixa':[.02,.02,.98,.97]}),('armadura','mf19','armas',5,'Natureza-morta com armadura','Theodoor Boeyermans',{})]:
    h.ob(n,q,t,i,tit,aut,**k)
def E(s,o,**k): S[s]['elementos'].insert(0,{"e":"estampa","obra":f"E44-{o}",**k})
E('S01','incendio',ponto=[.42,.5]);E('S03','vale',ponto=[.5,.5]);E('S04','sinai',ponto=[.6,.5]);E('S05','palacio',ponto=[.55,.5]);E('S06','celeiro',ponto=[.4,.5]);E('S07','patio',ponto=[.5,.5],w=1900);E('S08','olival',ponto=[.6,.5]);E('S09','caminho',ponto=[.42,.5]);E('S10','lago',ponto=[.5,.5]);E('S11','armadura',ponto=[.6,.5])
us={e['obra'] for c in S.values() for e in c['elementos'] if e.get('obra')}|{h.p['capa']['top']}; h.p['obras']={k:v for k,v in h.p['obras'].items() if k in us}
def el(s,i,**k):
    for e in S[s]['elementos']:
        if e.get('id')==i: e.update(k)
for f in ('contracts/arte_E44.json','prototipos/melhoria_estoque/arte_E44.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
el('S04','c2',y=895); el('S05','d1',y=800,fs=160); el('S06','e1',y=925,fs=96); el('S07','f2',y=870); el('S10','i1',y=855,fs=108)
S['S03']['camera']['foco'][0]['z']=1.02; S['S06']['camera']['foco'][0]['z']=1.36
for f in ('contracts/arte_E44.json','prototipos/melhoria_estoque/arte_E44.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
