from pl import *
A=dict(ruisdael='Jacob van Ruisdael',daubigny='Charles-François Daubigny',corot='Camille Corot',cole='Thomas Cole',church='Frederic Edwin Church',shishkin='Ivan Shishkin',levitan='Isaac Levitan',goyen='Jan van Goyen',panini='Giovanni Paolo Panini',saenredam='Pieter Saenredam',witte='Emanuel de Witte',moran='Thomas Moran',inness='George Inness',rousseau='Théodore Rousseau',achenbach='Andreas Achenbach',koekkoek='Barend Cornelis Koekkoek',hammershoi='Vilhelm Hammershøi',courbet='Gustave Courbet')
MF=dict(jerusalem=('mf18','deserto',10,'Eduard Hildebrandt'),cavaleiros=('mf18','deserto',11,'Jean-Léon Gérôme'),tendas=('mf18','deserto',1,'John Frederick Lewis'),vindima=('mf18','vinha',3,'David Teniers, o Jovem'),oliveiras=('mf19','oliveiras',1,'Vincent van Gogh'),luafloresta=('mf18','noite',11,'Charles Le Roux'),luafloresta2=('mf18','noite',12,'Julius von Klever'),aqueduto=('mf18','ruinas',9,'Hubert Robert'),ruinas=('mf18','ruinas',11,'Hubert Robert'),patio=('mf19','patio',8,'William Walcot'),milho=('mf20','campo',12,'Mihály Munkácsy'),passo=('mf19','estrada',4,'William Hind'),videiras=('mf18','vinha',12,'Károly Markó'),galileia=('mf18','praia',6,'segundo Jan Brueghel, o Velho'),picos=('mf19','estrada',1,'James Madison Alden'))
CX={'church8':[.04,.06,.95,.92],'koekkoek9':[.04,.05,.96,.95],'inness8':[.03,.03,.97,.97],'saenredam9':[.1,.08,.9,.95],'levitan2':[.05,.07,.95,.93],'church12':[.03,.05,.95,.9],'ruisdael2':[.02,.02,.98,.98],'daubigny10':[.03,.03,.97,.96]}
TT={'ruisdael1': 'Dunas', 'ruisdael3': 'O trigal sob as nuvens', 'ruisdael7': 'Planície antes da chuva', 'ruisdael8': 'O moinho ao entardecer', 'ruisdael9': 'Casas no inverno', 'ruisdael10': 'Rio gelado', 'ruisdael12': 'Caminho entre os carvalhos', 'daubigny6': 'Pôr do sol no rio', 'daubigny7': 'Trabalhadores no campo', 'daubigny9': 'A colheita', 'daubigny11': 'Vale perto de Crémieu', 'daubigny12': 'O muro do jardim', 'corot4': 'Mulher com cântaro junto às árvores', 'corot5': "Homem na estrada de Ville d'Avray", 'corot6': 'A ponte', 'corot11': 'Riacho nas dunas', 'corot12': 'Vista da Itália com gado', 'cole4': 'O estado selvagem', 'cole6': 'O estado pastoril', 'cole7': 'A árvore morta', 'cole12': 'O passado', 'church1': 'Aurora boreal', 'church2': 'Chuva nos trópicos', 'church4': 'Crepúsculo no ermo', 'church6': 'Montanha ao anoitecer', 'church11': 'O vulcão e a palmeira', 'shishkin3': 'Estrada no pinhal', 'shishkin5': 'À beira do pinhal', 'shishkin8': 'Riacho no bosque de bétulas', 'shishkin11': 'A mata de Mordvinovo', 'levitan1': 'Barcaças no Volga', 'levitan2': 'Monte de feno ao entardecer', 'levitan3': 'Praia da Crimeia', 'levitan6': 'A pequena estação', 'levitan9': 'Sobre a paz eterna', 'levitan10': 'Outono na alameda', 'levitan12': 'Dia claro de outono', 'goyen1': 'O porto de Nimega', 'goyen2': 'Fazenda à beira do mar', 'goyen7': 'Cabana de camponeses', 'goyen8': 'Dois carvalhos', 'goyen9': 'Gente no gelo', 'goyen10': 'Viajantes na estalagem', 'panini3': 'Pirâmide entre ruínas', 'panini4': 'Muralha em ruínas', 'panini2': 'O templo de Antonino', 'panini9': 'Obelisco romano', 'saenredam1': 'São Bavo, a nave', 'saenredam3': 'A capela gótica', 'saenredam6': 'São Bavo, o transepto', 'saenredam10': 'As portas vermelhas', 'witte1': 'Nave com colunas brancas', 'witte2': 'Fiéis entre as colunas', 'witte4': 'Gente à sombra dos arcos', 'witte8':'O sermão na igreja clara','saenredam7':'A igreja azulada','witte12': 'O templo ao cair da tarde', 'moran1': 'O grande cânion de Yellowstone', 'moran3': 'Os três Tetons', 'moran4': 'O cânion do Colorado', 'moran5': 'Manhã na serra Nevada', 'moran6': 'Filhos da montanha', 'moran8': 'A trilha do Mosquito', 'moran10': 'A hora dourada', 'inness1': 'Outono com dois olmos', 'inness2': 'Sol baixo', 'inness3': 'O lago e o barco', 'inness5': 'A ponte na estrada', 'inness6': 'Vacas no vale', 'inness7': 'Bosque ao entardecer', 'inness9': 'O arbusto amarelo', 'inness12': 'Sombra de verão', 'rousseau1': 'O barqueiro', 'rousseau2': 'Árvores contra o céu', 'rousseau3': 'O morro escuro', 'rousseau8': 'Árvore ao vento', 'rousseau12': 'A charneca vermelha', 'achenbach1': 'O riacho entre carvalhos', 'achenbach5':'Moinho de água na Vestefália','achenbach4': 'A serraria', 'achenbach6': 'O tempo abre na Sicília', 'achenbach7': 'Costa da Noruega', 'koekkoek2': 'Estrada coberta de neve', 'koekkoek5': 'Entardecer nas colinas', 'koekkoek6':'Manhã de vento nas colinas','koekkoek7': 'O grande carvalho', 'koekkoek9': 'Castelo no inverno', 'hammershoi1': 'O quarto', 'hammershoi2': 'A sala de música', 'hammershoi3': 'O sofá ao sol', 'hammershoi5': 'Estante e mesa', 'hammershoi8': 'A porta branca', 'hammershoi10': 'Mulher junto ao sofá', 'hammershoi12': 'Leitora ao lado da janela', 'courbet2': 'O cervo no desfiladeiro'}
TT.update({'levitan4':'O charco','goyen5':'Carvalhos ao vento','levitan11':'O carvalho','shishkin2':'Pinheiros na estrada','inness4':'Pasto com gado','rousseau5': 'O grupo de árvores', 'goyen6': 'O carvalho e a cabana', 'ruisdael6': 'A cachoeira', 'witte7': 'O templo imaginário', 'achenbach3': 'Costa rochosa', 'corot9': 'Lago sob as árvores', 'levitan7': 'Aldeia no outono', 'rousseau11': 'O charco depois da chuva', 'shishkin12': 'As faias', 'inness8': 'Colinas em silêncio', 'goyen3': 'Barcos na praia', 'saenredam2': 'A igreja vazia', 'cole11': 'Estudo de lago ao pôr do sol', 'goyen12': 'O mar de Haarlem', 'corot8': 'Encosta com gado', 'daubigny2': 'Gado junto ao riacho', 'achenbach2': 'Rio e cidade ao longe', 'hammershoi11': 'O espelho', 'saenredam9': 'São Bavo, vista do coro', 'shishkin4': 'Floresta ao longe', 'courbet1': 'Aldeia com lavadeiras', 'daubigny10': 'Anoitecer na margem', 'goyen4': 'As dunas', 'moran7': 'Rochedos junto ao riacho', 'inness11': 'O riacho no bosque', 'achenbach12': 'As quedas de Trollhättan', 'goyen11': 'Rio congelado', 'corot1': 'A estrela do pastor', 'achenbach8': 'Pescadores no gelo', 'daubigny5': 'O pomar', 'hammershoi9': 'O cavalete', 'rousseau10': 'A lagoa', 'corot7': 'Clareira', 'koekkoek11': 'Casas à beira do gelo', 'ruisdael11': "Queda d'água entre rochas", 'church8': 'Paisagem da América do Sul', 'ruisdael4': 'Montanha junto ao rio', 'corot3': 'Bosque com castelo ao fundo', 'achenbach10': 'A pedra antiga na colina', 'moran9': 'O castelo de Conway', 'koekkoek8': 'Pastor na estrada italiana', 'church5': 'O rio tropical', 'cole9': 'Campo dourado', 'daubigny4': 'Margem do rio ao meio-dia'})
def tit(k):
    n={'jerusalem':'Jerusalém vista do monte das Oliveiras','cavaleiros':'Cavaleiros atravessando o deserto','tendas':'Acampamento no deserto','vindima':'O outono','oliveiras':'Oliveiras','luafloresta':'Noite de lua na floresta','luafloresta2':'Noite de luar na floresta','aqueduto':'Aqueduto em ruínas','ruinas':'Ruínas romanas','patio':'Pátio do palácio dos Doges','milho':'Milharal','passo':'O passo das Montanhas Rochosas','videiras':'Tívoli na colheita das uvas','galileia':'A pregação no mar da Galileia','picos':'Picos das Montanhas Rochosas'}
    return n.get(k)
