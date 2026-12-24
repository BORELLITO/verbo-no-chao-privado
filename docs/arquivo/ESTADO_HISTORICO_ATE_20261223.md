# HISTÓRICO do estado até 23/12/2026 (texto integral, nada apagado). NÃO é estado vigente: ver docs/01_ESTADO_ATUAL.md

# ESTADO ATUAL — 23/12/2026 (registros mais novos no topo; o que for anterior é histórico)

## 23/12 (tarde) — FORA 17 APROVADO e guardado; DORES 20 refeito no motor novo
- FORA DO CONTEXTO 17: APROVADO pelo dono (16:17). Drive ESTOQUE com a versão nova; a antiga foi para a subpasta VERSÃO ANTIGA - NÃO POSTAR (nada apagado). Vídeo e capa novos hospedados; publicacao/midia_v1.json já aponta para eles.
- DORES DA VIDA 20 (O SENHOR É O MEU PASTOR) PRODUZIDO inteiro no motor `dores_luz` (run 51423989038, artefato por 3 dias), 64,4 s, voz já existente, capa do próprio motor, QA de áudio e capa OK, quadros conferidos; AGUARDA o dono assistir. Depois do ok: arquivar a versão antiga no Drive, enviar a nova, hospedar e trocar publicacao/capas_arte/E36.jpg e midia_v1.json. NÃO postar a versão antiga (é a que está no Drive e hospedada).
- Falta para fechar os três quadros: 1 episódio inteiro de HISTÓRIAS DA BÍBLIA no motor próprio + capa. Postagem segue SUSPENSA.

## 23/12 14:55 — ESTILOS APROVADOS; motores independentes por quadro
- Dono aprovou os três estilos e pediu motores com instruções, memória e travas. Implementado em `motores/` (ver README) e ligado ao fluxo vnc-arte (mesma voz, trilha licenciada, logo, final e QA).
- FORA DO CONTEXTO 17 (RAIZ DE TODO MAL?) PRODUZIDO no motor novo (run 51407222029, artefato por 3 dias), 68,8 s, QA de áudio e capa OK, enviado ao dono no chat; AGUARDA ele assistir. Depois do ok: Drive ESTOQUE, trocar a versão hospedada e a capa. DORES e HISTÓRIAS: motor testado no trecho aprovado; falta 1 episódio inteiro em cada.
- Postagem segue suspensa. FORA 17 antigo está no Drive e hospedado; não postar a versão antiga.

## 23/12 — (resolvido 14:55) IDENTIDADE VISUAL DOS 3 QUADROS em revisão (pedido do dono; vem antes de agendar)
- O dono NÃO liberou o agendamento de 24/12: quer cada quadro com identidade própria e a grade organizada antes.
- V1 REPROVADA pelo dono (14:17): pediu referências de edição, montagem, elementos, efeitos e transições, nível premium. PROPOSTA V3 (V2 revisada) em avaliação: docs/19 (Uma luz / Mesa de investigação / Dentro da pintura), com master de teste de 51 s com som enviado no chat.
- Motor atual sem mudança. Só alterar receita, capas e vídeos do estoque depois da aprovação.

## 23/12 14:05 — IG_TOKEN RENOVADO e testado (substitui o aviso das 13:50 de postar pelo navegador)
- Dono autorizou gerar a chave (app Verbo Publicador, só a Página VERBO NO CHÃO e o @verbonochao); ele mesmo colou no segredo IG_TOKEN. Probe OK: Instagram (runs 51389107162) e Facebook (51389107296).
- A chave de longa duração vence em 21/02/2027: renovar antes. Invalida também se a senha do Facebook mudar.
- Instagram e Facebook voltam a ser por workflow. Postagem continua suspensa até liberação específica.

## 23/12 13:50 — dono: SEM chave da Meta; postar pelo navegador. Conferência das redes (só leitura)
- Decisão do dono: não haverá IG_TOKEN novo. Instagram e Facebook passam a ser pelo navegador. Isso não libera data nem vídeo: postagem segue suspensa até liberação específica.
- Fato: até aqui Instagram e Facebook iam pela API; só YouTube e TikTok pelo navegador (fetch do Cloudinary + DataTransfer). Instagram/Facebook web bloquearam esse fetch (25/11) e o upload de arquivo pelo Chrome aceita no máximo 3,8 MB. Saída: o Claude preenche tudo e o dono seleciona o arquivo na janela do PC. Agendamento pela web do Instagram: NÃO VERIFICADO.
- Contagem: YouTube 39 Shorts públicos (+3 privados: FORA 15, DORES 18, FORA 16; + 1 longo), TikTok 39, Instagram 38, Facebook 38 Reels (só contagem). Instagram sem ORANDO 4 e 5; TikTok sem ORANDO 4. Nenhum agendado no YouTube e TikTok. Agendados no Instagram/Facebook: NÃO VERIFICADO na web.

## 23/12 — LOGINS CONFERIDOS no Chrome do PC (só leitura)
- Logados em VERBO NO CHÃO: Instagram (@verbonochao), YouTube Studio e TikTok Studio. Facebook na conta do dono, com a Página VERBO NO CHÃO visível. Substitui o aviso anterior de Facebook deslogado e Instagram pedindo senha.
- Cuidado: o Meta Business Suite abre em outra marca do dono; não operar por lá sem trocar o ativo. O navegador interno do app do Claude segue deslogado no Facebook (usar o Chrome).
- Login no navegador NÃO renova o IG_TOKEN (API). Falta o dono gerar o novo token e colar ele mesmo no segredo do GitHub; depois testar com probe. Postagem segue suspensa.

## 23/12 11:15 — integração: o que opera e o que está bloqueado
- Opera: produção em arte, Drive ESTOQUE, hospedagem (DORES 20 e FORA 17 hospedados), testes no CI.
- BLOQUEADO: Instagram e Facebook (token Meta invalidado, erro 190/460; Facebook confirmado no run de 23/12 09:19). Postagem suspensa.
- Não integrados ao main (de propósito, sem uso no fluxo atual em arte): branches de curadoria de paisagem (fix/mixkit-licenca, fix/wikimedia-clipe) e audit/vnc-confiabilidade; PR #4 segue aberto embora o conteúdo já esteja no main.
- Sem tarefas agendadas ativas no Claude (nada arma o Instagram sozinho).

## 23/12 — revisão das instruções e conferência do estoque
- Drive ESTOQUE (conferido pelo conector): DORES 18, 19, 20; FORA 15, 16, 17; HDB 04 = 7 episódios.
- A grade 24–30/12 tem 21 horários: faltam 14 (DORES 4, FORA 4, HDB 6). Produção nova só a pedido do dono. Primeiro horário: 24/12 11:55, com postagem suspensa e Meta deslogado.
- Corrigido: o envio da versão arte ao Drive não levava as legendas de postagem (DORES 20 e FORA 17 ficaram sem).

## 23/12 10:10 — integração master e grade proposta
- Ver `docs/14_INTEGRACAO_MASTER.md` (camadas, travas, pendências) e a grade de 7 dias (`tools/vnc_grade_random.py`). APROVADA pelo dono em 23/12 10:27; nada agendado (a ordem de 06:37 continua valendo).

## 23/12 09:59 — dono APROVOU: DORES DA VIDA 20 e FORA DO CONTEXTO 17
- Aprovação dos dois vídeos entregues (E36 run 51322134192; E37 run 51333640677). Ambos no Drive ESTOQUE.
- Aprovação NÃO libera publicação: a ordem de 06:37 (não postar nem agendar) continua valendo.

## 23/12 — FORA DO CONTEXTO 17 RAIZ DE TODO MAL? (1 Timóteo 6:10, arte): MONTADO, aguardando o dono
- E37: run 51333640677; QA de áudio APROVADO (68,8 s); capa no portão OK; folha de contato e quadros extras conferidos. Teologia, revisor independente e pré-voz OK. Voz: 1 geração (389 créditos).
- Vídeo, capa e quadros enviados no chat; envio ao Drive ESTOQUE disparado. NÃO aprovado, NÃO agendado, NÃO publicado.
- Motor: o filtro de tom "prosperidade/dinheiro" agora ignora só a palavra "dinheiro" quando o versículo-âncora fala de dinheiro (promessa/riqueza/enriquecer continuam barrados).

## 23/12 — DORES DA VIDA 20 O SENHOR É O MEU PASTOR (Salmos 23:1, arte): MONTADO, aguardando o dono
- E36: run 51322134192; QA de áudio APROVADO (−17,8 LUFS, −0,9 dBTP, 64,43 s); capa no portão OK; folha de contato conferida. Teologia e pré-voz OK. Voz: 1 geração (365 créditos).
- Vídeo, capa e quadros enviados no chat; enviado ao Drive ESTOQUE (run 51324452284). NÃO aprovado, NÃO agendado, NÃO publicado.
- Próximo: FORA DO CONTEXTO 17 (1 Timóteo 6:10), banco em docs/13.

## 23/12 06:54 — dono confirmou: ORANDO COM O VERBO saiu da grade de postagens
- Não produzir, agendar nem cobrar publicação pendente do ORANDO (ex.: ORANDO 4 fora do TikTok). Arquivos preservados em POSTADOS.

## 23/12 — Drive organizado (pedido do dono)
- ESTOQUE (não publicados): DORES 18, DORES 19, FORA 15, FORA 16, HDB 04. DORES 18 e FORA 15: versão final em gravuras com o nome normal; a antiga (paisagens) ficou em "VERSÃO ANTIGA - NÃO POSTAR". Nada foi apagado.
- Movidos para POSTADOS: DORES 13, 14, 17; FORA 10, 11; ORANDO 3, 4, 5. Base: públicos no YouTube; TikTok conferido (ORANDO 4 NÃO encontrado no TikTok). Instagram e Facebook: NÃO VERIFICADOS nesta passada.
- DORES 18, FORA 15 e FORA 16 continuam como PRIVADOS no YouTube (não contam como postados).
- Ferramenta: `run/drive.json` modo "arrumar" (`agents/vnc_drive_arrumar.py`): move/envia, nunca apaga nem sobrescreve.

