from pl import *
import sys
T='md26'
def P(e,o,pt,r,H,z0,z1,**k):
    return {"tipo":"paisagem","obra":f"{e}-{o}","ponto":pt,"larg":round(H*r/1080,4),"z0":z0,"z1":z1,"base":1,**k}
def E54():
    p=le('E54');S=p['cenas'];p['montagem']='caminhada';S['S01b'].pop('entra',None);p['capa_motor']['modelo']='caminhada'
    for s,r in dict(S01b='direita',S02='esquerda',S03='sobe',S04='direita',S05='esquerda',S06='direita',S07='desce',S08='direita',S09='esquerda',S10='sobe',S11='direita',S12='sobe').items(): S[s]['rumo']=r
    p['variacao'].update(transicao='a câmera caminha de uma pintura para a outra: segue a estrada, desce na pedra e sobe no versículo, na oração e na última estrada',virada='a trilha perdida da abertura vira estrada aberta depois da chuva, com alguém andando nela')
    fim(p)
    som('E54','Sai da conta que não fecha, no meio da noite, e chega a uma estrada que se vê um passo por vez.','maior',[
    ('descida','não entender nada: a melodia entra procurando chão'),('recolhe','a noite refazendo as contas, quase em silêncio'),('versiculo','confia no Senhor: a voz fica limpa'),('firme','apoiar-se num cajado: um passo firme'),('pulso','pensar continua valendo: a música anda'),('calor','conselho de pai para filho'),('descida','o caminho ainda tem pedra'),('caminho','cada decisão, contando com ele'),('quieto','contar a ele do seu jeito'),('oracao','segura a minha mão: um instrumento só'),('calor','ouvir gente sábia também é cuidado'),('abre','a estrada se abre no próximo passo')])
def E57():
    e='E57';p=le(e);S=p['cenas'];p['montagem']='costas'
    ob(p,'costas','m22d','costasA',3,'Mulher de costas com regador','Carl Holsøe')
    for n,t,i,ti,a in(('cidade','chuva',1,'Broadway em noite de chuva','Everett L. Warner'),('rua','chuva',9,'Bruxelas na chuva','Gustave Den Duyts'),('lua','crepusculo',9,'Pescadores no barco ao entardecer','Remigius van Haanen'),('ruina','marcalmo',13,'Torre junto ao mar, ao luar','Paul von Franken'),('aves','crepusculo',2,'Lago ao anoitecer','Józef Chełmoński'),('barcos','marcalmo',11,'Barcos na praia ao luar','Caspar David Friedrich'),('dois','nascer',15,'Vizinhos ao entardecer','Caspar David Friedrich')):
        d=base.C[(T,t,i)];ob(p,n,T,t,i,ti,a or d['autor']);print(n,d['arquivo'][:90],'|',d['autor'],d['w'],d['h'])
    p['pessoa']={"obra":"E57-costas","contorno":[[.34,.17],[.39,.135],[.45,.14],[.48,.18],[.475,.235],[.455,.27],[.52,.30],[.565,.36],[.57,.46],[.55,.56],[.555,.7],[.60,.9],[.18,.9],[.20,.7],[.23,.55],[.195,.45],[.205,.36],[.27,.30],[.36,.265],[.335,.22]],"centro":[.39,.45],"tela":[800,880],"larg":1.3,"base_pessoa":.7,"gama":1.1}
    L=S['S01'];S['S01b']={**L,'em':'S01:ninguém-0.12','entra':'piscar'};S['S01']=P(e,'cidade',[.3,.25],1.32,2100,1.1,1.0,aceso=True,gama=.9,caixa=[.02,.03,.98,.96])
    S['S02']=P(e,'rua',[.25,.24],1.33,2050,1.0,1.07,gama=1.0,caixa=[.01,.01,.99,.98])
    S['S04']=P(e,'lua',[.33,.34],1.52,2300,1.07,1.0,gama=1.0,caixa=[.01,.01,.99,.98],recuo=.2)
    S['S06']=P(e,'ruina',[.53,.42],1.557,2600,1.0,1.06,gama=1.0,caixa=[.01,.01,.99,.98],recuo=.3)
    S['S08']=P(e,'aves',[.3,.3],1.6,2150,1.06,1.0,gama=1.0,caixa=[.05,.08,.95,.93])
    S['S09']=P(e,'barcos',[.55,.32],1.4,2250,1.0,1.07,gama=1.0,caixa=[.02,.02,.98,.98],recuo=.3)
    S['S11']=S['S12'];S['S11'].pop('entra',None);S['S11'].pop('raios',None);S['S12']=P(e,'dois',[.45,.4],.774,2500,1.07,1.0,gama=.9,caixa=[.02,.02,.98,.98],recuo=.2,entra='clarao',raios=1)
    for s in('S01b','S03','S05','S07','S10','S11'):S[s]['sem_pessoa']=True
    p['capa_motor']={'cena':'S10','modelo':'cenas'}
    p['variacao'].update(objeto_simbolo='a mesma mulher de costas, que ninguém vê chorar; a luz é que chega até ela',abertura='uma mulher de costas diante da cidade molhada; na palavra ninguém a luz pisca e aparece o rosto de quem seca o choro com o pano',transicao='a chuva da rua vira rio, praia e campo; ela só sai de cena quando Jesus, Pedro e quem ora precisam do rosto inteiro',virada='depois que Jesus chora, a paisagem dela ganha gente: um abraço e, no fim, dois vizinhos no caminho')
    fim(p)
    som('E57','Sai do choro escondido no banho e no ônibus e chega a um Deus que viu cada lágrima.','maior',[
    ('recolhe','ninguém percebeu: quase nada de música'),('descida','o choro que vem no meio do dia'),('versiculo','bem-aventurados os que choram: a voz fica limpa'),('quieto','ele não disse que chorar é bom'),('descida','quem chora pelo pecado e quem chora de dor'),('firme','ele promete consolo, sem prometer pressa'),('recolhe','o próprio Jesus chorou'),('calor','quem ama também chora'),('quieto','a espera do consolo que ainda não chegou'),('oracao','tu viste o que eu chorei: um instrumento só'),('caminho','falar com alguém também é cuidado'),('abre','Deus vê, e a ajuda chega perto')])
