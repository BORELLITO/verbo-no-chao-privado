# ESTADO ATUAL — 29/12/2026 (painel único; só o que vale agora. O que passou, por inteiro: docs/arquivo/ESTADO_HISTORICO_ATE_20261228.md)

## 1. Em uma olhada
| Parte | Situação |
|---|---|
| Motores (3) | prontos, aprovados, selos em dia; suíte de testes no main |
| Último postado | DORES 19 (DEUS É O NOSSO REFÚGIO), 29/12 às 19:05, nas 4 redes; links em `data/postagens.json` |
| Próximo a postar | HISTÓRIAS 5 (DAVI E GOLIAS), 30/12 às 21:49; grade: `python tools/vnc_producao.py grade` |
| Estoque | 51 vídeos aprovados, no Drive ESTOQUE e hospedados: 16 da grade liberada (30/12 a 14/01) e 35 fora dela (FORA 22 a 35, DORES 25 a 35, HISTÓRIAS 11 a 20), que só entram com liberação nova |
| Em produção | nada montando |
| Marca | logo B nas 4 redes e no motor; no estoque, o DORES 35 e o FORA 17 a 32 têm o logo novo (volta: execução 52379941985, `vnc/dores35-bb63035c55`, `vnc/dores35-capa-a221a60f84`). Os demais do estoque ficam com o antigo |
| Postagem | LIBERADA pelo dono (25/12 16:05) só para a grade, pelo Chrome dele: docs/23. API da Meta fora de uso |
| Resultado nas redes (lido em 29/12, 09h) | Tabela na seção 7: Facebook disparou (5.272 no HISTÓRIAS 4 e 4.971 no FORA 16); YouTube parado (230 em 28 dias) |

Execução e aprovação de cada vídeo: `data/linha/<EP>.json`. Ids da hospedagem: `publicacao/midia_v1.json`.

## 2. Motores
| Quadro | Motor | Ideia | Vídeos feitos |
|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` v13 (v14 em teste no FORA 32, mural) | Mesa de investigação; cor de fundo (12) e montagem (6) sorteadas | FORA 15 a 35 |
| DORES DA VIDA | `dores_luz` v16 | Uma luz: preto e branco com um ponto dourado; montagem (6) sorteada | DORES 18 a 35 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` v10 | Dentro da pintura; montagem (6) sorteada | HISTÓRIAS 4 a 20 |
Base comum: `motores/nucleo` v13. Código, instruções e memória: `motores/`. Estilos travados: docs/22. Visual antigo (pintura em tela cheia, paisagem filmada): BLOQUEADO.

## 3. Vídeos
| Quadro | Postados | No estoque, aprovados | Próximo número |
|---|---|---|---|
| DORES DA VIDA | 1 a 19 | 20 O SENHOR É O MEU PASTOR, 21 a 34, 35 FIEL E JUSTO PARA PERDOAR | 36 |
| FORA DO CONTEXTO | 1 a 16 | 17 RAIZ DE TODO MAL?, 18 a 31, 32 “A QUEM MUITO FOI DADO”: É SÓ PARA RICO?, 33 a 35 | 36 |
| HISTÓRIAS DA BÍBLIA | 1 a 4 | 5 DAVI E GOLIAS, 6 a 19, 20 EMAÚS: O ESTRANHO NO CAMINHO | 21 |
| ORANDO COM O VERBO | 1 a 5 | nenhum | ENCERRADO pelo dono (29/12 09:33); o que está no ar fica |

