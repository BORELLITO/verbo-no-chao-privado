import json,sys
R='/tmp/v5/ramo/'
def corta(p,s,b,topo=0):
    """HISTORIAS: tira a parte de baixo (pes) da pintura da cena e reescreve as coordenadas"""
    c=p['cenas'][s];o=p['obras'][c['obra']];x=o.get('caixa') or [0,0,1,1];h=x[3]-x[1];f=1/(b-topo);y=lambda v:round(min(1,max(0,(v-topo)*f)),4)
    o['caixa']=[x[0],round(x[1]+h*topo,4),x[2],round(x[1]+h*b,4)]
    c['pontos']=[[a,y(v),z] for a,v,z in c['pontos']]
    if 'olho' in c:c['olho']=[c['olho'][0],y(c['olho'][1])]
    if 'frente' in c:
        q=c['frente'];q['perto']=[[a,y(v)] for a,v in q['perto']]
        if 'ancora' in q:q['ancora']=[q['ancora'][0],y(q['ancora'][1])]
def grava(p):
    e=p['episode']
    for f in(f'contracts/arte_{e}.json',f'prototipos/melhoria_estoque/arte_{e}_tela_cheia.json'):json.dump(p,open(R+f,'w'),ensure_ascii=False,indent=1)
def le(e):return json.load(open(R+f'contracts/arte_{e}.json'))