def acha(k):
    if k in MF: q,t,i,a=MF[k];return q,t,i,a,tit(k)
    m=re.match(r'([a-z]+)(\d+)',k);t,i=m[1],int(m[2]);d=base.C[('mfb',t,i)];return 'mfb',t,i,A[t],TT[k]
def faz(e,ks,aj=None):
    p=le(e);S=p['cenas'];vis=[]
    for s,c in S.items():
        if c['estacao'] not in vis: vis.append(c['estacao']);c['elementos'].insert(0,None)
    ks=ks.split();assert len(ks)==len(vis),(e,len(ks),vis)
    j=0
    for s,c in S.items():
        if c['elementos'][0] is None:
            k=ks[j];j+=1;q,t,i,a,ti=acha(k);ob(p,k,q,t,i,ti,a,**({'caixa':CX[k]} if k in CX else {}))
            c['elementos'][0]={"e":"estampa","obra":f"{e}-{k}","ponto":[.5,.5]}
        if c['estacao']!=vis[0]:
            L=[x for x in c['elementos'] if x['e']=='tira' and x['y']>780 and not x.get('sai')]
            if L:
                b=max(L,key=lambda x:x['y']);al=880 if b['fs']>=105 else 900
                if b['y']>930:
                    d=b['y']-al
                    if e=='E73': d=min(d,min(x['y'] for x in L)-785)
                    for x in L: x['y']-=d
        for f in c.get('camera',{}).get('foco',[]):
            if any(x['e']=='pagina' for x in c['elementos']) and f.get('z',1)>1.02: f['z']=1.02
    XT={'E73':{'S01':['levitan4','goyen5'],'S12':['levitan11']},'E86':{'S01':['shishkin2'],'S09':['inness4']}}.get(e,{})
    for s,k in XT.items():
        for st,kk in zip(sorted({x['estacao'] for x in S[s]['elementos'] if x.get('estacao') and x['estacao'] not in vis}),k):
            q,t,i,a,ti=acha(kk);ob(p,kk,q,t,i,ti,a);S[s]['elementos'].insert(0,{"e":"estampa","obra":f"{e}-{kk}","ponto":[.5,.5],"estacao":st})
    for s,c in S.items():
        xs=[f['x'] for f in c.get('camera',{}).get('foco',[]) if 'x' in f]
        if xs and max(xs+[540])-min(xs+[540])>=170 and p.get('montagem','mesa')=='mesa':
            for x in c['elementos']:
                if x['e']=='estampa': x.setdefault('w',2300)
    if e=='E56': next(x for x in S['S08']['elementos'] if x['e']=='estampa').update(w=2000,ponto=[.4,.62])
    if e=='E60':
        for x in S['S05']['elementos']:
            if x['e']=='tira': x['y']=790
    if aj: aj(S)
    fim(p)
