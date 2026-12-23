# RECEITA VIGENTE — DORES/FORA em MOTORES INDEPENDENTES (23/12/2026; modelo: FORA 17)
| # | Passo | Como | Trava |
|---|---|---|---|
| 1 | Escolher tema (docs/13), cadastrar número e título oficial, versículo-âncora ARA (2 fontes), `episodes/<EP>.json` com 12 cenas | `python -m agents.vnc_naming doc --write` | numeração |
| 2 | Teologia + revisão de roteiro + revisor independente (texto, direitos, decoro) com título final | agents.vnc_theology_gate, agents.vnc_script_review, agents.vnc_prevoice | selo por hash |
| 3 | Música livre: `music_page` no config; `run/curate.json` {"episode":..,"mode":"music","nonce":..} | push | sem reuso |
| 4 | `python -m agents.vnc_prevoice <EP>` até OK | local | pré-voz |
| 5 | Voz: 1 geração (Johnes Bittar). No config: `audio_link_file`="run/audio_link_<EP>.txt" e `audio_sha256`="PREENCHER". Depois do link, `run/ingest_voice.json` {"episode":..} | conector ElevenLabs + push; o link é temporário e o repo é público | sha |
| 6 | Plano do MOTOR do quadro em `contracts/arte_<EP>.json` (campos `motor`, `quadro`, `variacao`, `obras`, `cenas`): ler `motores/README.md` + INSTRUCOES e MEMORIA do motor | `python -m motores.travas plano contracts/arte_<EP>.json` = PLANO_OK | licença no Commons (só links do Commons; museus: conferir à mão) |
| 7 | Prévia (~4 min): `run/arte.json` {"episode":..,"only":"previa","nonce":..}; `python tools/vnc_extrair_log.py <run_id>`: placas_0 = pinturas com grade, placas_1 = 36 quadros | push | obra repetida, licença |
| 8 | Montagem: `run/arte.json` {"episode":..,"nonce":..}; extrair o log | push | QA de áudio. ATENÇÃO: a capa não derruba o run; procurar `VNC_COVER_GATE OK` |
| 9 | Ver todos os quadros: `ffmpeg -i video.mp4 -vf "fps=1,scale=180:320,tile=8x4" quadros_%d.jpg` | local | cortes, pés, logo no rosto |
| 10 | Entregar vídeo, capa e quadros no chat | | |
| 11 | Drive ESTOQUE: `gh api -X POST repos/BORELLITO/verbo-no-chao-privado/actions/workflows/vnc-drive.yml/dispatches -f ref=main -f "inputs[run_id]=<run arte>" -f "inputs[arte_run_id]=<run arte>" -f "inputs[episodio]=<EP>"` (um por vez: a fila descarta pendentes). Artefato dura 3 dias | conferir na pasta: vídeo, srt, capa e LEGENDAS | pasta completa |
| 12 | Hospedar e depois agendar/mover: `docs/18_OPERACAO_POS_PRODUCAO.md` (artefato expira em 3 dias) | | |
| 13 | docs/01; `vnc_neutralizar --check`; `vnc_inicio --fim` | | FIM_OK |

---
# HISTÓRICO — receita de paisagem filmada (não usar para os Shorts atuais)

# RECEITA DE UM EPISODIO (DORES/FORA) — ordem unica, tempos medidos em 07/12/2026

Objetivo: sair do roteiro ao Drive sem refazer etapas. Cada rodada de CI custa tempo; so rode quando a anterior fecha.