## 4. Decisões abertas do dono
0. **AUDITORIA GERAL de 29/12 à noite (docs/auditorias/20261229_GERAL.md):** HISTÓRIAS 5 com abertura nova APROVADO (29/12 22:34) e trocado: `vnc/hdb5-a92dd6f93b`; volta `vnc/hdb5-fa3ad4cf88`. **PEDIDO DO DONO 22:37: melhorar TODOS os não postados dos 3 quadros, começando por HISTÓRIAS e DORES, como nos FORA variados.** HISTÓRIAS 6 e DORES 20 refeitos: APROVADOS (23:39) e trocados; padrão aprovado para HISTÓRIAS 7 a 20 e DORES 21 a 35. Sorteio: `data/melhoria_estoque.json`; planos, som e originais: `prototipos/melhoria_estoque/`; troca: `tools/vnc_trocar.py`. HISTÓRIAS 7 e DORES 21: APROVADOS (30/12 08:33) e trocados. MOSAICO aposentado (docs/05). HISTÓRIAS 8 com a montagem nova PROFUNDIDADE: ramo `teste/historias-profundidade`, run 52744471913, esperando o ok; aprovada, levar o motor v12 ao main e refazer o HISTÓRIAS 16. Até o ok de cada um, `contracts/` guarda o aprovado. Mural (motor v14, FORA 32): falta tirar o fio de trás da logo. Teste de estilo ABERTO: nenhum outro FORA monta até `identidade aprovar` ou `encerrar`.
00. **FORA 23 variado: APROVADO pelo dono em 29/12 13:54** e trocado no Drive e na hospedagem (execução 52558898560, `vnc/fora23-754a6b732a`). Volta: 51867215877, `vnc/fora23-b82789fe72`.
0000. **FORA 33, FORA 34 e FORA 35 (pedido do dono, 29/12 16:15): APROVADOS (dono, 29/12 21:06 e 21:40). A primeira versão foi recusada às 19:16: fora do desenho de cenas dos refeitos; planos REFEITOS em 29/12 à noite com a mesma voz e capa (tira não repete a legenda; trava `desenho_das_cenas`), FORA 34 e 35 APROVADOS pelo dono (29/12 21:06) e FORA 33 com o topo limpo (29/12 21:40), os três no Drive e na hospedagem; motor `fora_mesa` v13 é o padrão. FORA 31 e 32 também não têm esse desenho.** 33 “MALDITO O HOMEM QUE CONFIA NO HOMEM”: E OS AMIGOS?; 34 “DEUS AJUDA QUEM CEDO MADRUGA”: E QUEM ESTÁ CANSADO?; 35 “OS ÚLTIMOS SERÃO OS PRIMEIROS”: É REVANCHE?. Internos E85, E86, E87. Roteiro com 2 rodadas do revisor; 1 voz cada (1.242 créditos); montagens sorteadas uma pintura só, quebra-cabeça e dossiê. Vídeos e execuções: `data/linha/`. Depois do ok: guardar no Drive, hospedar, estoque 51.
000. **FORA 17 a 22, 24 a 27 e 29 a 32 VARIADOS: APROVADOS pelo dono em 29/12 15:50 e trocados** no Drive, na hospedagem e no estoque local (com o 23 e o 28, os 16 do estoque estão na versão nova). Execuções novas e antigas: `data/linha/` (historico). Planos: `contracts/`, cópia em `prototipos/fora_variados_29dez/`. As antigas saíram do Drive; as cópias ocultas na hospedagem aguardam o ok do dono para apagar.
0. **FORA 28 variado: APROVADO pelo dono em 29/12 12:28 ("O novo está sensacional, aprovado, os antigos pode apagar"). Trocado no Drive e na hospedagem.** Volta: execução 51989630839, `vnc/fora28-ada3095ff2`, `vnc/fora28-capa-d94bbdefdb`, plano `prototipos/fora_28_plano_original_26dez.json`. Ainda para decidir, desligado: variar o desenho das cenas por sorteio (`prototipos/sorteio_completo_fora.py`) e a cor nova `barro` #6C3220.
1. RESOLVIDO em 29/12 09:24: os três repetidos do YouTube no visual antigo (FORA 15 `ruuUocHa7fg`, DORES 18 `OC82qmJN9RI`, FORA 16 `BNTlD2Hvz-o`; enviados em 23/12, 0 visualizações) foram EXCLUÍDOS para sempre, com confirmação do dono às 09:21. Conferido na lista de Shorts: ficou só a versão nova de cada um, pública. Causa de terem aparecido públicos em 28/12: não verificada.
2. Voz de HISTÓRIAS do 21 em diante (até a 20 já autorizadas).
3. Colar docs/17 nas instruções do projeto no claude.ai (o texto de lá é o de 26/12). FEITO em 29/12 (ok do dono às 10:44): entrou o ADENDO DE 29/12 no fim das instruções, sem tirar nada (texto em docs/24, seção 11).
4. O que postar depois de 14/01.
5. Só anotado, porque muda imagem ou som: cor do vídeo sem etiqueta (BT.601; o celular pode mostrar os escuros um pouco diferentes); som em mono; cartão final com cerca de 7 s.