## 23/12 06:37 — Dono CANCELOU: "não posta nem agenda nada" (vale até nova ordem)
- Os 4 (FORA 15, DORES 18, FORA 16, DORES 19) NÃO estão agendados em nenhuma rede. A liberação de 06:08 está REVOGADA.
- YouTube: FORA 15 (ruuUocHa7fg), DORES 18 (OC82qmJN9RI) e FORA 16 (BNTlD2Hvz-o) foram enviados e programados, depois mudados para PRIVADO (conferido na lista do Studio). Não reenviar: ao liberar, só programar esses três. DORES 19 não foi enviado.
- TikTok, Facebook, Instagram: nada enviado. IG_TOKEN segue inválido.
- Capa/título dos três do YouTube já aplicados; rótulo de IA marcado no envio (reconferir antes de programar).

## 23/12 (manhã) — Dono mandou AGENDAR os 4 nas 4 redes: AINDA NÃO AGENDADO (bloqueio Meta)
- Liberação do dono (23/12 06:08): "Agenda os 4, seguindo a ordem" (vale como aprovação de DORES 19 e FORA 16). Grade: 23/12 13h FORA 15, 18h30 DORES 18; 24/12 13h FORA 16, 18h30 DORES 19.
- Pronto: vídeos (versão arte) e capas no Cloudinary, ids em publicacao/midia_v1.json; legendas em publicacao/pacote_v1.json (falta o convite para as outras redes).
- Bloqueio: IG_TOKEN inválido (Meta 190/460, sessão invalidada); Facebook deslogado no navegador; Instagram pediu senha e recusou a digitada. YouTube e TikTok logados. Nada agendado em nenhuma rede (trava das 4 iguais).

## 23/12 — DORES DA VIDA 19 DEUS É O NOSSO REFÚGIO e FORA DO CONTEXTO 16 EIS QUE ESTOU À PORTA (arte): MONTADOS, aguardando o dono
- DORES 19 (E34): run 51246767940; QA de áudio APROVADO (−17,2 LUFS, −1,0 dBTP, 65,47 s). Vídeo enviado no chat.
- FORA 16 (E35): run 51249179983; QA de áudio APROVADO (−17,7 LUFS, −1,0 dBTP, 65,63 s). Vídeo enviado no chat.
- Voz: gerada UMA vez por episódio pelo conector ElevenLabs e persistida com vnc-ingest-voice.yml. O segredo ELEVENLABS_API_KEY do GitHub ainda é da conta ANTIGA (68 créditos); para voltar à voz automática o dono precisa colar a chave da conta atual.
- Lição: o Whisper pulou a leitura inteira do versículo no FORA 16; o motor agora transcreve em blocos cortados nas pausas (`vnc_align.transcribe_blocos`), com o mesmo portão estrito.
- NÃO aprovado, NÃO no Drive, NÃO publicado, NÃO agendado.

## 22/12 — Shorts DORES 18 e FORA 15 refeitos em GRAVURAS E PINTURAS (versão ARTE)
- Decisão do dono (22/12): "voltar aos shorts" só para refazer DORES 18 (E33) e FORA 15 (E32) com gravuras e pinturas livres (CC0/domínio público) no lugar de paisagem; montagem premium (2.5D, recortes, transições). A VOZ já gerada é reaproveitada (sha256 conferido; zero gasto). Masters aprovados em paisagem (14/12) seguem intactos no ESTOQUE. Regra em docs/05.
- **DORES 18 (E33) versão ARTE: APROVADA pelo dono (22/12 18:47) e ENVIADA ao ESTOQUE** (pasta do episódio, arquivos "… - ARTE.mp4/.srt" e "… - CAPA ARTE.jpg"; os arquivos de 14/12 não foram tocados). Run de montagem 51171824214 (65,07 s, 1080×1920, 4,3 Mbps, QA de áudio APROVADO −17,3 LUFS / −0,9 dBTP). NÃO publicado, NÃO agendado.
- **FORA 15 (E32) versão ARTE: focos reajustados a pedido do dono (22/12 19:47, sem pés nem corpo exposto); montagem vigente run 51204809679 (65,06 s, QA áudio APROVADO −17,9 LUFS / −1,3 dBTP, capa no portão OK), enviada ao dono; AGUARDA aprovação.** Saíram 2 gravuras (Cristo com a cruz, torso nu; pastores defendendo o rebanho, figura quase nua). Pendências: título da capa cobre o rosto de Cristo (avisado); DORES 18 aprovado ainda mostra calçados do idoso (Gogh, ~11 s) e sandálias de Davi (~18 s): só mudar se o dono pedir. Depois de aprovado: `gh api -X POST repos/BORELLITO/verbo-no-chao-privado/actions/workflows/vnc-drive.yml/dispatches -f ref=main -f inputs[run_id]=51204809679 -f inputs[episodio]=E32 -f inputs[arte_run_id]=51204809679` (artefato dura 3 dias). Pendência de autoria: 3 gravuras Rijksmuseum (RP-P-1949-675, RP-P-1998-431, RP-P-1911-385; CC0 declarada pelo acervo).
- **FORA 15 versão ARTE APROVADA pelo dono (22/12 21:25)** e enviada ao Drive ESTOQUE como "- ARTE" (run 51204809679, envio 51207973682). DORES 18 ARTE também aprovada e no ESTOQUE. Nenhum dos dois publicado nem agendado; publicar exige liberação específica.
- Auditoria de ritmo (22/12, pedido do dono): cortes agora na pausa da frase (`atraso_corte` 0,45), dissolve 0,45 s (`ovs`), movimento limitado (`vel_max` zoom 7%/s, pan 150 px/s) no contrato do plano; preto aos 42 s removido. Abertos para decisão do dono: gravura Luyken aparece 2x quase igual (~7 s e ~55 s); cartela final ~8 s; áudio em −17,9 LUFS (padrão da série; redes costumam ~−14). Karaokê palavra a palavra não foi conferido de forma independente.
- Como funciona (repo privado): `engine_arte/engine_v.py` (motor vertical 2.5D), `agents/vnc_arte.py` (plano→vídeo; `baixar` baixa obras; `pad_top` = margem de topo para a cabeça não ficar sob o logo), gancho `VNC_ARTE_PLAN` em `agents/vnc_master_build.py` (karaokê, logo, trilha Mixkit, loudnorm, QA; final ≤4,5 Mbps; dissolve 0,6 s), `agents/vnc_cover.py` com `VNC_COVER_ARTE` (capa com placas do plano), `vnc-arte.yml` (gatilho `run/arte.json` {"episode":"E33","only":"capa"?}; entrega por LOG: `python tools/vnc_extrair_log.py <run_id>` → video.mp4, folha.jpg, planos.jpg, capa.jpg), `vnc-drive.yml` com input `arte_run_id`. Contratos: `contracts/arte_E33.json`, `contracts/arte_E32.json` (cada obra 1x por vídeo; ledger de licença no report.json).
- Lições: o proxy do agente bloqueia download de artefato do GitHub (usar log); o Commons limita busca (retry); "mist" do motor faz manchas (usar dissolve); rosto no topo fica sob o logo → `pad_top`/reenquadrar; revisor independente achou: lobo é do mercenário (Jo 10:12), papiro P72 é "2 Pedro", Gogh "À porta da eternidade" não vai na capa de DORES.
- Enquadramento: usar `run/arte.json` {"only":"placas"} para ver as gravuras com grade de 10% antes de mexer em box/foco (não chutar).
- Próximo passo: dono assiste e aprova o FORA 15; depois ESTOQUE (mesmo comando) e só então, com liberação específica, publicação.

## 21/12 — HISTÓRIA NO CHÃO EP02 (Davi e Golias, vídeo longo): MONTADO, não aprovado, não publicado
- Dono autorizou "montar tudo" (21/12 17:35): vale até a entrega; NÃO vale para publicar, agendar, gastar ou fazer merge. Arte: 1 rodada extra (49 obras) feita antes.
- Montagem no repo `BORELLITO/historia-no-chao-render` (público): `voz/ep02_direcao.json` (48 planos, cada obra 1x, QA_LONGO_OK), render run 50898600042 (9 blocos) + montagem run 50903783091. Saída na branch órfã `final-ep02`: 913,37 s, 1080p (1,58 GB em partes) e versão leve 720p (138 MB); -16,3 LUFS, pico -0,5 dBFS, sem silêncio >1,5 s. Capa: `python voz/capa_ep02.py` (FUGEL, 1280x720).
- Voz: Chatterbox (aprovada 09/12), sem ElevenLabs. Trilha Mixkit provisória (7 faixas, NÃO aprovada): classical-10, classical-4, classical-vibes-4, possible-dreams, classical-vibes-3, classical-3, classical-6.
- Abertos para o dono: (1) assistir e aprovar/vetar; (2) cenas sensíveis p/ "sem sangue": Doré 071A (C2, cabeça erguida), Morgan 28V e MET/TISSOT-268 (C6, David sobre Golias); (3) possível "algo algo" no áudio da C3 (NÃO VERIFICADO); texto falado difere do roteiro revisado, selo teológico precisa ser refeito se o texto mudar; (4) pronúncia de 9 nomes NÃO VERIFICADA (Socó, Azeca, Elá, Gate, Ecrom, Eliabe, Jessé, Elanã, Lami); (5) créditos na descrição: Wellcome W-V0007104 e Rijksmuseum PK-1889-P-10 (CC BY 4.0), Morgan Library recomendado; (6) foto de Elá (CC BY-SA) fora por padrão; (7) relevo de Laquis (arquivo "fundeiros") mostra arqueiros: NÃO VERIFICADO se há fundeiros.
- Lição: a página do Mixkit lista faixas relacionadas; `voz/musica_mixkit.py` agora aceita `slug=id` e filtra o mp3 pelo id (antes classical-4 e classical-vibes-4 baixavam o mesmo arquivo). Workflow `hnc-ep02-final` aceita `reusar_blocos_do_run` para só remontar.
- Próximo passo: o dono assiste a versão leve e decide; só então revisão teológica final, créditos, título/descrição e liberação específica para publicar.

