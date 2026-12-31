# Histórico de 27 e 28/12/2026 (saiu de docs/01)

| Em produção | HISTÓRIAS 17 a 20 (dono, 28/12 08:20, "faz até o EP 20"): os quatro PRONTOS PARA ASSISTIR, entregues no chat em 28/12, aguardando a aprovação do dono; ainda NÃO estão no Drive nem hospedados. 17 NOEMI E RUTE (mergulho, casa, 71,4 s, execução 52290926190); 18 SAULO NO CAMINHO DE DAMASCO (retábulo, deserto, 71,3 s, execução 52293378062); 19 CINCO PÃES E DOIS PEIXES (galeria, mar, 69,4 s, execução 52300974909; a 52296464112 foi trocada por ter uma pintura em preto e branco); 20 EMAÚS: O ESTRANHO NO CAMINHO (original, noite, 71,3 s, execução 52301236676). Do 21 em diante, perguntar antes de gerar voz. Pedido do dono, 27/12 14:43: mais 1 de cada, um por vez. FORA 31 (“ATIRE A PRIMEIRA PEDRA”: E DEPOIS?) PRONTO com o som aprovado (17:26), no Drive e hospedado; execução 52173855609. DORES 31 (QUANDO PASSARES PELAS ÁGUAS, porta, piano, 71,5 s, execução 52186568732): APROVADO (dono, 20:40), no Drive e hospedado. HISTÓRIAS 16 (SALOMÃO E AS DUAS MÃES, mosaico, palácio, 71,2 s, execução 52195129916): APROVADO (dono, 21:55), no Drive e hospedado. Pedido CONCLUÍDO. Amostras de som em DORES 30 e HISTÓRIAS 13 não trocam os aprovados |

- 28/12 10:55: o dono aprovou HISTÓRIAS 17 a 20 ("Aprovado"); guardados no Drive (execuções 52309578263, 52309591049, 52309584784, 52309634943) e hospedados (vídeos 52310028636, capas 52310187205).

---
# Painel inteiro como estava em 28/12/2026 21:00 (arquivado na auditoria; vale o docs/01 atual)

## ESTADO ATUAL — 28/12/2026 (painel único; só o que vale agora. O que passou: docs/arquivo/ESTADO_HISTORICO_ATE_20261223.md)

