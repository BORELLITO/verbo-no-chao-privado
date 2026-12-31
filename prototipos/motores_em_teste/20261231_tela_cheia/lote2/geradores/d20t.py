import json,sys
R='/tmp/v5/ramo/'
def corta(c,b,topo=0):
    """tira a parte de baixo (pes) da pintura e reescreve as coordenadas"""
    x=c.get('caixa',[0,0,1,1]); h=x[3]-x[1]; f=1/(b-topo); y=lambda v:round((v-topo)*f,4); c['caixa']=[x[0],round(x[1]+h*topo,4),x[2],round(x[1]+h*b,4)]
    if 'ponto' in c: c['ponto']=[c['ponto'][0],y(c['ponto'][1])]
    if 'cy' in c: c['cy']=y(c['cy'])
    if 'fonte' in c: a=c['fonte']; c['fonte']=[a[0],y(a[1]),a[2],y(a[3])]
    if 'perto' in c: c['perto']=[[a,min(1,max(0,y(v)))] for a,v in c['perto']]
if __name__=='__main__':
    p=json.load(open(R+'contracts/arte_E36.json')); S=p['cenas']
    corta(S['S02b'],.8); corta(S['S05'],.80); S['S03'].update(larg=2.85,x=380,x1=430)
    for f in ('contracts/arte_E36.json','prototipos/melhoria_estoque/arte_E36_tela_cheia.json'): json.dump(p,open(R+f,'w'),ensure_ascii=False,indent=1)
