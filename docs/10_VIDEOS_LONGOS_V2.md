# 10 — HISTÓRIA NO CHÃO (vídeos longos): norma V2.0 adotada com registro de conflitos

Data: 09/12/2026. Escopo: SÓ vídeos longos (quadro HISTÓRIA NO CHÃO). Os Shorts (DORES, FORA, HISTÓRIAS DA BÍBLIA) seguem docs/00, 01, 05 e 09.
Fonte: "VERBO NO CHÃO — MASTER PRODUCTION SYSTEM V2.0" (120 seções), enviada pelo dono em 09/12/2026. O texto integral está em `docs/MASTER_PRODUCTION_SYSTEM_V2_0.md` no repo BORELLITO/historia-no-chao-render (main) ; resumo no projeto Claude (`claude/MASTER_V2_RESUMO_OPERACIONAL_20261209.txt`). Regras universais atuais: `docs/11_REGRAS_UNIVERSAIS_VIDEOS_LONGOS.md`. Este arquivo NÃO duplica a spec: só diz o que vale, o que prevalece e o que está implementado.

## 1. Hierarquia (V2.0 seção 05) aplicada
1. Segurança e lei. 2. Restrições e autorizações explícitas do dono. 3. Fidelidade bíblica. 4. Decisões já aprovadas. 5. Spec V2.0. 6. Regras antigas. Em conflito, vence o número menor.

## 2. Registro de conflitos (V2.0 x decisões aprovadas) — prevalece o aprovado
| Tema | V2.0 diz | Decisão vigente (vence) | Origem |
|---|---|---|---|
| Voz do longo | preservar "Qwen TTS local" se definido | Chatterbox gratuito, narração EP2 de 15:08 já aprovada; não regenerar por erro visual (V2.0 seção 65 concorda) | dono, 08/12 |
| Orçamento | zero custo, licenciamento por uso | igual: zero gasto sem liberação específica; ElevenLabs não é usado para verificar | dono |
| Imagem repetida | monitorar reuso; permite repetição "artisticamente motivada" (seção 64) | NENHUMA imagem repetida; recortes/impressões da mesma chapa contam como a mesma imagem; vinhetas distintas de uma prancha só com ok do dono | dono, 09/12 17:00 ("Não queremos mesma imagem") |
| Estilo visual EP2 | sistema cinematográfico amplo | gravuras/pinturas de domínio público + parallax 2.5D (como EP1); stock filmado Mixkit é regra dos SHORTS, não do longo | dono |
| Publicação | entrega e merge "quando autorizado" | nada é publicado, agendado, gasto ou mesclado sem liberação específica (escopo C); produção concluída ≠ autorização | dono |
| Merge/PR (seção 114) | branch isolada + PR + merge | repos privado e de render trabalham em main com commits pequenos do vnc-bot; merge de PR só com liberação; sem force push | operação atual |
| Novo episódio | executar episódios | NÃO iniciar episódio novo só porque a spec mudou; EP2 é o único em curso | V2.0 "Ordem imediata" |

## 3. Escopos de autorização (V2.0)
A engenharia (código, docs, testes, memória): autônoma. B produção (candidatas, render de blocos, QA): autônoma dentro do episódio em curso, sem gasto. C distribuição (publicar, agendar, gastar, merge): só com liberação específica do dono, registrada.

## 4. Regras adotadas para o longo (já eram do motor + V2.0)
- Cada obra/chapa aparece UMA vez no vídeo; ledger de direitos por obra (licença, autor, ID, URL, crédito exigido, ex.: Wellcome CC BY 4.0 vai na descrição).
- Rosto visível em plano com figuras; QA de rosto em tamanho cheio ANTES do render.
- Ver a imagem antes de decidir (folha de contato + Read). Metadado de API não aprova obra.
- Legenda v4, cartão final 14 s, transições de cinema, sincronia por palavra.
- Fidelidade bíblica: toda cena mapeada a versículos de 1 Samuel 17 (e contexto 16); revisor independente antes da voz/render.
- Aprovação final é do dono, assistindo. Mídia não vista = NÃO VERIFICADO.