if __name__=='__main__':
    import sys
    D=dict(E53='inness7 panini4 saenredam6 church6 witte8 koekkoek7 shishkin11 koekkoek6 levitan6 hammershoi12',
    E56='jerusalem cavaleiros moran4 saenredam3 moran10 ruisdael3 corot12 saenredam10 church2 cole12 inness2',
    E58='daubigny9 ruisdael7 levitan12 daubigny7 corot4 shishkin5 cole7 inness1 rousseau8 levitan2 inness6',
    E60='goyen8 achenbach5 oliveiras saenredam7 luafloresta luafloresta2 koekkoek9 rousseau2 achenbach6 levitan3 ruisdael8',
    E62='hammershoi5 goyen10 church1 aqueduto shishkin3 moran1 panini3 tendas achenbach4 daubigny12 corot6 levitan10',
    E63='hammershoi1 hammershoi10 levitan9 cole4 church4 rousseau3 rousseau12 ruisdael9 achenbach7 witte12 koekkoek2 hammershoi3',
    E64='witte2 saenredam1 church11 corot5 moran3 goyen1 patio panini9 hammershoi2 levitan1 inness12 hammershoi8',
    E65='ruisdael10 corot11 inness9 ruinas daubigny6 inness5 koekkoek5 goyen2 achenbach1 daubigny11 rousseau1 shishkin8',
    E66='milho goyen9 moran5 moran8 courbet2 moran6 passo cole6 goyen7 galileia ruisdael1 inness3')
    D.update(E73='rousseau5 goyen6 ruisdael6 witte7 achenbach3 corot9 levitan7 ruisdael12 rousseau11 shishkin12 inness8',E84='goyen3 saenredam2 cole11 goyen12 corot8 daubigny2 achenbach2 hammershoi11 saenredam9 shishkin4 courbet1',E86='daubigny10 goyen4 moran7 inness11 achenbach12 goyen11 corot1 achenbach8 daubigny5 hammershoi9 rousseau10 corot7',E87='koekkoek11 ruisdael11 church8 ruisdael4 corot3 videiras achenbach10 moran9 koekkoek8 church5 cole9 daubigny4')
    for e in (sys.argv[1:] or D): faz(e,D[e])
