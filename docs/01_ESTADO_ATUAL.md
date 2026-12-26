# ESTADO ATUAL — 26/12/2026 (painel único; só o que vale agora. O que passou: docs/arquivo/ESTADO_HISTORICO_ATE_20261223.md)

## 1. Em uma olhada
| Parte | Situação |
|---|---|
| Motores (3) | prontos e aprovados; selos em dia; testes passando no main |
| Linha automática (V3) | no main; provada com episódios novos (FORA 20 montado do início ao fim em 25/12) |
| Último postado | DORES 18 (DEUS CUIDA DE VOCÊ), 26/12, nas 4 redes; links em `data/postagens.json` |
| Estoque | 33 vídeos aprovados e guardados: 19 da grade liberada (27/12 a 14/01) e 14 FORA dela, que só entram com liberação nova: FORA 22 a 30, DORES 25 a 28 e HISTÓRIAS 11 |
| Em produção | DORES 26 (BEM-AVENTURADOS OS QUE CHORAM, Mateus 5:4): APROVADO pelo dono em 25/12 22:15 (montagem 51873520898, 68,3 s); guardado no Drive e na hospedagem, sem postar (fora da grade). FORA 24 (O QUE O HOMEM SEMEAR: É PRAGA PARA OS OUTROS?, Gálatas 6:7): APROVADO pelo dono em 25/12 23:54 (montagem 51884050611, 66,4 s); guardado no Drive e na hospedagem, sem postar (fora da grade). DORES 27 (DEUS AMOU O MUNDO, João 3:16): APROVADO pelo dono em 26/12 02:24 (montagem 51899901595, 71,2 s); guardado no Drive e na hospedagem, sem postar (fora da grade). FORA 25 (A CARNE É FRACA: É DESCULPA?, Mateus 26:41): APROVADO pelo dono em 26/12 03:50 (montagem 51909324808, 71,6 s); guardado no Drive e na hospedagem, sem postar (fora da grade). DORES 28 (NADA NOS SEPARARÁ DO AMOR DE DEUS, Romanos 8:39): APROVADO pelo dono em 26/12 12:37 (montagem 51922849932, 67,0 s); guardado no Drive e na hospedagem, sem postar (fora da grade). FORA 26 (DEUS ESCREVE CERTO POR LINHAS TORTAS?, Romanos 11:33): APROVADO pelo dono em 26/12 16:59 (montagem 51973745012, 69,0 s). Dono, 25/12 17:23: aumentar o estoque, um por vez. Ordem: FORA 22, DORES 25, HISTÓRIAS 11 (voz: perguntar). POSTAGEM LIBERADA pelo dono em 25/12 16:05: 1 por dia, 4 redes, pelo Chrome dele (PC BORELLI), 25/12 a 14/01. FORA 15 (VIDA EM ABUNDÂNCIA) no ar nas 4 desde 25/12 16:20 (links em `data/postagens.json`). Próximo: DORES 18, 26/12 18:24 LOTE FORA 27 A 30 (pedido do dono, 26/12 13:36: fazer até o 30 de forma autônoma e entregar juntos): FORA 27 (DEUS DEU, DEUS TIROU: CALA O LUTO?, Jó 1:21; montagem 51998391230, 68,0 s), FORA 28 (NÃO TOQUEIS NOS UNGIDOS: QUEM SÃO ELES?, Salmos 105:15; 51989630839, 67,8 s), FORA 29 (QUEM NÃO VEM PELO AMOR VEM PELA DOR?, Romanos 2:4; 51991262188, 63,7 s) e FORA 30 (NEM SÓ DE PÃO VIVE O HOMEM: E DE QUE MAIS?, Mateus 4:4; 51994456206, 66,2 s): roteiros aprovados pelo revisor independente, uma voz por vídeo, quadros vistos segundo a segundo; APROVADOS pelo dono em 26/12 16:59, junto com o FORA 26; os cinco no Drive ESTOQUE e na hospedagem (ids em publicacao/midia_v1.json), sem postar (fora da grade). |
| Últimos aprovados | FORA 23 (O CAMELO E A AGULHA: ERA UMA PORTA?): dono, 25/12 21:17; no Drive ESTOQUE e hospedado (`vnc/fora23-b82789fe72`, capa `vnc/fora23-capa-e6809db291`, execução 51867215877). HISTÓRIAS 11 (A RAINHA ESTER): dono, 25/12 20:34; no Drive ESTOQUE e hospedado (`vnc/hdb11-904083dd76`, capa `vnc/hdb11-capa-eab949c75a`, execução 51862365470). DORES 25 (CONFIA NO SENHOR): dono, 25/12 19:23; no Drive ESTOQUE e hospedado (`vnc/dores25-1536ed2bfa`, capa `vnc/dores25-capa-1549d77da9`, execução 51853746636). FORA 22 (“O AMOR TUDO SUPORTA”: ATÉ A INJUSTIÇA?): dono, 25/12 18:11; no Drive ESTOQUE e hospedado (`vnc/fora22-4c874c845b`, capa `vnc/fora22-capa-630868d5d2`, execução 51846864870). HISTÓRIAS 10 (O FILHO PRÓDIGO): dono, 25/12 15:27; no Drive ESTOQUE e hospedado (`vnc/hdb10-2d6ab7aac4`, capa `vnc/hdb10-capa-b2135dfa33`, execução 51825149615). DORES 24 (O SENHOR É A MINHA LUZ): dono, 25/12 14:38; no Drive ESTOQUE e hospedado (`vnc/dores24-5e35cefd6e`, capa `vnc/dores24-capa-e213cb7b05`, execução 51820078823). FORA 21 (“EU E A MINHA CASA”: PROMESSA OU ESCOLHA?): dono, 25/12 13:50; no Drive ESTOQUE e hospedado (`vnc/fora21-0f70c21e3f`, capa `vnc/fora21-capa-1eba216f55`, execução 51814181584). NÃO postados |
| Montagens | FORA: seis, sempre sorteadas (dono, 26/12 17:30; `fora_mesa` v11; `contracts/vnc_montagens_v1.json`). Provadas no texto inteiro do FORA 30 em quadros parados e em amostras de 21 s; falta o primeiro episódio completo montado com uma delas. DORES e HISTÓRIAS: variações ainda não desenhadas |
| Estilos | aprovados e travados: docs/22 (`python -m motores.identidade check`). Nenhum teste aberto |
| Trocados com abertura e trilha novas | HISTÓRIAS 9 (dono, 25/12 12:15; execução 51802521991; volta: `vnc/hdb9-2c9b9edd9b`, execução 51772971263). DORES 23 (dono, 25/12 11:21; execução 51794818071; volta: `vnc/dores23-dcb143b282`, execução 51765660693). FORA 20 (“A FÉ MOVE MONTANHAS”) com abertura e trilha novas: APROVADO pelo dono em 25/12 10:13, trocado no Drive ESTOQUE e na hospedagem (mesmo arquivo, sha conferido; execução 51786810992). Volta, se precisar: versão anterior na hospedagem `vnc/fora20-3b31a22a63`, execução 51756111246. FORA 21 não iniciado |
| Abertura nova | aprovada; padrão para episódios novos (docs/05). Aprovada nos três quadros. Os outros 15 do estoque FICAM COMO ESTÃO, com a abertura e a trilha antigas (dono, 25/12 12:34): não refazer nem propor de novo; o padrão novo vale para episódios novos |
| Trilha por quadro | regra do dono (docs/05); banco `contracts/vnc_trilhas_v1.json`: livres e aprovadas na medição depois do FORA 30: FORA 1 (a-blue-day), DORES 4, HISTÓRIAS 1 (procurar mais de FORA antes do FORA 31 e de HISTÓRIAS antes do HISTÓRIAS 13); aprovadas na medição; trava na pré-voz e na linha (E50 em diante e todo episódio refeito) |
| Retenção (TikTok Studio, 25/12, 5 vídeos lidos, visual antigo) | tempo médio de 4,2 a 6,7 s; a maioria sai em 0:02; até o fim 0,5% a 4,9% |
| Postagem | LIBERADA (dono, 25/12 16:05): "Vamos fazer pelo navegador meu, do PC BORELLI… já começa hoje". Como fazer: docs/23. API da Meta fora de uso |
| Conta Meta | suspensa por segurança em 24/12 18:16; recuperada (relato do dono, 18:28). Postagem pelo Chrome dele, já logado |

