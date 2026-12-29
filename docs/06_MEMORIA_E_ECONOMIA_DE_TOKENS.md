# MEMÓRIA E ECONOMIA DE TOKENS

## Onde cada coisa vive (fonte única por tipo)
| Tipo | Local | Observação |
|---|---|---|
| Código, gates, contratos, episódios, estado vigente, fluxo, travas | este repositório (`main`) | versionado, auditável, público: sem segredo |
| Estado e regras para o Claude no chat | `docs/00`, `01`, `05`, `09`, `17` a `23` + ponteiro `CLAUDE.md` | ler 00 e 01 primeiro |
| Memória pessoal do projeto no claude.ai (preferências e histórico de decisões do dono) | memória do Projeto, pasta `/projects/<id>/` | compacta, em português; NÃO vai para o git (contém detalhes pessoais) |
| Docs longos do projeto Claude (cerca de 130 arquivos) | projeto "VERBO NO CHÃO" | busca por RAG; ver `INDICE_DOCS_PROJETO.md` |
| Segredos | cofre do GitHub | nunca em arquivo |
| Mídia final | Drive (ESTOQUE/POSTADOS) e Cloudinary | nunca no git |
| Caixa "Project instructions" do claude.ai | cópia fiel em `docs/17` | mudou regra: atualizar o 17 e trocar a caixa com o ok do dono |

## Achados de consumo de tokens (07/12)
1. O estado vigente estava 12 dias defasado (25/11): cada sessão relia vários docs para reconstruir o presente. Corrigido com `01_ESTADO_ATUAL.md`.
2. Memória do projeto crescia como diário (16 KB + 15 KB), lida em toda tarefa. Compactada em regras estáveis; o histórico detalhado ficou em snapshot no projeto.
3. 60+ docs de QA/roteiro do vídeo longo (QA_ATIVOS_HNC partes 2–25, roteiros V1–V4g) poluem a busca do projeto. São histórico; não ler.
4. Vários passos caros foram refeitos por falta de checklist (voz regenerada 4×; build abortado por tipografia). Checklist agora em `09`.
5. `list_triggers` devolve prompts inteiros de outros projetos: não listar; o relatório diário e as tarefas de imóveis não são deste projeto.

## Regras de economia
- Ler `00` → `01`; só abrir o resto sob demanda. Nunca reler o histórico.
- Esperar com `gh run watch`; ler só o job necessário; preferir texto a screenshot; imagens só a folha de contato.
- Não regenerar voz, não refazer Runflow à toa: testar offline (`script_review`, `make_cues`) antes de disparar.
- Delegar a subagente só o que exige independência (revisor) ou volume; resultado volta resumido.
- Atualizar `01_ESTADO_ATUAL.md` ao fim de cada produção (3–6 linhas), em vez de criar doc novo por episódio.
- Docs novos só se forem regra ou estado; evidência de episódio fica no commit/log.

## Rotina de manutenção
Fim de cada vídeo: atualizar `01`, `EPISODIOS.md` (gerado), memória (regra nova do dono, se houver). Mensal: reler `07` e fechar achados.

## Ferramentas que poupam tokens (07/12)
- `tools/vnc_inicio.py`: painel de 1 comando no inicio (estado, gatilhos, pendencias, trilhas livres por quadro) e `--fim` no fechamento; substitui reler varios docs.
- `tools/vnc_extrair_log.py <run_id>`: video, capa e SRT do artefato (3 dias); folha e QA do log; evita escrever scripts ad hoc a cada episodio.
- `docs/09_RECEITA_UM_EPISODIO.md`: ordem unica com tempos; nao reconstruir o fluxo.
- `python tools/vnc_inicio.py --tempo <UTC>`: mede minutos e rodadas de CI de uma producao (meta ~30 min, <= 2 selecoes).
- Leitura de entrada: CLAUDE.md + 00 + 01 + 09 (~20 KB); `02`-`08` so sob demanda.
