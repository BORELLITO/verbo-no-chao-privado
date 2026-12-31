import sys,copy; sys.path.insert(0,'/tmp/v5/lote'); from base import *
h=H('E48','cenas'); S=h.S; q='md23'
h.ob('tempestade',q,'noite',2,'Viajante na tempestade (1835)','Carl Julius von Leypold')
h.ob('guarda',q,'guarda',12,'O anjo da guarda','Bernardo Strozzi')
h.ob('rosto',q,'guarda',6,'Anjo da guarda (detalhe, 1615)','Domenichino')
h.ob('jaco',q,'anjos',6,'O sonho de Jacó','Arent de Gelder')
h.ob('nascente',q,'ceu',8,'Nascer do sol','Alexander Wyant')
h.ob('junto',q,'guarda',18,'Tobias e o anjo','Adam Elsheimer')
h.ob('recusa',q,'templo',10,'A tentação de Cristo','Ludwig Ferdinand Schnorr von Carolsfeld')
h.ob('reza',q,'guarda',10,'Anjo da guarda','Bartolomeo Cavarozzi')
h.ob('trajeto',q,'ceu',11,'De manhã cedo','Louis K. Harlow')
h.ob('raios',q,'ceu',5,'Estudo de nuvens com raios de sol','Johan Christian Dahl')
cz=[.01,.01,.99,.99]
def base(k,m,**e):   # aumenta o chao no escuro para a pintura cobrir a tela sem chegar perto demais; coordenadas reescritas
    c=copy.deepcopy(S[k]); g=c.get('margem',[0,0,0,0]); T=1+g[1]+g[3]; f=T/(T+m); c['margem']=[g[0],g[1],g[2],round(g[3]+m,3)]; y=lambda v:round(v*f,4)
    c['ponto']=[c['ponto'][0],y(c['ponto'][1])]
    if 'perto' in c: c['perto']=[[a,y(b)] for a,b in c['perto']]
    if 'fonte' in c: a=c['fonte']; c['fonte']=[a[0],y(a[1]),a[2],y(a[3])]
    return {**c,**e}
K=dict(
tempestade=[(0,.72),(.14,.7),(.27,.66),(.33,.62),(.6,.6),(.7,.57),(.9,.54),(1,.53),(1,1),(0,1)],
guarda=[(.2,.02),(.25,.1),(.3,.2),(.38,.25),(.44,.15),(.5,.11),(.56,.15),(.56,.25),(.68,.22),(.76,.1),(.84,.05),(.82,.18),(.72,.28),(.75,.36),(.9,.38),(.9,.45),(.72,.42),(.64,.48),(.76,.56),(.6,.6),(.62,.99),(0,.99),(0,.9),(.06,.66),(.08,.5),(.16,.46),(.06,.45),(.08,.4),(.2,.38),(.22,.32),(.3,.3),(.3,.26),(.2,.14)],
rosto=[(0,.99),(0,.46),(.12,.48),(.07,.3),(.12,.16),(.3,.1),(.5,.08),(.7,.12),(.84,.25),(.88,.38),(.82,.5),(.74,.56),(.9,.55),(.98,.46),(1,.5),(1,.99)],
jaco=[(.42,.26),(.48,.25),(.53,.28),(.6,.25),(.7,.29),(.6,.32),(.57,.4),(.51,.39),(.5,.31),(.44,.3)],
nascente=[(.57,.5),(.58,.42),(.62,.38),(.7,.35),(.72,.24),(.8,.18),(1,.18),(1,1),(.7,1),(.64,.62)],
junto=[(.11,.22),(.15,.13),(.25,.085),(.4,.08),(.45,.14),(.5,.24),(.54,.25),(.57,.17),(.66,.15),(.74,.19),(.74,.24),(.84,.26),(.83,.3),(.7,.37),(.7,.5),(.66,.57),(.55,.57),(.54,.99),(.1,.99),(.16,.8),(.2,.62),(.27,.5),(.32,.42),(.35,.36),(.3,.3),(.24,.25),(.13,.25)],
recusa=[(.54,.3),(.57,.31),(.6,.35),(.65,.33),(.685,.3),(.69,.22),(.72,.2),(.75,.22),(.745,.29),(.8,.24),(.81,.14),(.83,.13),(.84,.2),(.8,.32),(.77,.36),(.79,.55),(.82,.78),(.79,.82),(.74,.82),(.64,.85),(.64,.7),(.62,.5),(.6,.4)],
reza=[(.05,.02),(.14,.03),(.15,.12),(.28,.2),(.32,.18),(.37,.14),(.45,.11),(.55,.13),(.57,.2),(.54,.27),(.58,.31),(.62,.3),(.7,.31),(.75,.36),(.78,.48),(.83,.58),(.8,.7),(.72,.84),(.25,.84),(.1,.65),(.2,.5),(.32,.42),(.22,.36),(.22,.28),(.12,.2),(.08,.1)],
trajeto=[(0,.42),(.1,.38),(.2,.42),(.28,.5),(.36,.54),(.42,.62),(.455,.62),(.455,.53),(.49,.53),(.49,.63),(.6,.62),(.7,.56),(.8,.52),(.92,.54),(1,.54),(1,1),(0,1)],
raios=[(0,.96),(.1,.94),(.1,.88),(.16,.86),(.19,.9),(.19,.95),(.26,.93),(.29,.84),(.31,.92),(.36,.97),(1,.97),(1,1),(0,1)])
def corta(k,r,m,**e):   # tira a parte de baixo da pintura (pes) e continua o chao no escuro; r = quanto da altura fica
    c=copy.deepcopy(S[k]); g=c.get('margem',[0,0,0,0]); T=1+g[1]+g[3]; t=g[1]/r; N=1+t+m; y=lambda v:round(min(1,((v*T-g[1])/r+t)/N),4); q=c['caixa']; c['caixa']=[q[0],q[1],q[2],round(q[1]+(q[3]-q[1])*r,4)]; c['margem']=[g[0],round(t,4),g[2],m]
    c['ponto']=[c['ponto'][0],y(c['ponto'][1])]; c['perto']=[[a,min(y(b),round((1+t)/N,4))] for a,b in c['perto']]; return {**c,**e}