## 2. Motores
| Quadro | Motor | Ideia | Provado com |
|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` v11 | Mesa de investigação; cor de fundo (12) e montagem (6) sorteadas | FORA 15 a 23 |
| DORES DA VIDA | `dores_luz` v13 | Uma luz: preto e branco com um ponto dourado | DORES 18 a 25 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` v9 | Dentro da pintura | HISTÓRIAS 4 a 11 |
Código, instruções e memória de cada um: `motores/`. Visual antigo (pintura em tela cheia, paisagem filmada): BLOQUEADO. Arquitetura, testes e manual: `docs/21_ARQUITETURA_V3.md`.

## 3. Vídeos (atualizado em 25/12 17:00)
| Quadro | Postados | No estoque, aprovados | Próximo número |
|---|---|---|---|
| DORES DA VIDA | 1 a 18 | 19 DEUS É O NOSSO REFÚGIO, 20 O SENHOR É O MEU PASTOR, 21 a 28 | 29 |
| FORA DO CONTEXTO | 1 a 15 | 16 EIS QUE ESTOU À PORTA, 17 RAIZ DE TODO MAL?, 18 a 30 | 31 |
| HISTÓRIAS DA BÍBLIA | 1 a 3 | 4 PEDRO NEGOU JESUS, 5 a 11 | 12 (voz: perguntar) |
| ORANDO COM O VERBO | 1 a 5 | nenhum; fora da grade | parado |
Execução de cada vídeo: `data/linha/<EP>.json`. Versões antigas: na lixeira do Drive (recuperáveis até 23/01/2027).

