import sys,json; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E75','profundidade'); S=h.S; c=h.c; q='mh16'
h.ob('zahrtmann',q,'sonho',2,'Rei Salomão','Kristian Zahrtmann')
h.ob('duas',q,'maes',2,'Mulheres napolitanas com um bebê à beira-mar (1848)','Frederik Storch',caixa=[.02,.12,.98,.86])
h.ob('gelder',q,'sonho',17,'Figura do Antigo Testamento, provavelmente o rei Salomão','Arent de Gelder',caixa=[.02,.02,.98,.98])
h.ob('poussin',q,'juizo',1,'O julgamento de Salomão (1649)','Nicolas Poussin',caixa=[.17,.0,.83,.86])
h.ob('israel',q,'sonho',8,'Guilherme III como Salomão','Jan van Orley',caixa=[.02,.1,.98,.86],luz=[.8,.07,.55])
for x in S.values(): x.pop('onda',None)
h.v('a espada: pedida na abertura, ordenada no meio e vencida pelo pedido da mãe',abertura='o rei coroado com o nome SALOMÃO aceso; o fundo vira as mulheres em disputa e o rei passa pela câmera até a lâmina erguida',transicao='profundidade: cada cena muda por trás de quem fala, e a pessoa sai por último, como quem deixa o tribunal',virada='o pedido da mãe: a câmera recua dela, mostra a frieza da outra e só então o bebê nos braços de quem o salvou')
g={k:dict(v) for k,v in S.items()}; g['S01']['corpo']=188
h.grava({"S01":g['S01'],"S01b":g['S01b'],
"S02":g['S02'],"S02b":c('zahrtmann',[.5,.3,1.0],[.5,.3,1.12],em="S02:pedido-0.3"),
"S03":c('duas',[.56,.34,1.5],[.5,.38,1.12]),"S03b":{**g['S03'],"em":"S03:cada-0.3"},
"S04":g['S04'],"S05":c('dorme',[.44,.42,1.5],[.56,.52,1.1]),"S06":g['S06'],
"S07":c('gelder',[.52,.42,1.05],[.54,.3,1.5]),"S07b":{**g['S07'],"em":"S07:Salomão-0.4"},
"S08":c('poussin',[.47,.2,1.75],[.5,.32,1.15]),
"S09":g['S09'],"S10":g['S10'],
"S11":g['S11'],"S11b":c('israel',[.52,.6,1.15],[.65,.55,1.75],em="S11:Israel-0.4"),"S12":g['S12']})
d=json.load(open(R+'contracts/som_E75.json')); som('E75',d['ideia'],d['final'],[(d['cenas'][f'S{i:02d}']['funcao'],d['cenas'][f'S{i:02d}']['porque']) for i in range(1,13)],d.get('ambientes'))