def M(o,x,y,W0,z0,z1,m=(0,0,0,0),**k):   # x,y na pintura; W0 largura da pintura na tela
    a,b=1+m[0]+m[2],1+m[1]+m[3]; c=h.P(o,[round((m[0]+x)/a,4),round((m[1]+y)/b,4)],round(W0*a/1080,4),z0,z1,**k)
    if any(m): c['margem']=list(m)
    c['perto']=[[round((m[0]+u)/a,4),round((m[1]+v)/b,4)] for u,v in K[o]]; c.setdefault('prof',1.25)
    if o in ('tempestade','nascente','trajeto','guarda','reza'): c['macio']=True
    if o=='raios': c['silhueta']=75
    return c
h.v('o anjo que caminha ao lado: na estrada, no sonho, no Getsêmani e no fim',abertura='rosto do ancião já aceso no primeiro quadro; em "está" o mundo pisca e aparece um homem sozinho diante do lago de luz',transicao='o mundo pisca na abertura, apaga na hora da tentação e guarda um único clarão para o caminho final',virada='o viajante sozinho na tempestade termina com o anjo andando ao lado, de dia')
h.grava({"S01":{**S['S01'],"aceso":True},"S01b":S['S01b'],
"S02":S['S02'],"S02b":M('tempestade',.62,.55,4300,1.0,1.07,em="S02:gente-0.2",gama=.75,caixa=cz,recuo=.3),
"S03":S['S03'],"S03b":M('guarda',.76,.2,1090,1.0,1.06,(0,.1,.35,0),em="S03:guardem-0.4",verso="S03:Porque",gama=.7,caixa=cz),
"S04":S['S04'],"S04b":M('rosto',.87,.2,1000,1.07,1.0,(0,.14,.3,.18),em="S04:anjos-0.35",gama=1.1,caixa=cz),
"S05":S['S05'],"S05b":M('jaco',.7,.19,2200,1.0,1.08,em="S05:envia-0.5",gama=.65,caixa=cz,raios=1),
"S06":S['S06'],"S06b":M('nascente',.56,.44,1900,1.07,1.0,em="S06:promete-0.4",gama=1.0,caixa=[.07,.06,.92,.96]),
"S07":base('S07',.14),"S07b":M('junto',.86,.2,1120,1.0,1.06,(0,.22,.25,0),em="S07:dor-0.5",gama=.7,caixa=[.01,.01,.99,.86]),
"S08":corta('S08',.80,0),"S08b":M('recusa',.88,.215,2850,1.06,1.0,(0,.06,0,0),em="S08:disse-0.9",gama=1.05,caixa=cz),
"S09":S['S09'],
"S10":base('S10',.13),"S10b":M('reza',.8,.2,1420,1.0,1.07,(0,.08,.14,0),em="S10:fica-0.4",gama=.65,caixa=cz),
"S11":base('S11',.3),"S11b":M('trajeto',.55,.42,3500,1.0,1.07,em="S11:entregue-0.3",gama=1.1,caixa=[.035,.045,.965,.95]),
"S12":M('raios',.6,.63,2500,1.06,1.0,(0,0,0,.42),gama=1.1,caixa=[.02,.05,.98,.95],raios=1),"S12b":{**(X:=corta('S12',.93,0,em="S12:Mas-0.25")),"ponto":[.685,X['ponto'][1]]}})
som('E48','Começa na estrada de quem anda com medo e chega ao caminho em que alguém anda ao lado.','maior',[
('descida','quem cuida de você quando ninguém está por perto: a pergunta desce sozinha'),('recolhe','o caminho feito com medo: quase nada de música'),('versiculo','aos seus anjos dará ordens a teu respeito: a voz fica limpa e a luz nasce'),('firme','quem dá a ordem é Deus: a música se apoia no chão'),('abre','a confiança está em Deus, que envia: a harmonia se abre'),('calor','Deus promete estar com quem o chama: cordas de abraço'),('recolhe','a dor continua doendo, e a música não finge que não'),('firme','Jesus disse não ao tentador: firme, sem susto'),('caminho','siga com cuidado e peça ajuda: passo tranquilo'),('oracao','guarda o meu caminho hoje: um instrumento só'),('caminho','a porta de casa se abre e o trajeto começa'),('calor','Deus vê você: a melodia da abertura volta acompanhada')])
