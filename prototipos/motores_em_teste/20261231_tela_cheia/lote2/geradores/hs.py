from pl import *
import cortah
def lim(p,**k):
    for s,b in k.items(): cortah.corta(p,s,b)
def son(e,*a): som(e,*a)
def E69():
    p=le('E69');S=p['cenas'];lim(p,S04=.8,S05=.84,S08b=.8,S12=.86,S07=.88);fim(p)
    son('E69','Sai do abandono de um homem quase morto na estrada e chega ao cuidado de quem ninguém esperava.','maior',[
    ('impacto','um homem quase morto na estrada: a pancada vem na primeira frase'),('quieto','a pergunta ao mestre: quem é o meu próximo'),('aperto','os ladrões cercam o caminho para Jericó'),('descida','o sacerdote vê e passa longe'),('quieto','o levita também não para: silêncio de abandono'),('caminho','chega um samaritano, de quem nada se esperava'),('abre','ele vê o ferido e tem compaixão: a virada'),('calor','óleo, vinho e faixas: a música cuida junto'),('caminho','leva o homem no próprio animal até a hospedaria'),('firme','paga a conta e promete voltar'),('vitoria','vá e faça o mesmo: o ponto mais alto'),('volta','o tema da estrada volta em paz')])
def E70():
    p=le('E70');lim(p,S02=.84);p['cenas']['S06']['pontos']=[[.24,.58,1.95],[.26,.55,2.35]];fim(p)
    son('E70','Sai do pânico no barco que enche de água e chega ao espanto de um mar parado por uma palavra.','maior',[
    ('impacto','Jesus dorme enquanto o barco enche: o susto abre o vídeo'),('caminho','a travessia começa tranquila'),('caminho','deixam a multidão e entram no mar'),('aperto','o temporal levanta de repente'),('pulso','as ondas batem e a água sobe'),('aperto','até os pescadores têm medo'),('quieto','no meio de tudo, ele dorme num travesseiro'),('descida','não te importa que a gente morra'),('vitoria','ele repreende o vento e o mar'),('quieto','o vento para: a música também'),('firme','por que vocês têm medo'),('volta','o tema volta em mar calmo')])
def E71():
    p=le('E71');lim(p,S05=.74,S09=.84,S10=.8,S07=.9);fim(p)
    son('E71','Sai do luto de quatro dias e chega à voz que chama Lázaro para fora.','maior',[
    ('descida','quatro dias no túmulo: a música entra de luto'),('calor','Jesus amava os três irmãos'),('caminho','o recado sai de Betânia com pressa'),('quieto','ele espera dois dias, e a espera pesa'),('descida','se o Senhor estivesse aqui, diz Marta'),('abre','eu sou a ressurreição e a vida'),('quieto','Jesus chora: quase nada de música'),('aperto','a pedra na frente da gruta'),('vitoria','Lázaro, vem para fora'),('impacto','ele aparece com as faixas'),('calor','desatem e deixem ele ir'),('volta','o tema do começo volta com vida')])
def E72():
    p=le('E72');S=p['cenas'];lim(p,S07=.82,S10=.88,S11=.86)
    ob(p,'bray','m36b','moises',12,'A filha do faraó e Moisés no cesto','Jan de Bray',caixa=[.11,.14,.9,.87])
    S['S01b'].update(obra='E72-bray',pontos=[[.48,.52,1.15],[.45,.42,1.35]])
    fim(p)
    son('E72','Sai do medo de uma mãe que esconde o filho e chega ao colo que o devolve para ela.','maior',[
    ('impacto','uma mãe põe o filho no rio para salvar a vida dele'),('firme','o faraó tem medo e manda no Egito inteiro'),('aperto','a ordem contra os meninos hebreus'),('quieto','três meses escondido, sem fazer barulho'),('pulso','o cesto vedado às pressas'),('descida','ela deixa o menino e vai embora'),('quieto','a irmã vigia de longe'),('caminho','a filha do faraó desce ao rio'),('abre','ele chora e ela tem compaixão: tudo muda'),('calor','a própria mãe é chamada para criar o menino'),('vitoria','ele recebe o nome de Moisés'),('volta','o tema do rio volta em paz')])
def E75():
    p=le('E75');lim(p,S08=.9,S09=.86);fim(p)
def E76():
    p=le('E76');lim(p,S03=.88,S12=.9);fim(p)
def E77():
    p=le('E77');lim(p,S07=.86);fim(p)
def E78():
    p=le('E78');lim(p,S06=.74,S09=.85);fim(p)
def E79():
    p=le('E79');lim(p,S06=.84);fim(p)
if __name__=='__main__':
    for e in sys.argv[1:]: globals()[e]()