## 1. Em uma olhada
| Parte | Situação |
|---|---|
| Motores (3) | prontos e aprovados; selos em dia; testes passando no main |
| Linha automática (V3) | no main; provada com episódios novos (FORA 20 montado do início ao fim em 25/12) |
| Último postado | FORA 16 (EIS QUE ESTOU À PORTA), 28/12, nas 4 redes; links em `data/postagens.json` |
| Estoque | 48 vídeos aprovados e guardados: 17 da grade liberada (29/12 a 14/01) e 31 FORA dela, que só entram com liberação nova: FORA 22 a 31, DORES 25 a 35 e HISTÓRIAS 11 a 20 |
| Em produção | nada montando. DORES 32 TENDE BOM ÂNIMO, 33 EM PAZ ME DEITO, 34 NÃO ME ESQUECEREI DE TI e 35 FIEL E JUSTO PARA PERDOAR: APROVADOS (dono, 28/12: 33 às 15:36; 32, 34 e 35, já refinados, às 18:25), no Drive ESTOQUE e hospedados, sem postar. Borda nova da montagem caminhada aprovada (motor DORES v16). HISTÓRIAS 17 a 20 (o último é EMAÚS: O ESTRANHO NO CAMINHO; dono, 28/12 08:20): APROVADOS (dono, 28/12 10:55), no Drive ESTOQUE e hospedados, sem postar. Voz de HISTÓRIAS 21 em diante: perguntar antes. Detalhes de 27 e 28/12: `docs/arquivo/ESTADO_HISTORICO_ATE_20261228.md` |
| Aprovados | todos os do estoque estão no Drive ESTOQUE e hospedados. Execução: `data/linha/<EP>.json`; ids: `publicacao/midia_v1.json`; datas e frases: `docs/arquivo/ESTADO_HISTORICO_ATE_20261226.md` |
| Montagens | FORA: seis, sempre sorteadas (dono, 26/12 17:30; `fora_mesa` v11; `contracts/vnc_montagens_v1.json`). Em episódio completo: quebra-cabeça (teste do FORA 30, aprovado) e julgamento (FORA 31). DORES: seis, sempre sorteadas (dono, 26/12 19:18; `dores_luz` v14; `contracts/vnc_montagens_dores_v1.json`), provadas em amostras de 19 s e no texto inteiro do DORES 28 em quadros parados; primeiro episódio completo aprovado: DORES 29 (vitral; dono, 26/12 22:26) e DORES 30 (de costas; dono, 26/12 23:59). HISTÓRIAS: seis, sempre sorteadas (dono, 26/12 20:34; `historias_pintura` v10; `contracts/vnc_montagens_historias_v1.json`), primeiros episódios completos: HISTÓRIAS 12 a 15 (dono, 27/12 06:35) |
| Estilos | aprovados e travados: docs/22 (`python -m motores.identidade check`). Nenhum teste aberto |
| Trocados com abertura e trilha novas | HISTÓRIAS 9 (dono, 25/12 12:15; execução 51802521991; volta: `vnc/hdb9-2c9b9edd9b`, execução 51772971263). DORES 23 (dono, 25/12 11:21; execução 51794818071; volta: `vnc/dores23-dcb143b282`, execução 51765660693). FORA 20 (“A FÉ MOVE MONTANHAS”) com abertura e trilha novas: APROVADO pelo dono em 25/12 10:13, trocado no Drive ESTOQUE e na hospedagem (mesmo arquivo, sha conferido; execução 51786810992). Volta, se precisar: versão anterior na hospedagem `vnc/fora20-3b31a22a63`, execução 51756111246. FORA 21 não iniciado |
| Abertura nova | aprovada; padrão para episódios novos (docs/05). Aprovada nos três quadros. Os outros 15 do estoque FICAM COMO ESTÃO, com a abertura e a trilha antigas (dono, 25/12 12:34): não refazer nem propor de novo; o padrão novo vale para episódios novos |
| Som (27/12 17:26) | trilha composta por vídeo, estilo próprio de cada quadro, efeitos reais: pasta `som/`, `contracts/som_<EP>.json`. Os três estilos APROVADOS pelo dono (FORA no FORA 31, 17:26; DORES e HISTÓRIAS por amostra, 19:10). Faixas prontas (`contracts/vnc_trilhas_v1.json`) só para vídeo antigo refeito |
| Retenção (TikTok Studio, 25/12, 5 vídeos lidos, visual antigo) | tempo médio de 4,2 a 6,7 s; a maioria sai em 0:02; até o fim 0,5% a 4,9% |
| Postagem | LIBERADA (dono, 25/12 16:05): "Vamos fazer pelo navegador meu, do PC BORELLI… já começa hoje". Como fazer: docs/23. API da Meta fora de uso |
| Conta Meta | suspensa por segurança em 24/12 18:16; recuperada (relato do dono, 18:28). Postagem pelo Chrome dele, já logado |

## 2. Motores
| Quadro | Motor | Ideia | Provado com |
|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` v11 | Mesa de investigação; cor de fundo (12) e montagem (6) sorteadas | FORA 15 a 31 |
| DORES DA VIDA | `dores_luz` v14 | Uma luz: preto e branco com um ponto dourado; montagem (6) sorteada | DORES 18 a 31 (32 a 35 aguardam o dono) |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` v10 | Dentro da pintura; montagem (6) sorteada | HISTÓRIAS 4 a 20 |
Código, instruções e memória de cada um: `motores/`. Visual antigo (pintura em tela cheia, paisagem filmada): BLOQUEADO. Arquitetura, testes e manual: `docs/21_ARQUITETURA_V3.md`.

## 3. Vídeos (atualizado em 28/12)
| Quadro | Postados | No estoque, aprovados | Próximo número |
|---|---|---|---|
| DORES DA VIDA | 1 a 18 | 19 DEUS É O NOSSO REFÚGIO, 20 O SENHOR É O MEU PASTOR, 21 a 35 | 36 |
| FORA DO CONTEXTO | 1 a 16 | 17 RAIZ DE TODO MAL?, 18 a 31 | 32 |
| HISTÓRIAS DA BÍBLIA | 1 a 4 | 5 DAVI E GOLIAS, 6 a 20 | 21 |
| ORANDO COM O VERBO | 1 a 5 | nenhum; fora da grade | parado |
Execução de cada vídeo: `data/linha/<EP>.json`. Versões antigas: na lixeira do Drive (recuperáveis até 23/01/2027).

