import json,urllib.parse
R='/home/claude/verbo-no-chao-privado/'; C={}
for l in open('/tmp/v5/m40a/log.txt'):
    if l.startswith('VNC_ACERVO {'): d=json.loads(l[11:]); C[(d['tema'],d['n'])]=d
p=json.load(open(R+'prototipos/historias_6_plano_original_24dez.json')); O=p['obras']; S=p['cenas']
def ob(n,t,i,tit,aut,**k):
    d=C[(t,i)]; O['E40-'+n]={"fonte":"Wikimedia Commons","url":"https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(d['arquivo'].replace(' ','_'))+("?width=3000" if d['w']>3000 else ""),"titulo":tit,"autor":aut,"lic":d['lic'],**k}
ob('chuva','diluvio',18,'O dilúvio (Livro dos Milagres de Augsburgo)','autor não identificado',caixa=[.18,.04,.84,.7])
ob('festa','diluvio',14,'A véspera do dilúvio','William Bell Scott')
ob('projeto','noe',11,'A construção da arca de Noé (projetos da arca)','Rijksmuseum, autor não identificado',caixa=[.1,.05,.92,.86],luz=1.5)
ob('andaime','noe',1,'A construção da arca','Jacopo Bassano')
ob('rampa','animais',8,'A entrada na arca','Jacopo Bassano')
ob('montes','diluvio',13,'O dilúvio','Ivan Aivazovsky')
ob('ararate','arca_mar',4,'A pomba enviada da arca','Gustave Doré',caixa=[.02,.02,.98,.5])
ob('volta','pomba',2,'A volta da pomba à arca','John Everett Millais',caixa=[.17,.035,.86,.6])
ob('arco','arcoiris',1,'Paisagem com arco-íris','Francis Bourgeois')
def c(o,a,b,olho=None,**k): return {"tipo":"passeio","obra":"E40-"+o,"pontos":[a,b],**({"olho":olho} if olho else {}),**k}
p['montagem']='mergulho'
s1=S['S01']; s1.pop('saida',None); s1.update(aceso=True,olho=[.46,.5]); s1['frente'].update(y0=890,y1=870,z0=.92,z1=1.0,sombra=.5)
s4=S['S04']; s4.pop('saida'); s4['frente'].pop('passa',None); s4['olho']=[.73,.36]
N={"S01":s1,
"S01b":c('chuva',[.5,.6,1.3],[.5,.5,1.0],[.5,.55],em="S01:dias-0.1"),
"S02":c('festa',[.5,.42,1.6],[.82,.45,1.3],[.86,.45]),
"S02b":c('vespera',[.3,.55,1.1],[.27,.6,1.7],[.26,.6],em="S02:Noé-0.3"),
"S03":c('conversa',[.42,.42,1.35],[.45,.45,1.02],[.45,.36]),
"S03b":c('projeto',[.5,.2,1.5],[.45,.62,1.3],[.42,.55],em="S03:arca-0.3"),
"S04":s4,
"S04b":c('andaime',[.5,.5,1.6],[.45,.5,1.05],[.45,.3],em="S04:tudo-0.2"),
"S05":c('rampa',[.25,.68,1.35],[.62,.42,1.5],[.7,.3]),
"S05b":c('bichos',[.55,.6,1.6],[.52,.55,1.0],[.52,.47],em="S05:animais-0.3"),
"S06":c('monaco',[.55,.3,1.08],[.6,.33,1.45],[.79,.47]),
"S07":c('diluvio',[.62,.5,1.4],[.36,.35,1.2],[.36,.25]),
"S07b":c('montes',[.36,.42,1.5],[.33,.45,1.0],[.14,.14],em="S07:até-0.3"),
"S08":c('luz',[.5,.45,1.55],[.48,.42,1.15],[.5,.45],harpa=S['S08']['harpa']),
"S08b":c('ararate',[.52,.5,1.0],[.52,.5,1.22],[.52,.5],em="S08:águas-0.3"),
"S09":c('solta',[.8,.38,1.5],[.62,.32,1.25],[.65,.22]),
"S10":c('pomba',[.4,.4,1.05],[.46,.4,1.35],[.5,.2]),
"S10b":c('volta',[.5,.5,1.0],[.5,.42,1.3],[.46,.45],em="S10:Ela-0.3"),
"S11":c('altar',[.6,.62,1.35],[.5,.35,1.0],[.4,.2]),
"S11b":c('arco',[.45,.5,1.1],[.82,.4,1.3],[.88,.4],em="S11:Deus-0.45"),
"S12":c('rosto',[.47,.36,1.35],[.47,.33,1.1])}
p['cenas']=N
p['variacao']={"objeto_simbolo":"a porta: a que se fecha antes da água, a janela por onde a pomba sai e a porta por onde todos saem",
"abertura":"a arca acesa com o nome atrás; em 'dias' a câmera entra pela cabine e sai debaixo da chuva",
"transicao":"mergulho: cada cena entra num ponto da pintura (a porta, o relâmpago, a luz no céu, a pomba) e sai na seguinte",
"virada":"a câmera entra na claridade do céu escuro e cai no raio de luz sobre a arca, quando Deus se lembra de Noé"}
json.dump(p,open(R+'contracts/arte_E40.json','w'),ensure_ascii=False,indent=1); print(len(N),'cenas',len(O),'obras')
