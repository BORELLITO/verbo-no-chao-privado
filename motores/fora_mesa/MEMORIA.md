# Memória: FORA DO CONTEXTO (mesa de investigação)
## Decisões do dono
- 23/12/2026 17:45: não quer "motor que faz edições engessadas e cruas".
- 23/12/2026: aprovou o estilo ("APROVADÍSSIMO"). Antes reprovou a versão que só mudava cor de fundo e letra: queria montagem, elementos, efeitos e transições premium.
- Palavra falada em laranja; frase popular ou versículo muito conhecido; gancho em pergunta.
- 24/12/2026: legenda na mesma posição e tamanho que já usávamos (ícones dos apps). A do FORA 17 ficou 150 px baixa e menor.
- FORA 15 (24/12): moeda contra cordeiro; ladrão e pastor lado a lado; a virada vem no fim.
- 24/12/2026: alternar a cor de fundo a cada episódio, no vídeo e na capa, para não parecer molde (risco de desmonetização).
- 26/12/2026 17:13 e 17:30: ama o estilo, mas os vídeos tinham "exatamente a mesma montagem", só mudando cor e roteiro. Viu cinco amostras (Julgamento, Quebra-cabeça, Mural, Uma pintura só, Dossiê): "SIMPLESMENTE SENSACIONAL... tudo está lindo, pode integrar e atualizar essa regra tudo no nosso motor... vamos randomizar sempre". O estilo visual não muda; a montagem é sempre sorteada.
## Erros que não podem voltar
- Montagens novas (26/12): resto de tira aparecendo por baixo do papel de cima e sombra acumulada na pilha (só as folhas próximas são desenhadas); logo sobre foto escura some (véu na cor da mesa, no mural e na pintura); segunda folha do julgamento usa cor de MESMA claridade, senão a logo e a caneta somem.
- A frase final mantinha o erro popular ("a raiz de todo mal") em vez do versículo. Hoje `frase_final` é conferida contra o texto.
- Tira nova cobriu a antiga na virada: usar `desce` para abrir espaço.
- Voz cortada no meio da frase; legenda na área dos botões; rosto e mão cortados no recorte.
- Mulher de costas recortada ficou estranha: figura de costas ou pintura escura vai em `foto`, não em `recorte`.
- FORA 18 (24/12): frase de cena curta entra na 1ª palavra e o X na palavra seguinte, senão a câmera já saiu. Animal recortado saiu com o queixo serrilhado: usar `foto`. Tira nunca sobre o detalhe que a fala cita (as mãos). Zoom final acima de 1.02 empurra o círculo do alto para a logo.
- FORA 19 (25/12): versículo de 21 palavras pede `pagina` com fs 74 e 7 linhas (`linhas` com até 19 letras cada); com fs 78 a última linha sai do papel. Duas tiras juntas: a de cima até y 872 e a de baixo perto de 1000, senão uma cobre a outra. Palavra com hífen não serve de referência em `em` (usar a palavra anterior com +tempo).
- FORA 20 (25/12 10:13): dono APROVOU a nova abertura e a trilha de investigação (Fallen Asper, trecho a partir de 94,97 s); virou padrão da abertura. Lições: título pronto no quadro 0 sem câmera ficou MAIS parado que o antigo; usar `foco` de 1.1 para 1.0 em 0,75 s. Pintura solta (Malczewski) vira mancha no meio-tom: preferir desenho ou figura contra fundo claro. Texto novo na tela sai do título já revisado, nunca inventado. `de: baixo` faz a tira cruzar a legenda: usar esq/dir. Círculo de caneta sai 0,2 s antes da peça cair.
- `run/arte.json` monta sem conferir: a escuta do vídeo final só roda pela linha (`run/linha.json`).
- FORA 21 (aprovado pelo dono em 25/12 13:50): versículo com salto no meio: os trechos de fora da `pagina` vão em tiras e a página mostra só o fim (`apos` pula as palavras; ela sempre mostra até o fim da cena). A virada completa a frase popular com o verbo que faltava. Título de capa com linha comprida fica abaixo de 64 px: quebrar em 3 linhas parecidas.
- FORA 22 (25/12, aprovado pelo dono às 18:11): três tiras na abertura: com fs 84, usar y 792 / 886 / 1004, senão a laranja corta o pé da segunda. Rosto da abertura acima de y 790. Versículo que dá a resposta (o de antes) vai na `pagina`; o famoso vai em tiras.
## Pendências
- (resolvido) Fita da `foto` na base da logo: a trava exige y 390 ou mais.