## 4. Regras em vigor sobre redes
- META: a chave da API caiu (190/467, leitura de 25/12 15:53) e NÃO é mais necessária: Instagram e Facebook saem pelo Chrome do dono. Não rodar `vnc-instagram` nem `vnc-facebook`, não gerar chave.
- As 4 redes sempre iguais. Todas pelo Chrome do PC do dono (docs/23).
- Produção da grade (pedido do dono, 24/12 19:01): concluída; detalhe de cada vídeo em `docs/arquivo/ESTADO_HISTORICO_ATE_20261226.md`.
- Corrigido em 24/12 por causa dele: revisor cobrava de HISTÓRIAS as regras de DORES/FORA; legenda entrava durante a pausa da voz (`tirar_do_silencio`); plano sem `capa.top` montava e quebrava no fim. Nova busca de pinturas livres: `tools/vnc_acervo.py` (docs/09).
- Grade 25/12 a 14/01 (docs/14): 1 por dia, 4 redes, quadros alternados. Ver: `python tools/vnc_producao.py grade`.
- Nada agendado dentro das redes (dono, 24/12); o agente posta na hora nas 4: `tools/vnc_postar.py` e docs/23, em uso: posts reais em `data/postagens.json`. YouTube Studio e TikTok Studio logados no navegador do Claude em 25/12.

## 5. Decisões abertas do dono
1. YouTube tem 3 vídeos PRIVADOS no visual antigo (FORA 15, DORES 18, FORA 16): apagar exige ok.
2. Voz de HISTÓRIAS do 21 em diante (17 a 20 autorizadas em 28/12 08:20).
3. MARCA NOVA (dono, 28/12 19:26 e 19:40): NO AR nas 4 redes e REGRA no motor (docs/05, MARCA; nucleo v12): selo de 189 px no alto (10% menor), medalhao dourado no cartao final. Testado: DORES 35 montado inteiro (run 52402242174, mesma voz), previas do FORA 30 (fundo claro) e do HISTORIAS 20; suite completa verde. O dono APROVOU o DORES 35 com logo novo (28/12 20:10): trocado no Drive ESTOQUE e na hospedagem (volta, se precisar: run 52379941985, dores35-bb63035c55 e capa-a221a60f84). E o episodio-modelo da marca nova. Os outros 47 do estoque ficam com o logo antigo. Falta o dono colar docs/17 nas instrucoes do projeto no claude.ai.
Resolvidas em 25/12: Meta sem chave, postagem liberada com 20 tarefas agendadas (16:36), HISTÓRIAS nas 4 redes; convite "siga nas outras redes" ligado nas legendas dos 20 da grade (17:05; o FORA 15 saiu sem). As LEGENDAS DE POSTAGEM .txt no Drive desses 20 são a versão sem o convite: vale o texto de `vnc_postar.py ensaio`.

## Auditoria dos 3 motores (27/12, pedido do dono)
Código dos motores intocado (mesmos selos). Corrigido em volta deles:
- 1 obra = 1 vez: a trava só via o nome do arquivo e os 6 últimos planos; agora vê os três quadros inteiros, por arquivo, código do museu, autor e título, já na escrita do plano. 9 obras repetidas entre vídeos aprovados ficam como estão (`contracts/vnc_obras_aceitas_v1.json`), confirmadas por dois métodos de comparação de imagem em 40 vídeos (o FORA 15 ficou fora). A que pesa: a mesma pintura abre e é a CAPA do DORES 26 e do FORA 27 (os dois fora da grade); RESOLVIDO: capa do DORES 26 trocada pela da idosa que chora, no padrão das outras (dono, 27/12 09:26; mesma execução do vídeo, só capa: 52105203458). Volta: `vnc/dores26-capa-dd300ad8bb`.
- Montagem e motor sorteados sumiam do registro depois da montagem: agora ficam; DORES 29 e 30 e HISTÓRIAS 12 a 15 restaurados.
- Trilha que some no meio (queda acima de 14 dB) não entra mais no sorteio nem à mão (do próximo episódio em diante). 
- Drive: vários envios seguidos cancelavam o que esperava; agora uma fila por episódio, no Drive e na etapa guardar.
- Capas (27/12): as 41 olhadas. HISTÓRIAS 5 trocada (dono, 10:16): a antiga mostrava pés e borrão; vídeo igual; volta: `vnc/hdb5-capa-4346ca132a`. Trocar só a capa no Drive: `vnc-drive.yml` com `so_capa=1` e `episodio` (depois do `upload_capa`), sem remontar nem depender do artefato do vídeo.
Só anotado, porque muda imagem ou som (dono decide): o vídeo sai com cor BT.601 sem etiqueta (o celular pode mostrar os tons escuros um pouco diferentes do desenhado); som em mono, os efeitos perdem o lado esquerdo/direito.

