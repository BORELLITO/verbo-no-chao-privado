from pl import *
e='E51';p=le(e);S=p['cenas'];p['montagem']='vitral';p['vitral']={"forma":"reta","colunas":2,"linhas":2}
ob(p,'castelo','mh9','noiteluz',1,'Costa à noite com farol','Albert de Marees');ob(p,'farol','mh9','noiteluz',2,'Farol no porto de Nápoles ao luar','Josef Rebell')
P=lambda o,pt,l,z0,z1,**k:{"tipo":"paisagem","obra":f"{e}-{o}","ponto":pt,"larg":l,"z0":z0,"z1":z1,"base":1,**k}
J=lambda o,pt,l,z0,z1,**k:{**P(o,pt,l,z0,z1,**k),'tipo':'janela','fonte':[pt[0]-.012,pt[1]-.014,pt[0]+.012,pt[1]+.014],'halo':1,'corte':150}
S['S01b'].pop('entra',None);S['S12'].pop('entra',None)
S['S03b']=J('castelo',[.625,.47],1.9,1.0,1.08,em='S03:fortaleza-0.3',aberta=True,gama=.85,recuo=.2,caixa=[.01,.01,.99,.98])
S['S07']=J('farol',[.59,.3],2.45,1.0,1.08,gama=.85,recuo=.3,caixa=[.01,.01,.99,.98])
ob(p,'escreve','mh9','vela',5,'Velho que escreve à luz da chama','segundo Godfried Schalcken');S['S01b']=J('escreve',[.735,.41],1.75,1.0,1.1,em='S01:quando-0.12',aceso=True,gama=1.7,recuo=.45)
p['capa_motor']={'cena':'S03','modelo':'cenas','ajuste':{'z0':1,'z1':1}}
for s in('S08','S09'):S[s]['aberta']=True
p['variacao'].update(objeto_simbolo='a janela de vidro que se abre no versículo',transicao='os vidros da janela trocam de imagem um a um',virada='a janela se abre inteira quando o Senhor é chamado de luz e fortaleza')
fim(p)
som(e,'Sai do quarto escuro de quem tem medo e chega a uma luz que não depende da lâmpada da casa.','maior',[
('descida','a luz se apaga e o medo aparece: a melodia entra descendo'),('recolhe','a noite é por dentro: quase nada de música'),('versiculo','o Senhor é a minha luz: a voz fica limpa'),('firme','o salmo fala de inimigos e de guerra, sem enfeitar'),('recolhe','Davi clama: só um fio de som'),('abre','não é deixar de sentir medo, é saber a quem chamar'),('caminho','a luz mostra onde pisar, um passo de cada vez'),('calor','se pai e mãe deixarem, ele acolhe'),('oracao','fica perto de mim: um instrumento só'),('calor','contar a alguém também é cuidado'),('caminho','um dia de cada vez'),('abre','a luz do Senhor continua acesa')])
