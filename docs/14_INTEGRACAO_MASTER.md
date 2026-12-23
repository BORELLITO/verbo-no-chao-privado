# 14 — Integração master (23/12/2026)

## Camadas (fonte: `main`)
| Camada | Onde | Situação |
|---|---|---|
| 1 Instruções e regras | CLAUDE.md, docs/00, 01, 05, este arquivo; hook de sessão | implementado |
| 2 Skills | docs/skills/ (cópia; a ativa fica na conta do Claude) | implementado |
| 3 Produção | run/*.json + workflows | em uso (DORES 20, FORA 17) |
| 4 Travas | testes em cada push; pré-voz; capa; áudio; licença no Commons; obra repetida | licença: testada no CI em 23/12 (runs 51340682920 e 51340887642) |
| 5 Publicação | agentes IG/FB, navegador no YouTube/TikTok | SUSPENSA (ordem de 23/12 06:37); IG_TOKEN inválido |
| 6 Prova final | sessão nova reproduz um episódio só lendo o `main` | pendente |

## Regras que precisam estar em qualquer assistente
- Só este projeto. Repositório PÚBLICO. Publicar, agendar, gastar, merge ou apagar só com liberação específica.
- Voz: autorizada para DORES e FORA (e ORANDO, hoje fora da grade), uma geração por episódio, após pré-voz OK; vídeo longo: perguntar.
- Falar com o dono por QUADRO + número + título. Vídeo conferido (quadro a quadro 1 por segundo, áudio por máquina) antes de dizer "pronto".
- 4 redes iguais, mesma capa e rótulo de IA. Aprovação do vídeo não libera publicação.
- Arte dos Shorts: 1 obra por vídeo e sem repetir a dos episódios recentes; licença PD/CC0.

## Limites conhecidos
- A trava de licença confere só obras do Commons; Cleveland e Wellcome seguem pela licença anotada no plano.
- A chapa de Chardin aparece em DORES 20 e FORA 17 (aprovados antes da trava).
- Revisor independente de direitos/decoro (regra de 22/12) não rodou em DORES 20 e FORA 17; o revisor cobriu texto e teologia.

## Pendentes de decisão do dono
1. Grade: docs/05 (14/12) diz só Histórias da Bíblia a cada 48 h; as ordens de 22–23/12 retomaram DORES/FORA só para pedidos específicos.
2. Instruções do projeto no claude.ai ainda citam 12h/19h; o contrato do repo agora usa FORA 13:00 e DORES 18:30.
3. FEITO em 23/12 ("continua integrando"): reforço do Instagram de 13/12 (docs/15 e 16) e Histórias V3 (`series/`). Testados por código; nenhuma publicação real foi feita com eles.

## Grade 24–30/12 APROVADA pelo dono em 23/12 10:27 (BRT, mesmo horário nas 4 redes)
Aprovar a grade NÃO libera agendar nem publicar. Nestes 7 dias vale a tabela (no lugar dos horários fixos do contrato).

| Dia | Fora do Contexto | Dores da Vida | Histórias da Bíblia |
|---|---|---|---|
| 24/12 | 11:55 | 18:50 | 21:54 |
| 25/12 | 12:45 | 19:32 | 22:40 |
| 26/12 | 11:53 | 18:38 | 22:06 |
| 27/12 | 12:59 | 19:21 | 21:43 |
| 28/12 | 13:20 | 19:43 | 22:29 |
| 29/12 | 12:42 | 19:25 | 21:46 |
| 30/12 | 12:10 | 18:10 | 22:08 |
Janelas: FORA 11:40–13:20, DORES 18:10–19:50, Histórias 20:50–22:40. Sorteio: `python tools/vnc_grade_random.py 2026-12-24`.
Base: `data/tiktok_leitura_20261223.csv` (parcial, só TikTok, amostra pequena) e estudos gerais. Reavaliar com 2 semanas de dados.

## Instruções para qualquer assistente
Ver `docs/17_INSTRUCOES_DO_PROJETO.md` (cópia das instruções do claude.ai, com os horários atualizados).