## 14/12 — mudança de grade
- **Só Histórias da Bíblia, só no YouTube, um episódio a cada 48 horas.** Fora do Contexto e Dores da Vida pausados por enquanto. Não agendar, publicar nem iniciar produção nesses quadros; manter os arquivos e posts que já existem. Não replicar em Instagram, TikTok, Facebook ou Kwai.
- Cadência aprovada; início, horário e fila ainda não confirmados. Não mover posts históricos, não publicar nem criar agendamentos com base apenas nesta grade. Automação do lote Fora 15 / Dores 18 já desligada; isso não comprova a fila dos canais. EP04 de Histórias: V3 e narração no projeto privado, vídeo ainda não montado.


## Atualização de 14/12 — inéditos Fora 15 e Dores 18
- FORA DO CONTEXTO 15 – VIDA EM ABUNDÂNCIA (João 10:7–11; E32): master gerado e entregue privadamente, aprovado pelo dono em 14/12. Run 49294111868, 65,07 s, 1080×1920 a 30 fps; capa reaproveitada do run 49289826427 (mesma configuração/seleção). Voz existente preservada. Troca autorizada de seis camadas C/E para fontes comerciais no commit d6f84b72. Não publicado.
- DORES DA VIDA 18 – DEUS CUIDA DE VOCÊ (1 Pedro 5:7; E33): aprovado pelo dono em 14/12, entregue e arquivado no ESTOQUE com capa, SRT e legendas de postagem. Master original 1080×1920 a 30 fps, run 49308341072, SHA256 a9b710085c8307448896cf1a73f8d7adc0432cbae993f1d39b90e2ee06c02c44. Arquivo no Drive atualizado no mesmo item para upscale 2160×3840 a 30 fps, 65,07 s, AAC idêntico; SHA256 3c3739f1415a0f3a99542ed939bec5d748387fbccf1023a0b56f65e294c25c57. Trilha 177, única voz preservada, sem Depth Anything. Não publicado.

- **Banco conferido de paisagem (14/12):** `data/vnc_banco_clipes_conferidos.json` traz 11 clipes de domínio público catalogados com origem, autor, duração, clima, checagem do 9:16 e impressões digitais; 10 candidatos livres na checagem e um na curadoria Dores 18. Não são reserva de episódio. Procedimento de uso em `docs/09_RECEITA_UM_EPISODIO.md`, sem mudança nas travas de curadoria.

Distinção usada: IMPLEMENTADO / TESTADO / APROVADO / PUBLICADO. "NÃO VERIFICADO" = não conferi de fato.

## Episódios dos Shorts (fonte: `EPISODIOS.md` e `contracts/vnc_numeracao_v1.json`)
- DORES DA VIDA 1–12 e FORA DO CONTEXTO 1–9 existem. Próximo: FORA 10 e DORES 13 (horários: FORA 12:00 e DORES 19:00 desde 30/11, conforme o dono).
- Postados/agendados nas 4 redes até o lote de 6 (DORES 8–10, FORA 6–8) conforme combinado em 30/11–01/12: o estado real por rede NÃO foi reverificado nesta auditoria.
- DORES DA VIDA 11 – ATÉ QUANDO, SENHOR? (id interno E19, Salmos 13:1-6): APROVADO pelo dono em 07/12 (assistindo). No ESTOQUE do Drive; não agendado, não publicado (publicar/agendar só com liberação).
  - Texto v3: 143 palavras, sha 51b1ebf74bd01f80; revisão independente APROVADA; dossiê teológico lacrado.
  - Voz Johnes Bittar 58,04 s, persistida em `assets/voice/E19.mp3` (4ª geração; as anteriores em `assets/voice_descartadas/`).
  - Última montagem: Runflow 47809792523 (CTA sem "hoje") + Drive 47811229229, ambos sucesso. 67,5 s, 1080x1920, áudio por máquina APROVADO (−17,5 LUFS, TP −0,9 dB, sem silêncio longo).
  - Quadros vistos pela folha de contato (12 cenas + final): legenda legível, cartão final correto. Áudio NÃO ouvido (só máquina). Texto literal do Salmo 13 em ARA completa: NÃO VERIFICADO (revisor conferiu de memória).
- FORA DO CONTEXTO 9 – ENSINA A CRIANÇA (id interno E20, Provérbios 22:6): APROVADO pelo dono em 07/12; no ESTOQUE do Drive, não agendado/publicado. Não agendado, não publicado.
  - Texto final 146 palavras, sha f00d11025639bbf0; revisão independente APROVADA com ajustes (S05/S08/S09 aplicados; S02/S11 ajustados depois só em forma, sem nova rodada do revisor); dossiê teológico lacrado. Texto literal ARA de Pv 22:6: conferido em fonte aberta; pontuação da ARA NÃO VERIFICADA no site oficial.
  - Voz Johnes Bittar 57,3 s (1 geração, 873 créditos), `assets/voice/E20.mp3`. Música Mixkit 797 "Forever in My Heart".
  - Montagem: Runflow 47828396650 (2ª; a 1ª mostrava turistas na cena 9 e foi descartada). 66,8 s, 1080x1920, sha 7496d882…; áudio por máquina APROVADO (−17,1 LUFS, TP −0,9 dB, sem silêncio); alinhamento 2 palavras interpoladas (1 de borda, dentro do limite 3). Frames vistos pela folha de contato (12 cenas + final, sem rosto/texto); áudio NÃO ouvido.
