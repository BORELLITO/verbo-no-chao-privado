# ESTADO ATUAL — 07/12/2026 (substitui o ESTADO_E_CONTINUIDADE de 25/11, arquivado)

Distinção usada: IMPLEMENTADO / TESTADO / APROVADO / PUBLICADO. "NÃO VERIFICADO" = não conferi de fato.

## Episódios dos Shorts (fonte: `EPISODIOS.md` e `contracts/vnc_numeracao_v1.json`)
- DORES DA VIDA 1–11 e FORA DO CONTEXTO 1–8 existem. Próximos: DORES 12 (12:00) e FORA 9 (19:00).
- Postados/agendados nas 4 redes até o lote de 6 (DORES 8–10, FORA 6–8) conforme combinado em 30/11–01/12: o estado real por rede NÃO foi reverificado nesta auditoria.
- DORES DA VIDA 11 – ATÉ QUANDO, SENHOR? (id interno E19, Salmos 13:1-6): PRONTO NO ESTOQUE do Drive, aguardando o dono assistir. Não agendado, não publicado.
  - Texto v3: 143 palavras, sha 51b1ebf74bd01f80; revisão independente APROVADA; dossiê teológico lacrado.
  - Voz Johnes Bittar 58,04 s, persistida em `assets/voice/E19.mp3` (4ª geração; as anteriores em `assets/voice_descartadas/`).
  - Última montagem: Runflow 47809792523 (CTA sem "hoje") + Drive 47811229229, ambos sucesso. 67,5 s, 1080x1920, áudio por máquina APROVADO (−17,5 LUFS, TP −0,9 dB, sem silêncio longo).
  - Quadros vistos pela folha de contato (12 cenas + final): legenda legível, cartão final correto. Áudio NÃO ouvido (só máquina). Texto literal do Salmo 13 em ARA completa: NÃO VERIFICADO (revisor conferiu de memória).
- ORANDO COM O VERBO 1 e 2: agendados em 02/12 (a cada 2 dias, 21:00). Resultado de publicação por rede (IG run 47399457340; YouTube, TikTok, Facebook): NÃO VERIFICADO nesta auditoria.
- HISTÓRIA NO CHÃO EP1 (Sodoma): vídeo final aprovado pelo dono em 02/12, não publicado nesta base (ver docs do projeto Claude).
- Drive ESTOQUE ainda guarda pastas já postadas (DORES 8–10, FORA 6–8): mover para POSTADOS exige liberação do dono.

## Gatilhos `run/*.json` (só disparam se alterados por push; deixar neutros)
- `voice.json` = check (E19), neutro. `instagram.json` e `facebook.json` = probe. `drive.json` = listar.
- `runflow.json` e `curate.json` ainda apontam E19 (curate = music_list): NÃO reescrever sem querer rodar de novo; mexer em runflow reenvia ao Drive.
- `orando.json` ainda armado (mode ig, O2, publicar_em 2026-12-05T00:00:00Z): voltar a `{"mode":"check","id":"O1"}` após confirmar a publicação do ORANDO 2.
- `media.json` = upload_capa do lote 6 (antigo, inofensivo).

## Pendências em ordem
1. Dono assistir e aprovar DORES 11 (única decisão dele agora).
2. Confirmar ORANDO 2 nas redes e neutralizar `orando.json`.
3. Revalidar o estado real das 4 redes (títulos em MAIÚSCULAS com emoji; rótulo de IA) — só leitura.
4. Mover pastas já postadas do ESTOQUE para POSTADOS (com liberação).
5. Estoque novo (FORA 9, DORES 12…) só quando o dono pedir; um vídeo por vez.
