# VERBO NO CHÃO — LEIA PRIMEIRO (entrada única, ~2 min)

Atualizado: 13/12/2026. Repositório BORELLITO/verbo-no-chao-privado, branch `main`. **O repositório é PÚBLICO** (decisão do dono em 25/11, para o GitHub Actions voltar): nunca commitar segredo, token, dado pessoal ou mídia com direitos pendentes. O nome "privado" é só histórico.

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
- Grade vigente de Shorts: FORA DO CONTEXTO às 13h, DORES DA VIDA às 18h30 e HISTÓRIAS DA BÍBLIA às 22h (Brasília). ORANDO COM O VERBO fica fora da grade diária; agendamentos anteriores só mudam com autorização específica. HISTÓRIA NO CHÃO é o formato longo, separado. A grade não autoriza postagem nem confirma agendamento.
- Enquanto a correção de planejamento não estiver integrada, **não executar o exportador antigo** `tools/vnc_publisher.py` na cópia operacional, nem usar `publicacao/calendario_v1.csv` como fila. As sugestões antigas não são agendamentos e regenerá-las pode sobrescrever o pacote de publicação. Para planejar, cruzar o estado de cada rede com a grade acima.
- DORES/FORA: paisagem filmada real, 62–72 s; narração natural e tom cristão sóbrio. HISTÓRIAS DA BÍBLIA usa gravuras/pinturas, 2.5D contínuo e fluxo editorial distinto (`docs/05_REGRAS_DO_DONO.md`).
- Ao dono: sempre QUADRO + número + título (nunca E01…E19). O mapa de ids está em `EPISODIOS.md`.
- Produção por push de `run/*.json` em `main` (gatilhos), nunca por comando manual no meio.
- Publicar/agendar/gastar/merge/apagar só com liberação específica do dono (`liberado_pelo_dono=true`). Teste, rascunho e prévia não são aprovação.
- Distinguir implementado / testado / aprovado / publicado. Mídia não vista ou ouvida = NÃO VERIFICADO.
- Toda resposta ao dono termina com o bloco de 4 linhas (Onde estamos / Por que este passo / O que melhora / Como confirmo) e UM próximo passo prioritário.

Nota 23/12: o pacote foi regenerado uma vez para trocar só os horários sugeridos; o teste do exportador agora restaura os arquivos.
Travas, camadas e pendências: `docs/14_INTEGRACAO_MASTER.md`.

## Nunca
Tocar em outros projetos do dono (imóveis, CAPTAPRONTO, Because Of This, Corte Fino, VACINA 01); resolver CAPTCHA; digitar senha; regenerar voz sem o checklist de `02`; afrouxar o portão de tipografia; forjar registro de revisão; mover/apagar a voz para burlar o bloqueio.