## Revisão das travas e instruções (27/12 10:33, pedido do dono)
Cada trava recebeu um caso errado de propósito, em cópia isolada. Fechadas as que deixavam passar: voz de HISTÓRIAS sem número autorizado passava na pré-voz; licença errada no plano só caía na montagem; trilha trocada depois do registro; capa do repo diferente da hospedada na hora de postar; painel contava trilha com buraco como livre. Nenhuma tinha causado erro: capas e trilhas conferidas nos 41, vídeo igual ao hospedado nos 19 da grade. Documentos vencidos corrigidos ou marcados como histórico (voz, API da Meta, agendamento, horários fixos, obra repetida). Limites que continuam: o navegador não tem trava própria (vale o `ensaio`); licença fora do Commons é à mão; a conferência do vídeo aceita 58 a 75 s, a de 62 a 72 s é feita na voz.
Segunda revisão (27/12 10:47): o primeiro ataque contava qualquer erro como "barrado", sem olhar o motivo. Refeito exigindo o motivo certo; fechadas mais: dois vídeos no mesmo dia da grade, hospedagem de outro episódio, roteiro, voz ou plano mudado depois da aprovação, registro de post fora da grade, mesma pintura cadastrada duas vezes no plano, pintura repetida só vista depois de gastar a voz, licença de museu sem anotação, e entrada de voz pelo conector sem autorização ou por cima da aprovada. Testes: `tests/test_vnc_travas_2712.py`.
O texto das instruções no claude.ai ainda diz "voz de HISTÓRIAS 5 a 10": trocar pelo docs/17 depende do dono.

## Auditoria 360 (27/12, relatório privado do dono)
Autorizado por ele às 12:11 e feito: parecer independente de HISTÓRIAS 4 registrado (texto APROVADO, Lucas 22:61 na ARA; o dossiê teológico dele segue ausente, vídeo anterior ao fluxo); postagem exige revisão válida; vídeo fora do log público (vem do artefato); versões das bibliotecas fixas em `contracts/pip_versoes.txt`. Repositório público: decisão do dono, sem problema.
Falta do plano, sem autorização ainda: montagem esperar a suíte verde, plano B da postagem, desligar workflows antigos (depois de 14/01).

Teste do FORA na versão 11 (dono, 27/12 12:56): FORA 30 inteiro em quebra-cabeça, execução 52135499137, montagem APROVADA pelo dono às 13:28 (não troca o FORA 30 nem libera postagem). Mural, uma pintura só e dossiê seguem provadas só em amostras.

## 6. Parado, sem urgência
- Ideia: a linha não tem modo "só o som"; trocar a música remonta tudo (até 38 min no julgamento).
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1 e 2 entregue em 21/12, não aprovado (docs/10 e 11).
- Limpeza do GitHub: PR #4 (o conteúdo já está no main) e ramos antigos sem uso. Fechar e apagar exige ok do dono.
- HISTÓRIAS 4: o canto do galo exige crédito na postagem (já nas legendas).
- Diferenças antigas entre redes, só no ORANDO: Instagram sem o 4 e o 5; TikTok sem o 4.
- Ideia (25/12, sem decisão do dono): o cartão final ocupa cerca de 7 s de tela preta em todo Short; encurtar pode ajudar a conclusão. Mexe na cauda travada de `vnc_endings`.


## Movido de docs/01 em 30/12/2026
O que ainda pesa: desenhar os quadros (4 a 5 min; só cai dividindo entre máquinas, não feito) e refazer vídeo por defeito visto só no fim (ordem nova em docs/09). O Commons ainda recusa alguns termos: a busca avisa quais.


(movido do painel em 30/12/2026, texto integral)
00. **FORA 23 variado: APROVADO pelo dono em 29/12 13:54** e trocado no Drive e na hospedagem (execução 52558898560, `vnc/fora23-754a6b732a`). Volta: 51867215877, `vnc/fora23-b82789fe72`.

(movido do painel em 30/12/2026, texto integral)
0. **FORA 28 variado: APROVADO pelo dono em 29/12 12:28 ("O novo está sensacional, aprovado, os antigos pode apagar"). Trocado no Drive e na hospedagem.** Volta: execução 51989630839, `vnc/fora28-ada3095ff2`, `vnc/fora28-capa-d94bbdefdb`, plano `prototipos/fora_28_plano_original_26dez.json`. Ainda para decidir, desligado: variar o desenho das cenas por sorteio (`prototipos/sorteio_completo_fora.py`) e a cor nova `barro` #6C3220.

