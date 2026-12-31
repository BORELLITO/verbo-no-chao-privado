# 14 — Integração master (23/12/2026)

## Camadas (fonte: `main`)
| Camada | Onde | Situação |
|---|---|---|
| 1 Instruções e regras | CLAUDE.md, docs/00, 01, 05, este arquivo; hook de sessão | implementado |
| 2 Skills | docs/skills/ (cópia; a ativa fica na conta do Claude) | implementado |
| 3 Produção | `vnc-arte` + motor do quadro (`motores/`) | em uso (FORA 17, DORES 20) |
| 4 Travas | testes em cada push, inclusive desenho real dos 3 motores no Chrome; motor do quadro obrigatório; repetição e montagem engessada; pré-voz; capa; áudio; licença no Commons; obra repetida | licença: testada no CI em 23/12 (runs 51340682920 e 51340887642) |
| 5 Publicação | as 4 redes pelo Chrome do dono (docs/23) | LIBERADA em 25/12 16:05, pelo Chrome do dono; API da Meta fora de uso (chave inválida desde 25/12; não é mais necessária) |
| 6 Prova final | sessão nova reproduz um episódio só lendo o `main` | pendente |

## Regras que precisam estar em qualquer assistente
- Só este projeto. Repositório PÚBLICO. Publicar, agendar, gastar, merge ou apagar só com liberação específica.
- Voz: autorizada para DORES e FORA, uma geração por episódio, após pré-voz OK; HISTÓRIAS DA BÍBLIA: número a número, com ok do dono (lista em `contracts/vnc_voice_v1.json`; fora dela a pré-voz bloqueia); vídeo longo: perguntar.
- Falar com o dono por QUADRO + número + título. Vídeo conferido (quadro a quadro 1 por segundo, áudio por máquina) antes de dizer "pronto".
- 4 redes iguais, mesma capa e rótulo de IA. Aprovação do vídeo não libera publicação.
- Arte dos Shorts: cada obra em um único episódio, dos três quadros; licença PD/CC0.

## Limites conhecidos
- A trava de licença confere só obras do Commons; Cleveland e Wellcome seguem pela licença anotada no plano.
- Revisor independente de direitos/decoro (regra de 22/12) não rodou em DORES 20 e FORA 17; o revisor cobriu texto e teologia.

## Pendentes de decisão do dono
1. (resolvido em 25/12 15:39) HISTÓRIAS DA BÍBLIA vai nas 4 redes.
2. (feito em 23/12) Instruções do projeto no claude.ai trocadas pelo docs/17.
3. FEITO em 23/12 ("continua integrando"): reforço do Instagram de 13/12 (docs/15 e 16) e Histórias V3 (`series/`). Testados por código; nenhuma publicação real foi feita com eles.

## Grade 25/12 a 14/01 (dono, 25/12/2026 15:39 e 16:05: 1 vídeo por dia, 4 redes, quadros alternados, começa hoje)
Fonte única: `data/grade_atual.json`. Ver a situação na hora: `python tools/vnc_producao.py grade`. Substitui a de 3 por dia (24/12), nunca usada. Postagem LIBERADA em 25/12 16:05.

