# VERBO NO CHÃO — LEIA PRIMEIRO (entrada única, ~2 min)

Atualizado: 28/12/2026. Repositório BORELLITO/verbo-no-chao-privado, branch `main`. **O repositório é PÚBLICO** (decisão do dono em 25/11, para o GitHub Actions voltar): nunca commitar segredo, token, dado pessoal ou mídia com direitos pendentes. O nome "privado" é só histórico.

## PROTOCOLO DE INÍCIO (obrigatório, autorizado pelo dono em 07/12)
Antes de agir: (1) ler memória e instruções do projeto; (2) ler este arquivo, `01_ESTADO_ATUAL.md` e `05_REGRAS_DO_DONO.md`; (3) `git pull` e revalidar o estado real; (4) só então executar. Divergência entre memória, instruções e repo = parar e expor. Ao fim: atualizar `01` no `main`. Nunca se perder: o `main` é a fonte única.

**Entrada única da produção:** `python tools/vnc_producao.py status` (guia curto em `AGENTS.md`).

## Ordem de leitura (economiza tokens: pare quando tiver o que precisa)
1. Este arquivo.
2. `docs/01_ESTADO_ATUAL.md` — o que está pronto, pendente e NÃO VERIFICADO agora.
3. Só se for produzir: **`docs/22_IDENTIDADE_DOS_QUADROS.md` (os 3 estilos aprovados, com prancha; não desviar)**, `docs/09_RECEITA_UM_EPISODIO.md` (ordem única). `docs/02_FLUXO_DE_PRODUCAO.md` é histórico.
3b. Só se for vídeo LONGO (HISTÓRIA NO CHÃO): `docs/11_REGRAS_UNIVERSAIS_VIDEOS_LONGOS.md` (regras que valem para todo episódio) e `docs/10_VIDEOS_LONGOS_V2.md` (V2.0 + conflitos). Spec integral no repo historia-no-chao-render.
4. Só se for mexer em código/segurança: `docs/03_AGENTES_E_PAPEIS.md`, `docs/04_TRAVAS_E_SEGURANCA.md`.
5. `docs/05_REGRAS_DO_DONO.md` — regras permanentes (comunicação, estilo, publicação).
5b. **`docs/24_MAPA_DE_REGRAS.md`** — todas as regras organizadas por assunto, com situação (vigente ou substituída), trava e fonte. Em dúvida entre dois textos, abrir este.
6. `docs/06_MEMORIA_E_ECONOMIA_DE_TOKENS.md` — onde cada coisa vive e como gastar pouco.
7. `docs/07_AUDITORIA_20261207.md` — achados da auditoria, conflitos entre documentos.
8. `docs/21_ARQUITETURA_V3.md` — arquitetura, agentes, memórias, testes e pendências.
9. `docs/INDICE_DOCS_PROJETO.md` — o que vale e o que é histórico nos 110 docs do projeto Claude e nos `docs/*.md` antigos.
Não precisa ler os `docs/*.md` antigos (PHASE_*, PILOT_*, E01_* em `docs/arquivo/`): são histórico.

## O projeto em 8 linhas
- Canal cristão de Shorts, 4 redes (YouTube Shorts, Instagram, TikTok, Facebook), mesma capa e rótulo de IA nas 4; se não ficar igual, não posta.
- Grade vigente: `python tools/vnc_producao.py grade` e docs/14 (horários sorteados, 3 quadros). ORANDO encerrado (29/12). HISTÓRIA NO CHÃO é o longo, separado. Postagem da grade liberada pelo dono em 25/12 16:05 (docs/23); fora dela, só com liberação nova. Grade e liberação vão até 18/02 (dono, 31/12 13:17; `liberada_ate`). Montar, auditar, remarcar e desenhar o calendário: `tools/vnc_grade.py`.
- Planejamento: `tools/vnc_publisher.py --inicio AAAA-MM-DD --saida <pasta fora do repo>` (integrado em 23/12; nunca sobrescreve o pacote vivo). `publicacao/calendario_v1.csv` não é fila. Cruzar o estado de cada rede com a grade.
- **Visual: um motor por quadro em `motores/`** (FORA `fora_mesa`, DORES `dores_luz`, HISTÓRIAS `historias_pintura`). Ler `motores/README.md` + INSTRUCOES + MEMORIA do motor antes do plano. O workflow recusa plano sem motor, repetido ou engessado.
- Ao dono: sempre QUADRO + número + título (nunca o id interno, E01 em diante). O mapa de ids está em `EPISODIOS.md`.
- Produção por push de `run/*.json` em `main` (gatilhos), nunca por comando manual no meio.
- Publicar/agendar/gastar/merge/apagar só com liberação específica do dono (`liberado_pelo_dono=true`). Teste, rascunho e prévia não são aprovação.
- Distinguir implementado / testado / aprovado / publicado. Mídia não vista ou ouvida = NÃO VERIFICADO.
- Toda resposta ao dono termina com o bloco de 4 linhas (Onde estamos / Por que este passo / O que melhora / Como confirmo) e UM próximo passo prioritário.

Travas, camadas e pendências: `docs/14_INTEGRACAO_MASTER.md`.

Depois da produção (Drive, hospedagem, redes, POSTADOS): `docs/18_OPERACAO_POS_PRODUCAO.md`.

## Nunca
Tocar em outros projetos do dono (imóveis, CAPTAPRONTO, Because Of This, Corte Fino, VACINA 01); resolver CAPTCHA; digitar senha; regenerar voz; afrouxar o portão de tipografia; forjar registro de revisão; mover/apagar a voz para burlar o bloqueio.
