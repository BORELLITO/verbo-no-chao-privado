from pl import *
import json
le2=lambda e:json.load(open(R+f'contracts/arte_{e}.json'))
p=le2('E84');S=p['cenas']
if not any(k.endswith('koekkoek12') for k in p['obras']):
    ob(p,'koekkoek12','mfb','koekkoek',12,'Paisagem com vista ampla','Barend Cornelis Koekkoek')
    S['S01']['elementos'].insert(0,{"e":"estampa","obra":"E84-koekkoek12","ponto":[.5,.5],"estacao":"Z"})
fim(p)
p=le('E85');S=p['cenas'];p['tela_cheia']=1
if 'E85-cidade' not in p['obras']:
    ob(p,'cidade','mfb','cole',2,'A cidade em ruínas (O curso do império)','Thomas Cole')
    S['S01']['elementos'].insert(0,{"e":"estampa","obra":"E85-cidade","ponto":[.5,.5]})

fim(p)
