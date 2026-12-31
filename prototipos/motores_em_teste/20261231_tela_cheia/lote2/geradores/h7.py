import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E43','galeria'); S=h.S; c=h.c; q='m36b'
h.ob('exercito',q,'egito',2,'O faraó Tutancâmon contra os inimigos (arca pintada)','artista egípcio desconhecido',caixa=[.17,.16,.83,.84])
h.ob('escravos',q,'egito',1,'Israel no Egito','Edward Poynter')
h.ob('deserto',q,'egito',5,'Os israelitas no deserto','Jacopo Bassano')
h.ob('aoki',q,'mar_vermelho',9,'Moisés no Mar Vermelho','Shigeru Aoki',caixa=[.02,.02,.98,.74])
h.ob('coluna',q,'mar_vermelho',10,'A travessia do Mar Vermelho','atribuído a Crispijn van den Broeck')
h.ob('vento',q,'mar_vermelho',8,'Moisés abre o Mar Vermelho','Vincent Malo')
h.ob('caminho',q,'mar_vermelho',15,'A passagem dos israelitas pelo Mar Vermelho','Lucas Cranach, o Velho')
h.ob('cavaleiros',q,'mar_vermelho',3,'A destruição do exército egípcio no Mar Vermelho (gravura)','Rijksmuseum',caixa=[.07,.08,.94,.86],luz=1.45)
h.ob('praia',q,'mar_vermelho',4,'A travessia do Mar Vermelho','Cornelis de Wael')
for k in S.values(): k.pop('saida',None)
s1=S['S01']; s1['aceso']=True; s1['frente'].update(sombra=.5,y0=930,y1=915,z0=.84,z1=.9)
s6=S['S06']; s6['frente'].pop('passa',None)
h.v('a mão estendida entre o exército e o mar',abertura='o rosto de Moisés com o nome aceso dentro da moldura; em "exército" a câmera corre pela parede e para no carro do faraó',transicao='galeria: cada cena é um quadro pendurado; a câmera anda pela parede, entra na pintura e segue para a próxima',virada='o quadro escuro do vento dá lugar ao caminho aberto no meio do mar')
h.grava({"S01":s1,"S01b":c('exercito',[.42,.5,1.5],[.55,.5,1.05],em="S01:exército-0.1"),
"S02":S['S02'],"S02b":c('escravos',[.72,.62,1.25],[.42,.68,1.5],em="S02:escravidão-0.4"),
"S03":S['S03'],"S04":S['S04'],
"S05":S['S05'],"S05b":c('deserto',[.3,.5,1.4],[.35,.5,1.0],em="S05:morrer-0.4"),
"S06":s6,"S06b":c('aoki',[.2,.3,1.35],[.2,.3,1.48],em="S06:Senhor-0.35"),
"S07":S['S07'],"S07b":c('coluna',[.4,.3,1.5],[.48,.45,1.02],em="S07:entre-0.4"),
"S08":S['S08'],"S08b":c('vento',[.74,.45,1.0],[.76,.45,1.4],em="S08:vento-0.4"),
"S09":S['S09'],"S09b":c('caminho',[.2,.45,1.75],[.24,.45,1.3],em="S09:Israel-0.3"),
"S10":c('cavaleiros',[.72,.6,1.35],[.45,.55,1.05]),"S10b":{**S['S10'],"em":"S10:águas-0.4"},
"S11":S['S11'],"S11b":c('praia',[.35,.6,1.45],[.4,.55,1.0],em="S11:confiou-0.4"),"S12":S['S12']})
som('E43','Sai do pânico de quem está preso entre um exército e o mar e chega à confiança de quem atravessou.','maior',[
('impacto','o exército atrás e o mar na frente: não há saída logo na primeira frase'),('firme','a libertação do Egito ainda é recente e o povo anda de cabeça erguida'),('aperto','os carros do faraó voltam: a música fecha o cerco'),('pulso','o povo vê a poeira chegando e o coração acelera'),('descida','a queixa puxa todos para trás, de volta à escravidão'),('firme','não tenham medo: Moisés fala sem gritar'),('quieto','a nuvem entra no meio e separa os dois acampamentos'),('pulso','o vento sopra a noite inteira e a mão continua estendida'),('vitoria','o mar se abre e há chão seco: é o ponto mais alto'),('aperto','as águas voltam sobre o exército, sem festa pela morte de ninguém'),('calor','do outro lado, o povo confia: a música descansa'),('volta','o tema da abertura volta em paz, na margem segura')],
[{"id":1267,"de":"S08","ate":"S08","nivel":-36},{"id":1200,"de":"S10","ate":"S10","nivel":-35}])