| # | Passo | Comando / gatilho | Tempo CI | Trava que pega erro ANTES |
|---|---|---|---|---|
| 1 | Cadastrar (numeracao, ARA em versiculos_ancora, E<N>.json com 12 cenas, title_lines CURTAS, cover, music_page) | editar + `python -m agents.vnc_naming doc --write` | local | vnc_script_review, teologia (selar), capa_check |
| 2 | Revisor independente (protocolo v2) com o titulo JA final | `python -m agents.vnc_prevoice prompt <EP>` / `review-write` | agente | hash por cena + title_lines |
| 3 | Curadoria: `run/curate.json` mode select (1 passada; veto so apos ver a folha) | push | 9-15 min | REFORMULA/REFORMULA2 (nao bloquear cena) |
| 4 | Musica: escolher em `contracts/vnc_music_candidates.json` (`python tools/vnc_inicio.py` lista as livres) -> `music_page` -> `mode music` (so se o banco acabar: `music_list` e atualizar o json) | push x1 | ~1 min | music_check (sem reuso) |
| 5 | Pre-voz LOCAL: `python -m agents.vnc_prevoice <EP>` ate OK | local | segundos | roteiro, legendas, musica, clipes, capa |
| 6 | Voz: `run/voice.json` mode generate (1 geracao) | push | ~2 min | pre-voz roda dentro do workflow |
| 7 | Runflow: stages `gates,build,cover` JUNTOS | push | ~8 min | gates, QA audio |
| 8 | Video, folha e capa: `python tools/vnc_extrair_log.py <run_id>` (gera video.mp4, folha.jpg, capa.jpg, legenda.srt e imprime o QA); VER a folha e enviar ao dono | local | 1 min | olhar a folha |
| 9 | Fechar: docs/01 (3-6 linhas), memoria/instrucoes se houve regra nova, `python tools/vnc_neutralizar.py --check`, checar a fila e preservar gatilhos autorizados, `python tools/vnc_inicio.py --fim` sem forçar resultado | local | 1 min | FIM_OK |

Meta: ~25-30 min de CI no total (curadoria 1x, voz 1x, runflow 1x). Em 07/12 o DORES 12 levou ~95 min: curadoria 4 rodadas (~50 min: 2 cenas bloqueadas, 1 bug Wikimedia, 1 veto visual), voz falhou 1x por Pillow (7), runflow 2x (16, capa larga). Os tres ultimos viraram travas; REFORMULA2 e o fix Wikimedia atacam as rodadas de curadoria. NAO VERIFICADO ate o proximo episodio: confirmar se a curadoria fecha em 1-2 rodadas.
Falhas conhecidas e onde ficaram travadas: Pillow na voz (teste), capa larga (capa_check), cover sem build (regra), banco de clipes curto (modo `bank` mede livres por tag; reformulacao usa so tags medidas; fonte nova so com prova oficial: docs/02).

Piso medido (nao encurta sem mexer no motor): curadoria ~8 min (listagens 96 s + avaliacao por cena), build ~7,4 min (cenas 46 s, concat 31 s, master 107 s, ending ~3 min, mais ~45 s imprimindo o video no log). Preset final `medium` crf21: trocar por `fast` economizaria ~1 min, mas muda qualidade: so com decisao do dono.

### Banco manual de paisagem conferida (14/12)
- Use `data/vnc_banco_clipes_conferidos.json` antes de repetir buscas que retornam clipes restritos. Filtre por assunto, duração e clima; confira o recorte novamente e consulte o registro atual de uso. Os clipes marcados em curadoria não ficam livres para outro episódio.
- Para uma cena que precise de Wikimedia com a busca ampla desligada, use o procedimento existente de item exato: `pin: {"Sxx":"wikimedia:commons-ID"}` e `commons_exato: {"Sxx":"commons-ID"}` em `run/curate.json`, com somente um item Commons exato por rodada. O seletor ainda exige fonte, direitos, métricas, visão e não reutilização por cena. Não há aprovação automática nem ordem de produção no catálogo.

## Medir e travar (upgrades de 07/12)
- Custo real de uma producao: `python tools/vnc_inicio.py --tempo <AAAA-MM-DDTHH:MM em UTC do inicio>` (baseline DORES 12: ~86 min, 4 selecoes de curadoria). Meta: <= 2 selecoes e ~30 min.
- Drive: o upload agora FALHA (`VNC_DRIVE_ALERTA_INCOMPLETO`, exit 6) se a pasta do episodio nao tiver video, srt, capa e legendas de postagem.
- Fora de escopo ate decisao do dono: preset final `fast` (muda qualidade); curadoria incremental por cena (mexe no coracao do motor, risco de regressao).

