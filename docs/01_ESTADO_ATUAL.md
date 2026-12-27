# ESTADO ATUAL — 26/12/2026 (painel único; só o que vale agora. O que passou: docs/arquivo/ESTADO_HISTORICO_ATE_20261223.md)

## 1. Em uma olhada
| Parte | Situação |
|---|---|
| Motores (3) | prontos e aprovados; selos em dia; testes passando no main |
| Linha automática (V3) | no main; provada com episódios novos (FORA 20 montado do início ao fim em 25/12) |
| Último postado | DORES 18 (DEUS CUIDA DE VOCÊ), 26/12, nas 4 redes; links em `data/postagens.json` |
| Estoque | 34 vídeos aprovados e guardados: 19 da grade liberada (27/12 a 14/01) e 15 FORA dela, que só entram com liberação nova: FORA 22 a 30, DORES 25 a 29 e HISTÓRIAS 11 |
| Em produção | DORES 30 (ELE ENXUGARÁ TODA LÁGRIMA, Apocalipse 21:4; pedido do dono, 26/12 22:40): PRONTO PARA O DONO ASSISTIR (execução 52044454238, 70,9 s, -17,6 LUFS), montagem de costas; não guardado no Drive. O sorteio tinha dado a porta: descartada por segurança (luto + câmera atravessando a porta pode soar como convite a sair da vida; revisor independente) e sorteada de novo, com o motivo em `data/linha/E68.json`. Último aprovado: DORES 29 (A MINHA GRAÇA TE BASTA, 2 Coríntios 12:9), APROVADO pelo dono em 26/12 22:26 (execução 52033066494, 71,6 s): no Drive ESTOQUE e hospedado, sem postar (fora da grade). Episódio novo só quando o dono pedir |
| Aprovados | todos os do estoque estão no Drive ESTOQUE e hospedados. Execução: `data/linha/<EP>.json`; ids: `publicacao/midia_v1.json`; datas e frases: `docs/arquivo/ESTADO_HISTORICO_ATE_20261226.md` |
| Montagens | FORA: seis, sempre sorteadas (dono, 26/12 17:30; `fora_mesa` v11; `contracts/vnc_montagens_v1.json`). Provadas no texto inteiro do FORA 30 em quadros parados e em amostras de 21 s; falta o primeiro episódio completo montado com uma delas. DORES: seis, sempre sorteadas (dono, 26/12 19:18; `dores_luz` v14; `contracts/vnc_montagens_dores_v1.json`), provadas em amostras de 19 s e no texto inteiro do DORES 28 em quadros parados; primeiro episódio completo aprovado: DORES 29 (vitral; dono, 26/12 22:26). HISTÓRIAS: seis, sempre sorteadas (dono, 26/12 20:34; `historias_pintura` v10; `contracts/vnc_montagens_historias_v1.json`), provadas em amostras de 20 s e no texto inteiro do HISTÓRIAS 10 em quadros parados; falta o primeiro episódio completo |
| Estilos | aprovados e travados: docs/22 (`python -m motores.identidade check`). Nenhum teste aberto |
| Trocados com abertura e trilha novas | HISTÓRIAS 9 (dono, 25/12 12:15; execução 51802521991; volta: `vnc/hdb9-2c9b9edd9b`, execução 51772971263). DORES 23 (dono, 25/12 11:21; execução 51794818071; volta: `vnc/dores23-dcb143b282`, execução 51765660693). FORA 20 (“A FÉ MOVE MONTANHAS”) com abertura e trilha novas: APROVADO pelo dono em 25/12 10:13, trocado no Drive ESTOQUE e na hospedagem (mesmo arquivo, sha conferido; execução 51786810992). Volta, se precisar: versão anterior na hospedagem `vnc/fora20-3b31a22a63`, execução 51756111246. FORA 21 não iniciado |
| Abertura nova | aprovada; padrão para episódios novos (docs/05). Aprovada nos três quadros. Os outros 15 do estoque FICAM COMO ESTÃO, com a abertura e a trilha antigas (dono, 25/12 12:34): não refazer nem propor de novo; o padrão novo vale para episódios novos |
| Trilha por quadro | regra do dono (docs/05); banco `contracts/vnc_trilhas_v1.json`: livres e aprovadas na medição depois do FORA 30: FORA 1 (a-blue-day), DORES 2, HISTÓRIAS 1 (procurar mais de FORA antes do FORA 31 e de HISTÓRIAS antes do HISTÓRIAS 13); aprovadas na medição; trava na pré-voz e na linha (E50 em diante e todo episódio refeito) |
| Retenção (TikTok Studio, 25/12, 5 vídeos lidos, visual antigo) | tempo médio de 4,2 a 6,7 s; a maioria sai em 0:02; até o fim 0,5% a 4,9% |
| Postagem | LIBERADA (dono, 25/12 16:05): "Vamos fazer pelo navegador meu, do PC BORELLI… já começa hoje". Como fazer: docs/23. API da Meta fora de uso |
| Conta Meta | suspensa por segurança em 24/12 18:16; recuperada (relato do dono, 18:28). Postagem pelo Chrome dele, já logado |

