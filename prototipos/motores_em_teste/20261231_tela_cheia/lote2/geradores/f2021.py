import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
def faz(ep,L):
    h=H(ep,'mesa'); S=h.S; h.p.pop('montagem'); h.p['tela_cheia']=1
    for s,n,q,t,i,tit,aut,k,pt in L:
        h.ob(n,q,t,i,tit,aut,**k); S[s]['elementos'].insert(0,{"e":"estampa","obra":f"{ep}-{n}","ponto":pt})
    return h
def fim(h):
    us={e['obra'] for c in h.S.values() for e in c['elementos'] if e.get('obra')}|{h.p['capa']['top']}; h.p['obras']={k:v for k,v in h.p['obras'].items() if k in us}
    json.dump(h.p,open(R+f'contracts/arte_{h.ep}.json','w'),ensure_ascii=False,indent=1); print(h.ep,len(h.p['obras']))
def el(h,s,i,**k):
    for e in h.S[s]['elementos']:
        if e.get('id')==i: e.update(k)
m={'caixa':[.02,.02,.97,.97]}
h=faz('E47',[('pico','mf20','montanha',2,'Pico com nuvens passando','Caspar David Friedrich',m,[.6,.5]),('serra','mf20','montanha',4,'Clarão de sol na serra','Caspar David Friedrich',{},[.45,.5]),('estrada','mf20','estrada',1,'Estrada junto ao rio','Christoffer Wilhelm Eckersberg',{},[.55,.5]),('trigo','mf20','campo',4,'Campo de trigo','Giuseppe De Nittis',m,[.45,.5]),('trilha','mf20','campo',6,'Caminho entre os trigais','Claude Monet',{},[.55,.5]),('elbrus','mf18','noite',8,'Monte Elbrus ao luar','Arkhip Kuindzhi',{},[.5,.5]),('nuvens','mf20','ceu',2,'Nuvens','John Constable',{},[.5,.5]),('noite','mf18','noite',1,'Paisagem ao luar com ponte','Aert van der Neer',{},[.5,.5]),('capela','mf20','igreja',4,'Sexta-feira santa','Albin Egger-Lienz',{},[.5,.5]),('vila','mf19','estrada',8,'Estrada no campo','Salomon van Ruysdael',{},[.5,.5])] and
 [(s,)+x for s,x in zip(['S01','S03','S04','S05','S06','S07','S08','S09','S10','S11'],[('pico','mf20','montanha',2,'Pico com nuvens passando','Caspar David Friedrich',m,[.6,.5]),('serra','mf20','montanha',4,'Clarão de sol na serra','Caspar David Friedrich',{},[.45,.5]),('estrada','mf20','estrada',1,'Estrada junto ao rio','Christoffer Wilhelm Eckersberg',{},[.55,.5]),('trigo','mf20','campo',4,'Campo de trigo','Giuseppe De Nittis',m,[.45,.5]),('trilha','mf20','campo',6,'Caminho entre os trigais','Claude Monet',{},[.55,.5]),('elbrus','mf18','noite',8,'Monte Elbrus ao luar','Arkhip Kuindzhi',{},[.5,.5]),('nuvens','mf20','ceu',2,'Nuvens','John Constable',{},[.5,.5]),('noite','mf18','noite',1,'Paisagem ao luar com ponte','Aert van der Neer',{},[.5,.5]),('capela','mf20','igreja',4,'Sexta-feira santa','Albin Egger-Lienz',{},[.5,.5]),('vila','mf19','estrada',8,'Estrada no campo','Salomon van Ruysdael',{},[.5,.5])])])
el(h,'S04','c2',y=880); el(h,'S05','d2',y=895); el(h,'S05','d1',x=580); el(h,'S08','g1',y=930); el(h,'S10','i2',y=900); el(h,'S11','j3',y=900)
fim(h)
h=faz('E50',[(s,)+x for s,x in zip(['S01','S03','S04','S05','S06','S07','S08','S09','S10','S11'],[('lar','mf18','abandono',12,'Mãe e filho à mesa do café','Carl Holsøe',{},[.5,.5]),('jordao','mf20','tenda',1,'Josué atravessa o Jordão','Benjamin West',{},[.6,.5]),('travessia','mf18','deserto',3,'Acampamento nas montanhas do Atlas','Eugène Fromentin',{},[.5,.5]),('templo','mf18','ruinas',12,'Arcos em ruínas','Hubert Robert',{},[.5,.5]),('terra','mf18','deserto',6,'Vista do monte das Oliveiras','Hubert Sattler',{},[.5,.5]),('igreja','mf20','igreja',2,'Interior de uma igreja italiana','Johann Nepomuk Schödlberger',{},[.4,.5]),('celeiro','mf18','abandono',8,'Interior de um celeiro com pastor','David Teniers, o Jovem',{},[.5,.5]),('vale','mf18','rio',12,'Um vale com rio','Anton Doll',{},[.5,.5]),('meninas','mf20','campo',10,'Duas meninas com coroa de flores','Christian Eduard Boettcher',{'caixa':[0,0,1,.8]},[.5,.45]),('patio','mf19','patio',10,'Pátio de um palácio','Rudolf von Alt',{},[.5,.5])])])
el(h,'S04','c2',y=900); el(h,'S07','f1',y=890); el(h,'S09','h1',y=905); el(h,'S10','i3',y=890)
fim(h)