| Dia | Hora | Quadro | Vídeo |
|---|---|---|---|
| 25/12 sex | 17:00 | Fora do Contexto | 15 VIDA EM ABUNDÂNCIA |
| 26/12 sab | 18:24 | Dores da Vida | 18 DEUS CUIDA DE VOCÊ |
| 27/12 dom | 22:20 | Histórias da Bíblia | 4 PEDRO NEGOU JESUS |
| 28/12 seg | 11:53 | Fora do Contexto | 16 EIS QUE ESTOU À PORTA |
| 29/12 ter | 19:05 | Dores da Vida | 19 DEUS É O NOSSO REFÚGIO |
| 30/12 qua | 21:49 | Histórias da Bíblia | 5 DAVI E GOLIAS |
| 31/12 qui | 12:30 | Fora do Contexto | 17 RAIZ DE TODO MAL? |
| 01/01 sex | 18:15 | Dores da Vida | 20 O SENHOR É O MEU PASTOR |
| 02/01 sab | 22:14 | Histórias da Bíblia | 6 A ARCA DE NOÉ |
| 03/01 dom | 11:48 | Fora do Contexto | 18 “FAZ A TUA PARTE QUE EU TE AJUDO” ESTÁ NA BÍBLIA? |
| 04/01 seg | 18:53 | Dores da Vida | 21 SE DEUS É POR NÓS |
| 05/01 ter | 22:40 | Histórias da Bíblia | 7 MOISÉS E O MAR |
| 06/01 qua | 12:55 | Fora do Contexto | 19 “OLHO POR OLHO” É LICENÇA PARA VINGANÇA? |
| 07/01 qui | 19:44 | Dores da Vida | 22 NÃO SE PREOCUPE COM O AMANHÃ |
| 08/01 sex | 20:59 | Histórias da Bíblia | 8 DANIEL NA COVA DOS LEÕES |
| 09/01 sab | 12:10 | Fora do Contexto | 20 “A FÉ MOVE MONTANHAS”: E SE NÃO MOVER? |
| 10/01 dom | 18:56 | Dores da Vida | 23 DARÁ ORDEM AOS SEUS ANJOS |
| 11/01 seg | 21:22 | Histórias da Bíblia | 9 JONAS E O GRANDE PEIXE |
| 12/01 ter | 12:24 | Fora do Contexto | 21 “EU E A MINHA CASA”: PROMESSA OU ESCOLHA? |
| 13/01 qua | 19:38 | Dores da Vida | 24 O SENHOR É A MINHA LUZ |
| 14/01 qui | 22:31 | Histórias da Bíblia | 10 O FILHO PRÓDIGO |

## Grade estendida 15/01 a 18/02 (dono, 31/12/2026 12:42: "Atualiza a grade, inclui todos do estoque, na sequência")
Continua a de cima, sem mudar nada até 14/01. 35 vídeos, 1 por dia, horário sorteado na janela de cada quadro (semente 1501), nunca o mesmo quadro em dias seguidos, sem pular número. FORA tem mais vídeos (14) que DORES (11) e HISTÓRIAS (10), por isso aparece mais vezes, espalhado. **Postagem liberada só até 14/01** (`liberada_ate`): depois disso a trava segura até nova liberação do dono.

