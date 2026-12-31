from pl import *
p=le('E49');S=p['cenas'];e='E49'
ob(p,'dorme','mh9','dormindo',4,'Velho dormindo junto ao fogo','Rembrandt');ob(p,'rochas','mh9','naufragio',5,'Navios em perigo junto a uma costa rochosa','Ludolf Bakhuizen');ob(p,'calmo','mh9','noiteluz',3,'Velejando à noite','Frans Maexmontan')
S['S04b']=pas(e,'dorme',(.5,.42,1.25),(.55,.38,1.7),em='S04:Jonas-0.12',saida='fusao')
S['S06b']=pas(e,'rochas',(.72,.5,1.2),(.45,.52,1.35),em='S06:Eles-0.12',saida='fusao')
S['S07b']=pas(e,'calmo',(.72,.5,1.3),(.6,.5,1.05),em='S07:tempestade-0.2',saida='fusao',suave=True)
p['capa_motor']['ajuste']={'titulo':'JONAS','corpo':268,'frente':None,'pontos':[[.5,.42,1.0],[.5,.42,1.03]]}
S['S08']['saida']=S['S09']['saida']='fusao';S['S11']['pontos']=[[.7,.29,2.0],[.5,.45,1.5],[.25,.72,1.6]]
fim(p)
som(e,'Sai da fuga e do medo no mar e chega à calma de quem recebeu outra chance de obedecer.','maior',[
('impacto','fugir de Deus e parar dentro de um peixe: o absurdo entra logo na primeira frase'),('firme','a ordem é clara: Nínive precisa ser avisada'),('caminho','o navio sai para o lado oposto e a música anda com ele, sem saber do que vem'),('aperto','a tempestade quase parte o navio enquanto Jonas dorme'),('quieto','os marinheiros descobrem o motivo e todos olham para ele'),('pulso','remam contra o mar com toda a força e não conseguem'),('descida','Jonas cai na água e a tempestade para: a música também solta'),('abre','o peixe não é castigo, é resgate: a virada da história'),('quieto','três dias no escuro, só a oração'),('calor','terra firme debaixo do corpo de novo'),('vitoria','Nínive ouve, muda e é poupada: o ponto mais alto'),('volta','o tema da abertura volta em paz')],
[{"id":1200,"de":"S04","ate":"S06","nivel":-34}])
e='E52';p=le(e);S=p['cenas'];p['montagem']='retabulo'
ob(p,'taverna','mh9','prodigo',9,'Taverna à noite','atribuído a Joos van Winghe',caixa=[.02,.02,.98,.8]);ob(p,'longe','mf19','estrada',2,'Vista ampla com casa de campo','Philips Koninck')
for c in S.values(): c.pop('saida',None);c.pop('frente',None)
S['S03b']=pas(e,'taverna',(.38,.62,1.6),(.42,.6,1.3),em='S03:vivendo-0.1')
S['S08b']=dict(S['S08'],em='S08:pai-0.15',pontos=[[.55,.15,1.0],[.55,.17,1.2]]);S['S08']=pas(e,'longe',(.3,.55,1.5),(.6,.5,1.15))
p['obras'][f'{e}-fome']['caixa']=[0,0,1,.82];p['obras'][f'{e}-fim']['caixa']=[0,0,1,.74]
S['S01']['pontos']=[[.42,.45,1.0],[.42,.43,1.12]];S['S05']['pontos']=[[.36,.64,1.6],[.42,.62,1.35]];S['S02']['pontos'][1]=[.29,.13,1.65];S['S12']['pontos']=[[.5,.4,1.25],[.5,.42,1.05]]
for s,k in dict(S01='esq',S01b='dir',S02='dir',S03='esq',S03b='esq',S04='dir',S05='esq',S06='esq',S07='dir',S08='esq',S08b='centro',S09='esq',S10='dir',S11='dir',S12='centro').items(): S[s]['painel']=k
p['variacao'].update(transicao='a câmera passa de um painel do altar para o outro: o filho de um lado, a casa do pai do outro',virada='o painel do meio se abre quando o pai corre e abraça o filho')
fim(p)
som(e,'Sai da pressa de ir embora, passa pela vergonha e chega ao abraço do pai.','maior',[
('impacto','pedir a herança com o pai vivo é uma pancada'),('caminho','o filho parte com os bolsos cheios'),('pulso','a festa sem limites corre depressa demais'),('descida','a fome chega e ele desce até os porcos'),('quieto','ninguém lhe dá nada: quase silêncio'),('abre','cai em si: a primeira nota de esperança'),('caminho','o caminho de volta, passo a passo'),('vitoria','o pai corre e abraça: é aqui que tudo muda'),('quieto','a confissão pede voz limpa'),('calor','roupa, anel e festa em casa'),('aperto','o irmão fica do lado de fora: resta uma tensão'),('volta','o tema da abertura volta como quem voltou para casa')])