## 4. Regras em vigor sobre redes
- META: a chave da API caiu (190/467, leitura de 25/12 15:53) e NÃO é mais necessária: Instagram e Facebook saem pelo Chrome do dono. Não rodar `vnc-instagram` nem `vnc-facebook`, não gerar chave.
- As 4 redes sempre iguais. Todas pelo Chrome do PC do dono (docs/23).
- 24/12 19:01: o dono mandou produzir todos os que faltam na grade, um por vez, com voz (HISTÓRIAS 5 a 10 inclusive). HISTÓRIAS 5 (DAVI E GOLIAS): APROVADO pelo dono em 24/12 20:28, no Drive ESTOQUE e hospedado. HISTÓRIAS 6 (A ARCA DE NOÉ): APROVADO pelo dono em 24/12 21:31, no Drive ESTOQUE, vídeo e capa hospedados. FORA 18 (“FAZ A TUA PARTE QUE EU TE AJUDO” ESTÁ NA BÍBLIA?): APROVADO pelo dono em 24/12 22:50, no Drive ESTOQUE, vídeo e capa hospedados. DORES 21 (SE DEUS É POR NÓS, Romanos 8:31): APROVADO pelo dono em 24/12 23:54, no Drive ESTOQUE, vídeo e capa hospedados. HISTÓRIAS 7 (MOISÉS E O MAR, Êxodo 14): APROVADO pelo dono em 25/12 00:31, no Drive ESTOQUE, vídeo e capa hospedados. FORA 19 (“OLHO POR OLHO” É LICENÇA PARA VINGANÇA?, Mateus 5:39): APROVADO pelo dono em 25/12 01:21, no Drive ESTOQUE, vídeo e capa hospedados. DORES 22 (NÃO SE PREOCUPE COM O AMANHÃ, Mateus 6:34): APROVADO pelo dono em 25/12 02:18, no Drive ESTOQUE, vídeo e capa hospedados. HISTÓRIAS 8 (DANIEL NA COVA DOS LEÕES, Daniel 6): APROVADO pelo dono em 25/12 05:20, no Drive ESTOQUE, vídeo e capa hospedados. FORA 20 (“A FÉ MOVE MONTANHAS”: E SE NÃO MOVER?, Mateus 17:20): MONTADO e conferido em 25/12 (71,1 s; execução 51756111246; voz 395 créditos). APROVADO pelo dono em 25/12 06:09, no Drive ESTOQUE, vídeo e capa hospedados. DORES 23 (DARÁ ORDEM AOS SEUS ANJOS, Salmos 91:11): MONTADO e conferido em 25/12 (66,0 s; execução 51765660693; escuta 145 de 146; voz 387 créditos). APROVADO pelo dono em 25/12 07:11, no Drive ESTOQUE, vídeo e capa hospedados. HISTÓRIAS 9 (JONAS E O GRANDE PEIXE, Jonas 1-3): MONTADO e conferido em 25/12 (68,7 s; execução 51772971263; escuta 146 de 147; voz 397 créditos). APROVADO pelo dono em 25/12 08:06, no Drive ESTOQUE, vídeo e capa hospedados. Próximo da grade: FORA 21 (EU E A MINHA CASA), NÃO iniciado: o dono pediu uma opinião antes.
- Corrigido em 24/12 por causa dele: revisor cobrava de HISTÓRIAS as regras de DORES/FORA; legenda entrava durante a pausa da voz (`tirar_do_silencio`); plano sem `capa.top` montava e quebrava no fim. Nova busca de pinturas livres: `tools/vnc_acervo.py` (docs/09).
- Grade 25/12 a 14/01 (docs/14): 1 por dia, 4 redes, quadros alternados. Ver: `python tools/vnc_producao.py grade`.
- Nada agendado dentro das redes (dono, 24/12); o agente posta na hora nas 4: `tools/vnc_postar.py` e docs/23, em uso: 1 post real (FORA 15, 25/12), conferido no ar nas 4 redes às 16:53. YouTube Studio e TikTok Studio logados no navegador do Claude em 25/12.

