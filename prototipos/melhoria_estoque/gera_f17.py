import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
import copy
h=H('E37','mesa'); S=h.S; q='mf17'; h.p.pop('montagem')
for n,t,i,tit,aut,k in [('galhos','igreja',6,'Igreja de São Tiago, Winterswijk (árvore)','Piet Mondrian',{}),('nave','igreja',2,'Interior de uma igreja','Emanuel de Witte',{}),('feira','rua',10,'O velho mercado de peixe, Exeter','Autor desconhecido',{}),
 ('dados','taverna',3,'Os jogadores de dados','David Teniers, o Jovem',{'caixa':[0,0,1,.64]}),('naufragio','tempestade',2,'Navio contra a costa rochosa','Matthieu van Plattenberg',{}),('porto','cidade',3,'Mercadores num porto do sul','Thomas Wijck',{'caixa':[0,0,1,.60]}),
 ('mesa','casa',12,'Natureza-morta com pão, limão e taça','Monogramista DVH',{'caixa':[.03,.03,.97,.96]}),('trigo','campo',4,'Campo de trigo atrás do hospital Saint-Paul','Vincent van Gogh',{}),('sopa','moedas',10,'Interior na aldeia de Ring','Laurits Andersen Ring',{}),('porta','moedas',8,'Interior com o velho fogão, Lyngby','Vilhelm Hammershøi',{'caixa':[.02,.02,.98,.98]})]:
    h.ob(n,q,t,i,tit,aut,**k)
def E(o,**k): return {"e":"estampa","obra":f"E37-{o}",**k}
S['S01']['elementos'].insert(0,E('galhos'))
S['S03']['elementos'].insert(0,E('nave',ponto=[.5,.45]))
S['S05']['elementos'].insert(0,E('feira',ponto=[.45,.5]))
for e in S['S06']['elementos']:
    if e.get('id')=='v2': e['y']=835
    if e.get('id')=='v3': e['y']=940
S['S06']['elementos'].insert(0,E('dados',ponto=[.45,.5]))
S['S07']['elementos'].insert(0,E('naufragio',ponto=[.3,.5]))
S['S08']['elementos'].insert(0,E('porto',ponto=[.42,.5]))
S['S09']['elementos'].insert(0,E('mesa',ponto=[.36,.5]))
S['S10']['elementos'].insert(0,E('trigo',ponto=[.6,.5],w=1760))
S['S11']['elementos'].insert(0,E('sopa',ponto=[.62,.5]))
S['S12']['elementos'].insert(0,E('porta',ponto=[.6,.5]))
us={e['obra'] for c in S.values() for e in c['elementos'] if e.get('obra')}|{h.p['capa']['top']}; h.p['obras']={k:v for k,v in h.p['obras'].items() if k in us}
for f in ('contracts/arte_E37.json','prototipos/melhoria_estoque/arte_E37.json'): json.dump(h.p,open(R+f,'w'),ensure_ascii=False,indent=1)
print('E37',len(us),'obras')