## 5. Matriz de requisitos x estado (honesta)
| Requisito V2.0 | Estado | Onde |
|---|---|---|
| Memória operacional recuperável (seção 114–116) | IMPLEMENTADO | CLAUDE.md, docs/00, 01, vnc_inicio.py |
| Hierarquia e conflitos | IMPLEMENTADO (este doc) | docs/10 |
| Ledger de direitos por obra | IMPLEMENTADO; qa_longo --ledger bloqueia chapa sem ledger | voz/candidatas.py, voz/qa_longo.py |
| Veto de imagem repetida | IMPLEMENTADO e TESTADO (3 testes unitários; rodado nos shots do EP1: acusa 20 repetições legadas, o que valida o detector) | render: voz/qa_longo.py (exit 6 = não renderizar) |
| Mapa de obras do EP2 (obra→cena→versículo) | IMPLEMENTADO e com gate: `voz/qa_mapa_obras.py` + workflow `hnc-qa-longo.yml` (CI verde); mapa em hnc/ep02_obras.json: 45 obras utilizáveis (as 2 com nudez e as fotos P&B ficaram fora) | render: hnc/ep02_obras.json |
| QA de rosto em tamanho cheio | MANUAL (olho) | sem detector automático |
| Glossário de pronúncia | IMPLEMENTADO como arquivo (9 nomes do EP2), pronúncia NÃO VERIFICADA (falta o dono ouvir) | render: hnc/glossario_pronuncia.json |
| Mapa temporal da narração | PARCIAL (alinhamento por palavra existe no motor) | docs EP1 |
| Teste de sessão independente (seção 116) | NÃO EXECUTADO | próxima sessão nova deve rodar vnc_inicio.py e conseguir retomar só pelos docs |
| Validação pós-merge | N/A (sem PR) | — |

## 6. Lacunas que mais pesam (ordem)
1. Volume: 53 obras utilizáveis (média ~17 s por obra); cenas 1, 2, 5 e 9 pobres de arte; RESOLVIDO pelo dono em 09/12: as 2 obras com nudez ficam fora e fotos P&B não entram (mapa: 45 obras; docs/11).
2. Checagem automática de repetição no plano (evita regressão do veto).
3. Glossário de pronúncia e mapa obra→cena→versículo.

## 6b. Lacunas achadas na leitura integral da V2.0 (auditoria 09/12, sem maquiagem)
| Seção V2.0 | Exigência | Estado real | Ação |
|---|---|---|---|
| 71, 81 | trilha/ambiência contínua, sem reiniciar nos limites de bloco | MÓDULO PRONTO (voz/audio_global.py, 17 testes, CI verde); scripts audio_proto_bN antigos ainda reiniciam por bloco | corrigir ANTES de renderizar o EP2: timeline sonora global (loop contínuo com crossfade) |
| 109 | registrar e declarar uso de IA (voz sintética Chatterbox, imagens animadas 2.5D) | NÃO VERIFICADO para o longo; dono ainda não decidiu rótulo | no upload marcar conteúdo alterado/sintético; registrar no ledger |
| 14, 22, 61 | tradução bíblica aprovada, registrada com edição e licença | NÃO VERIFICADO: não achei registro explícito da tradução do EP2 | confirmar com o dono/roteiro antes de citar versículo na tela |
| 70 | referência -16 a -14 LUFS, true peak -1 dBTP | mix medido ~-17,7 LUFS (narração) | medir no final e decidir com o dono; spec diz adaptar |
| 104 | preservar SRT/VTT | legenda é queimada no vídeo; sem SRT | gerar SRT do alinhamento por palavra no fim |
| 66 | validar a saída efetiva do TTS | glossário existe, pronúncia NÃO VERIFICADA | dono ouve os 9 nomes |
| 44 | evitar sépia permanente | gravuras sépia dominam | alternar com pinturas e fotos COLORIDAS e cartões (foto P&B vetada, docs/11); avaliar na folha |
| 91, 100 | aprovações vinculadas a versão/hash; invalidar aprovação obsoleta | manual | registrar hash do vídeo aprovado em docs/01 |
| 116 | teste de sessão independente | NÃO EXECUTADO | a próxima sessão nova roda vnc_inicio.py e retoma só pelos docs |

## 7. Atualizar sempre
Este arquivo muda quando houver decisão nova do dono para o longo. Estado de produção do EP2 fica em docs/01.

## 8. Uso (render repo)
`python voz/qa_longo.py [--grupos hnc/grupos_chapa.json] [--ledger ledger.json] [--mapa mapa.json] hnc/shots_<ep>_*.json` antes de qualquer render de bloco do longo. Grupos: id->grupo para impressões da mesma chapa. EP1 legado (blocos já renderizados) não é re-checado como bloqueio.
