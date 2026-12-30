import json,urllib.parse
R='/home/claude/verbo-no-chao-privado/'; C={}
for q in ('m40a','m36b','m36c'):
    for l in open(f'/tmp/v5/{q}/log.txt'):
        if l.startswith('VNC_ACERVO {'): d=json.loads(l[11:]); C[(q,d['tema'],d['n'])]=d
p=json.load(open(R+'prototipos/dores_20_plano_original_23dez.json')); O=p['obras']; S=p['cenas']
def ob(n,q,t,i,tit,aut):
    d=C[(q,t,i)]; O['E36-'+n]={"fonte":"commons","url":"https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(d['arquivo'].replace(' ','_'))+("?width=3000" if d['w']>3000 else ""),"titulo":tit,"autor":aut,"lic":d['lic']}
ob('aprisco','m36c','aprisco',3,'Aprisco (Schafstall)','Albert König')
ob('insone','m40a','contas',4,'Noite sem dormir','Edvard Munch')
ob('aurora','m40a','pastor',3,'Pastor com o rebanho na luz da tarde','August Fink')
ob('lago','m40a','aguas',3,'Tarde calma de verão junto a um lago','P. C. Skovgaard')
ob('garganta','m40a','vale',1,'Soldados numa garganta, com tempestade','Joseph Vernet')
ob('pausa','m40a','descansa',5,'Camponesa em repouso','Léon Lhermitte')
ob('cuida','m40a','cansado',5,'Convalescente','Nathaniel Hill')
ob('poente','m40a','vale',4,'Pôr do sol no vale do Hudson','Frederic Edwin Church')
P=lambda o,pt,l,z0,z1,**k: {"tipo":"paisagem","obra":"E36-"+o,"ponto":pt,"larg":l,"z0":z0,"z1":z1,"base":1,**k}
J=lambda o,pt,l,z0,z1,f,**k: {**P(o,pt,l,z0,z1,**k),"tipo":"janela","fonte":f,"halo":1,"corte":k.get("corte",150)}
s=S; [s[k].pop('entra',None) for k in ('S12',)]
s1b=dict(s['S01']); s1b.update(em="S01:cansado-0.35",aceso=True,fora=True,z0=1.1,z1=1.0,x=680,y=610)
s12b=dict(s['S12']); s12b.update(em="S12:pastor-0.35",fora=True)
s2=dict(s['S02']); s2['z0'],s2['z1']=1.1,1.0
s10=dict(s['S10']); s10['em']="S09:descanso-1.0"; s10['entra']="piscar"
p['montagem']='porta'
p['cenas']={
"S01":{"tipo":"porta","obra":"E36-aprisco","ponto":[.575,.45],"larg":2.7,"vao":[.535,.335,.612,.61],"aceso":True,"gama":.95},
"S01b":s1b,"S02":s2,
"S02b":J('insone',[.73,.25],1.53,1.0,1.08,[.66,.2,.8,.33],em="S02:cabeça-0.4",corte=120),
"S03":s['S03'],
"S03b":P('aurora',[.62,.35],1.9,1.0,1.07,em="S03:nada-0.3",verso="S03:nada",gama=1.5,claro=[205,196,186],raios=1,recuo=.1),
"S04":s['S04'],"S05":s['S05'],"S06":s['S06'],
"S06b":J('lago',[.42,.25],2.25,1.08,1.0,[.41,.24,.43,.26],em="S06:águas-0.3",gama=.75,recuo=.05,raios=1,corte=170),
"S07":s['S07'],
"S07b":J('garganta',[.62,.25],1.22,1.0,1.08,[.61,.24,.63,.26],em="S07:vale-0.3",gama=.85,recuo=.45,corte=150),
"S08":s['S08'],
"S08b":None,
"S09":s['S09'],"S09b":s10,
"S10":P('pausa',[.78,.25],1.25,1.0,1.06,perto=[[.355,.27],[.38,.18],[.5,.155],[.63,.19],[.67,.3],[.62,.36],[.73,.42],[.76,.58],[.71,.7],[.71,.99],[.2,.99],[.27,.75],[.27,.6],[.33,.45],[.35,.36]],macio=True,gama=1.2,recuo=.25,prof=1.08),
"S11":s['S11'],
"S11b":P('cuida',[.72,.2],1.5,1.05,1.0,em="S11:alguém-0.4",perto=[[.14,.99],[.14,.55],[.22,.36],[.34,.28],[.46,.32],[.52,.42],[.58,.28],[.7,.24],[.82,.32],[.86,.48],[.97,.62],[.97,.99]],macio=True,gama=.75,recuo=.3,prof=1.05),
"S12":J('poente',[.5,.38],1.5,1.0,1.06,[.35,.3,.65,.44],gama=.7,recuo=.1,corte=150),
"S12b":s12b}
del p['cenas']['S08b']
p['cenas']['S07']['entra']='escuro'; p['cenas']['S06']['entra']='clarao'; p['cenas']['S03'].pop('entra',None)
p['variacao']={"objeto_simbolo":"a porta do aprisco: fechada em volta de quem acorda cansado e aberta para o redil no fim",
"abertura":"o aprisco no escuro com um fio de ouro na porta; em 'cansado' a folha gira e o trabalhador curvado aparece do outro lado",
"transicao":"a câmera atravessa a porta e fica do lado de dentro; clarão nos pastos, escuro no vale, e volta à porta na última frase",
"virada":"a luz amanhece no versículo atrás do pastor, some quase toda no vale e termina sobre o redil visto pela porta"}
p['capa_motor']={"cena":"S03"}
json.dump(p,open(R+'contracts/arte_E36.json','w'),ensure_ascii=False,indent=1); print(len(p['cenas']),'cenas',len(O),'obras')