## ORANDO COM O VERBO: receita rápida (07/12, medida: ORANDO 3 em ~31 min)
1. Roteiro + voz (1 geração, autônoma) -> run/oracaoN.json no repo historia-no-chao-render com `voz_url` e `mixkit_auto: {"tags": [...], "n": 30}` (NÃO usar `queries`/Commons: rendeu 0 clipes aproveitáveis).
2. O passo de candidatos escolhe ids livres do banco medido (sem reuso: registro do privado + oracao/usados_orando.json), confere a licença em cada página (descarta "Restricted") e amostra quadros. Teste 07/12: 30 escolhidos, 29 com licença ok.
3. Ver as folhas, escolher ~10 (noite -> amanhecer, sem pessoas/cidade/objetos), montar run/oracaoN_previa.json (música Mixkit ainda não usada: contracts/vnc_music_candidates.json), conferir folha + áudio (LUFS/pico/alinhamento), capa, pacote em publicacao/orando.json.
4. Workflows com nome único (nomes duplicados dão startup_failure). Atualizar oracao/usados_orando.json com os ids escolhidos.

## Licoes da curadoria do DORES 13 (E22): 8 selects, ~2 h (07/12/2026)
- Causas: (1) prefer identico nas 12 cenas (o motor avaliava os mesmos 30 clipes em todas) -> agora prefer = tags da propria cena (vnc_plan.scene_prefer); (2) tag da cena dentro do proprio avoid (neve, praia) zerava a oferta -> scene_avoid remove a colisao e soma GLOBAL_AVOID (satelite rotulado, panela/fogueira, traineira); (3) frases livres em queries -> so tags medidas do banco; (4) clima dark e escasso (1 candidato para 4 cenas) -> usar mid; (5) Wikimedia traz satelite: sem_wikimedia=true nos DORES/FORA.
- Antes do select: `python tools/vnc_preflight.py <EP>` (0 min de CI). Depois do select: conferir TITULOS dos clipes (veto em run/curate.json) e `python tools/vnc_preflight.py <EP> --capa` (capa topo mais escuro, base mais clara: portao tristeza->luz).
- Whisper com o roteiro como dica (asr_prompt, padrao ligado) resolve palavras raras (inexprimiveis) sem mexer nos portoes.
- Select PARCIAL (novo): `run/curate.json` {"episode":"E22","mode":"select","nonce":"..","scenes":["S01","S03"],"veto":["mixkit:ID",...]} refaz so essas cenas (mais as de clipe vetado) e mantem as demais: ~3,5 min no CI (select completo ~10 min). Veto pela folha SEMPRE com `scenes`.
- Pre-filtro gratis no motor: clipes ja medidos no cache e reprovados pelas regras nao ocupam as vagas do top-N (cena 1 foi de 1 para 8 candidatos).
- Whisper: sem dica; se o alinhamento estrito falhar, retry com vocabulario raro (>=10 letras), registrado em report.asr_hint.
- Ordem: preflight (`tools/vnc_preflight.py`) -> select -> conferir folha/titulos -> select parcial com veto -> pre-voz -> voz -> runflow.
- Medicao DORES 13 (E22): 8 selects completos (~9-13 min cada) + 1 parcial (3,5 min); baseline do DORES 12 era 4 selects.

## Pre-portao local da capa (regra 2026-12-07, apos DORES 13 / FORA 10)
- ANTES de qualquer runflow: `python tools/vnc_precapa.py <EP>` (0 min). Reprova capa fora da selecao, clipe ja usado em capa, nitidez de cache < 20, DORES com topo nao mais escuro que a base (delta >= 25). `--fix` escolhe o melhor par da selecao e grava em episodes/<EP>.json (FORA: so topo, o mais nitido).
- `vnc_preflight.py <EP> --capa` agora delega para ele. Exit 5 = nao dispare o runflow; troque uma cena (select parcial).
- Motivo: no DORES 13 e FORA 10 cinco rodadas de runflow (~35 min) falharam por erro de capa que o cache ja mostrava.

## Regras do dono de 07/12 (DORES 14)
- Versículo SEMPRE hiper conhecido (ex.: Salmos 121, 23, 91, 46; João 3:16; Josué 1:9; Provérbios 3:5-6); conferir o ARA em 2 fontes abertas.
- 2 cenas de espaço por episódio, "bem de leve": tags medidas milky-way, stars, night-sky-stars, space, earth.
- Capa: se o preflight/precapa não achar par, usar `pin` nas cenas certas (escolher no cache: topo escuro, base clara, m.sharp>=20, título coerente com as queries da cena). Vetar pela folha ANTES de pinar: título com city/paris/bear/photographer/person = veto.