- DORES DA VIDA 12 – QUANDO A ANSIEDADE APERTA (id interno E21, Filipenses 4:6-7): PRODUZIDO (07/12), aguardando o dono assistir. Não agendado, não publicado.
  - Custo de CI medido: ~86 min (4 seleções de curadoria); novas travas: título da capa, Pillow na voz, Drive exige pasta completa, `vnc_inicio --tempo`.
  - PENDÊNCIA: `episodes/E21_revisao_independente.json` ficou com hash antigo (só mudou a quebra do título da capa depois da revisão); o gate de pré-voz acusa isso. Decisão do dono: nova rodada do revisor ou aceitar como forma.
  - Texto 139 palavras; dossiê teológico lacrado; revisão independente protocolo v2 APROVADA (rodada 1 reprovada por não abrir a ARA; rodada 2 aprovada com ARA conferida).
  - Curadoria: 12 clipes (run 47860268351, após 2 vetos pela folha). Voz Johnes Bittar 54,67 s (1 geração, 830 créditos), `assets/voice/E21.mp3`. Música Mixkit 18 "Singing Bowl Meditation".
  - Montagem: Runflow 47865751827 (capa falhou por título largo) e refeito com título em 3 linhas: Runflow 47868140308 + Drive 47869829950 (mp4, srt, capa, legendas), sucesso. 64,17 s, 1080x1920; áudio por máquina APROVADO (−17,8 LUFS, TP −0,9 dB, sem silêncio). Quadros vistos pela folha (só paisagem, sem pessoas/marca-d'água). Ponto de atenção: quadro 10 mostra um pote de barro em riacho (objeto, não só paisagem). Áudio NÃO ouvido.
- ORANDO COM O VERBO 1 e 2: publicados nas 4 redes, confirmado pelo dono em 07/12 (palavra do dono; não reverificado por mim). `run/orando.json` neutro.
- HISTÓRIA NO CHÃO EP1 (Sodoma): vídeo final aprovado pelo dono em 02/12, não publicado nesta base (ver docs do projeto Claude).
- Drive ESTOQUE ainda guarda pastas já postadas (DORES 8–10, FORA 6–8): mover para POSTADOS exige liberação do dono.

## Gatilhos `run/*.json` (só disparam se alterados por push; deixar neutros)
- `voice.json` = check (E20), neutro. `instagram.json` e `facebook.json` = probe. `drive.json` = listar.
- `runflow.json` aponta E20 (nonce fora9-2) e `curate.json` = probe (dry_run, com episode): NÃO reescrever sem querer rodar de novo; mexer em runflow reenvia ao Drive.
- `orando.json` ainda armado (mode ig, O2, publicar_em 2026-12-05T00:00:00Z): voltar a `{"mode":"check","id":"O1"}` após confirmar a publicação do ORANDO 2.
- `media.json` = upload_capa do lote 6 (antigo, inofensivo).

## Auditoria do motor (07/12)
- Ver `docs/08_AUDITORIA_MOTOR_20261207.md`: motor único confirmado, correções aplicadas, legado listado, causa dos ~80 min do FORA 9.

## Banco de clipes (07/12)
- Modo `bank` (`agents/vnc_bank.py`, tags em `contracts/vnc_fontes_clipes.json`, resultado em `data/vnc_banco_medido.json`), incremental (ids guardados; estoque recalculado sem rede; 429 e tags por tempo sao medidas de novo). Testes: 471 ok.
- MEDIDO na CI (2 rodadas, 07/12): 130 de 135 tags medidas (5 com 429 e 4 por tempo: completam na proxima rodada `bank`). Estoque BRUTO do Mixkit: ~2.240 clipes distintos livres (nao usados) vistos nas tags; 53 tags com >=40 livres. Brutos = ainda sem o filtro de pessoas/urbano/tema da curadoria (esse filtro reduz; falta medir o rendimento aprovado).
- CAUSA-RAIZ do aperto: 12 consultas de episodios (ex.: golden-hour-meadow, fog-rolling-hills, sunlight-breaking-clouds, tree-canopy-sunlight, lagoon) NAO existem como tag no Mixkit (listagem vazia) e gastavam rede e pausa sem candidato; as tags amplas de uma palavra (storm, clouds, meadow, grass, wind, horizon, island...) tem 50-75 livres cada. Wikimedia (CC0/PD >=1280 px): so ~54 livres no total (storm clouds 11, fog 9, sunrise 7, night sky 7): complemento, nao solucao.
- Aplicado: a curadoria PULA tags medidas como vazias (`VNC_CURATE_TAGS_VAZIAS`) e, na reformulacao (<3 candidatos), tenta PRIMEIRO tags reais medidas com >=3 livres (`VNC_CURATE_SUGESTAO_BANCO`); falha cedo em tag 404. NAO VERIFICADO ate um episodio real: menos rodadas de curadoria (meta <=2).
- Fontes novas (Life of Vids, Dareful, Mazwai, Videezy, Vidsplay, Videvo): BLOQUEADAS por trava testada (`candidata_liberada`); licenca oficial nao comprovada (Life of Vids bloqueia leitor automatico; Mazwai redireciona para magnific.com).

## Pendências em ordem
1. Dono assistir e aprovar FORA 9 (única decisão dele agora).
2. Confirmar ORANDO 2 nas redes e neutralizar `orando.json`.
3. Revalidar o estado real das 4 redes (títulos em MAIÚSCULAS com emoji; rótulo de IA) — só leitura.
4. Mover pastas já postadas do ESTOQUE para POSTADOS (com liberação).
5. Estoque novo (DORES 12, FORA 10…) só quando o dono pedir; um vídeo por vez.

- 07/12 11:35: pontuacao ARA de Provérbios 22:6 (FORA 9) CONFERIDA em bibliaonline.com.br/ara+jps (SBB): igual ao contrato. Pendencia fechada.
- 07/12 11:40: dono confirmou ORANDO 1 e 2 publicados nas 4 redes (confirmacao do dono, nao verificada por mim na plataforma). run/orando.json neutro (mode check). PR #1 fechada sem merge a pedido do dono.

## ORANDO COM O VERBO 3 (07/12)
- Prévia pronta (41,6 s, voz Johnes Bittar 1 geração, 10 clips Mixkit com licença conferida por página, música drawing-the-sky), pacote O3 em publicacao/orando.json + capa_3.jpg. NÃO aprovado pelo dono, NÃO publicado. Revisão teológica independente: pendente. Verificação de licença por clip: oracao/licenca_mixkit.py (repo render, workflow oracao3-licenca) descarta "Restricted License".

- (07/12) ORANDO COM O VERBO 3 APROVADO pelo dono assistindo; versao congelada na branch oracao3-previa-aprovada-v1 (repo render); no Drive ESTOQUE/QUADRO - ORANDO COM O VERBO/ORANDO COM O VERBO 3 - SAUDADE DE QUEM ESTA LONGE. Nao publicado nem agendado (aguarda liberacao especifica). Revisao teologica: texto parafraseia Numeros 6:24-26 e Salmo 121, sem promessa milagrosa. Regra: vnc_orando drive grava em ESTOQUE (destino POSTADOS so depois de publicado).

## DORES 13 (E22) - QUANDO NÃO HÁ PALAVRAS (Romanos 8:26-27) - 07/12/2026
- Estado: APROVADO pelo dono assistindo (07/12, 20:43 Brasilia) + TESTADO (gates, audio QA LUFS -17,1, capa OK) + no Drive ESTOQUE. NAO publicado/agendado (falta liberacao especifica).
- Selecao: run 47935199823 (parcial cenas 1 e 3); build run 47935872488; musica 594 River Flow; voz 1 geracao.
- Diagnostico de tempo: inicio 20:19Z; 8 selects completos (~9-26 min) por causas de config (prefer igual nas cenas, tag em avoid, dark escasso, satelite Wikimedia), 1 select parcial (3,5 min). Motor corrigido: docs/09 (licoes), tools/vnc_preflight.py, select parcial, pre-filtro por cache.
- Pendente do dono: assistir/aprovar; liberar publicacao (nenhuma ate la).

## FORA DO CONTEXTO 10 (E23) - ALÉM DAS FORÇAS (1 Coríntios 10:13) - 08/12/2026
- Estado: PRODUZIDO + TESTADO (gates, audio QA LUFS -17,3, capa OK nitidez 4,3) + enviado ao Drive ESTOQUE. NAO aprovado pelo dono, NAO publicado/agendado.
- Build run 47951441477; musica 580; voz 1 geracao (outra sessao); curadoria com select parcial (rodadas 7,8/4,2/2,9/2,4 min).
- Licao da capa FORA: usa so o clipe do topo e exige nitidez >= 1,5 (metrica sharp do clipe ~>= 20 e pouco movimento); escolher o topo pela metrica sharp do cache, nao por brilho.

## DORES 14 (E24) — DE ONDE VEM O SOCORRO (Salmos 121:1-3) — 07/12/2026
- Produzido e testado (roteiro, teologia, revisor independente v2, voz 1 geração, build e capa 1ª tentativa; QA áudio -17,2 LUFS, pico -0,9 dB, 65,7 s). NÃO aprovado pelo dono, NÃO publicado. Drive: envio FALHOU (invalid_grant: token do Drive expirou/revogado; precisa do dono renovar GDRIVE_REFRESH_TOKEN). Vídeo/capa/folha entregues no chat.
- Decisões do dono (07/12): FORA 10 aprovado; versículos SEMPRE hiper conhecidos; incluir vídeos de espaço/galáxia "bem de leve" (2 cenas por episódio: nebulosa e céu estrelado).
- Motor: `pin` em run/curate.json ({"pin": {"S07": "mixkit:ID"}}) fixa um clipe medido numa cena (dispensa só o filtro narrativo e a classe CLIP indoor; pessoas/CGI/licença/antirrepetição valem); preflight agora modela o filtro narrativo. Medido: 39 min de CI, 4 selects (meta ≤2: 2 selects perdidos por vetos de Paris/ursos/fotógrafo e 2 por pin barrado pelo CLIP/narrativo), 0 falhas de runflow.

## 07/12/2026 23:20 — DORES DA VIDA 11 (ATÉ QUANDO, SENHOR?) PUBLICADO nas 4 redes (liberação específica do dono, 23:04)
- Instagram: publicado (reel Dgq5aOHhtAu). YouTube Shorts: publicado (dJk209mgf-c), IA Sim, não infantil. TikTok: publicado (IA ligado, capa própria).
- Facebook: Reel AGENDADO para 23:21 BRT (a API não publica na hora); duplicado cancelado. Conferir que foi ao ar.
- Mídia: Cloudinary vnc/dores11-seguro-26b3f8c98b e vnc/dores11-capa-58ca23558f (capa registrada em publicacao/midia_v1.json). Lição: registrar a capa em midia_v1.json antes de disparar Instagram; cancelar Facebook exige o id completo PAGEID_postid.
- Drive: token expirado (invalid_grant); mover E19 para POSTADOS pendente.

## 07/12/2026 23:50 — DRIVE RESTAURADO e token que não vence mais
- Causa do invalid_grant a cada 7 dias: app OAuth (projeto Google Cloud "verbo-no-chao", conta vtborelli@gmail.com) estava em modo TESTE. Agora está EM PRODUÇÃO (Branding preenchido: home = repo no GitHub, política = PRIVACIDADE.md na raiz do repo, domínio github.com).
- Cliente OAuth novo "vnc-drive-2" (redirect OAuth Playground), escopo drive completo; 3 segredos GDRIVE_* renovados pelo dono. Teste: DORES 14 enviado ao ESTOQUE (token_ok); DORES 11 movido para POSTADOS. Cliente antigo "vnc-drive" ainda existe (não apagado).
- Se voltar invalid_grant: refazer autorização (Playground) com o cliente vnc-drive-2; app em produção não vence em 7 dias.

## 08/12/2026 — Drive padronizado (pedido do dono)
- Regra nova: pastas e arquivos do Drive começam pelo número: `DORES 11 - TÍTULO`, `FORA 3 - TÍTULO`, `ORANDO 2 - TÍTULO` (fonte: agents/vnc_naming.rotulo_drive). Substitui "DORES DA VIDA N" nos nomes do Drive.
- Executado via modo `padronizar` (agents/vnc_drive_padronizar.py, API por ID; ensaio `dry_run` antes): pastas duplicadas vazias do quadro ORANDO foram para a lixeira do Drive (recuperáveis); HISTÓRIA NO CHÃO movida para ESTOQUE; DORES 8, 9, 10 movidos para POSTADOS.
- Árvore: POSTADOS = DORES 1–11, FORA 1–8, ORANDO 1–2. ESTOQUE = DORES 12–14, FORA 9–10, ORANDO 3, HISTÓRIA NO CHÃO.
- Escopo OAuth do robô agora `drive` (cliente vnc-drive-2). Árvore antiga "02 - PROJETOS ATIVOS/…" e "99 - TRIAGEM" não foi tocada.
- NÃO VERIFICADO por mim: nomes dos arquivos dentro de ORANDO e HISTÓRIA (a listagem só mostra 2 níveis); renomeação foi planejada e executada sem erro (VNC_DRIVE_PAD_OK).

## DORES 15 (E25) — ONDE A ALMA ENCONTRA ABRIGO (Salmos 91:1-2) — 08/12/2026
- Produzido e enviado ao Drive (ESTOQUE); Runflow 47985694742. Música id 67. QA de máquina: capa OK, áudio APROVADO (−17,4 LUFS, 70,2 s). Aprovação final: do dono, assistindo.
- Curadoria custou 6 selects (banco curto: mood escuro e nascer do sol escassos). Lição: preflight + veto por título (pessoas, cidade, porto, aldeia, animais, trator, nebulosa CGI).


## FORA 11 (E26) — AQUIETAI-VOS (Salmos 46:10) — 08/12/2026
- Produzido e enviado ao Drive; Runflow 47992067004. Música id 92. QA de máquina: capa OK, áudio APROVADO (−17,6 LUFS, 71,6 s). Aprovação final: do dono, assistindo. Obs.: S03 tem um barquinho minúsculo ao fundo (NÃO VERIFICADO em movimento).
- Curadoria: 5 selects. Lição: cenas "dark/tempestade" travam; usar mood mid com nuvens/neblina desde o início; gaivotas e cano = veto por título.
- Estoque (meta do dono até domingo 13/12): 4 DORES (12–15 ok), 4 FORA (9, 10, 11 ok; falta FORA 12), 3 ORANDO (falta produzir/conferir).

## TRILHAS EMOCIONAIS (pedido do dono, 08/12/2026)
- Regra nova: trilha = piano/cordas/harpa emotivos (contracts/vnc_music_candidates.json, faixas "emocional" primeiro). Mix travado atualizado: música -22 LUFS (era -26) e duck suave (ratio 3, release 700); lock vnc_style_lock_v1 refeito a pedido expresso.
- Piloto: FORA 11 refeita com Wedding 01 (Runflow 47994254722, áudio APROVADO −17,2 LUFS). A versão anterior (Time Out, Runflow 47992067004) NÃO subiu ao Drive como final: o upload ao Drive da FORA 11 foi disparado com ela; reenviar após o dono aprovar a nova.
- Episódios já prontos (DORES 12–15, FORA 9–10) seguem com a trilha antiga até o dono pedir remix.

## REMIX EMOCIONAL concluído (08/12/2026) — dono aprovou o som
- Remixados com trilha emocional e enviados ao Drive: DORES 12 (Romantic), 13 (Possible Dreams), 14 (Discover), 15 (Classical 3), FORA 9 (Classical 6), FORA 10 (Classical vibes 3), FORA 11 (Wedding 01). Áudio de todos APROVADO pela máquina; o dono aprovou o som pelo piloto da FORA 11 (não ouviu cada remix).
- Lição: com a trilha em -22 LUFS o pico verdadeiro estourou na FORA 9 (alimiter com auto-level religava o ganho até o limite). Correção travada: alimiter=limit=0.90:level=0 (lock refeito). Remix de episódio já pronto = trocar music_page + registro de trilha + runflow (sem voz); 429 do Mixkit: repetir.
- Trilhas emocionais livres restantes: 711 Classical 4, 717 Classical 10, 684 Classical vibes 4, 758 Romantic 04, 759 Romantic 05 (FORA 12 e ORANDO).

## FORA 12 (E27) — TUDO TEM SEU TEMPO (Eclesiastes 3:1) — 08/12/2026
- Produzido e enviado ao Drive; Runflow 48063259725. Música 684 Classical 4 (trilha emocional). QA de máquina: capa OK, áudio APROVADO (−17,7 LUFS, pico −1,2 dB, 68,0 s). Aprovação final: do dono, assistindo.
- Revisor independente (2 rodadas) aprovou condicionado a "no seu devido tempo" no S08 (aplicado) e a S06 como lista resumida de v.4 e v.7; v.11 lido só em trecho (NÃO VERIFICADO o versículo inteiro).
- Curadoria: 6 selects. Lições: tag "sunset" dispara classe "indoor" e trava cenas; cena do versículo (S03) passa com tags de montanha; ao criar episódio por script, conferir que "selection" aponta para o próprio episódio (bug: apontava para a seleção da FORA 11).
- Estoque FORA completo (9–12). Falta o ORANDO (meta 3).

## Regra do dono (08/12/2026): checar o Drive sozinho
- O Claude tem acesso total ao Drive (conector). Em qualquer pergunta ou plano de estoque/agenda, conferir ANTES de responder: ESTOQUE vs POSTADOS, pasta por quadro (DORES/FORA/ORANDO), contando pastas com mp4+capa+legendas. Nunca dizer "não consegui confirmar" nem esperar o dono mandar.
- Estoque real em 08/12 12:06: ORANDO só o 3 em ESTOQUE (1 e 2 em POSTADOS). Faltam ORANDO 4 e 5 para fechar 3 até domingo 13/12.
- IDs Drive: ESTOQUE 17t1OP3MwVpBcFcshNqHiDQqLLoZrhskC; POSTADOS 1gpy2MKXCk24DfHwSDRfpDBSm0xg80Rrh; QUADRO ORANDO (estoque) 1xg2dSwWjlvXCzAwBk_7YE7deIh1GAHVJ.

## Agenda 08/12/2026 (liberada pelo dono)
- Publicado hoje: FORA 9 (YouTube, TikTok, Instagram, Facebook). ORANDO 3: YouTube, TikTok e Facebook agendados 08/12 22:00 (horario fixo do ORANDO a partir de agora).
- YouTube/TikTok/Facebook agendados: DORES 12 (08/12 19:00), FORA 10 e DORES 13 (09/12), FORA 11 e DORES 14 (10/12), FORA 12 e DORES 15 (11/12). Facebook conferido por listar (8 itens).
- Instagram: armado em sequencia com publicar_em (maximo 5,5 h antes de cada horario), via lembretes; pendente: todos exceto FORA 9.
- Estoque cobre ate 11/12; 12-13/12 vazios.

## FORA 13 SEJA FORTE E CORAJOSO (Josué 1:9) produzido 08/12/2026
- Roteiro + dossiê teológico selado + revisão independente v2 (revisor aprovou; cauda do v.9 confirmada por mim em bible.com e bibliaonline; revisor só viu o trecho até "é contigo"). Pré-voz OK, voz 1 geração (1ª tentativa cancelada no CI, 2ª OK), música 717 Classical 10, Runflow 48117458782: áudio APROVADO (-17,8 LUFS, 70,1 s), capa OK.
- Folha vista: 12 paisagens sem pessoas; ressalvas NÃO aprovadas pelo dono: S07 montanha com neve (31387, único clipe viável) e S01 estrada com possível veículo minúsculo. Aprovação final: do dono, assistindo. NÃO publicado, NÃO hospedado.
- Banco de clipes: curadoria travou 4 vezes por anti-repetição (cenas S02/S04/S07/S08); estoque de clipes é o gargalo para DORES 16 e seguintes.
- Lição: precapa --fix pode deixar bottom fora da seleção; gate do runflow exige bottom da seleção (FORA: trocar para clipe da seleção). Voz: job pode ser cancelado no CI; refazer só após checar assets/voice (sem gasto se cancelou antes da geração).
- Teste de naming exigia E27 no calendário legado (19:00 FORA, datas contínuas): ajustado o campo sugerido do pacote (publicação real usa "quando").

## Correcao de sincronia 08/12/2026
- YouTube: DORES 11 estava em rascunho; publicado. FORA 9 excluido (ordem do dono) e republicado depois do DORES 11 (mesmo video/capa/titulo). Agora YouTube = TikTok = Facebook = Instagram na ordem DORES 11 > FORA 9 > DORES 12 (19:00) > ORANDO 3 (22:00). Instagram: DORES 12 armado 19:00; demais ainda a armar em sequencia.

## FORA 14 e DORES 17 QUANDO O CORAÇÃO NÃO ACHA PAZ aprovados e agendados 08/12/2026 (liberados pelo dono)
- FORA 14 (Salmos 37:4) 13/12 12:00 e DORES 17 (João 14:27) 13/12 19:00: hospedados (Cloudinary vnc/fora14-* e vnc/dores17-*), agendados em YouTube (tela do Studio "Vídeo programado"), TikTok (lista do Studio, rótulo de IA ligado) e Facebook (API, success). Instagram NÃO armado: armar com publicar_em ≤5,5 h antes (FORA 14 a partir de 06:30 BRT de 13/12; DORES 17 a partir de 13:30).
- DORES 17: primeira folha tinha S08 (ilha 3D, parecia animação) e S04 (cachoeira roxa); vetados via select parcial. Lição: clipe de "ilha com pôr do sol" do Mixkit pode ser animação; checar na folha antes de aprovar. Não verificado em movimento: S08 nova (entrada de mina à beira-mar).
- Auditoria 08/12: os 14 últimos ganchos são pergunta retórica em caixa-alta com 📖/🕊️ alternando (risco de "genérico/repetitivo" na política YPP). Proposta ao dono: variar tipo de gancho/título; não aplicada.
- Pendente: ORANDO 4 (13/12 22:00) e ORANDO 5 não produzidos; Instagram de todos os episódios exceto FORA 9 e ORANDO 3 (armado 22:00).

## ORANDO 3, 4 e 5 agendados 09/12/2026 (liberação do dono: "sempre com intervalo de 2 dias", "às 23h")
- Regra nova: horário fixo do ORANDO = 23:00 BRT (antes 22:00), sempre com intervalo de 2 dias. ORANDO 3, 4 e 5 em 11, 13 e 15/12 às 23:00.
- ORANDO 4 (UMA MÁGOA QUE NÃO PASSA?, Ef 4:32 e Sl 51, música 711 Classical 4) e ORANDO 5 (COM MEDO DO AMANHÃ?, Mt 6:34 e Sl 56:3, música 594 River Flow) aprovados pelo dono assistindo; 5 no Drive ESTOQUE. Músicas 711 e 594 registradas como usadas.
- YouTube (tela do Studio) e TikTok (lista do Studio, rótulo de IA ligado) conferidos pelo Claude; Facebook agendado por API (success). Rótulo de IA no Facebook: NÃO VERIFICADO.
- Instagram: armado por 3 lembretes às 18:00 BRT de cada dia (publicar_em 02:00Z do dia seguinte); conferir o permalink de cada um depois. Nenhum publicado ainda.
- Ao publicar, mover pasta ORANDO 3, 4, 5 de ESTOQUE para POSTADOS (o organizador do Drive não conhece ids ORANDO).
- (09/12 12:40) Instagram FORA 10: workflow concluído com sucesso, permalink https://www.instagram.com/reel/Dgu2KVhK8ZD/ (visto no log do workflow). Gatilho instagram neutralizado.

## HISTÓRIA NO CHÃO EP2 (Davi e Golias): regra de recortes (09/12/2026, dono: "Vamos testar")
- Estilo = gravuras/pinturas de domínio público com 2.5D (igual ao EP1), narração Chatterbox aprovada (15 min 08 s).
- Regra de teste aprovada: de 2 a 3 recortes DIFERENTES por gravura grande (câmera/enquadramento distintos), nunca o mesmo quadro duas vezes e nunca dois recortes seguidos da mesma prancha. Meta 75–90 planos: ~60 por recortes + 15–30 de novas obras (Wellcome, Cleveland, Doré, Hoet, Merian, Luyken). Teste: se o QA de repetição reprovar, voltar a pedir decisão.
- Próximo: rodada 4 de busca de arte; depois alinhamento por palavra e planos por bloco com QA de rostos. NÃO publicar sem liberação específica.
- (09/12 17:00) DONO VETOU os recortes múltiplos: "Não queremos mesma imagem". REVOGA a regra de teste de 2–3 recortes por gravura. EP2 (e vídeos longos): cada imagem/chapa aparece UMA vez, sem recortes da mesma obra. Impressões diferentes da mesma chapa contam como a mesma imagem. Vinhetas distintas de uma prancha (ex.: 4 quadros) só com ok do dono. Meta passa a ser ~75–90 obras únicas (ou reduzir o número de planos alongando a duração por plano, só com ok do dono).


## V2.0 adotada para vídeos longos (09/12/2026)
- Spec V2.0 do dono adotada como norma do longo, com registro de conflitos em docs/10_VIDEOS_LONGOS_V2.md: decisões aprovadas e restrições do dono prevalecem (zero gasto, voz Chatterbox gratuita, imagem única, estilo gravura+2.5D, nada publicado sem liberação específica). Shorts inalterados.
- Implementado: docs/10 + memória. Implementado e testado no repo de render (09/12): voz/qa_longo.py (imagem única + direitos + mapa de versículo) e hnc/glossario_pronuncia.json (pronúncia NÃO VERIFICADA). NÃO implementado: mapa obra→cena→versículo do EP2 (depende das candidatas), teste de sessão independente.

## EP2 arte rodada 6 (09/12, vista)
- 39 candidatas lidas em 4 folhas; ~22 utilizáveis únicas (Rubens, Rembrandt, Doré, Tissot, Fugel, Hoecke, Israëls, fotos Matson de Belém e Elá). Duplicatas agrupadas (mesma obra = mesma imagem). Total ~52 únicas; meta 75–90. Detalhes: doc do projeto claude/HNC_EP02_ARTE_RODADA6_VISTA_20261209.txt. Próxima: rodada 7 (Figuer-Bibel, Merian, Holbein, Met/Cleveland, LOC). Nada aprovado nem publicado.

## EP2 arte rodada 7 (09/12, vista)
- Achado: série Figuer-Bibel (Rijksmuseum, CC0) cobre 1 Sm 17 em sequência (9 utilizáveis; páginas de livro: recortar a gravura). +4 Wellcome (CC BY, crédito), +4 MET (CC0), +5 fotos Matson de pastores. Total ~74 obras únicas vistas (meta 75–90). Pendentes: conferir duplicatas por ID entre rodadas, recortes, mapa obra→cena→versículo, QA de rostos, alinhamento, render; decisão do dono sobre nudez e proporção de fotos. Doc: claude/HNC_EP02_ARTE_RODADA7_VISTA_20261209.txt. Nada aprovado/publicado.

## EP2: CORREÇÃO da contagem de arte (09/12 18:25)
- As "~74 obras únicas" da rodada 7 estavam infladas por duplicatas entre rodadas. Mapa deduplicado (hnc/ep02_obras.json, repo de render): 50 obras úteis, média 18 s por obra; cenas 1, 2, 5, 9 com poucas obras, cena 6 com sobra. Rodada 8 adicionou Medinet Habu, Lachish (CC0), Qeiyafa, capacete. Meta 60 obras / ~15 s: rodada 9 focada nas cenas pobres. Doc: claude/HNC_EP02_MAPA_OBRAS_E_CORRECAO_20261209.txt. Nada aprovado/publicado.

## EP2 arte rodadas 8 e 9 (09/12 18:55)
- Mapa deduplicado: 56 obras úteis (média 16,2 s/obra) em hnc/ep02_obras.json (repo de render, commit 5287d0b). Cenas 1, 2, 5, 9 ainda pobres; cena 6 com sobra. Busca em holandês no Rijksmuseum rende mais. Decisões do dono pendentes: nudez e proporção de fotos P&B; recomendação: fechar em 56 obras com planos ~16 s e 2.5D lento. Doc: claude/HNC_EP02_RODADAS_8_E_9_20261209.txt. Nada aprovado/publicado.

## AUDITORIA 09/12 (V2.0 universal)
- CORREÇÃO: as "56 obras" do EP2 incluíam 2 com nudez pendente (Rubens, MET DP883330) e 1 com licença incerta (ARTBIBLE-HARPA-1896, agora fora do mapa). Contagem segura: 53 obras utilizáveis (+2 FLAG), ~17 s/obra. Cenas 1, 2, 5, 9 pobres.
- Spec V2.0 integral agora na main do repo de render (docs/MASTER_PRODUCTION_SYSTEM_V2_0.md) e resumo no projeto; docs/11 = regras universais dos longos; gate automático voz/qa_mapa_obras.py + workflow hnc-qa-longo.yml (CI verde); créditos Wellcome (CC BY 4.0) marcados no mapa. Corrigido docs/00 (horários DORES 19:00, FORA 12:00, ORANDO 23:00) e referência quebrada em docs/10.
- Achado aberto: main do repo de render tem ~20 artefatos de run na raiz (C*.jpg, FOLHA_1, mp4, logs); limpeza proposta, sem pressa.
- 09/12 19:00 BRT: DORES 13 publicado no Instagram (job 48356238818, success): https://www.instagram.com/reel/DgvmQYSJbES/ ; gatilho run/instagram.json neutralizado.
- 09/12 19:18: dono decidiu: obras com nudez (Rubens, MET DP883330) FORA do EP2 (status DESCARTADA). Pendente: limite de fotos P&B Matson (proposta <=8).
- 09/12 20:40 EP2 rodadas 10/11: 8 candidatas Met barradas (API: nao PD); Saenredam CC0 em reserva (1Sm 18:6-7, fora do roteiro); 3 refs Rijks nao achadas no Commons. Cena 1 rebalanceada (Elah Tel-Azeka e Sharon realocadas): 3 obras. Mapa: 53 utilizaveis {1:3,2:2,3:7,4:10,5:5,6:14,7:8,8:2,9:2}; 11 fotos P&B (acima do teto 8 proposto: decisao do dono pendente). Cena 5 = 33 s/obra; cenas 2 e 9 ainda pobres.
- 09/12 20:45 dono: NAO aceita fotos P&B no EP2 (8 Matson P&B em RESERVA). Mapa: 45 utilizaveis {1:1,2:2,3:7,4:6,5:5,6:14,7:8,8:1,9:1}; cenas 1, 5, 9 (e 4 no limite) acima de 25 s/obra: precisam de arte nova ou ritmo lento. Regra universal: sem P&B.
- 09/12 21:15 EP2 rodada 12 (NGA CC0 + Cleveland CC0, resolvedor nga em voz/candidatas.py; folha vista): entram Heemskerck x4 (17:31, 17:39-40, 17:43-44, 17:49-51) e Pencz Saul; Tempesta (1Sm 31) e vitral (nudez) descartados; Lorrain e Serwouters em reserva. Mapa: 50 utilizaveis {1:2,2:3,3:7,4:6,5:7,6:14,7:8,8:1,9:2}; sem P&B; avisos: cena 1 (26,9 s/obra) e 4 (25,3 s/obra).
- 09/12 21:25 EP2 QA cheio: Heemskerck 54341 tem soldados nus a esquerda (recorte obrigatorio x>=35%); Pencz ok. Heemskerck 54338/54339/54340 ainda so em miniatura (NAO VERIFICADO em cheio).
- 09/12 21:40 EP2 QA cheio concluido nas 6 obras novas: recortes obrigatorios em NGA-54338 (x>=44%,y>=26%), NGA-54339 (x<=52%), NGA-54341 (x>=35%); NGA-54340 ambigua (couraca anatomica de Golias); Pencz ok. Proximo: QA de rostos/nudez nas obras antigas do mapa (44) e qa_longo.
- 09/12 21:55 EP2 rodada 13: 8 pranchas duplicadas (mesma composicao: Heemskerck NGA = Figuer FIG-149..152 etc.) rebaixadas; FIG-154/SERWOUTERS = 1Sm 18:6-7 e W-V0007111 = 17:54 fora do roteiro; 2 Medinet baixa resolucao. Contagem correta: 37 obras UTILIZAVEIS (nao 50). Cenas 1,3,4,5 acima de 25 s por obra; cena 8 com 1 obra. Falta arte nova (gravura/pintura colorida, sem P&B, sem nudez, 1Sm 17:1-53).
- 09/12 22:30 EP2 rodada 14 (busca Commons, 48 cand.): +4 UTILIZAVEIS (TISSOT-265 c5, LAVAL-BNF c3, MEJANES-MS22 c6, FRANCKEN-1579 c6) = 41; Zoffany/Ford Madox Brown (torso nu) descartados; Caravaggio Viena so com OK do dono; vitral Mariawald (1Sm 18) fora. Cenas 1,4,8 seguem fracas (1: 2 obras, 4: 5, 8: 1); busca Commons genérica rende pouco, proxima: Rijksmuseum/Wellcome/Cleveland por tema (rapaz pastor, Elah, acampamento).
- 09/12 22:50 EP2 rodada 15: +4 UTILIZAVEIS (NGA-39354 Hirschvogel c4; RIJKS-PK-1889-P-10 c5 CC BY 4.0 credito na descricao; FETTI c9; riacho c6) = 45. Fora: Saul harpa (1Sm16), Abisai (26), Mical (19), suicidio (31); cromolitografia com nudez so com OK do dono. Cenas 1 e 8 ainda com 2 e 1 obras.
- 10/12 14:25 FORA 11 publicada no Instagram (permalink https://www.instagram.com/reel/DgxrfCXB6PP/, job 48603053058) para igualar as 4 redes; DORES 14 re-armada 19:00 BRT; criada TRAVA GERAL de sincronia em docs/02_TRAVAS. Falta: auditar YouTube/TikTok/Facebook e armar IG de 11-13/12.
- 10/12 15:00: TikTok refeito com capa da marca e IA ligada: DORES 16 (12/12 19:00), FORA 14 (13/12 12:00), DORES 17 (13/12 19:00); cópias sem capa excluídas. ORANDO 3 duplicado (11/12 23:00) excluído no Facebook, TikTok e YouTube; tarefa IG correspondente desligada. Pendente: conferir capas no YouTube/Facebook, capas novas do ORANDO, IG DORES 14 às 19:00.
- 10/12 16:00: DONO APROVOU (15:32) as capas ORANDO 4 e 5 no estilo ORANDO (foto real + titulo dourado; regra em docs/02). Aplicadas: TikTok O4 13/12 23:00 e O5 15/12 23:00 excluidos e reagendados com capa nova + IA ligada (conferido na lista); YouTube: miniaturas trocadas nos dois agendados (Alteracoes salvas); Facebook: O4 e O5 cancelados e reagendados (video_ids 1170408082585397 e 2035289517123783), capa enviada por API (success). Cloudinary: o4-capa-cc68a069f8, o5-capa-bc58ff7359. NAO VERIFICADO: rotulo de IA no Facebook dos dois novos (ligar pela web); capa no Instagram (as tarefas "IG armar ORANDO 4/5" usam a capa nova). Handoff para outra IA: docs/12_HANDOFF_OUTRA_IA.md. Atencao: as tarefas "IG armar ..." do Claude disparam na sessao do Claude; se ela acabar, a outra IA deve armar o Instagram (run/instagram.json e run/orando.json modo ig) 5,5 h antes de cada horario.

## 11/12/2026 — Reposição no Instagram
- O dono liberou neste dia uma exceção de horário só para o Instagram, na ordem abaixo. Nenhuma outra rede foi alterada.
- FORA DO CONTEXTO 12 — TUDO TEM SEU TEMPO: publicado no Instagram, confirmação da API às 20h44 BRT: https://www.instagram.com/reel/Dg079nXgzOH/ (run 48900202254).
- DORES DA VIDA 15 — ONDE A ALMA ENCONTRA ABRIGO: publicado no Instagram, confirmação da API às 20h47 BRT: https://www.instagram.com/reel/Dg08Q8nzvMU/ (run 48900444933).
- Ambos usaram os vídeos e capas cadastrados e o texto de Instagram do pacote oficial; pedido de rótulo de IA incluído. Exibição da capa, das legendas e do selo no app não reverificada visualmente nesta rodada. YouTube, TikTok e Facebook constavam como agendados; publicação nas três não reverificada aqui. Não marcar o lote como publicado nas quatro redes.
- Gatilho do Instagram voltou a `probe`. Não reexecutar esses dois envios.

## 12/12/2026 — Reposição no Instagram
- Autorização específica do dono: repor os dois episódios de 12/12, exclusivamente no Instagram, na ordem 12h → 19h.
- FORA DO CONTEXTO 13 — SEJA FORTE E CORAJOSO: publicado no Instagram às 20h00 BRT (confirmação da API, run 49037406479): https://www.instagram.com/reel/Dg3bp-ahdhB/. Público antes da reposição: YouTube https://www.youtube.com/shorts/qQwe9ylB-U0, TikTok às 12h https://www.tiktok.com/@verbonochao/video/7716990894850854165, Facebook https://www.facebook.com/reel/1605338681610988/.
- DORES DA VIDA 16 — A NOITE DE CHORO: publicado no Instagram às 20h02 BRT (confirmação da API, run 49037567769): https://www.instagram.com/reel/Dg3b7A_hWoO/. Público antes da reposição: YouTube https://www.youtube.com/shorts/nPDHnzX-3v4, TikTok às 19h https://www.tiktok.com/@verbonochao/video/7717731762234756373, Facebook https://www.facebook.com/reel/1515957023732367/.
- Ambos no ar nas quatro redes, na ordem correta; Instagram saiu mais tarde. Horário exato de YouTube/Facebook não reverificado. Capas oficiais enviadas e textos e rótulos de IA verificados diretamente nos dois Reels do Instagram. Gatilho Instagram restaurado para `probe`. Não repetir a reposição.

## 13/12/2026 — reposição do Instagram e preparo do horário das 19h
- FORA DO CONTEXTO 14 — AGRADA-TE DO SENHOR (12h): publicado no Instagram às 16h43 BRT via API, Reel https://www.instagram.com/reel/Dg5p70gBqLS/; run 49154864276 concluído com sucesso. Capa oficial enviada, legenda do pacote e parâmetro de IA aplicado pelo motor. Também conferido no YouTube https://www.youtube.com/shorts/YJ6KxBy7jwQ, TikTok https://www.tiktok.com/@verbonochao/video/7717732475920780565 e Facebook https://www.facebook.com/reel/29952731340978995. Não repetir.
- DORES DA VIDA 17 — QUANDO O CORAÇÃO NÃO ACHA PAZ: programado no Instagram para iniciar o processamento às 19h BRT, sem início antecipado. Run 49155035511, job 151210480478 em andamento. O campo técnico publicar_em foi ajustado para 22:02:30 UTC porque o motor atual começa 150 segundos antes e publica assim que a Meta concluir o processamento. Ainda NÃO confirmado como publicado. Conferir permalink após 19h; não repetir sem verificar o resultado. Nenhuma outra rede alterada nesta sessão.

## 13/12/2026 — nova grade de Shorts e retirada do Orando 04
- Decisão vigente do Borelli para próximos posts: três vídeos curtos por dia (America/Sao_Paulo), FORA DO CONTEXTO 13:00, DORES DA VIDA 18:30 e HISTÓRIAS DA BÍBLIA 22:00. A grade é instrução de planejamento, não confirmação de agendamentos recorrentes nem autorização irrestrita para publicar. A programação já confirmada de DORES 17 em 13/12 continua às 19:00. Não mudar outras versões/horários sem verificar o alvo.
- Pedido específico substituiu a ideia de 00:00: retirado ORANDO COM O VERBO 4 — UMA MÁGOA QUE NÃO PASSA? do horário de 13/12 23:00. YouTube confirmado Privado, sem horário; TikTok retirado da lista de agendados (somente o item O4; o master do Drive não foi excluído); Facebook movido para Rascunhos e não aparece mais no calendário; não havia O4 agendado no Instagram no calendário consultado e run/orando.json segue neutro. ORANDO 05 não alterado. Nenhum novo post deste quadro disparado.
- HISTÓRIAS DA BÍBLIA 01 — JOSÉ DO EGITO: o dono relatou publicação manual no Kwai. O endereço público não foi aferido. Para as quatro redes principais, pedido de 22h com rascunhos em preparação; agendamento ainda não comprovado. Capa oficial do YouTube enviada e salva no rascunho após processamento. Não usar os gatilhos de ORANDO/FORA/DORES para este quadro.

## 13/12/2026 — inventário após conciliação do Drive
- POSTADOS: 28 curtas dos quadros anteriores, mais HISTÓRIAS DA BÍBLIA 01 — JOSÉ DO EGITO (Kwai; não significa 4/4) e o longo HISTÓRIA NO CHÃO 01 — SODOMA E GOMORRA (YouTube).
- ESTOQUE: 8 curtas dos quadros anteriores, mais HISTÓRIAS DA BÍBLIA 02 — O NASCIMENTO DE JESUS e 03 — SIMEÃO E ANA, com masters e capas. Os oito não são fila livre: FORA 10/11, DORES 13/14 e ORANDO 3 ainda requerem conciliar a publicação em todas as redes; DORES 17 e ORANDO 5 têm programação registrada; ORANDO 4 foi retirado do horário e preservado. Não repostar nenhum por inferência.
- Ponto de atenção no Instagram: o código abre o preparo antes da hora e o sucesso do preparo não substitui o horário real nem o permalink. Não alterar nem neutralizar envio autorizado em andamento. Conferir o envio aprovado das 19h e só depois atualizar o estado.

- Ponto de atenção no Instagram: o código abre o preparo antes da hora e o sucesso do preparo não substitui o horário real nem o permalink. Não alterar nem neutralizar envio autorizado em andamento. Conferir o envio aprovado das 19h e só depois atualizar o estado.

## 13/12/2026, noite — preparação para 14/12
- FORA DO CONTEXTO 15 — VIDA EM ABUNDÂNCIA (João 10:10) e DORES DA VIDA 18 — DEUS CUIDA DE VOCÊ (1 Pedro 5:7): roteiros e fontes revisados em versão exata, numeração validada e pré-voo local com 12/12 cenas atribuíveis em cada. A estimativa de duração não é medição do vídeo.
- Iniciada a curadoria de FORA 15; DORES 18 aguarda essa rodada para não disputar a fila ou reutilizar clipes. Nenhuma voz, master, aprovação final ou publicação confirmada.
- Horários de planejamento para 14/12 (Brasília): FORA 15 às 13h e DORES 18 às 18h30, conforme docs/05. O horário legado impresso em EPISODIOS.md não é autorização nem fila ativa.

## 19/12/2026 13:30 — revisão geral das redes (Claude, só leitura; nada publicado, agendado ou excluído)
- YouTube Shorts: 38 publicados + 1 rascunho (HDB03 SIMEÃO E ANA, sem título/data). TikTok: painel diz 38 publicações, 0 rascunhos (consegui ler 37 pelo scroll; 1 NÃO VERIFICADO). Instagram (@verbonochao): 36 reels lidos (perfil diz 37 posts). Facebook: só os 10 mais recentes são visíveis pelo modo listar (limite 10); anteriores NÃO VERIFICADO.
- DIVERGÊNCIAS: (1) ORANDO COM O VERBO 5 — COM MEDO DO AMANHÃ? está no YouTube, TikTok e Facebook (15/12 23:00) e NÃO está no Instagram (o gatilho de armar de 15/12 não foi executado por falta de confirmação do dono após a grade de 14/12). (2) ORANDO 4 — UMA MÁGOA QUE NÃO PASSA? está PÚBLICO só no YouTube (14/12, 4 views); não aparece no TikTok nem no Instagram; Facebook em rascunho segundo docs; docs/01 de 13/12 dizia YouTube Privado. (3) HISTÓRIAS DA BÍBLIA 01 e 02 estão em YouTube, TikTok e Facebook; Instagram tem os dois também; a grade de 14/12 manda só YouTube (não mexido). (4) DORES 1, 2 e 3 têm títulos diferentes entre YouTube, TikTok e Instagram (legado de nov.).
- Tarefas agendadas "IG armar …" do Claude (DORES/FORA/ORANDO) são obsoletas com a grade de 14/12.

## 21/12/2026 20:55 — HISTÓRIA NO CHÃO EP02 (Davi e Golias): rodada 16 de arte (dono escolheu "mais 1 rodada de arte" para cenas 1, 3, 4, 8)
- Busca Commons (leitura, 3 rodadas) + folha de contato (render repo, commit 4ceb3a9). Achado: Bíblia Morgan (MS M.638, iluminuras coloridas, domínio público) cobre 1 Samuel 16–18. Vistas em tamanho real e registradas como UTILIZÁVEIS: fol. 27v (cena 1), fol. 27r (cena 3), fol. 25v e fol. 26r (cena 4). Cada página = 1 imagem (os 4 quadros nunca viram imagens separadas). Ledger com crédito: The Morgan Library & Museum, via Commons.
- Mapa de obras: 49 utilizáveis {1:3, 2:3, 3:6, 4:8, 5:7, 6:10, 7:8, 8:1, 9:3}; `qa_mapa_obras.py` = QA_MAPA_OK, SEM avisos de ritmo (cena 3 = 24,7 s/obra, menor ou igual a 25).
- Reserva (só miniatura, NÃO verificadas em tamanho real): Morgan fol. 26v, 28r, 28v, 29r, 29v, 24v, 25r. Foto do vale de Elá CC BY-SA (Jarvis) em RESERVA_PRECISA_OK_DONO. Descartadas: galpão em ruína, vale com armazéns, flores, Hehab/Aminadab (não são filhos de Jessé), cavaleiro de Zurique, gravura P&B Land and the Book.
- Nada aprovado, publicado ou gasto; sem ElevenLabs. PRÓXIMO PORTÃO (G5): QA de rostos em tamanho real das 49 + alinhamento por palavra das narrações (out/narr_C1..C9.wav, branch gemini-teste) + planos por bloco (hnc/shots_ep02*.json) ANTES de renderizar. Pendências: glossário de pronúncia NÃO VERIFICADO; selo/hash da revisão teológica a regenerar se o texto mudar.

## 21/12 noite — HISTÓRIA NO CHÃO EP02 v2 (documentário): PILOTO cenas 1–2 entregue, NÃO aprovado
- Dono achou a v1 "muito CRU". Decisão do dono: manter **1 obra = 1 vez** (ritmo vem de imagens NOVAS, não de recortes repetidos).
- Render repo: motor ganhou camada premium (cartões de capítulo/título, créditos das obras, contador, textos tipográficos, grade_to "dia que passa", dim) + desenho de som sintetizado (`voz/audio_ep02v2.py`) + `voz/montar_ep02v2.py` + `voz/montar_v2.py` + workflow `hnc-ep02v2.yml` (gatilho `run/ep02v2.json`; saída em branch `piloto-ep02v2`/`final-ep02v2`).
- Obras novas (CC0/PD) na branch `ep02-obras`: ELA-FOTO, AZEKA-FOTO, GATH-FOTO (mapa do sítio), ALEPPO-*, ISAIAS-CH53, SINAI-CRON, PELESET-RELEVO, PULASTI-EVANS, CLE-* (capacete coríntio, calcídico, guerreiros etruscos, espírito assírio). CLE-DAVI-ESCULT é nu: NÃO usar. Met API de busca devolve 410; usar Cleveland/Commons.
- Pendências: dono assistir o piloto e aprovar a direção; depois refazer cenas 3–9 no mesmo padrão. Áudio do piloto só medido (−15 LUFS), não ouvido: NÃO VERIFICADO. Nada publicado/agendado/gasto.

## 23/12 — Drive: sobras antigas arquivadas (autorizado pelo dono, nada apagado)
- Duas áreas do projeto: `VERBO NO CHÃO` (vídeos: ESTOQUE/POSTADOS; aberta a quem tem o link) e `02 - PROJETOS ATIVOS / VERBO NO CHÃO — OPERAÇÃO` (interna, privada). Não colocar material interno na pasta de vídeos.
- Foram para `OPERAÇÃO/99 - ARQUIVO`: fragmento conferido (antes em 99 - TRIAGEM), 2 índices antigos e o calendário de 23–25/11.
- Documento de direção editorial (Magos e Herodes), antes solto na raiz, foi para `OPERAÇÃO/05 - INTELIGÊNCIA EDITORIAL`.

---
# PAINEL docs/01 COMO ESTAVA EM 24/12/2026 18:30 (antes da reorganização pedida pelo dono)
## ESTADO ATUAL — 24/12/2026 (só o que vale agora; tudo que passou está em docs/arquivo/ESTADO_HISTORICO_ATE_20261223.md)

### 1. Ordens do dono em vigor
- **Postagem SUSPENSA** (23/12 06:37). Só volta com liberação explícita. Aprovar vídeo, estilo ou grade não libera.
- **Visual aprovado (23/12 14:55; integração pedida de novo às 17:45):** um motor por quadro, em `motores/`. O visual antigo (pintura em tela cheia) e a paisagem filmada estão BLOQUEADOS no fluxo.
- Nada de edição engessada ou crua: cada episódio varia abertura, câmera, transição, objeto e virada (a trava mede).
- ORANDO COM O VERBO fora da grade. Grade 24–30/12 aprovada em docs/14; reprogramar as datas que passarem.

### 2. Motores
| Quadro | Motor | Episódio inteiro | Capa | Situação |
|---|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` | FORA 17 (RAIZ DE TODO MAL?) | pronta | APROVADO pelo dono (16:17) |
| DORES DA VIDA | `dores_luz` | DORES 20 (O SENHOR É O MEU PASTOR) | pronta | APROVADO pelo dono (23/12 20:08); run 51455463277 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` | HISTÓRIAS DA BÍBLIA 4 (PEDRO NEGOU JESUS) | pronta | APROVADO pelo dono (23/12 21:31); run 51467875021; narração de 14/12 reaproveitada, sem crédito |

### 3. Estoque (Drive ESTOQUE, não publicado)
- Visual novo: FORA 17, DORES 20 e HISTÓRIAS DA BÍBLIA 4 (aprovados; Drive e hospedagem atualizados; versões antigas na subpasta VERSÃO ANTIGA - NÃO POSTAR).
- DORES 18 (DEUS CUIDA DE VOCÊ): refeito em `dores_luz` (run 51482871575), APROVADO pelo dono (23/12 22:43); Drive e hospedagem atualizados, antiga na subpasta.
- DORES 19 (DEUS É O NOSSO REFÚGIO): refeito em `dores_luz` (run 51488986529), APROVADO pelo dono (24/12 12:10); Drive e hospedagem atualizados, antiga na subpasta.
- FORA 15 (VIDA EM ABUNDÂNCIA): refeito em `fora_mesa` (run 51624457779), APROVADO pelo dono (24/12 14:15); Drive e hospedagem atualizados, antiga na subpasta.
- FORA 16 (EIS QUE ESTOU À PORTA): refeito em `fora_mesa`, cor vinho (run 51654672483), APROVADO pelo dono (24/12 18:12); Drive e hospedagem atualizados. Estoque dos motores novos completo: FORA 15, 16 e 17, DORES 18, 19 e 20, HISTÓRIAS 4.
- Execuções vigentes de cada vídeo: `data/linha/<EP>.json` (as citadas acima são as da primeira aprovação, antes da troca de legenda).
- YouTube tem 3 PRIVADOS no visual antigo (FORA 15, DORES 18, FORA 16): não publicar sem decidir a versão.

### 4. Redes
- **24/12: a Meta suspendeu a conta por segurança (acesso suspeito, não conteúdo) às 18:16; o dono informou às 18:28 que recuperou.** Segunda vez em 5 dias (a outra: 19/12). Até o dono liberar: não abrir Instagram nem Facebook por navegador, não rodar `vnc-instagram` nem `vnc-facebook` (nem probe) e não gerar chave nova. IG_TOKEN: NÃO VERIFICADO desde a suspensão; em 19/12 ele caiu (erro 190/460). Grade 24–30/12 vencendo: refazer as datas antes de agendar.
- Instagram e Facebook por workflow; IG_TOKEN vence em 21/02/2027. YouTube e TikTok pelo navegador do PC do dono (Chrome logado).
- Diferenças conhecidas (só ORANDO, fora da grade): Instagram sem ORANDO 4 e 5; TikTok sem ORANDO 4.

### 5. Decisões abertas do dono
1. HISTÓRIAS DA BÍBLIA nas 4 redes ou só no YouTube.
2. (resolvida em 24/12 18:12) FORA 16 aprovado e guardado.
2b. Todas as versões antigas dos sete episódios (15 de legenda baixa e 26 mais antigas) estão na LIXEIRA do Drive, por ordem do dono; somem em 30 dias. As pastas VERSÃO ANTIGA - NÃO POSTAR ficaram vazias.
2c. FORA: cor de fundo alterna por episódio, vídeo e capa (dono, 24/12). FORA 15 = papel, FORA 16 = vinho, FORA 17 = petroleo.
3. Voz ElevenLabs para HISTÓRIAS DA BÍBLIA: a autorização permanente cita DORES, FORA e ORANDO.

### 6. Outros
- **V3 NO MAIN (junção autorizada pelo dono em 24/12 18:08, PR #6, que inclui o #5):** entrada única `python tools/vnc_producao.py`, retomada, 12 cores no FORA, escuta do vídeo final, portão da capa. Relatório, testes e pendências: `docs/21_ARQUITETURA_V3.md`. As 7 cores novas entraram junto. Falta provar com um episódio novo (gasta 1 voz). O ramo `v3-teste` é só laboratório.
- **Linha inteira (24/12):** `docs/20_LINHA_INTEIRA.md`. Testada com o FORA 17: vídeo completo em 13 min sem toque (run 51652586675); plano com defeito parou na prévia (run 51656023265). Falta exercitar: disparo ao fim de uma voz nova, etapa guardar e registro no main.
- Instruções e descrição do projeto no claude.ai atualizadas e conferidas em 23/12.
- HISTÓRIAS 4: o texto tem revisão interna (conferido com ressalvas) e aprovação do dono em 14/12; não houve revisor independente. O canto do galo exige crédito na postagem (campo `posting.credito`, já nas 4 redes).
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1–2 entregue em 21/12, não aprovado. Detalhes no histórico e em docs/10 e 11.
- PR #4 aberto; o conteúdo já está no main. Branches antigas de paisagem sem uso.
