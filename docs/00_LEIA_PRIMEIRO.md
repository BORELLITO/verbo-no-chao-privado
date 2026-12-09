# VERBO NO CHÃO — LEIA PRIMEIRO (entrada única, ~2 min)

Atualizado: 07/12/2026. Repositório BORELLITO/verbo-no-chao-privado, branch `main`. **O repositório é PÚBLICO** (decisão do dono em 25/11, para o GitHub Actions voltar): nunca commitar segredo, token, dado pessoal ou mídia com direitos pendentes. O nome "privado" é só histórico.

## PROTOCOLO DE INÍCIO (obrigatório, autorizado pelo dono em 07/12)
Antes de agir: (1) ler memória e instruções do projeto; (2) ler este arquivo, `01_ESTADO_ATUAL.md` e `05_REGRAS_DO_DONO.md`; (3) `git pull` e revalidar o estado real; (4) só então executar. Divergência entre memória, instruções e repo = parar e expor. Ao fim: atualizar `01` no `main`. Nunca se perder: o `main` é a fonte única.

## Ordem de leitura (economiza tokens: pare quando tiver o que precisa)
1. Este arquivo.
2. `docs/01_ESTADO_ATUAL.md` — o que está pronto, pendente e NÃO VERIFICADO agora.
3. Só se for produzir: `docs/09_RECEITA_UM_EPISODIO.md` (ordem única, tempos) e `docs/02_FLUXO_DE_PRODUCAO.md` (checklists, travas, lições).
3b. Só se for vídeo LONGO (HISTÓRIA NO CHÃO): `docs/11_REGRAS_UNIVERSAIS_VIDEOS_LONGOS.md` (regras que valem para todo episódio) e `docs/10_VIDEOS_LONGOS_V2.md` (V2.0 + conflitos). Spec integral no repo historia-no-chao-render.
4. Só se for mexer em código/segurança: `docs/03_AGENTES_E_PAPEIS.md`, `docs/04_TRAVAS_E_SEGURANCA.md`.
5. `docs/05_REGRAS_DO_DONO.md` — regras permanentes (comunicação, estilo, publicação).
6. `docs/06_MEMORIA_E_ECONOMIA_DE_TOKENS.md` — onde cada coisa vive e como gastar pouco.
7. `docs/07_AUDITORIA_20261207.md` — achados da auditoria, conflitos entre documentos.
8. `docs/INDICE_DOCS_PROJETO.md` — o que vale e o que é histórico nos 110 docs do projeto Claude e nos `docs/*.md` antigos.
Não precisa ler os `docs/*.md` antigos (PHASE_*, PILOT_*, E01_* em `docs/arquivo/`): são histórico.

## O projeto em 8 linhas
- Canal cristão de Shorts, 4 redes (YouTube Shorts, Instagram, TikTok, Facebook), mesma capa e rótulo de IA nas 4; se não ficar igual, não posta.
- Quadros: DORES DA VIDA (19:00 BRT, karaokê lilás) e FORA DO CONTEXTO (12:00 BRT, karaokê laranja); ORANDO COM O VERBO (a cada 2 dias, 23:00); HISTÓRIA NO CHÃO (vídeo longo, 1 por semana, só YouTube).
- 12 cenas de paisagem filmada REAL (Mixkit e Wikimedia/PD), 62–72 s, voz Johnes Bittar (ElevenLabs eleven_v4), tom cristão sóbrio, zero promessa milagrosa.
- Ao dono: sempre QUADRO + número + título (nunca E01…E19). O mapa de ids está em `EPISODIOS.md`.
- Produção por push de `run/*.json` em `main` (gatilhos), nunca por comando manual no meio.
- Publicar/agendar/gastar/merge/apagar só com liberação específica do dono (`liberado_pelo_dono=true`). Teste, rascunho e prévia não são aprovação.
- Distinguir implementado / testado / aprovado / publicado. Mídia não vista ou ouvida = NÃO VERIFICADO.
- Toda resposta ao dono termina com o bloco de 4 linhas (Onde estamos / Por que este passo / O que melhora / Como confirmo) e UM próximo passo prioritário.

## Nunca
Tocar em outros projetos do dono (imóveis, CAPTAPRONTO, Because Of This, Corte Fino, VACINA 01); resolver CAPTCHA; digitar senha; regenerar voz sem o checklist de `02`; afrouxar o portão de tipografia; forjar registro de revisão; mover/apagar a voz para burlar o bloqueio.
