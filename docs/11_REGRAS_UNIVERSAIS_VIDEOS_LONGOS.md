# 11 — HISTÓRIA NO CHÃO: regras UNIVERSAIS dos vídeos longos (valem para o vídeo inteiro e para TODO episódio)

Criado em 09/12/2026 por pedido do dono: toda regra decidida aqui vale para o vídeo todo e para os próximos longos, não só para o bloco em edição. Este arquivo é a lista viva; `docs/10` registra conflitos com a V2.0; o texto integral da spec está no repo de render.

## 1. O modelo universal (V2.0)
- Texto integral (120 seções, enviado pelo dono em 09/12/2026): `docs/MASTER_PRODUCTION_SYSTEM_V2_0.md` no repo **BORELLITO/historia-no-chao-render** (main) e resumo no projeto Claude (`claude/MASTER_V2_RESUMO_OPERACIONAL_20261209.txt`). É o modelo de TODO vídeo longo: a cada episódio ele é ADAPTADO (tema, versículos, época, acervos, trilha), nunca reescrito nem inflado.
- Hierarquia: segurança/lei > restrições e autorizações explícitas do dono > fidelidade bíblica > decisões já aprovadas > V2.0 > regras antigas. Conflitos: `docs/10` seção 2.
- Escopos: A engenharia (autônoma) · B produção do episódio em curso (autônoma, sem gasto) · C distribuição (publicar, agendar, gastar, merge: só com liberação específica do dono).

## 2. Regras universais (todas valem para o vídeo inteiro, todos os blocos, todos os episódios)
1. IMAGEM ÚNICA: cada chapa/obra aparece uma vez; recorte, enquadramento ou impressão diferente da mesma chapa = mesma imagem; vinhetas de uma prancha só com ok do dono. (Dono, 09/12 17:00.)
2. VER antes de decidir: folha de contato + Read; metadado de API não aprova obra; rosto/mão em tamanho cheio antes de renderizar.
3. Rosto visível em plano com figuras (terço superior/médio); sem nudez (obra com nudez = FLAG até decisão do dono). Sem fotos P&B (decisão do dono, 09/12, EP2; vale para os próximos até o dono dizer o contrário): fotos só coloridas; gravura e pintura seguem permitidas. Gravuras renascentistas trazem nudez heroica (torsos nus, figuras nuas ao fundo): inspecionar SEMPRE em tamanho cheio antes de aprovar; recorte obrigatório fica registrado no mapa de obras e vale no render.
4. Direitos por obra: licença confirmada na página do acervo; licença incerta ("PD?") fica FORA; CC BY exige crédito na descrição (ex.: Wellcome CC BY 4.0).
5. Fidelidade bíblica: toda cena mapeada a versículos; só entra arte que ilustra o texto narrado; revisor independente antes da voz/render.
6. Voz do longo: gratuita (Chatterbox); narração aprovada não se regenera por erro visual; ElevenLabs só com ok do dono.
7. Legenda v4, cartão final 14 s, transições de cinema, sincronia por palavra, 2.5D com profundidade (`docs/…REGRAS_HNC_MOTOR_V1` no projeto).
8. Zero gasto, zero publicação/agendamento/merge sem liberação específica; aprovação final do vídeo é do dono, assistindo; mídia não vista/ouvida = NÃO VERIFICADO.
9. ÁUDIO GLOBAL (V2.0 §71/81): música e ambiência numa timeline única; nunca reiniciar nos limites de bloco; conferir junções. (IMPLEMENTADO 09/12: `voz/audio_global.py` no repo de render faz mix único a -16 LUFS e fatia por bloco; falta usá-lo no render do EP2 e ouvir as junções.)
10. IA declarada (V2.0 §109): voz sintética e imagens animadas 2.5D registradas e declaradas no upload; reconstituição nunca apresentada como gravação real.
11. Tradução bíblica registrada por episódio (edição, licença); citação literal ≠ paráfrase.
12. Aprovação vinculada à versão: aprovar = hash do arquivo + data em docs/01; mudou o arquivo, a aprovação caduca.
13. Contagens sempre auditáveis: contar só obras UTILIZAVEL no `ep02_obras.json` (obras FLAG ficam de fora até decisão).

## 3. Gates automáticos (implementados e testados; rodam no GitHub sem custo)
- `voz/qa_longo.py` (imagem única nos shots, ledger, mapa→versículo) · `voz/qa_mapa_obras.py` (mapa de obras: ids, status, licença, crédito, chapa repetida, cena sem obra) · 14 testes em `hnc/tests` · workflow `hnc-qa-longo.yml` (push em main nos arquivos do EP2 ou dos gates; falha = não renderizar).
- Ainda MANUAIS (não fingir automação): QA de rosto em tamanho cheio, escuta de pronúncia, revisão teológica independente, teste de sessão independente (V2.0 §116).

## 4. Como adaptar a V2.0 para um episódio novo (procedimento)
1. Ler docs/00, 01 e este arquivo; `git pull` nos dois repos. 2. Copiar `hnc/ep02_obras.json` como `hnc/epNN_obras.json` vazio e ajustar o workflow `hnc-qa-longo.yml` (durações e arquivos do episódio). 3. Roteiro por blocos → dossiê teológico → revisor independente → narração gratuita aprovada pelo dono → acervos → mapa obra→cena→versículo → `qa_mapa_obras` + `qa_longo` verdes → render por bloco → QA de quadros/áudio → entrega ao dono → só então liberação. 4. Ao terminar: docs/01, memória, instruções, `--fim`.

## 5. Atualizar sempre
Nova decisão do dono sobre vídeo longo → entra aqui (seção 2) no mesmo dia, e na memória do projeto. Não manter regra só na conversa.
