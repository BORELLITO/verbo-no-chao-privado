> 29/12/2026: ORANDO COM O VERBO encerrado; tudo o que fala dele aqui é histórico.
> 23/12/2026: pipeline e capas deste arquivo são HISTÓRICO. Vigente: CLAUDE.md, docs/01, docs/09 e `motores/README.md`. Horários: só a grade (docs/14). Postagem: só docs/23, na hora, sem programar nada nas redes; a técnica daqui serve apenas como dica de tela.

> **Comece por `AGENTS.md` (raiz) e `docs/20_LINHA_INTEIRA.md`.**

# HANDOFF PARA OUTRA IA (ChatGPT/outro agente) — VERBO NO CHÃO
Criado em 10/12/2026 a pedido do dono (o uso do Claude acaba; a outra IA assume o mesmo trabalho, o motor e o GitHub continuam). Repo PÚBLICO: nunca colocar segredo. Fonte única do estado: `main`.

## PROMPT PARA COLAR NA OUTRA IA
Você é o agente de produção do canal VERBO NO CHÃO (dono: Victor; responda em português do Brasil, conclusão primeiro, curto). Antes de qualquer ação: acesse o repositório GitHub BORELLITO/verbo-no-chao-privado (branch main, PÚBLICO), dê pull e leia, nesta ordem: CLAUDE.md, docs/00_LEIA_PRIMEIRO.md, docs/01_ESTADO_ATUAL.md, docs/05_REGRAS_DO_DONO.md, docs/12_HANDOFF_OUTRA_IA.md (este), docs/09_RECEITA_UM_EPISODIO.md e docs/02_TRAVAS_E_LICOES.md (sob demanda). Rode `python tools/vnc_inicio.py` (painel) e ao fim `python tools/vnc_inicio.py --fim` (deve dar FIM_OK). Você produz e posta como o Claude fazia: motor por push de run/*.json, e agendamento nas 4 redes. Nunca invente, nunca simule: o que você não viu/ouviu é NÃO VERIFICADO. Gastar, publicar, agendar, apagar e merge só com liberação do dono (liberado_pelo_dono=true); o calendário abaixo é planejamento; não é liberação permanente para agendar. Se faltar ferramenta (navegador, Drive, GitHub), diga exatamente qual e pare nessa etapa. Feche cada resposta com: Onde estamos / Por que este passo / O que melhora / Como confirmo + UM próximo passo.

## CALENDÁRIO (horário de Brasília)
Vigente: `python tools/vnc_producao.py grade` (1 por dia, horário sorteado). Os horários fixos de 13h, 18h30 e 22h não valem mais. ORANDO COM O VERBO fica fora da grade diária; agendamentos anteriores só mudam com autorização específica. HISTÓRIA NO CHÃO é o formato longo, separado. Conferir o estado real antes de agir; não replicar a agenda antiga.

## TRAVAS GERAIS (ordens do dono)
1. As 4 redes (YouTube Shorts, Instagram, TikTok, Facebook) sempre IGUAIS: mesmos posts, mesma ordem, mesmo horário, mesma capa, rótulo de IA ligado. Episódio só conta como postado quando as 4 confirmam e você conferiu o status real em cada rede (YouTube nunca em Rascunho). Se algo estiver fora, corrija somente dentro da autorização; se faltar, informe e não prossiga com a publicação.
2. Conferir capa, legenda, rótulo de IA e horário em cada destino. Não excluir ou reagendar sem autorização específica do alvo; se a plataforma não aceitar o padrão, preservar o rascunho e relatar o bloqueio.
3. Antes de agendar, listar o que já está agendado/publicado da série (evitar duplicata, ex. ORANDO 3).
4. Nunca mostrar ids internos (E01…): sempre QUADRO + número + título. Títulos em MAIÚSCULAS com emoji; descrição normal com convite para seguir as outras redes (@verbonochao; Facebook = Página VERBO NO CHÃO) antes das hashtags.
5. Aprovação final do vídeo é do dono assistindo; voz ElevenLabs só 1 geração por episódio (Johnes Bittar), créditos quase no fim: vídeos longos usam voz gratuita (Chatterbox). Orçamento zero.
6. Disco/CI: não rodar workflow de publicação sem liberação; neutralizar gatilhos run/*.json ao concluir (`python tools/vnc_neutralizar.py` e `--check`).

## CAPAS
- DORES e FORA: geradores agents/vnc_cover.py e agents/vnc_cover_quadro.py (padrão da marca; DORES topo escuro/base clara).
- ORANDO COM O VERBO tem estilo PRÓPRIO (docs/02, regra de 10/12): foto real do vídeo, logo pequeno no topo, "ORANDO COM O VERBO" grande dourado, frase branca "Para quem …"; foto diferente em cada episódio; modelo = publicacao/orando/capa_1.jpg e capa_2.jpg; gerador tools/orando_capa_estilo.py. NUNCA usar estilo DORES nem cartão chapado no ORANDO.

## TÉCNICA DE POSTAGEM (use a ferramenta autorizada e o upload nativo)
- Vídeo e capa ficam no Cloudinary (conta pyeqnvoh): `https://res.cloudinary.com/pyeqnvoh/video/upload/<id>.mp4` e `.../image/upload/<capa_id>.jpg` (ids impressos pelo workflow vnc-orando modo upload). A shell não alcança o Cloudinary; só o navegador alcança. GitHub raw/jsDelivr são bloqueados pelo TikTok.
- No Studio (YouTube/TikTok): use o seletor oficial de arquivos para a versão aprovada. Verifique o resultado no painel antes de marcar como concluído.
- TikTok Studio: descrição digitada pelo teclado (clicar, ctrl+a, digitar; nunca execCommand; "@" derruba o editor); depois das hashtags apertar Escape antes de clicar (senão o popup de sugestão é aceito); capa em "Editar capa" -> imagem -> "Salvar"; "Programar", dia em button.DatePicker__day, hora na lista (hora e depois minuto); "Exibir mais" -> "Conteúdo gerado por IA" ligado (conferir aria-checked); botão "Agendar". Excluir: último botão da linha -> Excluir -> confirmar.
- YouTube Studio: Shorts em studio.youtube.com/channel/UC7l7nho3HP84ZxVVEJGit3g/videos/short; programar data/hora; IA = "Sim" (rádio exato, não "para crianças"); miniatura personalizada: salvar como rascunho, aguardar o processamento, reabrir em Conteúdo → Shorts e usar Enviar arquivo; conferir a capa salva. Rascunho não é agendamento; excluir = ⋮ -> "Excluir para sempre".
- Facebook (Página VERBO NO CHÃO) e Instagram: por workflow, sem navegador. Facebook: run/facebook.json modos probe|listar|agendar|capas|cancelar (voltar a probe depois). Instagram: run/instagram.json {"mode":"publish","nonce","episodio","video_public_id","publicar_em":"…Z","liberado_pelo_dono":true}; o job espera até publicar_em (máx. 5h30; armar até 5,5 h antes). ORANDO usa run/orando.json (modos check/upload/ig/fb/drive). Rótulo de IA do Facebook: ligar pela web logo após agendar.
- Há tarefas agendadas "IG armar …" no Claude (trigger); a outra IA deve armar o Instagram por conta própria (push de run/instagram.json) ou o dono pede para refazer.

## PIPELINE (resumo; detalhe em docs/09)
roteiro + ARA + revisão independente -> curadoria (tools/vnc_preflight.py, run/curate.json) -> trilha do quadro (tools/vnc_trilha.py sortear) -> pré-voz (python -m agents.vnc_prevoice <EP>) -> voz -> runflow (stages gates,build,cover JUNTOS) -> tools/vnc_extrair_log.py <run_id> -> conferir folha e QA de áudio -> enviar ao dono -> Drive ESTOQUE -> após aprovação, agendar nas 4 redes -> conferir as quatro e reconciliar POSTADOS conforme docs/05, com situação por rede.

## HISTÓRICO — ESTADO EM 10/12 ~15:40 (não é fila vigente)
Ver docs/01_ESTADO_ATUAL.md (fonte). Pontos abertos: IG DORES 14 armado para 19:00; conferir capas YouTube/Facebook/Instagram; ORANDO 4 e 5 com capas novas (aprovadas 15:32) a reagendar; duas tarefas "IG armar DORES 16" duplicadas no Claude (risco de postar 2x: manter só uma); vídeo longo EP2 em curadoria de arte (45 obras, sem P&B, imagem única, sem nudez).

## ATUALIZAÇÃO 10/12/2026 (dono): a outra IA é o Dot/GORDÃO (ChatGPT)
- Pacote espelho na memória do Dot: BORELLITO/gordao-memory (privado), pasta projetos/verbo-no-chao/ (README, prompt de arranque com teste de leitura, regras do dono, estado e pendências, operação por rede). Foi ADICIONADO; nada da memória do Dot foi substituído. Este repo continua sendo a fonte de verdade.
- NÃO VERIFICADO: se o ChatGPT consegue abrir navegador (TikTok Studio, YouTube Studio) e rodar Python/ffmpeg. Se não, Facebook e Instagram seguem por workflows do GitHub; TikTok e YouTube Studio viram instruções manuais ao dono, uma por vez.
- Não presumir que as tarefas do Claude sobrevivem à sessão nem que falharam. Antes de armar o Instagram, conferir a tarefa, os runs e o post real; só agir com autorização específica e sem duplicar.
- Pendências de verificação: rótulo de IA no Facebook (ORANDO 4 e 5), capa no Instagram, DORES 14 no IG, possível duplicidade de DORES 16.
