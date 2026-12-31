import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E39','dentro'); S=h.S; c=h.c; q='mh5'
if not S['S01'].get('titulo'): raise SystemExit('original errado')
h.p.pop('montagem',None)
h.ob('vale',q,'davi',18,'Paisagem com cena do Antigo Testamento','Cornelis van Poelenburch (Rijksmuseum)')
h.ob('tissot',q,'davi',4,'Davi lança a pedra','James Tissot')
h.ob('riacho',q,'riacho',4,'Riacho da montanha','Albert Bierstadt',luz=.42)
h.ob('ceu',q,'golias',14,'Davi com a cabeça de Golias (olhar ao céu)','Guercino')
h.ob('fuga',q,'golias',6,'Davi e Golias','Marcantonio Raimondi')
h.ob('triunfo',q,'batalha',1,'O triunfo de Davi','Nicolas Poussin')
h.ob('aponta',q,'golias',12,'Davi com a cabeça de Golias','Guercino')
h.p['obras']['E39-caravaggio']['luz']=.62
f28=dict(grupo='folio28')
S['S04']['caixa']=[.155,.15,.715,.79]; S['S04']['pontos']=[[.35,.45,1.0],[.5,.45,1.1]]
S['S06'].update(caixa=[.475,.105,.84,.40],pontos=[[.62,.4,1.0],[.68,.4,1.08]],**f28)
S['S07']['pontos']=[[.66,.62,2.8],[.66,.60,2.5]]
S['S05'].pop('frente',None); S['S05']['saida']='fusao'
S['S08'].update(caixa=[.40,.035,.975,.76],pontos=[[.46,.3,1.12],[.5,.3,1.0]])
S['S09'].pop('saida',None); S['S09']['saida']='fusao'
S['S10'].update(caixa=[.10,.29,.66,.90],pontos=[[.30,.5,1.0],[.33,.5,1.12]])
S['S11']['caixa']=[.01,.01,.99,.93]; S['S11']['pontos']=[[.25,.6,1.0],[.6,.6,1.12]]
S['S12']['pontos']=[[.55,.3,1.12],[.55,.28,1.0]]
h.v('as cinco pedras: do riacho para a mão de quem ninguém esperava',abertura='o gigante com o nome GOLIAS atrás; em "desafiou" a câmera atravessa a figura e cai no meio da batalha',transicao='a câmera atravessa Golias; as outras pinturas se fundem; a vela apaga antes da queda',virada='da resposta de Davi, olhando para o céu, para o gigante no chão')
h.grava({"S01":S['S01'],"S01b":S['S01b'],
"S02":S['S02'],"S02b":c('vale',[.45,.5,1.0],[.58,.5,1.12],em="S02:ido-0.3",saida='fusao',caixa=[.45,.30,.75,.98]),
"S03":S['S03'],"S04":S['S04'],"S04b":c('tissot',[.36,.4,1.12],[.38,.4,1.0],em="S04:enfrentar-0.4",saida='fusao',caixa=[.10,.15,.92,.70]),
"S05":S['S05'],"S06":S['S06'],"S07":S['S07'],"S07b":c('riacho',[.55,.6,1.0],[.58,.62,1.14],em="S07:pedras-0.35",saida='fusao',caixa=[.24,.42,.86,.99]),
"S08":S['S08'],"S09":S['S09'],"S09b":c('ceu',[.5,.3,1.08],[.5,.28,1.0],em="S09:batalha-0.5",saida='vela',caixa=[.055,.05,.945,.80]),
"S10":S['S10'],"S10b":c('fuga',[.75,.4,1.0],[.6,.4,1.12],em="S10:Os-0.3",saida='fusao',caixa=[.03,.05,.97,.95]),
"S11":S['S11'],"S11b":c('triunfo',[.5,.4,1.0],[.5,.4,1.1],em="S11:veio-0.6",saida='fusao',caixa=[.015,.16,.40,.88]),
"S12":S['S12'],"S12b":c('aponta',[.5,.3,1.0],[.5,.3,1.08],em="S12:Conta-0.4",saida='fusao',caixa=[.02,.02,.98,.70])})
som('E39','Começa no peso de um gigante que ninguém enfrenta e termina no grito de um povo que voltou a ter coragem.','maior',[
('impacto','quarenta dias de ameaça: o gigante entra pesado na primeira frase'),('recolhe','aparece quem ninguém esperava: a música abre espaço para o menino'),('caminho','Davi só veio trazer comida: passo simples de pastor'),('firme','ele ouve o desafio e se oferece: a música fica de pé com ele'),('aperto','a armadura do rei pesa e não é dele'),('quieto','ele tenta andar e para: quase nada de música'),('descida','cinco pedras e a água do riacho: tudo fica pequeno e claro'),('pulso','Golias zomba, e o tambor volta'),('abre','em nome do Senhor: a harmonia se abre antes da luta'),('impacto','o gigante cai: o golpe mais forte do vídeo'),('vitoria','Israel, que recuava, agora grita: ponto mais alto'),('volta','o tema da abertura volta manso para o convite')])