def E59():
    e='E59';p=le(e);S=p['cenas'];p['montagem']='porta'
    ob(p,'porta',T,'porta6',12,'Interior com mulher junto à porta','Carl Holsøe');ob(p,'amanhece',T,'nascer',14,'',"");ob(p,'manha',T,'nascer',10,'',"")
    for n,t,i,ti in(('amanhece','nascer',14,'Paisagem de outono'),('manha','nascer',10,'O sol nasce na serra')):
        d=base.C[(T,t,i)];p['obras'][f'{e}-{n}'].update(titulo=ti,autor=d['autor']);print(n,d['arquivo'][:90],d['autor'])
    S['S01']={"tipo":"porta","obra":"E59-porta","ponto":[.6,.45],"larg":1.97,"vao":[.495,.16,.715,.87],"aceso":True,"gama":1.0}
    S['S01b']=P(e,'amanhece',[.5,.32],1.43,2250,1.1,1.0,em='S01:amor-0.12',aceso=True,fora=True,gama=1.1,recuo=.2)
    S['S12b']=P(e,'manha',[.45,.3],1.39,2300,1.0,1.05,em='S12:chegar-0.2',fora=True,raios=1,gama=1.2,recuo=.15)
    for s in('S01b','S12b'):
        x,y=S[s]['ponto'];S[s].update(tipo='janela',fonte=[x-.01,y-.01,x+.01,y+.01],halo=1,corte=150)
    p['variacao'].update(objeto_simbolo='a porta: fechada para quem acha que não merece; no fim, aberta para a manhã',abertura='a mulher parada junto à porta fechada, com o ouro na fresta; na palavra amor a porta abre e o vale amanhece lá fora',transicao='a câmera atravessa a porta e cai em quem carrega culpa; a noite de Nicodemos fica para trás quando o pai abraça o filho',virada='a mesma porta do começo, agora aberta para a manhã')
    fim(p)
    som('E59','Sai da culpa antiga de quem parou diante da porta e chega a um amor que veio primeiro.','maior',[
    ('recolhe','não me sinto digno: quase nada de música'),('descida','a culpa antiga pesa'),('versiculo','Deus amou ao mundo: a voz fica limpa'),('quieto','Nicodemos chega de noite, sem barulho'),('pulso','o líder respeitado também precisava'),('abre','Deus amou primeiro: a música se abre'),('firme','veio para salvar'),('caminho','quem crê não é condenado: a história segue'),('calor','nessa frase cabe você'),('oracao','eu creio, me ajuda: um instrumento só'),('calor','procurar alguém também é cuidado'),('abre','a porta aberta para chegar perto')])
def E61():
    p=le('E61');p['montagem']='cenas';fim(p)
    som('E61','Sai do silêncio depois da perda e chega a um amor que nenhuma distância separa.','maior',[
    ('descida','sofrer e achar que Deus se afastou'),('recolhe','tudo fica quieto depois da perda'),('versiculo','nada poderá separar-nos: a voz fica limpa'),('firme','Paulo não falava de vida fácil'),('descida','tribulação, angústia, fome e perigo'),('abre','a dor não separa: a música se abre'),('calor','esse amor está em Cristo'),('caminho','nem o hoje nem o que vem muda isso'),('recolhe','faltam palavras, o Espírito ajuda'),('oracao','fica comigo: um instrumento só'),('calor','procurar alguém também é cuidado'),('abre','Deus não foi embora')])
def E67():
    som('E67','Sai do cansaço de pedir sem resposta e chega a uma graça que sustenta no meio da dor.','maior',[
    ('recolhe','cansou de pedir: quase nada de música'),('descida','ora, espera e a dor continua'),('versiculo','a minha graça te basta: a voz fica limpa'),('quieto','o espinho na carne'),('descida','três vezes pediu e o espinho ficou'),('abre','não foi alívio, foi graça'),('firme','a dor não é prova de pouca fé'),('calor','Deus chega perto de quem está fraco'),('recolhe','Jesus também orou três vezes'),('oracao','me sustenta: um instrumento só'),('caminho','cuidar do corpo também'),('abre','a graça basta')])
def E68():
    som('E68','Sai da casa que ficou quieta e chega à promessa de que o próprio Deus enxuga cada lágrima.','maior',[
    ('descida','a saudade de quem partiu'),('recolhe','a casa quieta'),('versiculo','enxugará dos olhos toda lágrima: a voz fica limpa'),('firme','é promessa para um dia'),('recolhe','ainda há luto, e chorar não é falta de esperança'),('calor','o próprio Deus vai enxugar'),('caminho','Deus vem morar com seu povo'),('abre','a morte não terá a última palavra'),('quieto','chorar na presença dele, sem pressa'),('oracao','tu vês o meu choro: um instrumento só'),('calor','procurar alguém também é cuidado'),('abre','o choro não é para sempre')])
if __name__=='__main__':
    for x in sys.argv[1:]:globals()[x]()
