import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E46','mosaico'); S=h.S; c=h.c; q='m46'
h.ob('frente','m36b','leoes',4,'Retrato de um leão','Rosa Bonheur')
h.ob('banquete',q,'babilonia',3,'O banquete de Belsazar (palácio da Babilônia)','John Martin')
h.ob('corte',q,'babilonia',5,'O banquete de Belsazar','Washington Allston')
h.ob('salao',q,'babilonia',10,'O banquete de Belsazar','Mestre do Banquete de Belsazar')
h.ob('rubens',q,'daniel',1,'Daniel na cova dos leões (detalhe dos leões)','Peter Paul Rubens',caixa=[.0,.12,.5,.98])
h.ob('riviere',q,'daniel',2,'Daniel na cova dos leões','Briton Rivière')
for k in S.values(): k.pop('saida',None); k.pop('fogo',None)
s1=S['S01']; s1['aceso']=True; s1['frente'].update(sombra=.5,y0=985,y1=970,z0=.76,z1=.82); s1['onda']=[620,760]
h.v('a boca do leão: aberta para a ameaça e fechada pela mão do anjo',abertura='o perfil do leão com o nome DANIEL aceso; em "leões" as pedras viram e outro leão encara quem assiste',transicao='mosaico: pedrinhas de ouro viram a partir do assunto da fala e formam a cena seguinte',virada='da noite azul do rei para a manhã na boca da cova')
h.grava({"S01":s1,"S01b":c('frente',[.5,.42,1.25],[.5,.4,1.02],em="S01:leões-0.12",onda=[540,560]),
"S02":c('palacio',[.3,.4,1.0],[.38,.36,1.14]),"S02b":c('banquete',[.35,.6,1.15],[.7,.5,1.35],em="S02:importantes-0.4",onda=[540,300]),
"S03":S['S03'],"S03b":c('corte',[.45,.45,1.4],[.5,.5,1.0],em="S03:Não-0.3",onda=[200,800]),
"S04":S['S04'],"S04b":c('salao',[.5,.6,1.0],[.5,.45,1.45],em="S04:ninguém-0.4",onda=[540,500]),
"S05":S['S05'],"S06":S['S06'],"S07":S['S07'],"S08":S['S08'],"S09":S['S09'],
"S10":S['S10'],"S10b":c('rubens',[.45,.35,1.6],[.5,.5,1.05],em="S10:boca-0.7",onda=[760,500]),
"S11":S['S11'],"S11b":c('riviere',[.78,.45,1.0],[.8,.42,1.2],em="S11:porque-0.3",onda=[760,500]),"S12":c('retrato',[.62,.3,1.35],[.6,.3,1.28])})
som('E46','Sai da injustiça de uma cova fechada e chega à calma de quem confiou e saiu sem um arranhão.','maior',[
('impacto','uma cova com leões por causa de uma oração: o choque vem na primeira frase'),('firme','Daniel é honrado no reino, e a música o apresenta com respeito'),('aperto','os rivais procuram um erro e não acham: a armadilha começa'),('pulso','a lei absurda corre pelo palácio e fecha o cerco'),('oracao','a janela aberta, três vezes ao dia, como sempre'),('descida','o rei tenta salvar o amigo e percebe que não consegue'),('aperto','a pedra fecha a entrada da cova'),('quieto','a noite sem comida e sem sono de quem espera o pior'),('pulso','o rei corre de manhã e grita com medo da resposta'),('abre','Daniel responde lá de dentro: um anjo fechou a boca dos leões'),('vitoria','ele sai sem nenhum ferimento: é o ponto mais alto'),('volta','o tema da abertura volta manso, com os leões calados')],
[{"id":1789,"de":"S08","ate":"S08","nivel":-37}])
