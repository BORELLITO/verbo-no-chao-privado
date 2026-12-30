import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E45','costas'); S=h.S; q='m22d'
h.ob('pessoa','m22e','costasC',2,'Repouso (1905)','Vilhelm Hammershøi')
h.ob('lua',q,'noite',5,'Estudo de céu e paisagem ao luar','Johan Christian Dahl')
h.ob('estrelas','m22e','noite2',2,'Noite estrelada','Jean-François Millet')
h.ob('ovelhas',q,'manha',9,'Paisagem ao nascer do sol','Maksymilian Gierymski')
h.ob('larvik',q,'noite',9,'Larvik ao luar (1839)','Johan Christian Dahl')
h.ob('costura',q,'costura',14,'Mulher costurando junto à janela, com uma criança','André Waroquy')
h.ob('pardais',q,'aves',11,'Pardais no feixe de aveia (1892)','Bruno Liljefors')
h.ob('lavra',q,'semeador',3,'Alegoria do outono','Sebastiaen Vrancx')
h.ob('visita',q,'ajuda',14,'A visita à doente','Wilhelm Gause')
h.ob('mar',q,'manha',13,'Nascer do sol junto ao mar (1923)','Frederik Larsen-Særsløv')
h.ob('salgueiros',q,'caminho',3,'Os salgueiros de Marissel','Jean-Baptiste Camille Corot')
h.ob('costa',q,'manha',14,'Paisagem costeira na luz da manhã (c. 1817)','Caspar David Friedrich')
h.ob('jesus','m22f','jesusA',15,'Cristo e a samaritana junto ao poço (c. 1640)','Guercino')
cz=[.01,.01,.99,.99]; T=lambda *q:[[round((.15+(x-.005)/.57)/1.75,4),round((.3+(y-.01)/.91)/1.3,4)] for x,y in q]
h.p['pessoa']={"obra":"E45-pessoa","contorno":[[.36,.28],[.385,.17],[.45,.12],[.54,.12],[.63,.17],[.66,.27],[.62,.39],[.62,.44],[.77,.49],[.83,.6],[.885,.74],[.86,.84],[.8,.9],[.8,.985],[.1,.985],[.05,.92],[.1,.78],[.16,.62],[.2,.5],[.4,.44],[.42,.39]],"centro":[.5,.5],"tela":[775,935],"larg":.72,"base_pessoa":.96,"gama":1.0}
sp=lambda k,**e: {**{a:b for a,b in S[k].items() if a!='entra'},"sem_pessoa":True,**e}
h.v('a cadeira de quem não dorme: a mesma mulher, de costas, vê a lua virar manhã',abertura='de costas, acordada diante da lua entre nuvens; em "tirado" tudo pisca e surge um ancião acordado ao lado da vela',transicao='o mundo muda diante dela: piscar na vigília, escuro antes do versículo, clarão quando o dia chega',virada='quem velava sozinha diante da lua termina diante de Jesus, que olha para ela, com a luz entre os dois')
h.p['capa_motor']={"cena":"S12b"}
h.grava({
"S01":h.P('lua',[.3,.59],1.72,1.1,1.0,gama=.8,caixa=cz,aceso=True),
"S01b":sp('S01',em="S01:tirado-0.2",entra="piscar",aceso=True),
"S02":sp('S02'),
"S02b":h.P('estrelas',[.45,.5],1.62,1.0,1.08,em="S02:mas-0.3",gama=.55,caixa=cz,recuo=.1),
"S03":{**S['S03']},
"S03b":h.P('ovelhas',[.62,.45],1.75,1.0,1.07,em="S03:basta-0.3",gama=1.35,caixa=cz,verso="S03:Portanto",raios=1),
"S04":h.P('larvik',[.6,.43],2.05,1.06,1.0,gama=1.0,caixa=cz,recuo=.45),
"S04b":sp('S04',em="S04:hoje-0.3"),
"S05":sp('S05'),
"S05b":h.P('costura',[.42,.31],1.58,1.06,1.0,em="S05:roupa-0.4",gama=1.4,caixa=cz,sem_pessoa=True),
"S06":h.P('pardais',[.42,.48],1.72,1.0,1.08,gama=1.35,caixa=cz),
"S06b":h.P('pombas',[.5,.3228],1.62,1.08,1.0,em="S06:você-0.3",gama=1.35,caixa=cz,margem=[0,.06,.4,0]),
"S07":h.P('lavra',[.24,.5],1.86,1.0,1.06,gama=1.3,caixa=cz),
"S07b":{**S['S07'],"em":"S07:carregar-0.6","entra":"escuro","sem_pessoa":True},
"S08":sp('S08'),
"S08b":h.P('visita',[.35,.37],1.16,1.06,1.0,em="S08:ajuda-0.5",gama=.8,caixa=cz,sem_pessoa=True),
"S09":sp('S09'),
"S09b":h.P('mar',[.49,.6],2.75,1.0,1.06,em="S09:força-0.6",gama=1.2,caixa=cz),
"S10":sp('S10'),
"S10b":h.P('salgueiros',[.48,.58],1.36,1.0,1.08,em="S10:passo-0.5",gama=1.3,caixa=cz),
"S11":{**S['S11'],"entra":"clarao","sem_pessoa":True},
"S12":h.P('costa',[.42,.5],2.0,1.06,1.0,gama=1.15,caixa=cz),
"S12b":h.P('jesus',T((.43,.27))[0],1.42,1.0,1.05,em="S12:hoje-0.6",entra="clarao",caixa=[.005,.01,.575,.92],margem=[.15,.3,.6,0],raios=1,gama=1.25,prof=1.3,
 perto=T((0,.92),(.01,.6),(.05,.5),(.09,.46),(.05,.33),(.12,.33),(.15,.4),(.16,.33),(.195,.2),(.24,.15),(.3,.145),(.34,.18),(.357,.27),(.345,.33),(.33,.38),(.4,.44),(.5,.55),(.555,.65),(.56,.78),(.52,.92)))})
som('E45','Começa na vigília de quem não dorme com medo do amanhã e chega à manhã em que ninguém está sozinho.','maior',[
('descida','o medo do amanhã rouba o sono: a melodia já entra descendo'),('recolhe','a casa dorme e só a cabeça anda: quase nada de música'),('versiculo','basta ao dia o seu próprio mal: a voz fica limpa'),('firme','Jesus não prometeu amanhã fácil, e a música não promete'),('recolhe','comida e roupa: preocupação de casa simples'),('abre','as aves são sustentadas, e você vale mais'),('caminho','planejar sim, carregar o amanhã não'),('calor','procurar ajuda também é cuidado: alguém segura a mão'),('oracao','eu te entrego o amanhã: um instrumento só'),('caminho','um passo escrito no papel'),('abre','a luz do dia chega'),('calor','o amanhã não chegou, e hoje há companhia')])
