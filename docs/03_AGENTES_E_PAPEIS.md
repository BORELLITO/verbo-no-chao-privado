> 23/12/2026: a montagem dos Shorts é feita pelos motores de `motores/` via `vnc-arte` (docs/09).

# AGENTES, SUBAGENTES, WORKFLOWS E PAPÉIS

## Papéis (quem faz o quê)
| Papel | Quem | Entrega |
|---|---|---|
| Dono | Victor | pede o vídeo; assiste e aprova; libera publicar/gastar/apagar; logins |
| Diretor/roteirista/operador | Claude (chat) | roteiro, dossiê, dispara os `run/*.json`, QA de frames, postagem nas 4 redes |
| Revisor independente | subagente (Agent) sem acesso ao processo de produção | aprova ou reprova o texto com o sha final; rigoroso: contexto bíblico, ancoragem, hedge, repetição, promessa milagrosa, "hoje"/urgência; rodadas registradas em `_revisao_independente.json` |
| Pesquisador teológico | Claude + `vnc_theology_gate` | dossiê com fontes (Bible.com ARA/NVI, BibleServer, comentários) e selo |
| QA visual | Claude (folha de contato) | verificado por amostra |
| QA de áudio | `vnc_audio_qa.py` + `vnc_align.py` | por máquina; escuta humana = dono |
| Auditor de direitos | `motores/travas.py`, `vnc_arte.py` + conferência à mão em museu fora do Commons | imagem: só domínio público/CC0, cada obra em um único episódio; efeitos de som: Mixkit (nunca no repositório) e instrumentos CC0 |
Skills do dono: `conselho-vnc` ("DECIDE:" / "DECIDE+:"), `hnc-produzir-episodio`, `hnc-qa-bloco`. Regras do canal ficam no PROJETO, não em skills globais.

## Agentes de código (`agents/`)
- **Texto/teologia:** `vnc_script_review.py` (portão de roteiro), `vnc_theology_gate.py` (selo teológico e estético), `vnc_endings.py` (finais de cinema C/D/E), `vnc_naming.py` (numeração/nomes).
- **Clipes (fluxo antigo, fora de uso):** `vnc_curate.py` (orquestra), `vnc_plan.py`, `vnc_sources.py`, `vnc_select.py`, `vnc_vision.py`, `vnc_memory.py` (ledger anti-repetição, flock, tudo-ou-nada), `vnc_probe_sources.py`, `vnc_overlay_probe.py`.
- **Voz/legenda:** `vnc_voice.py` (único que chama ElevenLabs), `vnc_ingest_voice.py`, `vnc_align.py` (Whisper small × base), `e01_v2_caption_pipeline.py` (cues de legenda).
- **Montagem:** `vnc_master_build.py` (aborta no style lock exit 8 e no portão de tipografia), `vnc_style.py`, `vnc_cover.py`, `vnc_cover_quadro.py`, `vnc_cover_gate.py`, `vnc_final_preview*.py`, `vnc_audio_qa.py`.
- **Agente-mestre:** `vnc_pipeline_gate.py` (PRE: roteiro, voz, postagem; POST: montagem, estilo, vídeo, legenda, música), `vnc_gates.py`.
- **Entrega/publicação:** `vnc_drive.py`, `vnc_drive_organizar.py`, `vnc_media.py` (Cloudinary), `vnc_instagram.py`, `vnc_facebook.py`, `vnc_orando.py`.
- **Laboratório:** `vnc_qa_lab.py` (só leitura). Em `orchestrator/`, `engine/`, `qa/`, `rights/`, `editorial/`, `tools/`: base do motor e testes herdados; mantidos porque testes dependem.
- `agents/e01_*` e `contracts/e01_*`: legado do E01, não usar como estado.

## Workflows (`.github/workflows/`, todos sem cron; `contents: read`, salvo voz, linha, arte e curadoria, que gravam no main; timeout, concurrency, checkout por SHA)
`vnc-runflow` (gates→build→cover), `vnc-voice`, `vnc-ingest-voice`, `vnc-curate`, `vnc-drive` (auto após Runflow), `vnc-drive-organizar`, `vnc-media`, `vnc-instagram` (único com IG_TOKEN), `vnc-facebook`, `vnc-orando`, `vnc-overlays`, `vnc-qa-lab`, `vnc-tests`. Cada um é disparado por mudança no seu `run/<nome>.json`.

`vnc-instagram` e `vnc-facebook`: fora de uso desde 25/12 (chave inválida); a postagem é pelo Chrome do dono, docs/23. `vnc-orando` e `vnc_orando.py`: quadro encerrado em 29/12, não acionar.

**Som:** `tools/vnc_som.py`, `som/` (trilha composta por vídeo). **Linha:** `tools/vnc_producao.py`, `tools/vnc_linha.py`, `vnc-linha.yml`.

## Segredos (cofre do GitHub; nunca em arquivo)
GDRIVE_*, CLOUDINARY_*, IG_TOKEN, ELEVENLABS_API_KEY. Token do Facebook (Explorer) expira; Drive OAuth em "Testando" pode expirar em ~7 dias.
