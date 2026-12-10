
## TRAVA SINCRONIA DAS 4 REDES (09/12/2026, ordem do dono, vale sempre)
- YouTube, Instagram, TikTok e Facebook devem ter OS MESMOS posts, na MESMA ordem e nos MESMOS horarios. Nenhuma rede pode ter um episodio que outra nao tem, nem pular numeracao (DORES n, FORA n, ORANDO n).
- Um episodio so conta como POSTADO/AGENDADO quando as 4 redes confirmam. Se uma rede falhar, o episodio fica PENDENTE nas 4 ate corrigir; nao seguir para o proximo na rede que falhou.
- Verificacao obrigatoria depois de CADA agendamento/publicacao: YouTube (Studio > Shorts: coluna Data/Visibilidade, nunca "Rascunho"), TikTok (Studio > Conteudo), Facebook (run/facebook.json mode listar), Instagram (workflow/ultima run). Comparar titulo, numero e horario nas 4.
- Licao 08/12: DORES 11 ficou RASCUNHO no YouTube (so aparecia "publicado" no log) e a sequencia la pulou DORES 10 > FORA 8 > ORANDO > FORA 9. Rascunho nao e publicado: conferir o status real na lista, nao so a mensagem de sucesso.
- Auditoria de sincronia obrigatoria no inicio de cada sessao de publicacao e antes do fim (--fim).

## TRAVA GERAL: NUNCA AGENDAR 3 REDES E ESQUECER O INSTAGRAM (10/12/2026, ordem do dono, vale sempre)
- Agendar um episodio = agendar nas 4 redes NO MESMO ATO. YouTube/TikTok/Facebook agendados sem o Instagram armado = episodio PENDENTE, nao agendado.
- Instagram so aceita um gatilho por vez (run/instagram.json; jobs em fila, o job com publicar_em fica esperando e bloqueia os seguintes). Entao: armar cada Reel por ordem de horario; ao armar o seguinte, conferir o permalink do anterior e so entao trocar o gatilho. Nunca empilhar gatilho com publicar_em de uma data posterior a frente de um horario anterior.
- Horario ja passado numa rede e nao nas outras: corrigir NA HORA (publicar a rede atrasada agora, cancelando o job em espera se preciso) e so depois continuar. Licao 10/12: FORA 11 saiu 12:00 em 3 redes e o Instagram ficou sem gatilho; corrigido 14:23 (permalink DgxrfCXB6PP).
- Tarefas agendadas (routine) que armam o Instagram contam como liberacao do dono quando o dono as criou; para a semana toda, criar uma tarefa por episodio ate o fim do periodo combinado (ate domingo 13/12), cada uma conferindo o permalink anterior.
- Antes de encerrar qualquer turno com publicacao: tabela rede x episodio x horario x status real (YouTube, Instagram, TikTok, Facebook) nas 4 colunas iguais; qualquer diferenca = corrigir antes de responder.

## TRAVA DA CAPA (10/12/2026): AGENDAR NÃO É CONFERIR TÍTULO E HORA
Lição: DORES 16, FORA 14 e DORES 17 foram agendados no TikTok só com título/horário conferidos e saíram sem a capa da marca (o TikTok não edita capa de post agendado: só excluir e reagendar). Regra: após cada agendamento, conferir a CAPA em cada rede (miniatura na lista de conteúdo do TikTok/YouTube; `modo capas` no Facebook; Reel do Instagram) e só então marcar como agendado. Capa ausente = corrigir na hora. Capas do ORANDO precisam ser distintas por episódio (não repetir o mesmo cartão azul). Duplicata detectada (ORANDO 3 em 08/12 e 11/12) foi cancelada com liberação do dono; antes de agendar, listar o já agendado/publicado da série.

## CAPA DO ORANDO COM O VERBO (10/12/2026, dono)
O ORANDO tem estilo de capa PROPRIO (nao e o padrao DORES): foto real do video ao fundo (capa_1 e capa_2 aprovadas e postadas), logo pequeno no topo, "ORANDO COM O VERBO" grande dourado, frase branca "Para quem ...". Cada episodio com foto diferente (nada de cartao azul chapado igual). Gerador: tools/orando_capa_estilo.py (quadro do video, logo queimado apagado). Capas 4 e 5 refeitas e aprovadas pelo dono em 10/12 15:32.