## 5. Auditoria e velocidade (28/12 20:56, pedido do dono)
Resultado: os 3 motores íntegros (selos, identidade, planos e suíte). Nada mudou na imagem, no som, na legenda ou na capa: DORES 35 remontado (execução 52418837510) tem capa, áudio e legenda idênticos bit a bit ao aprovado; o vídeo difere só no ruído da compressão.
Corrigido: suíte estava vermelha porque este painel passou do tamanho (o `--fim` não avisava; agora avisa); versão do motor DORES e situação do DORES 32 a 35 vencidas neste painel; docs 09, 20, 21, README e INSTRUCOES do DORES em dia.
| Onde o tempo ia | Antes (28/12) | Agora (medido) |
|---|---|---|
| Busca de pinturas (Commons ocupado travava a fila) | média 8 min, até 14 | menos de 3 min numa busca de 10 temas |
| Prévia do DORES (recortes refeitos 3 vezes; modelo baixado sempre) | 3 a 6 min | 3 min na primeira, 2 min nas seguintes |
| Prévia repetida pela linha | 1,5 a 6 min | não roda se a avulsa passou sem avisos |
| Montagem | 7,5 a 16 min | 8 min e 45 s no DORES 35 (antes 10 min e 38 s no mesmo vídeo) |
| Suíte de testes (roda à parte) | 8 a 11 min | 6 min e meio a 8 min |
| **Linha inteira, do botão ao vídeo conferido** | 11,4 a 30 min; DORES 35: 15,5 a 21,5 | **10 min e 19 s** com a prévia já pronta (DORES 35, execução 52438467315); **cerca de 14 min** somando a prévia avulsa (3 min e 46 s) |

**Revisão desta entrega (29/12, pedido do dono 28/12 23:59).** Defeitos meus, corrigidos e com teste: (1) a linha podia pular a prévia depois de trocar logo ou fonte; (2) "imagem não se repete" era só texto: agora `motores/travas.py` reprova, salvo motivo escrito em `repete`, nos vídeos novos; (3) nada impedia o logo antigo de voltar: `contracts/vnc_style_lock_v1.json` guarda a digital dos dois arquivos; (4) a busca desistia cedo de termo recusado; (5) o registro guardava a prévia antiga; (6) o encurtador de pausas da voz só existia na máquina do agente: agora `tools/vnc_pausas.py`, com saída idêntica às vozes aprovadas de DORES 32, DORES 35 e HISTÓRIAS 20. O vídeo do teste tem capa, som e legenda idênticos ao aprovado; o aprovado continua valendo. Episódio novo pelo caminho novo: FORA 32, em 29/12, do tema ao vídeo em cerca de 1 h, com duas montagens (15 min e 21 s; 11 min e 43 s).
**Segunda revisão (29/12, 06:16).** Corrigido, com teste: (1) o registro do DORES 35 apontava para a execução antiga (52379941985, logo antigo); "guardar" de novo mandaria o vídeo errado ao Drive. Agora aponta para 52402242174 e `guardar` recusa registro trocado; Drive conferido, o arquivo lá é o certo; (2) retirado na terceira revisão; (3) `vnc_postar.py ensaio --em` quebrava com hora sem fuso; (4) voz longa: a linha já parava, agora diz o comando. Drive: os 48 do estoque e os 4 já postados no visual novo, um arquivo de cada, sem duplicata.
**Terceira revisão (29/12, 06:39).** A mudança (2) acima foi erro meu: era desnecessária (`obra_unica` já reprova a mesma pintura com dois nomes) e faria a trava reprovar todo FORA novo. Desfeita antes de qualquer produção; teste novo passa os planos reais dos três motores pela trava. Os 48 vídeos do estoque no Drive têm o mesmo tamanho do arquivo hospedado ou da cópia conferida; os 17 da grade conferem por sha e legenda.
O que ainda pesa: desenhar os quadros (4 a 5 min; só cai dividindo entre máquinas, não feito) e refazer vídeo por defeito visto só no fim (ordem nova em docs/09). O Commons ainda recusa alguns termos: a busca avisa quais.