## Versões
- v1 (2026-12-23): Primeira versão, a partir do modelo aprovado pelo dono em 23/12/2026
- v2 (2026-12-23): Capa no estilo da mesa (capa.py); a capa antiga escura não combinava com o vídeo
- v3 (2026-12-24): Capa aceita deslocamento proprio das tiras do titulo (titulo comprido saia da area segura)
- v4 (2026-12-24): Legenda volta a posicao e ao tamanho oficiais (76 px, base em y 1344), pedido do dono por causa dos icones dos apps
- v5 (2026-12-24): Paletas alternadas: cor de fundo propria por episodio, video e capa
- v6 (2026-12-24): Doze cores de fundo com direcao automatica (contracts/vnc_cores_v1.json); capa passa a respeitar capa_motor.y
- v7 (2026-12-24): Capa: titulo de 3 linhas sobe para caber na area segura (FORA 18)
- v8 (2026-12-25): Campos opcionais: caneta com caixa propria (marca dentro da pagina), som e som_sai por peca. Sem eles nada muda

- FORA 23 (25/12, aprovado pelo dono às 21:17): X sobre tira que já diz NÃO vira dupla negação; usar círculo. Tira nunca sobre as mãos que mostram o objeto da fala. Vale buscar no Rijksmuseum pela frase do versículo em holandês: há gravura do próprio texto. `som_sai` não existe em `recorte`.
- FORA 24 (aprovado pelo dono em 25/12 23:54): o aviso de tira sob os ícones mede no FIM de cada legenda: tira que entra pela direita (`de: dir`) perto desse instante reprova, e também quando a câmera sai para a esquerda antes de a fala acabar. Entrar pela esquerda e, em cena de pausa curta, ir para baixo ou para a direita. Título com três tiras: rosto da abertura com w perto de 590 para os olhos ficarem livres.
- FORA 25 (aprovado pelo dono em 26/12 03:50): título em três tiras com fs 86 e y 776/876/984 não se cobre. Caricatura inglesa costuma ter palavras escritas no desenho (LIBERTY, MINISTERIAL): ampliar o quadro antes de montar. Câmera que sobe no fim da cena leva a tira para trás da legenda: tiras em 800/920. Voz de 66,5 s com 139 palavras: pausas limitadas a 0,37 s, sem mexer em palavra.
- FORA 26 (aprovado pelo dono em 26/12 16:59): a primeira troca de imagem se prende a uma palavra dita perto de 2 s, nunca a uma das primeiras palavras: presa em "Bíblia" (0,6 s) ela cobriu o título. A prévia tem tempo estimado e não mostra isso: conferir os 4 primeiros segundos do vídeo final. Página com versículo longo: 8 linhas no máximo, fs 66, até 23 letras por linha. Tira nunca em cima do rosto do personagem que a cena cita.
- FORA 27 a 30 (lote, aprovados pelo dono em 26/12 16:59): o lote funciona se cada vídeo tiver caminho de mesa próprio (queda e subida; volta em espiral; ida e volta para casa; linha por linha) e cor própria (ameixa, papel, sálvia, areia). `marca` da página inclui a última palavra. A foto da cena seguinte que entra pelo lado da saída da câmera passa por cima da tira da cena atual: entrar por cima ou pelo lado oposto. Risco de caneta em palavra final: no máximo +0,08 s depois da palavra, senão a câmera sai antes. Expressão repetida na fala (`você`, `é`) prende a peça na primeira ocorrência: usar outra palavra.
- FORA 27: a escuta não reconheceu "Nu saí do ventre" (ouviu "No saído ventre", mesmo som). `ouvir_buracos` escuta de novo só o trecho que faltou, sem dica do texto, e aceita o mesmo som separado em outras palavras.
- Fila de montagens: nunca pôr outro `run/linha.json` enquanto uma montagem roda (o registro colide). Usar o botão da linha (workflow_dispatch).
- v9 (2026-12-26): Seis montagens no mesmo estilo (mesa, julgamento, quebra-cabeca, mural, uma pintura so, dossie), sempre sorteadas; a mesa continua igual
- v10 (2026-12-26): Acabamento: nas montagens de folhas a foto ja vem colada na pagina (no Dossie ela passava por cima da logo)
- v11 (2026-12-26): Quebra-cabeca: a foto da abertura volta a chegar em pedacos (regressao da v10)
- Teste do FORA 30 inteiro em quebra-cabeça (27/12): APROVADO pelo dono às 13:28 depois de assistir ao vídeo inteiro; vale para a montagem quebra-cabeça, não troca o FORA 30 já aprovado nem libera postagem: primeira montagem completa da v11. Lições de plano para as montagens de papel sobre papel: toda `caneta` leva `sai` 0,1 s antes da cena seguinte, senão as pontas do risco sobram para fora do papel novo por meio segundo; o último risco ou tira entra 0,5 s ou mais antes de a folha seguinte cobrir; na `quebra`, pôr uma `tira` com a referência enquanto a voz a diz, senão a folha fica vazia por 2,5 s. Plano: `prototipos/fora_30_quebracabeca_teste.json`.
- FORA 31 (27/12, primeira montagem julgamento em episódio inteiro; aguarda o dono): a montagem leva ~31 min no GitHub (as outras, 10 a 14): folhas grandes pesam. Tira que divide a cena com um `vai` precisa entrar no começo da cena e ter 1,5 s ou mais na tela: presa na 4ª palavra, ficou 0,7 s. Na estação com `corte`, a primeira tira entra em `Sxx+0.15`, senão a metade de baixo fica vazia por mais de 1 s. Mão que fala ou escreve: uma tira só, em y 990, e recorte que deixe a mão acima dela. A troca da abertura se prende ao FIM da palavra dita perto de 2 s (`S01:pedra+0.2`).
- FORA 32 (29/12, primeira montagem mural em episódio inteiro; APROVADO pelo dono em 29/12 08:43): o fio liga alfinete a alfinete e passa POR CIMA das fotos. Caminho em cobra, de cima para baixo (só para o lado ou para baixo): voltar a uma estação de cima põe um risco em pé no rosto. Terminar na última estação e abrir `camera.geral` dali. A `pagina` entra em `"S01"` (já presa), senão o alfinete dela fica sozinho no meio da legenda da cena anterior. Tira nunca sobre o detalhe que dá sentido à cena (a criada dormindo, o pão): diminuir a `foto` (x 160 a 180, w 720 a 760) e descer as tiras.
- FORA 28 variado (29/12, APROVADO pelo dono 12:28: "O novo está sensacional"; entrou no lugar do original): mesma mesa, mesma voz, cada cena com desenho próprio (close no rosto, imagem de lado com palavras ao lado, cena larga com a câmera andando, palavra gigante, palavras em cima, cena sem palavra). O versículo: referência em tiras gigantes enquanto a voz a diz, a `pagina` só entra em `S03:primeira palavra-0.4` e o `foco` vai ao trecho esquecido; assim a legenda nunca cobre a última linha (defeito dos 23, 24, 26, 27, 29 e 32). Cena larga: a câmera termina nas pessoas, nunca na paisagem, e as tiras ficam no céu.
- FORA 23 variado: APROVADO pelo dono (29/12 13:54). FORA 17 a 32 variados (29/12, aguardam o dono), lições: a trava dos ícones vale também para tira ao lado da foto quando a base passa de y 800 (segunda tira do lado direito em y 640 a 655); câmera que passeia corta a tira na borda se o foco final passar de ~180 do x da tira; `foco` com zoom empurra a tira para baixo da legenda: conferir (y + fs*1,3 - foco)*z + 830 <= 1150; tira da última palavra precisa de 0,8 s antes da cena seguinte e o risco de 0,45 s; recorte `caixa` na cena tira pés quando o close mostra o pé da pintura.
- v12 (2026-12-29): Topo limpo: sai a faixa e a mancha escura; a logo ganha so um contorno com a silhueta dela (dono, 29/12 21:06)
- v13 (2026-12-29): Topo limpo: sai a faixa e a mancha escura; a logo ganha so um contorno com a silhueta dela (dono, 29/12 21:06)
- FORA 33, 34 e 35 (29/12): a primeira versão dos três foi recusada (19:16, tira como segunda legenda); a refeita foi aprovada: 34 e 35 às 21:06, 33 às 21:40 já com o topo limpo (v13). Na `pintura`, sem a faixa do alto, conferir em tamanho real: tira sobre os olhos, fita encostando na logo, pés no topo.
- v14 (2026-12-29): Mural: linha de baixo mais longe (MY 980 para 1300); sem a faixa do topo, as tiras da linha de cima apareciam por cima da logo
- Lição de 29/12 (auditoria): o topo limpo foi testado só na `pintura` e quebrou a `mural`. Mudança no motor se vê em prévia nas SEIS montagens antes de pedir o ok do dono. Falta ver `quebracabeca` e `dossie` com o topo novo.
- v15 (2026-12-30): Capas: seis composicoes (dono, 30/12/2026)
- v16 (2026-12-30): Capas: margens (teste)
- v17 (2026-12-30): Capas: seis composicoes, dentro da area segura (dono, 30/12/2026)
- v18 (2026-12-30): Capa mural: terceira foto mais baixa, sem tapar rosto
- v19 (2026-12-30): mesa forrada: pintura impressa na cor da mesa ocupa o video todo, video e capa (dono, 30/12/2026 23:07)
- FORA 18 e 19 refeitos com a mesa forrada: APROVADOS pelo dono em 31/12 05:28; padrão para o FORA 20 a 35.
- v20 (2026-12-31): Uma pintura so: a mesa atras da gravura tambem e forrada (ok do dono, 31/12/2026 09:17)