## 5. Decisões abertas do dono
1. YouTube tem 3 vídeos PRIVADOS no visual antigo (FORA 15, DORES 18, FORA 16): apagar exige ok.
2. Voz de HISTÓRIAS do 11 em diante (5 a 10 autorizadas em 24/12).
3. Logo: "VERBO" em roxo quase some nos fundos escuros do FORA.
Resolvidas em 25/12: Meta sem chave, postagem liberada com 20 tarefas agendadas (16:36), HISTÓRIAS nas 4 redes; convite "siga nas outras redes" ligado nas legendas dos 20 da grade (17:05; o FORA 15 saiu sem). As LEGENDAS DE POSTAGEM .txt no Drive desses 20 são a versão sem o convite: vale o texto de `vnc_postar.py ensaio`.

## 6. Parado, sem urgência
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1 e 2 entregue em 21/12, não aprovado (docs/10 e 11).
- Limpeza do GitHub: PR #4 (o conteúdo já está no main) e ramos antigos sem uso. Fechar e apagar exige ok do dono.
- HISTÓRIAS 4: o texto teve revisão interna, sem revisor independente; o canto do galo exige crédito na postagem (já nas legendas).
- Diferenças antigas entre redes, só no ORANDO: Instagram sem o 4 e o 5; TikTok sem o 4.
- Ideia (25/12, sem decisão do dono): o cartão final ocupa cerca de 7 s de tela preta em todo Short; encurtar pode ajudar a conclusão. Mexe na cauda travada de `vnc_endings`.