## 2. Motores
| Quadro | Motor | Ideia | Provado com |
|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` v11 | Mesa de investigação; cor de fundo (12) e montagem (6) sorteadas | FORA 15 a 23 |
| DORES DA VIDA | `dores_luz` v14 | Uma luz: preto e branco com um ponto dourado; montagem (6) sorteada | DORES 18 a 29 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` v10 | Dentro da pintura; montagem (6) sorteada | HISTÓRIAS 4 a 11 |
Código, instruções e memória de cada um: `motores/`. Visual antigo (pintura em tela cheia, paisagem filmada): BLOQUEADO. Arquitetura, testes e manual: `docs/21_ARQUITETURA_V3.md`.

## 3. Vídeos (atualizado em 26/12 22:30)
| Quadro | Postados | No estoque, aprovados | Próximo número |
|---|---|---|---|
| DORES DA VIDA | 1 a 18 | 19 DEUS É O NOSSO REFÚGIO, 20 O SENHOR É O MEU PASTOR, 21 a 29 | 30 |
| FORA DO CONTEXTO | 1 a 15 | 16 EIS QUE ESTOU À PORTA, 17 RAIZ DE TODO MAL?, 18 a 30 | 31 |
| HISTÓRIAS DA BÍBLIA | 1 a 3 | 4 PEDRO NEGOU JESUS, 5 a 11 | 12 (voz: perguntar) |
| ORANDO COM O VERBO | 1 a 5 | nenhum; fora da grade | parado |
Execução de cada vídeo: `data/linha/<EP>.json`. Versões antigas: na lixeira do Drive (recuperáveis até 23/01/2027).

## 4. Regras em vigor sobre redes
- META: a chave da API caiu (190/467, leitura de 25/12 15:53) e NÃO é mais necessária: Instagram e Facebook saem pelo Chrome do dono. Não rodar `vnc-instagram` nem `vnc-facebook`, não gerar chave.
- As 4 redes sempre iguais. Todas pelo Chrome do PC do dono (docs/23).
- Produção da grade (pedido do dono, 24/12 19:01): concluída; detalhe de cada vídeo em `docs/arquivo/ESTADO_HISTORICO_ATE_20261226.md`.
- Corrigido em 24/12 por causa dele: revisor cobrava de HISTÓRIAS as regras de DORES/FORA; legenda entrava durante a pausa da voz (`tirar_do_silencio`); plano sem `capa.top` montava e quebrava no fim. Nova busca de pinturas livres: `tools/vnc_acervo.py` (docs/09).
- Grade 25/12 a 14/01 (docs/14): 1 por dia, 4 redes, quadros alternados. Ver: `python tools/vnc_producao.py grade`.
- Nada agendado dentro das redes (dono, 24/12); o agente posta na hora nas 4: `tools/vnc_postar.py` e docs/23, em uso: 1 post real (FORA 15, 25/12), conferido no ar nas 4 redes às 16:53. YouTube Studio e TikTok Studio logados no navegador do Claude em 25/12.

## 5. Decisões abertas do dono
1. YouTube tem 3 vídeos PRIVADOS no visual antigo (FORA 15, DORES 18, FORA 16): apagar exige ok.
2. Voz de HISTÓRIAS do 12 em diante (5 a 11 autorizadas).
3. Logo: "VERBO" em roxo quase some nos fundos escuros do FORA.
Resolvidas em 25/12: Meta sem chave, postagem liberada com 20 tarefas agendadas (16:36), HISTÓRIAS nas 4 redes; convite "siga nas outras redes" ligado nas legendas dos 20 da grade (17:05; o FORA 15 saiu sem). As LEGENDAS DE POSTAGEM .txt no Drive desses 20 são a versão sem o convite: vale o texto de `vnc_postar.py ensaio`.

## 6. Parado, sem urgência
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1 e 2 entregue em 21/12, não aprovado (docs/10 e 11).
- Limpeza do GitHub: PR #4 (o conteúdo já está no main) e ramos antigos sem uso. Fechar e apagar exige ok do dono.
- HISTÓRIAS 4: o texto teve revisão interna, sem revisor independente; o canto do galo exige crédito na postagem (já nas legendas).
- Diferenças antigas entre redes, só no ORANDO: Instagram sem o 4 e o 5; TikTok sem o 4.
- Ideia (25/12, sem decisão do dono): o cartão final ocupa cerca de 7 s de tela preta em todo Short; encurtar pode ajudar a conclusão. Mexe na cauda travada de `vnc_endings`.
