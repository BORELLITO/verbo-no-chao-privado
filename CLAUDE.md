# PRIORIDADE 1 — PRODUÇÃO SEM DESVIO (ordem do dono, 23/12/2026; vale sobre texto mais antigo)
0. ENTRADA ÚNICA: `python tools/vnc_producao.py status` (tudo), `status <EP>` (próximo passo), `iniciar` ("produza o próximo vídeo"), `retomar`, `refazer`, `cancelar`. Seguir até o passo ser do dono ou da máquina, sem perguntar "continuo?". Linha automática (um passo dispara o outro): `docs/20_LINHA_INTEIRA.md`. O plano do motor vem ANTES da voz.
1. Uma entrega de produção por vez, até o fim: roteiro → revisão → voz → arte → conferência → Drive ESTOQUE → docs/01. Receita única: `docs/09_RECEITA_UM_EPISODIO.md` (seção ARTE).
2. Não iniciar auditoria, ferramenta, motor ou reorganização nova sem pedido do dono ou bloqueio real da produção. Ideia boa vira 1 linha em docs/01, não desvio.
3. **NÃO DESVIAR DO ESTILO (dono, 25/12/2026 11:21):** antes de qualquer plano, abrir `docs/22_IDENTIDADE_DOS_QUADROS.md` e a prancha do quadro; antes de entregar, pôr os quadros do vídeo ao lado da prancha. Mudar motor só com teste aberto num episódio e o ok do dono (`python -m motores.identidade`). Padrão visual (aprovado pelo dono em 23/12): um MOTOR INDEPENDENTE por quadro em `motores/` — FORA = `fora_mesa`, DORES = `dores_luz`, HISTÓRIAS DA BÍBLIA = `historias_pintura`. Antes do plano, ler `motores/README.md` e INSTRUCOES.md + MEMORIA.md do motor do quadro. LOGO (dono, 28/12 19:40): selo novo 189 px no alto, vira o medalhão dourado no fim; nunca o roxo antigo (docs/05, MARCA). O visual antigo (pintura em tela cheia) e a paisagem filmada estão bloqueados no fluxo. TELA CHEIA (dono, 31/12 05:28): a pintura ocupa o vídeo todo nas seis montagens dos três quadros, plano com `tela_cheia: 1` (docs/05). TOPO LIMPO (dono, 29/12 21:06): nada de faixa ou mancha escura atrás da logo, nos três quadros. TIRA NÃO É SEGUNDA LEGENDA (dono, 29/12 19:16) (docs/05). MONTAGEM SORTEADA (dono, 26/12): são seis por quadro, nos três, no mesmo estilo, `python tools/vnc_montagem.py escolher <EP>`, nunca igual às 3 últimas. Nada engessado: cada episódio tem montagem própria (abertura, câmera, transições, virada); a trava `python -m motores.travas plano` mede e reprova repetição. ABERTURA (dono, 25/12): movimento e título no quadro 0, novidade antes de 1 s, troca de imagem perto de 2 s. SOM (dono, 27/12 17:26; modelo FORA 31): estilo musical próprio de cada quadro e trilha COMPOSTA para as cenas de cada vídeo, nunca repetida, com efeitos reais variados; ler `som/INSTRUCOES.md` e escrever o porquê de cada cena; `python tools/vnc_som.py criar|assinar|validar <EP>`, antes da voz.
4. Postagem LIBERADA pelo dono em 25/12/2026 16:05: 1 vídeo por dia da grade, nas 4 redes, pelo Chrome dele (PC BORELLI), como em docs/23. Fora da grade, só com liberação nova.
5. Grade vigente: `python tools/vnc_producao.py grade` (fonte: `data/grade_atual.json`; docs/14). Nada se agenda dentro das redes: o agente posta na hora, nas 4. ORANDO ENCERRADO pelo dono em 29/12 (docs/05). Postagem: `tools/vnc_postar.py` e docs/23 (travas de ordem, horário e repetição).
6. Depois de produzir (Drive, hospedagem, POSTADOS); postar: docs/23: `docs/18_OPERACAO_POS_PRODUCAO.md`.
7. NUNCA EXCLUIR, SÓ AGREGAR (dono, 29/12/2026 09:58). Qual regra vale, com trava e fonte: `docs/24_MAPA_DE_REGRAS.md`.

# PASSO 0 (sempre, antes de tudo): ler memória e instruções do projeto (ficam fora do repo) e rodar `python tools/vnc_inicio.py`. No fim de toda produção: atualizar docs/01 + memória/instruções (se houver regra nova), `python tools/vnc_neutralizar.py`, push e `python tools/vnc_inicio.py --fim` (deve dar FIM_OK). Nunca deixar estado, instruções ou memória desatualizados.

# VERBO NO CHÃO — ponteiro para o Claude

## PROTOCOLO OBRIGATÓRIO DE INÍCIO (autorizado pelo dono em 07/12/2026; vale para toda sessão, sempre)
ANTES de qualquer ação, nesta ordem, sem pular:
1. Ler a MEMÓRIA do projeto (preferências e área verbo-no-chao) e as INSTRUÇÕES do projeto.
2. Ler `docs/00_LEIA_PRIMEIRO.md`, `docs/01_ESTADO_ATUAL.md` e `docs/05_REGRAS_DO_DONO.md` (um hook de início de sessão já os imprime).
3. `git pull` e revalidar o estado real (`main`, runs recentes) antes de agir.
4. Só então executar. Se a memória, as instruções e o repositório divergirem, parar e expor o conflito.
Ao terminar qualquer produção ou decisão: atualizar `docs/01_ESTADO_ATUAL.md` no `main` e, se houver regra nova do dono, a memória.
Para produzir: `docs/09_RECEITA_UM_EPISODIO.md`. Para vídeo LONGO (HISTÓRIA NO CHÃO): `docs/11_REGRAS_UNIVERSAIS_VIDEOS_LONGOS.md` + `docs/10_VIDEOS_LONGOS_V2.md` (a spec V2.0 integral está em BORELLITO/historia-no-chao-render/docs). O resto (`docs/02`–`04`, `06`, `07`, índice) só sob demanda.

Resumo inegociável: só este projeto; repositório PÚBLICO (nunca segredo/dado pessoal); produção por push em `run/*.json`; publicar/agendar/gastar/merge/apagar só com liberação específica do dono; voz só com `python -m agents.vnc_prevoice <EP>` OK; frames (folha de contato) e áudio (máquina) conferidos antes de dizer "pronto"; mídia não vista = NÃO VERIFICADO; mostrar ao dono QUADRO + número + título; fechar com um único próximo passo prioritário.

## Gatilhos neutros (regra permanente, dono 07/12/2026)
Ao concluir QUALQUER producao de video (e antes da resposta final), rodar `python tools/vnc_neutralizar.py` e dar push; confirmar com `--check` (exit 0). Nenhum gatilho run/*.json fica armado depois da conclusao.
