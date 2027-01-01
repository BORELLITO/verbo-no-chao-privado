import json
# a montagem obedece a voz: a = tempo na gravacao, b = tempo no video
SEG=[(0,3.55,1.6),(3.55,18.30,2.15),(18.30,23.70,3.55),(23.70,28.67,4.55)]   # blocos inteiros da gravacao; so os silencios entre eles crescem
v=lambda a:next(a+d for i,f,d in SEG if i<=a<f or f==28.67)
P=[('s1',0,v(2.0),0),('s2',v(2.0),v(3.75)-.1,.35),('s3',v(3.75)-.1,v(8.45),.5),('s4',v(8.45),v(13.3),.6),('s5',v(13.3),v(16.85),.7),('s6',v(16.85),v(18.28)+1.25,.5),('s7',v(18.28)+1.25,v(23.9)-.1,1.0),('s8',v(23.9)-.1,v(28.67)+.35,.8),('s9',v(28.67)+.35,40.2,1.5)]
C=[(0,1.42,['O gigante avança']),(2.18,3.08,['E o rapaz corre']),(4.08,5.26,['Qualquer um correria']),(5.5,7.96,['Um exército inteiro já tinha corrido']),(8.8,10.0,['Mas Davi corre']),(10.85,12.28,['na direção dele']),(13.66,14.7,['Você conhece o final']),(15.74,16.75,['A pedra']),(17.2,17.75,['a queda']),(18.86,23.0,['E por que um rapaz sem espada','correu para onde ninguém queria ir?']),(24.3,26.54,['Davi deu a razão antes da luta']),(27.2,28.6,['E não falou da própria coragem'])]
json.dump({'T':40.2,'titulo':v(28.67)+1.35,'seg':SEG,'planos':P,'cap':[[v(a),v(b),l] for a,b,l in C]},open('tempo.json','w'),ensure_ascii=False,indent=1);print(P)
