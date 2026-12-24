# 14 — Integração master (23/12/2026)

## Camadas (fonte: `main`)
| Camada | Onde | Situação |
|---|---|---|
| 1 Instruções e regras | CLAUDE.md, docs/00, 01, 05, este arquivo; hook de sessão | implementado |
| 2 Skills | docs/skills/ (cópia; a ativa fica na conta do Claude) | implementado |
| 3 Produção | `vnc-arte` + motor do quadro (`motores/`) | em uso (FORA 17, DORES 20) |
| 4 Travas | testes em cada push, inclusive desenho real dos 3 motores no Chrome; motor do quadro obrigatório; repetição e montagem engessada; pré-voz; capa; áudio; licença no Commons; obra repetida | licença: testada no CI em 23/12 (runs 51340682920 e 51340887642) |
| 5 Publicação | agentes IG/FB, navegador no YouTube/TikTok | SUSPENSA (ordem de 23/12 06:37); IG_TOKEN renovado e testado |
| 6 Prova final | sessão nova reproduz um episódio só lendo o `main` | pendente |

## Regras que precisam estar em qualquer assistente
- Só este projeto. Repositório PÚBLICO. Publicar, agendar, gastar, merge ou apagar só com liberação específica.
- Voz: autorizada para DORES e FORA (e ORANDO, hoje fora da grade), uma geração por episódio, após pré-voz OK; vídeo longo: perguntar.
- Falar com o dono por QUADRO + número + título. Vídeo conferido (quadro a quadro 1 por segundo, áudio por máquina) antes de dizer "pronto".
- 4 redes iguais, mesma capa e rótulo de IA. Aprovação do vídeo não libera publicação.
- Arte dos Shorts: 1 obra por vídeo e sem repetir a dos episódios recentes; licença PD/CC0.

## Limites conhecidos
- A trava de licença confere só obras do Commons; Cleveland e Wellcome seguem pela licença anotada no plano.
- Revisor independente de direitos/decoro (regra de 22/12) não rodou em DORES 20 e FORA 17; o revisor cobriu texto e teologia.

## Pendentes de decisão do dono
1. HISTÓRIAS DA BÍBLIA: 4 redes ou só YouTube.
2. (feito em 23/12) Instruções do projeto no claude.ai trocadas pelo docs/17.
3. FEITO em 23/12 ("continua integrando"): reforço do Instagram de 13/12 (docs/15 e 16) e Histórias V3 (`series/`). Testados por código; nenhuma publicação real foi feita com eles.

## Grade 28/12 a 03/01 (pedido do dono em 24/12/2026 18:52; mesmo horário nas 4 redes)
Fonte única: `data/grade_atual.json`. Ver a situação na hora: `python tools/vnc_producao.py grade`. Substitui a de 24–30/12, que venceu sem postagem. Estar na grade NÃO libera postar.

| Dia | Fora do Contexto | Dores da Vida | Histórias da Bíblia |
|---|---|---|---|
| 28/12 seg | 13:02 · 15 VIDA EM ABUNDÂNCIA | 18:24 · 18 DEUS CUIDA DE VOCÊ | 22:20 · 4 PEDRO NEGOU JESUS |
| 29/12 ter | 11:53 · 16 EIS QUE ESTOU À PORTA | 19:05 · 19 DEUS É O NOSSO REFÚGIO | 21:49 · 5 DAVI E GOLIAS (a produzir) |
| 30/12 qua | 12:30 · 17 RAIZ DE TODO MAL? | 18:15 · 20 O SENHOR É O MEU PASTOR | 22:14 · 6 A ARCA DE NOÉ (a produzir) |
| 31/12 qui | 11:48 · 18 “FAZ A TUA PARTE QUE EU TE AJUDO” ESTÁ NA BÍBLIA? (a produzir) | 18:53 · 21 SE DEUS É POR NÓS (a produzir) | 22:40 · 7 MOISÉS E O MAR (a produzir) |
| 01/01 sex | 12:55 · 19 OLHO POR OLHO (a produzir) | 19:44 · 22 NÃO SE PREOCUPE COM O AMANHÃ (a produzir) | 20:59 · 8 DANIEL NA COVA DOS LEÕES (a produzir) |
| 02/01 sab | 12:10 · 20 A FÉ MOVE MONTANHAS (a produzir) | 18:56 · 23 DARÁ ORDEM AOS SEUS ANJOS (a produzir) | 21:22 · 9 JONAS (a produzir) |
| 03/01 dom | 12:24 · 21 EU E A MINHA CASA (a produzir) | 19:38 · 24 O SENHOR É A MINHA LUZ (a produzir) | 22:31 · 10 O FILHO PRÓDIGO (a produzir) |
Títulos "a produzir" são previstos: mudam se a revisão pedir. Janelas: FORA 11:40–13:20, DORES 18:10–19:50, Histórias 20:50–22:40. Sorteio: `python tools/vnc_grade_random.py 2026-12-28 --semente 2812`.
**Como se posta (dono, 24/12 18:46 e 18:51):** nada fica agendado dentro das redes; na hora, o agente posta nas 4 e confere. O dono não posta nada.

## Instruções para qualquer assistente
Ver `docs/17_INSTRUCOES_DO_PROJETO.md` (cópia das instruções do claude.ai, com os horários atualizados).
