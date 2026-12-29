> 27/12/2026: o que fala de AGENDAR nas redes, gatilho do Instagram e API é HISTÓRICO (desde 25/12 posta-se na hora, pelo Chrome do dono: docs/23). Continua valendo: as 4 redes iguais e na mesma ordem, uma rede falhou = completar a mesma antes da próxima, conferir título, CAPA e status real em cada rede, não repetir post com retorno ambíguo.


## TRAVA SINCRONIA DAS 4 REDES (09/12/2026, ordem do dono, vale sempre)
- YouTube, Instagram, TikTok e Facebook devem ter OS MESMOS posts, na MESMA ordem e nos MESMOS horarios. Nenhuma rede pode ter um episodio que outra nao tem, nem pular numeracao (DORES n, FORA n, HISTÓRIAS n).
- Um episodio so conta como POSTADO/AGENDADO quando as 4 redes confirmam. Se uma rede falhar, o episodio fica PENDENTE nas 4 ate corrigir; nao seguir para o proximo na rede que falhou.
- Verificacao obrigatoria depois de CADA agendamento/publicacao: YouTube (Studio > Shorts: coluna Data/Visibilidade, nunca "Rascunho"), TikTok (Studio > Conteudo), Facebook (run/facebook.json mode listar), Instagram (workflow/ultima run). Comparar titulo, numero e horario nas 4.
- Licao 08/12: DORES 11 ficou RASCUNHO no YouTube (so aparecia "publicado" no log) e a sequencia la pulou DORES 10 > FORA 8 > ORANDO > FORA 9. Rascunho nao e publicado: conferir o status real na lista, nao so a mensagem de sucesso.
- Auditoria de sincronia obrigatoria no inicio de cada sessao de publicacao e antes do fim (--fim).

## TRAVA GERAL: NUNCA AGENDAR 3 REDES E ESQUECER O INSTAGRAM (10/12/2026, ordem do dono, vale sempre)
- Agendar um episodio = agendar nas 4 redes NO MESMO ATO. YouTube/TikTok/Facebook agendados sem o Instagram armado = episodio PENDENTE, nao agendado.
- Instagram so aceita um gatilho por vez (run/instagram.json; jobs em fila, o job com publicar_em fica esperando e bloqueia os seguintes). Entao: armar cada Reel por ordem de horario; ao armar o seguinte, conferir o permalink do anterior e so entao trocar o gatilho. Nunca empilhar gatilho com publicar_em de uma data posterior a frente de um horario anterior.
- Horario ja passado numa rede e nao nas outras: confirmar os estados e parar a duplicacao. Repor, cancelar ou reagendar exige liberacao especifica para o alvo e horario. Licao 10/12: FORA 11 saiu 12:00 em 3 redes e o Instagram ficou sem gatilho; corrigido 14:23 (permalink DgxrfCXB6PP).
- Tarefas agendadas (routine) só executam se houver autorização específica verificável para o episódio, alvo e horário; a tarefa deve conferir o permalink anterior e não duplicar a postagem.
- Antes de encerrar qualquer turno com publicacao: tabela rede x episodio x horario x status real (YouTube, Instagram, TikTok, Facebook) ; se houver diferença, corrigir só com a autorização aplicável ou informar a pendência.

## TRAVA DA CAPA (10/12/2026): AGENDAR NÃO É CONFERIR TÍTULO E HORA
Lição: DORES 16, FORA 14 e DORES 17 foram agendados no TikTok só com título/horário conferidos e saíram sem a capa da marca (o TikTok não edita capa de post agendado: só excluir e reagendar). Regra: após cada agendamento, conferir a CAPA em cada rede (miniatura na lista de conteúdo do TikTok/YouTube; `modo capas` no Facebook; Reel do Instagram) e só então marcar como agendado. Capa ausente = corrigir se autorizado; se não, manter pendente. Capas do ORANDO precisam ser distintas por episódio (não repetir o mesmo cartão azul). Duplicata detectada (ORANDO 3 em 08/12 e 11/12) foi cancelada com liberação do dono; antes de agendar, listar o já agendado/publicado da série.

## HISTÓRICO (quadro encerrado em 29/12): CAPA DO ORANDO COM O VERBO (10/12/2026, dono)
O ORANDO tem estilo de capa PROPRIO (nao e o padrao DORES): foto real do video ao fundo (capa_1 e capa_2 aprovadas e postadas), logo pequeno no topo, "ORANDO COM O VERBO" grande dourado, frase branca "Para quem ...". Cada episodio com foto diferente (nada de cartao azul chapado igual). Gerador: tools/orando_capa_estilo.py (quadro do video, logo queimado apagado). Capas 4 e 5 refeitas e aprovadas pelo dono em 10/12 15:32.

## Read-back e Drive (13/12/2026)
- Manter estado por destino: rascunho, agendado, publicado, pendente ou não verificado. Não repetir publicação com retorno ambíguo antes de pesquisar post e fila. A paridade das quatro redes não é inferida do estado do Drive nem de um post no Kwai.
- Histórias da Bíblia segue ESTOQUE / POSTADOS, com pasta do quadro nos dois locais, conforme docs/05. Não usar gatilhos de outros quadros. Para Shorts no YouTube, conferir a opção de capa depois de processado, reabrindo o rascunho em Conteúdo → Shorts.
