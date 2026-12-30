import sys; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E42','caminhada'); S=h.S; q='m46'
h.ob('vagalhao',q,'tempestade',3,'Navio holandês na tempestade (1836)','Raden Saleh')
h.ob('costas',q,'pessoa',6,'Mulher vista de costas','Edgar Degas')
h.ob('sicilia',q,'tempestade',1,'Pôr do sol depois da tempestade na costa da Sicília','Andreas Achenbach')
h.ob('criancas',q,'fome',3,'Crianças pedindo esmola','Matthias Ranftl')
h.ob('pedras','m36b','paulo',1,'O apedrejamento de Paulo','Jean-Baptiste de Champaigne')
h.ob('calvario',q,'cruz2',7,'Cristo na cruz','Francisco de Zurbarán')
h.ob('contas',q,'escreve',10,'Retrato à luz da lâmpada','Karl Gottlieb Schweikart')
h.ob('fragata',q,'tempestade',10,'Fragata na tempestade','Thomas Chambers')
for k in S.values(): k.pop('entra',None)
r=lambda k,x,**e: {**S[k],"rumo":x,**e}
cz=[.01,.01,.99,.99]
h.v('a luz do outro lado: quem aparece sozinho na praia termina acompanhado diante dela',abertura='homem de rosto na mão, aceso desde o primeiro quadro; em "tudo" a câmera anda e encontra um navio no meio da tempestade',transicao='caminhada: a câmera vai de uma pintura à outra; desce nas perdas, sobe no versículo e na cruz, volta à esquerda na oração',virada='o mar da ameaça amanhece no versículo e a figura sozinha vira três pessoas juntas na pedra')
s1={**S['S01'],"aceso":True,"z0":1.14,"z1":1.0,"recuo":.05}
h.grava({"S01":s1,
"S01b":{**h.J('vagalhao',[.36,.36],1.75,1.1,1.0,gama=.8,caixa=cz,aceso=True),"em":"S01:tudo-0.2","rumo":"direita"},
"S02":r('S02','direita'),
"S02b":h.P('costas',[.36,.33],1.55,1.0,1.06,em="S02:alguém-0.3",rumo="esquerda",caixa=cz,gama=.9,recuo=.2,prof=1.1,macio=True,perto=[[.55,.37],[.59,.24],[.7,.16],[.85,.19],[.86,.37],[.77,.45],[.83,.56],[.86,.72],[.8,.8],[.86,.99],[.48,.99],[.5,.8],[.46,.66],[.53,.52],[.57,.45]]),
"S03":r('S03','sobe'),
"S03b":{**h.J('sicilia',[.5,.38],1.86,1.0,1.07,gama=.78,caixa=cz,raios=1),"em":"S03:quem-0.3","verso":"S03:quem","rumo":"sobe"},
"S04":r('S04','desce'),"S05":r('S05','direita'),
"S05b":h.P('criancas',[.23,.34],1.27,1.06,1.0,em="S05:fome-0.4",rumo="direita",caixa=[.02,.02,.98,.97],gama=1.2,recuo=.3,prof=1.06,macio=True,perto=[[.27,.99],[.23,.7],[.27,.45],[.29,.27],[.38,.18],[.48,.22],[.53,.2],[.64,.14],[.76,.21],[.76,.36],[.84,.5],[.84,.75],[.78,.99]]),
"S06":r('S06','esquerda'),
"S06b":{**h.J('pedras',[.37,.42],1.22,1.0,1.07,gama=.75,caixa=[.01,.01,.99,.93]),"em":"S06:apedrejado-0.7","rumo":"direita","recuo":.2},
"S07":r('S07','sobe'),
"S07b":{**h.J('calvario',[.23,.285],1.56,1.05,1.0,gama=.75,caixa=[.02,.02,.98,.8]),"em":"S07:mas-0.3","rumo":"esquerda","recuo":.1},
"S08":r('S08','direita'),"S09":r('S09','esquerda'),"S10":r('S10','direita'),
"S10b":{**h.J('contas',[.285,.41],1.47,1.0,1.06,[.255,.348,.315,.49],gama=.8,caixa=cz,margem=[0,.12,0,0],corte=110),"em":"S10:conta-0.5","rumo":"direita"},
"S11":r('S11','sobe'),
"S12":{**h.J('fragata',[.236,.425],1.45,1.06,1.0,gama=.85,caixa=cz,margem=[0,.3,0,0]),"rumo":"desce","recuo":.3},
"S12b":r('S12','sobe',em="S12:Nenhuma-0.3")})
som('E42','Sai da sensação de estar cercado e chega à certeza de que nada separa quem é amado por Cristo.','maior',[
('descida','o peso de achar que tudo está contra: a melodia já entra descendo'),('recolhe','a porta fechada e as costas viradas doem: a música só acompanha'),('versiculo','se Deus é por nós: a voz fica limpa'),('firme','não é promessa de vida sem adversário, e a música não exagera'),('descida','angústia, fome e perigo, ditos sem drama'),('firme','Paulo fala de dentro da própria dor'),('abre','Deus não poupou o próprio Filho: aqui está a prova'),('calor','o amor não se mede pelo tamanho do problema'),('oracao','lembra-me de que tu estás comigo: um instrumento só'),('quieto','a conversa difícil e a conta ainda estão lá'),('caminho','um passo só, e alguém ao lado'),('calor','nenhuma delas separa: o tema pousa acompanhado')])