## 6. Parado, sem urgência
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1 e 2 entregue em 21/12, não aprovado (docs/10 e 11).
- Limpeza do GitHub: PR #4 (já está no main) e ramos antigos. Fechar e apagar exige ok do dono.
- HISTÓRIAS 4: o canto do galo exige crédito na postagem (já nas legendas).
- Ordem conferida nas 4 redes em 29/12 (lista inteira de cada uma): DORES 1 a 18, FORA 1 a 16 e HISTÓRIAS 1 a 4 completos, sem repetição e em ordem crescente. Diferenças antigas, só no ORANDO (quadro encerrado; não corrigir): o 4 só está no YouTube (falta no TikTok, Instagram e Facebook); o 5 falta no Instagram; no Facebook, 1, 3 e 5 aparecem em posição diferente das outras redes.
- As LEGENDAS DE POSTAGEM .txt no Drive dos vídeos da grade são a versão sem o convite: vale o texto de `vnc_postar.py ensaio`.
- Ideia: a linha não tem modo "só o som"; trocar a música remonta tudo.

## 7. Resultado nas redes (lido nas telas das 4 redes em 29/12, cerca de 09h; só leitura)
| Vídeo | Facebook | TikTok (tempo médio) | Instagram | YouTube |
|---|---|---|---|---|
| FORA 15, 25/12 | 118 | 74 (4,1 s) | 25 | 5 |
| DORES 18, 26/12 | 153 | 156 (4,8 s) | 14 | 4 |
| HISTÓRIAS 4, 27/12 | 5.272 (9 s; 19 seguidores) | 229 (15,1 s) | 304 | 5 |
| FORA 16, 28/12 | 4.971 (8 s; 6 seguidores) | 84 (8,3 s) | 9 | 2 |
| Antes: HISTÓRIAS 1 / 2 / 3 | 212 / 229 / 222 | 106 (2,9 s) / 511 (3,4 s) / 471 (4,4 s) | 224 / 63 / 29 | 49 / 8 / 9 |
- Facebook: 99,5% de quem viu não segue a Página; 45 anos ou mais = 69% no HISTÓRIAS 4 e 65% no FORA 16. Seguidores: 35.
- Ainda perde a maioria em 0:01 ou 0:02, nas duas redes que mostram.
- YouTube: 67% das visualizações dos Shorts vêm de busca e só 12% do feed.
- Releitura 29/12, 22h: YouTube 260 em 28 dias, 3 inscritos, 50,8% continuam vendo; TikTok 676 em 7 dias (-74,3%); Instagram 34 seguidores; Facebook FORA 16 5.145 e HISTÓRIAS 4 5.302.
- Cuidado: 4 vídeos, idades diferentes. HIPÓTESE, não prova. Não muda a grade; reler depois do dia 02/01, com 3 HISTÓRIAS no motor novo.