## Movido de docs/01 em 30/12/2026 23:05 (já concluído, texto inteiro)
- HISTÓRIAS 5 com abertura nova APROVADO (29/12 22:34) e trocado: `vnc/hdb5-a92dd6f93b`; volta `vnc/hdb5-fa3ad4cf88`.
- HISTÓRIAS 7, 8 e DORES 21: APROVADOS e trocados (30/12). MOSAICO aposentado; PROFUNDIDADE no lugar (aprovada 10:42). Capa segue a montagem: aplicada nos 3 quadros (FORA 17 a 35: ok 11:18, no Drive). Folha do sorteio: docs/25.


## Linhas movidas do painel em 31/12/2026 (texto inteiro)
| Último postado | DORES 19 (DEUS É O NOSSO REFÚGIO), 29/12 às 19:05, nas 4 redes; links em `data/postagens.json` |
| Próximo a postar | HISTÓRIAS 5 (DAVI E GOLIAS), 30/12 às 21:49; grade: `python tools/vnc_producao.py grade` |
| Em produção | nada montando |
| FORA DO CONTEXTO | `fora_mesa` v13 (v14 em teste no FORA 32, mural) | Mesa de investigação; cor de fundo (12) e montagem (6) sorteadas | FORA 15 a 35 |
| DORES DA VIDA | `dores_luz` v16 | Uma luz: preto e branco com um ponto dourado; montagem (6) sorteada | DORES 18 a 35 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` v10 | Dentro da pintura; montagem (6) sorteada | HISTÓRIAS 4 a 20 |
| HISTÓRIAS DA BÍBLIA | 1 a 4 | 5 DAVI E GOLIAS, 6 a 19, 20 EMAÚS: O ESTRANHO NO CAMINHO | 21 |
000. **FORA 17 a 22, 24 a 27 e 29 a 32 VARIADOS: APROVADOS pelo dono em 29/12 15:50 e trocados** no Drive, na hospedagem e no estoque local (com o 23 e o 28, os 16 do estoque estão na versão nova). Execuções novas e antigas: `data/linha/` (historico). Planos: `contracts/`, cópia em `prototipos/fora_variados_29dez/`. As antigas saíram do Drive; as cópias ocultas na hospedagem aguardam o ok do dono para apagar.

(movido do painel em 31/12/2026)
| Em produção | **REFEITOS em tela cheia (31/12, madrugada), ESPERAM O OK DO DONO para trocar:** DORES 20, 21 e 22, FORA 18 e 19, HISTÓRIAS 6 e 7 (HISTÓRIAS 8 ainda montando). Planos, som, motores candidatos e execuções: `prototipos/motores_em_teste/20261231_tela_cheia/`. No `main` segue o aprovado. Depois: HISTÓRIAS 9, DORES 24, HISTÓRIAS 10 e os de fora da grade |


## Linhas de docs/01 movidas inteiras em 31/12/2026 10:10
| Em produção | **Refazer TODOS os não postados em tela cheia (dono, 31/12 05:28).** Já trocados no Drive e na hospedagem: DORES 20 a 23, FORA 17 a 19, HISTÓRIAS 5 a 7. Cada um vai ao dono antes da troca. **Lote 2 montado, à espera do ok:** HISTÓRIAS 8 a 20, FORA 20 a 35, DORES 24 a 35 (todos; planos, som e execuções: `prototipos/motores_em_teste/20261231_tela_cheia/lote2/`) |
| Marca | logo B nas 4 redes e no motor; no estoque, o DORES 35 e o FORA 17 a 32 têm o logo novo (volta: execução 52379941985, `vnc/dores35-bb63035c55`, `vnc/dores35-capa-a221a60f84`). Os demais do estoque ficam com o antigo |

## Movido de docs/01 em 31/12/2026 (resolvido: textos reenviados ao Drive e conferidos)
- As LEGENDAS DE POSTAGEM .txt no Drive dos vídeos da grade são a versão sem o convite: vale o texto de `vnc_postar.py ensaio`.

## Movido de docs/01 (seção 4) em 31/12/2026
1. RESOLVIDO em 29/12 09:24: os três repetidos do YouTube no visual antigo (FORA 15 `ruuUocHa7fg`, DORES 18 `OC82qmJN9RI`, FORA 16 `BNTlD2Hvz-o`; enviados em 23/12, 0 visualizações) foram EXCLUÍDOS para sempre, com confirmação do dono às 09:21. Conferido na lista de Shorts: ficou só a versão nova de cada um, pública. Causa de terem aparecido públicos em 28/12: não verificada.
