from d20t import R
def cortam(c,b):
    """como corta, mas para pintura com margem criada no alto: b e a fracao final que fica"""
    m=(c.get('margem') or [0,0,0,0]);mt=m[1];h=1+mt;pf=b*h-mt;x=c.setdefault('caixa',[0,0,1,1]);x[3]=round(x[1]+(x[3]-x[1])*pf,4)
    if c.get('margem'):m[1]=round(mt/pf,4)
    c['ponto'][1]=round(c['ponto'][1]/b,4)
    if 'perto' in c:c['perto']=[[a,round(min(v/b,1.01),4)] for a,v in c['perto']]
    if 'fonte' in c:f=c['fonte'];c['fonte']=[f[0],round(f[1]/b,4),f[2],round(f[3]/b,4)]
def le(e):
    import json;return json.load(open(R+f'contracts/arte_{e}.json'))
def grava(p):
    import json;e=p['episode']
    for f in(f'contracts/arte_{e}.json',f'prototipos/melhoria_estoque/arte_{e}_tela_cheia.json'):json.dump(p,open(R+f,'w'),ensure_ascii=False,indent=1)
