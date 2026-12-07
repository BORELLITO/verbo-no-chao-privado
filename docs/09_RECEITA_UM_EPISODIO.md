# RECEITA DE UM EPISODIO (DORES/FORA) — ordem unica, tempos medidos em 07/12/2026

Objetivo: sair do roteiro ao Drive sem refazer etapas. Cada rodada de CI custa tempo; so rode quando a anterior fecha.

| # | Passo | Comando / gatilho | Tempo CI | Trava que pega erro ANTES |
|---|---|---|---|---|
| 1 | Cadastrar (numeracao, ARA em versiculos_ancora, E<N>.json com 12 cenas, title_lines CURTAS, cover, music_page) | editar + `python -m agents.vnc_naming doc --write` | local | vnc_script_review, teologia (selar), capa_check |
| 2 | Revisor independente (protocolo v2) com o titulo JA final | `python -m agents.vnc_prevoice prompt <EP>` / `review-write` | agente | hash por cena + title_lines |
| 3 | Curadoria: `run/curate.json` mode select (1 passada; veto so apos ver a folha) | push | 9-15 min | REFORMULA/REFORMULA2 (nao bloquear cena) |
| 4 | Musica: `mode music_list` (dry_run) -> `music_page` -> `mode music` | push x2 | ~2 min | music_check (sem reuso) |
| 5 | Pre-voz LOCAL: `python -m agents.vnc_prevoice <EP>` ate OK | local | segundos | roteiro, legendas, musica, clipes, capa |
| 6 | Voz: `run/voice.json` mode generate (1 geracao) | push | ~2 min | pre-voz roda dentro do workflow |
| 7 | Runflow: stages `gates,build,cover` JUNTOS | push | ~8 min | gates, QA audio |
| 8 | Folha de contato + audio QA (ler do log: VNC_MASTER_SHEETB64/B64, VNC_COVERB64) e enviar ao dono | gh api jobs/<id>/logs | 1 min | olhar a folha |
| 9 | Fechar: docs/01 (3-6 linhas), `python tools/vnc_neutralizar.py` + `--check`, push | local | 1 min | check exit 0 |

Meta: ~25-30 min de CI no total (curadoria 1x, voz 1x, runflow 1x). Em 07/12 o DORES 12 levou ~95 min: curadoria 4 rodadas (~50 min: 2 cenas bloqueadas, 1 bug Wikimedia, 1 veto visual), voz falhou 1x por Pillow (7), runflow 2x (16, capa larga). Os tres ultimos viraram travas; REFORMULA2 e o fix Wikimedia atacam as rodadas de curadoria. NAO VERIFICADO ate o proximo episodio: confirmar se a curadoria fecha em 1-2 rodadas.
Falhas conhecidas e onde ficaram travadas: Pillow na voz (teste), capa larga (capa_check), cover sem build (regra), banco de clipes curto (REFORMULA2; ampliar consultas por cena e registrar nova fonte livre se necessario).
