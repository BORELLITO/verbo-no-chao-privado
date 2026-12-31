# Memória: HISTÓRIAS DA BÍBLIA (dentro da pintura)
## Decisões do dono
- 23/12/2026 17:45: não quer "motor que faz edições engessadas e cruas".
- 23/12/2026: aprovou o estilo, com o nome atrás da figura e a travessia entre pinturas.
- Regras do quadro continuam em `series/historias-da-biblia/` (roteiro, numeração, direitos).
- 23/12/2026 21:31: aprovou o HISTÓRIAS DA BÍBLIA 4 (PEDRO NEGOU JESUS), primeiro episódio inteiro deste motor.
- 26/12/2026 20:34: aprovou as cinco montagens novas (galeria, teatro, retábulo, mergulho, mosaico), sorteadas junto com a original. Amostras feitas com trechos do HISTÓRIAS 10.
- Lições das montagens: nome visível no quadro 0 (a cortina e as pedras não podem esconder); parede muito larga vazava por cima do escuro da legenda (hoje só o trecho perto da câmera é desenhado, com teste); fundo do retábulo tem de sobrar para a vista final.
## Erros que não podem voltar
- Abertura em preto; borda de escudo que parecia asa em Davi (campo `apagar`); travessia que fechava no olho e escurecia (campo `passa`).
- Capa com título sobre o rosto: hoje a figura sobe (y 740).
- Primeira frase sem legenda; fala entre aspas junto com a frase seguinte; pintura escura lavada pelo brilho do fogo; corte reto na base da pintura; foco que chegava borrado em Pedro (todos corrigidos no HISTÓRIAS 4).
- Mesma pintura com outro nome de arquivo (Cabeça de Cristo, Negação de Rembrandt): a trava de repetição não vê; conferir pelo museu.
- HISTÓRIAS 5 (24/12): pintura cujo rosto fica no alto (y < .2) cai atrás da logo; recortar a figura (`frente.perto`, contorno só do corpo, sem incluir o vão entre braço e tronco) e descer com `y0`. Travessia ancorada na roupa ou armadura, nunca no olho. Capa: `capa_motor.ajuste.frente` substitui a `frente` inteira da cena, então repetir `perto` e `ancora` ali; o nome atrás não pode ter letra escondida.
- Obra com nome certo e cena errada (Golias já caindo na hora em que zombava): olhar a pintura, não o título.
- Folha com vários quadros (Bíblia Morgan): duas cenas seguidas na mesma obra com `grupo` igual; a câmera desce de uma para a outra.
- 24/12/2026 20:28: dono aprovou o HISTÓRIAS 5 (DAVI E GOLIAS), primeiro episódio novo pela linha automática.
- HISTÓRIAS 6 (24/12): objeto inteiriço recortado saiu com buracos; usar `cheio`. Nome atrás pode ser a coisa (A ARCA) quando a história é conhecida por ela.
- HISTÓRIAS 8 (25/12): a abertura pode ser o animal da história (leão de perfil, `cheio`) em vez do personagem. Câmera que desce de um rosto passa com ele atrás da logo: usar um ponto do meio deslocado para o lado. Obra com licença "No restrictions" é barrada: escolher Public domain ou CC0.
- HISTÓRIAS 9 (25/12): personagem nu na pintura famosa (Lastman): usar só o detalhe que serve (a cabeça do peixe) com `caixa`. Nome curto atrás de figura à direita: figura menor (z .62) e baixa, para nenhuma letra sumir. Close de rosto alto: zoom a partir de 1.2 com y .28 deixa a cabeça abaixo do logo; conferir isso na prévia, antes da voz.
- HISTÓRIAS 9 (25/12 12:15): dono APROVOU ("APROVADÍSSIMO") a abertura e a trilha novas. Jonas de Watts no quadro 0 e, aos 1,9 s, a câmera o atravessa e cai no peixe. Fundo dourado apagava o nome: usar `frente.sombra`. Jonas de Michelangelo não serve de fecho (rosto virado e atrás da logo).
- HISTÓRIAS 10 (aprovado pelo dono em 25/12 15:27): parábola com muita arte própria: dá para contar tudo só com obras da mesma história. Nome atrás pode ser o começo do título (O FILHO) e a linha de baixo o resto (pródigo). Obra com vários rostos (Rembrandt): uma cena só, a câmera vai do irmão ao pai. Rosto no alto da pintura (y < .2): zoom de 1.9 a 2.3 com y .2 tira do logo.
- HISTÓRIAS 12 a 15 (aprovados pelo dono em 27/12 06:35), primeiros com as montagens novas: o nome atrás da figura só se lê inteiro com a figura menor e mais baixa (z .64 a .95, y0 835 a 1035); mudar o zoom da cena usada na capa muda a capa junto (fixar `capa_motor.ajuste.pontos`); no `teatro` com `cenario: sobe`, a pintura sai mostrando a parte de baixo: cortar os pés na `caixa`; gravura clara apaga a logo: `luz` com gama 1.3 a 1.5 (este motor não lê `gama` nem `claro`); trilha com `buraco_db` abaixo de -14 some no meio: sortear de novo.
## Pendências
- Voz deste quadro: autorização vigente em docs/05.
- Redes do quadro: as 4 (dono, 25/12/2026 15:39).

