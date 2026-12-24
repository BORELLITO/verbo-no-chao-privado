# ESTADO ATUAL — 24/12/2026 (só o que vale agora; tudo que passou está em docs/arquivo/ESTADO_HISTORICO_ATE_20261223.md)

## 1. Ordens do dono em vigor
- **Postagem SUSPENSA** (23/12 06:37). Só volta com liberação explícita. Aprovar vídeo, estilo ou grade não libera.
- **Visual aprovado (23/12 14:55; integração pedida de novo às 17:45):** um motor por quadro, em `motores/`. O visual antigo (pintura em tela cheia) e a paisagem filmada estão BLOQUEADOS no fluxo.
- Nada de edição engessada ou crua: cada episódio varia abertura, câmera, transição, objeto e virada (a trava mede).
- ORANDO COM O VERBO fora da grade. Grade 24–30/12 aprovada em docs/14; reprogramar as datas que passarem.

## 2. Motores
| Quadro | Motor | Episódio inteiro | Capa | Situação |
|---|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` | FORA 17 (RAIZ DE TODO MAL?) | pronta | APROVADO pelo dono (16:17) |
| DORES DA VIDA | `dores_luz` | DORES 20 (O SENHOR É O MEU PASTOR) | pronta | APROVADO pelo dono (23/12 20:08); run 51455463277 |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` | HISTÓRIAS DA BÍBLIA 4 (PEDRO NEGOU JESUS) | pronta | APROVADO pelo dono (23/12 21:31); run 51467875021; narração de 14/12 reaproveitada, sem crédito |

## 3. Estoque (Drive ESTOQUE, não publicado)
- Visual novo: FORA 17, DORES 20 e HISTÓRIAS DA BÍBLIA 4 (aprovados; Drive e hospedagem atualizados; versões antigas na subpasta VERSÃO ANTIGA - NÃO POSTAR).
- DORES 18 (DEUS CUIDA DE VOCÊ): refeito em `dores_luz` (run 51482871575), APROVADO pelo dono (23/12 22:43); Drive e hospedagem atualizados, antiga na subpasta.
- DORES 19 (DEUS É O NOSSO REFÚGIO): refeito em `dores_luz` (run 51488986529), APROVADO pelo dono (24/12 12:10); Drive e hospedagem atualizados, antiga na subpasta.
- FORA 15 (VIDA EM ABUNDÂNCIA): refeito em `fora_mesa` (run 51624457779), APROVADO pelo dono (24/12 14:15); Drive e hospedagem atualizados, antiga na subpasta.
- FORA 16 (EIS QUE ESTOU À PORTA): refeito em `fora_mesa`, cor vinho (run 51654672483), APROVADO pelo dono (24/12 18:12); Drive e hospedagem atualizados. Estoque dos motores novos completo: FORA 15, 16 e 17, DORES 18, 19 e 20, HISTÓRIAS 4.
- Execuções vigentes de cada vídeo: `data/linha/<EP>.json` (as citadas acima são as da primeira aprovação, antes da troca de legenda).
- YouTube tem 3 PRIVADOS no visual antigo (FORA 15, DORES 18, FORA 16): não publicar sem decidir a versão.

## 4. Redes
- **24/12: a Meta suspendeu a conta por segurança (acesso suspeito, não conteúdo) às 18:16; o dono informou às 18:28 que recuperou.** Segunda vez em 5 dias (a outra: 19/12). Até o dono liberar: não abrir Instagram nem Facebook por navegador, não rodar `vnc-instagram` nem `vnc-facebook` (nem probe) e não gerar chave nova. IG_TOKEN: NÃO VERIFICADO desde a suspensão; em 19/12 ele caiu (erro 190/460). Grade 24–30/12 vencendo: refazer as datas antes de agendar.
- Instagram e Facebook por workflow; IG_TOKEN vence em 21/02/2027. YouTube e TikTok pelo navegador do PC do dono (Chrome logado).
- Diferenças conhecidas (só ORANDO, fora da grade): Instagram sem ORANDO 4 e 5; TikTok sem ORANDO 4.

## 5. Decisões abertas do dono
1. HISTÓRIAS DA BÍBLIA nas 4 redes ou só no YouTube.
2. (resolvida em 24/12 18:12) FORA 16 aprovado e guardado.
2b. Todas as versões antigas dos sete episódios (15 de legenda baixa e 26 mais antigas) estão na LIXEIRA do Drive, por ordem do dono; somem em 30 dias. As pastas VERSÃO ANTIGA - NÃO POSTAR ficaram vazias.
2c. FORA: cor de fundo alterna por episódio, vídeo e capa (dono, 24/12). FORA 15 = papel, FORA 16 = vinho, FORA 17 = petroleo.
3. Voz ElevenLabs para HISTÓRIAS DA BÍBLIA: a autorização permanente cita DORES, FORA e ORANDO.

## 6. Outros
- **V3 NO MAIN (junção autorizada pelo dono em 24/12 18:08, PR #6, que inclui o #5):** entrada única `python tools/vnc_producao.py`, retomada, 12 cores no FORA, escuta do vídeo final, portão da capa. Relatório, testes e pendências: `docs/21_ARQUITETURA_V3.md`. As 7 cores novas entraram junto. Falta provar com um episódio novo (gasta 1 voz). O ramo `v3-teste` é só laboratório.
- **Linha inteira (24/12):** `docs/20_LINHA_INTEIRA.md`. Testada com o FORA 17: vídeo completo em 13 min sem toque (run 51652586675); plano com defeito parou na prévia (run 51656023265). Falta exercitar: disparo ao fim de uma voz nova, etapa guardar e registro no main.
- Instruções e descrição do projeto no claude.ai atualizadas e conferidas em 23/12.
- HISTÓRIAS 4: o texto tem revisão interna (conferido com ressalvas) e aprovação do dono em 14/12; não houve revisor independente. O canto do galo exige crédito na postagem (campo `posting.credito`, já nas 4 redes).
- HISTÓRIA NO CHÃO EP02 (Davi e Golias, longo): piloto das cenas 1–2 entregue em 21/12, não aprovado. Detalhes no histórico e em docs/10 e 11.
- PR #4 aberto; o conteúdo já está no main. Branches antigas de paisagem sem uso.