| Dia | Hora | Quadro | Vídeo |
|---|---|---|---|
| 15/01 sex | 13:01 | Fora do Contexto | 22 “O AMOR TUDO SUPORTA”: ATÉ A INJUSTIÇA? |
| 16/01 sab | 18:38 | Dores da Vida | 25 CONFIA NO SENHOR |
| 17/01 dom | 21:44 | Histórias da Bíblia | 11 A RAINHA ESTER |
| 18/01 seg | 12:01 | Fora do Contexto | 23 O CAMELO E A AGULHA: ERA UMA PORTA? |
| 19/01 ter | 18:17 | Dores da Vida | 26 BEM-AVENTURADOS OS QUE CHORAM |
| 20/01 qua | 22:08 | Histórias da Bíblia | 12 O BOM SAMARITANO |
| 21/01 qui | 13:14 | Fora do Contexto | 24 O QUE O HOMEM SEMEAR: É PRAGA PARA OS OUTROS? |
| 22/01 sex | 18:46 | Dores da Vida | 27 DEUS AMOU O MUNDO |
| 23/01 sab | 12:20 | Fora do Contexto | 25 A CARNE É FRACA: É DESCULPA? |
| 24/01 dom | 21:23 | Histórias da Bíblia | 13 JESUS ACALMA A TEMPESTADE |
| 25/01 seg | 19:50 | Dores da Vida | 28 NADA NOS SEPARARÁ DO AMOR DE DEUS |
| 26/01 ter | 11:40 | Fora do Contexto | 26 DEUS ESCREVE CERTO POR LINHAS TORTAS? |
| 27/01 qua | 21:37 | Histórias da Bíblia | 14 A RESSURREIÇÃO DE LÁZARO |
| 28/01 qui | 12:26 | Fora do Contexto | 27 DEUS DEU, DEUS TIROU: CALA O LUTO? |
| 29/01 sex | 19:12 | Dores da Vida | 29 A MINHA GRAÇA TE BASTA |
| 30/01 sab | 21:20 | Histórias da Bíblia | 15 MOISÉS NO CESTO |
| 31/01 dom | 12:14 | Fora do Contexto | 28 NÃO TOQUEIS NOS UNGIDOS: QUEM SÃO ELES? |
| 01/02 seg | 18:34 | Dores da Vida | 30 ELE ENXUGARÁ TODA LÁGRIMA |
| 02/02 ter | 11:44 | Fora do Contexto | 29 QUEM NÃO VEM PELO AMOR VEM PELA DOR? |
| 03/02 qua | 22:34 | Histórias da Bíblia | 16 SALOMÃO E AS DUAS MÃES |
| 04/02 qui | 19:11 | Dores da Vida | 31 QUANDO PASSARES PELAS ÁGUAS |
| 05/02 sex | 12:26 | Fora do Contexto | 30 NEM SÓ DE PÃO VIVE O HOMEM: E DE QUE MAIS? |
| 06/02 sab | 21:18 | Histórias da Bíblia | 17 NOEMI E RUTE |
| 07/02 dom | 11:52 | Fora do Contexto | 31 “ATIRE A PRIMEIRA PEDRA”: E DEPOIS? |
| 08/02 seg | 18:38 | Dores da Vida | 32 TENDE BOM ÂNIMO |
| 09/02 ter | 12:53 | Fora do Contexto | 32 “A QUEM MUITO FOI DADO”: É SÓ PARA RICO? |
| 10/02 qua | 22:04 | Histórias da Bíblia | 18 SAULO NO CAMINHO DE DAMASCO |
| 11/02 qui | 18:17 | Dores da Vida | 33 EM PAZ ME DEITO |
| 12/02 sex | 12:22 | Fora do Contexto | 33 “MALDITO O HOMEM QUE CONFIA NO HOMEM”: E OS AMIGOS? |
| 13/02 sab | 21:44 | Histórias da Bíblia | 19 CINCO PÃES E DOIS PEIXES |
| 14/02 dom | 19:37 | Dores da Vida | 34 NÃO ME ESQUECEREI DE TI |
| 15/02 seg | 13:01 | Fora do Contexto | 34 “DEUS AJUDA QUEM CEDO MADRUGA”: E QUEM ESTÁ CANSADO? |
| 16/02 ter | 21:15 | Histórias da Bíblia | 20 EMAÚS: O ESTRANHO NO CAMINHO |
| 17/02 qua | 18:31 | Dores da Vida | 35 FIEL E JUSTO PARA PERDOAR |
| 18/02 qui | 12:24 | Fora do Contexto | 35 “OS ÚLTIMOS SERÃO OS PRIMEIROS”: É REVANCHE? |

Janelas: FORA 11:40–13:20, DORES 18:10–19:50, Histórias 20:50–22:40. Sorteio: `python tools/vnc_grade_random.py 2026-12-28 --semente 2812 --um-por-dia`.
**Como se posta (dono, 24/12 18:46 e 18:51):** nada fica agendado dentro das redes; na hora, o agente posta nas 4 e confere: `docs/23_POSTAGEM_AUTOMATICA.md`. O dono não posta nada.

## Instruções para qualquer assistente
Ver `docs/17_INSTRUCOES_DO_PROJETO.md` (cópia das instruções do claude.ai, com os horários atualizados).