## Versões
- v1 (2026-12-23): Primeira versão, a partir do modelo aprovado pelo dono em 23/12/2026
- v2 (2026-12-23): Saida vela e capa propria do quadro
- v3 (2026-12-23): Som do galo, abertura de sombras (luz) e recorte por contorno (perto)
- v4 (2026-12-23): Base da pintura sem corte visivel, forca do fogo por cena, linhas da capa configuraveis
- v5 (2026-12-23): Luz com preto e branco: abre pintura escura sem lavar o fundo
- v6 (2026-12-23): Legenda desde a primeira frase (selo abaixo dela) e camera suave por cena
- v7 (2026-12-24): Legenda volta a posicao e ao tamanho oficiais (76 px, base em y 1344), pedido do dono por causa dos icones dos apps
- v8 (2026-12-24): Recorte cheio para objeto inteirico (arca com buracos na cabine)
- v9 (2026-12-25): Abertura nova: segunda imagem na primeira fala (S01b), nome aceso no quadro 0 e fundo sombreado atras da figura

- HISTÓRIAS 11 (25/12, aprovado pelo dono às 20:34): nome próprio dito na voz tem de cair sobre a pessoa certa da pintura (na gravura do anel, Hamã é o ajoelhado; o de pé é o rei). Travessia entre dois rostos distantes: 4 pontos (dois em cada rosto), para a câmera não parar no vazio. Nome atrás da figura: cabeça baixa (y0 885, z 1.25) deixa todas as letras visíveis. Nome que o Whisper grafa em inglês (Esther, Hamam): lista explícita em `agents/e01_v2_caption_pipeline.py`.
- v10 (2026-12-26): Cinco montagens novas no mesmo estilo (galeria, teatro, retabulo, mergulho, mosaico), sorteadas; a original fica identica
- HISTÓRIAS 16 (27/12, aprovado pelo dono às 21:55): `mosaico` com palavra-chave tardia ("espada" aos 4 s) deixou a abertura parada; a S01b tem de entrar na palavra dita perto de 1,8 s, mesmo que o objeto só seja nomeado depois. Rei com véu: `perto` folgado SEM `cheio` recorta limpo. Capa: `capa_motor.ajuste.frente` com y0 885 deixa o nome inteiro acima da cabeça. Julgamento de Salomão: quase toda pintura mostra o bebê morto no chão e o carrasco sem roupa; cortar com `caixa`.
- HISTÓRIAS 17 a 20 (28/12): 1) o logo fica no centro, perto do topo: cabeça de personagem precisa cair abaixo dele ou para o lado; pintura sem espaço acima da cabeça só serve com o rosto fora do centro. 2) Capa: rosto com menos de uns 200 px na obra original fica borrado; escolher outra pintura para a abertura. 3) Recorte com auréola: contornar o cabelo, não a auréola. 4) Reprodução em preto e branco de pintura não entra (HISTÓRIAS 19 foi remontado por isso, com Tintoretto em cores). 5) Se o texto diz que alguém sumiu, a cena seguinte não pode mostrá-lo. 6) Depois de um texto grande, olhar também o último quadro de cada cena: a câmera pode terminar em parede vazia.
- HISTÓRIAS 6 refeito (29/12, APROVADO pelo dono às 23:39 como padrão dos demais): 21 imagens em vez de 12, segunda imagem em toda frase longa. No `mergulho`, o `olho` cai num ponto com sentido (porta da arca, relâmpago, luz no céu) e o fim da cena tem de deixar o rosto fora da logo. Figura com a cabeça no alto da pintura fica sem cabeça: trocar a obra.

- HISTÓRIAS 7 e 8 refeitos (30/12, esperando o dono): no retrato do fim, a testa cai para o lado da logo (ponto x .60 a .62), porque a câmera que se afasta leva o rosto para trás dela.
- v11 (2026-12-30): Montagem nova profundidade (3D da pintura) em teste, no lugar do mosaico aposentado
- v12 (2026-12-30): Profundidade: figura sai mais cedo e sem borrao quadrado (teste)
- v13 (2026-12-30): Profundidade: figura sai inteira, cor harmonizada; capas por montagem (teste)
- v14 (2026-12-30): Capa: nome cabe na largura; letra medida depois de carregar (teste)
- v15 (2026-12-30): Profundidade: so gravura sem cor ganha sepia; luz da troca mais leve (teste)
- v16 (2026-12-30): Capa do mosaico aposentado usa a original (teste)
- v17 (2026-12-30): Profundidade: pintura ate o fim da tela e figura sai inteira com borda macia (aprovado 30/12 17:19)
- v18 (2026-12-30): Dentro da pintura vai ate o fim da tela, sem fade cobrindo o video; topo limpo, so a silhueta da logo (dono, 30/12/2026 21:33)
- v19 (2026-12-30): silhueta da logo acende junto com a logo; capa de Dentro da pintura tambem ate o fim da tela (dono, 30/12/2026 21:33)
- v20 (2026-12-31): pintura na tela inteira em todas as montagens, pe do quadro sem escurecer, logo so com silhueta (ok do dono 31/12 05:28)
- v20 APROVADO pelo dono em 31/12 05:28, vendo HISTÓRIAS 6 e 7 em tela cheia: "Aprovado, ja vamos aproveitar e ajustar todos videos que não foram atualizados".
