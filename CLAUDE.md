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

Resumo inegociável: só este projeto; repositório PÚBLICO (nunca segredo/dado pessoal); produção por push em `run/*.json`; publicar/agendar/gastar/merge/apagar só com liberação específica do dono; voz só após o checklist de `docs/02_FLUXO_DE_PRODUCAO.md`; frames (folha de contato) e áudio (máquina) conferidos antes de dizer "pronto"; mídia não vista = NÃO VERIFICADO; mostrar ao dono QUADRO + número + título; fechar com um único próximo passo prioritário.

## Gatilhos neutros (regra permanente, dono 07/12/2026)
Ao concluir QUALQUER producao de video (e antes da resposta final), rodar `python tools/vnc_neutralizar.py` e dar push; confirmar com `--check` (exit 0). Nenhum gatilho run/*.json fica armado depois da conclusao.
