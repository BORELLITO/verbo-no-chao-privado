# 24 — MAPA DE REGRAS (organização de 29/12/2026, pedido do dono às 10:11)
> **Este arquivo só ORGANIZA. Não substitui nem apaga nada.** O texto completo de cada regra continua onde sempre esteve (coluna Fonte). Se algo aqui divergir da fonte, vale a decisão mais nova do dono; corrigir o mapa.

## 1. Como ler
**Ordem de força:** 1º segurança e lei; 2º a decisão mais nova do dono; 3º fidelidade bíblica; 4º estilos aprovados (docs/22); 5º textos mais antigos.
**Situação:** VIGENTE = seguir. SUBSTITUÍDA = guardada como história, não seguir (seção 9).
**Trava:** CÓDIGO = a máquina impede. AVISO = a máquina mede e avisa. MANUAL = depende de quem executa.
**Fontes:** D05 = docs/05; D09 = docs/09 e assim por diante; MEM = memória do projeto no claude.ai.

| Preciso de… | Abrir |
|---|---|
| saber como está hoje | docs/01 e `python tools/vnc_inicio.py` |
| a regra completa do dono | docs/05 |
| produzir um vídeo curto | docs/09, docs/20, docs/22, `motores/<motor>/INSTRUCOES.md` e `MEMORIA.md`, `som/INSTRUCOES.md` |
| guardar, hospedar, mover | docs/18 |
| postar | docs/23 |
| vídeo longo | docs/10 e docs/11 |
| todas as travas, uma a uma | docs/04 e `motores/README.md` |
| o que é histórico | seção 9 daqui e docs/INDICE_DOCS_PROJETO.md |

## 2. Autorizações
| Nº | Regra | Desde | Trava | Fonte |
|---|---|---|---|---|
| A1 | Postar: liberado só para a grade, 1 vídeo por dia, 25/12 a 14/01, nas 4 redes, pelo Chrome do dono. Fora dela, liberação nova | 25/12 16:05 | CÓDIGO no `ensaio`; publicar no navegador é MANUAL | D05, D23 |
| A2 | Nada agendado dentro das redes: o agente posta na hora; o dono não posta nada | 24/12 18:46 | MANUAL | D05, D23 |
| A3 | Voz (Johnes Bittar): DORES e FORA com autorização permanente, uma geração por episódio, só com pré-voz OK | 21/11, revista em 07/12 | CÓDIGO | D05, `contracts/vnc_voice_v1.json` |
| A4 | Voz de HISTÓRIAS: número a número; autorizada até a 20; da 21 em diante, perguntar | 28/12 08:20 | CÓDIGO | D05, `contracts/vnc_voice_v1.json` |
| A5 | Vídeo longo: voz gratuita; perguntar antes de qualquer gasto | 08/12 | MANUAL | D11, MEM |
| A6 | Gastar, apagar, merge, cancelar ou refazer publicação: só com ordem específica | sempre | MANUAL | D05, D17 |
| A7 | Episódio novo de DORES ou FORA: só quando o dono pedir | 23/12 | MANUAL | D05 |
| A8 | **Nunca excluir, só agregar** (memória, instruções, documentos, motores) | 29/12 09:58 | MANUAL | D05, MEM |

**Como A8 convive com docs/01:** o painel mostra só o presente e tem limite de 12 KB (teste automático). O que sai dele vai, por inteiro, para `docs/arquivo/`. Nunca se apaga.

## 3. Forma de trabalho
| Nº | Regra | Trava | Fonte |
|---|---|---|---|
| T1 | Ler memória, instruções e docs/00, 01 e 05 antes de agir; `git pull`; `python tools/vnc_inicio.py` | hook de início | CLAUDE.md, D00 |
| T2 | Um vídeo por vez, até o fim; nada de auditoria, ferramenta ou motor novo sem pedido ou bloqueio real | CÓDIGO na entrada (`vnc_producao.py`); resto MANUAL | D05, D17 |
| T3 | Só este projeto; repositório PÚBLICO: nunca segredo nem dado pessoal | teste de higiene (segredos) | D00, D04 |
| T4 | Falar com o dono por QUADRO + número + título; português, conclusão primeiro, curto, uma instrução manual por vez, com link | MANUAL | D05, MEM |
| T5 | Fechar com: Onde estamos / Por que este passo / O que melhora / Como confirmo + UM próximo passo | MANUAL | D05, D17 |
| T6 | Status, agenda ou estoque: conferir tudo antes de responder (GitHub, Drive e as 4 redes) | MANUAL | MEM |
| T7 | Separar implementado, testado, aprovado e publicado; o que não foi visto ou ouvido = NÃO VERIFICADO | MANUAL | D05, D17 |
| T8 | No fim: docs/01, memória e instruções se houver regra nova, `vnc_neutralizar.py`, push, FIM_OK | `vnc_inicio.py --fim` | CLAUDE.md, D09 |
| T9 | `DECIDE:` = recomendação curta; `DECIDE+:` = com as 3 lentes | skill conselho-vnc | MEM |

## 4. Os três quadros (estilos aprovados: não mudar sem o ok do dono)
| | FORA DO CONTEXTO | DORES DA VIDA | HISTÓRIAS DA BÍBLIA |
|---|---|---|---|
| Estilo | Mesa de investigação | Uma luz | Dentro da pintura |
| Motor | `fora_mesa` v11 | `dores_luz` v16 | `historias_pintura` v10 |
| Imagem | preto e branco em meio-tom, papel, caneta vermelha | preto e branco frio, um ponto dourado | pintura em cor plena |
| Montagens (6, sorteadas) | mesa, julgamento, quebra-cabeça, mural, uma pintura só, dossiê | cena a cena, caminhada, uma pintura só, a porta, vitral, de costas | dentro da pintura, galeria, teatro, retábulo, mergulho, mosaico |
| Catálogo | `contracts/vnc_montagens_v1.json` | `contracts/vnc_montagens_dores_v1.json` | `contracts/vnc_montagens_historias_v1.json` |
| Palavra falada | laranja | lilás | dourado |
| Som | Investigação | Colo | Cinema bíblico |
| Só dele | cor de fundo alterna (12 cores) | luz no mesmo lugar da tela o vídeo todo | história em terceira pessoa |
| Como montar | `motores/fora_mesa/INSTRUCOES.md` | `motores/dores_luz/INSTRUCOES.md` | `motores/historias_pintura/INSTRUCOES.md` |
| Lições aprendidas | `motores/fora_mesa/MEMORIA.md` | `motores/dores_luz/MEMORIA.md` | `motores/historias_pintura/MEMORIA.md` |

**Aposentada (dono, 30/12/2026 08:33):** mosaico, em HISTÓRIAS DA BÍBLIA. Não sortear nem usar; substituta em teste, só entra com o ok dele. Substituta: PROFUNDIDADE, aprovada em 30/12/2026 10:42. A capa segue a montagem (mesma data).
**Pintura até o fim da tela (dono, 30/12/2026 15:43 e 17:19):** sem bloco preto embaixo e sem recorte com degrau na troca de cena. Aprovada na Profundidade (HISTÓRIAS 16). Trava: `tests/test_vnc_montagem.py`. Fonte: docs/05.

## 5. Regras de vídeo (valem para os três)
| Nº | Regra | Desde | Trava | Fonte |
|---|---|---|---|---|
| V1 | Motor do quadro obrigatório; motor diferente do aprovado não monta | 23 e 25/12 | CÓDIGO | D22, `motores/travas.py` |
| V2 | Montagem sempre sorteada, nunca igual às 3 últimas do quadro | 26/12 | CÓDIGO | D05, `tools/vnc_montagem.py` |
| V3 | Cada obra em um único episódio, contando os três quadros; só domínio público ou CC0 | 23/12 | CÓDIGO (museu fora do Commons: à mão) | D04, D05 |
| V4 | Dentro do vídeo a imagem não se repete sem motivo escrito | 28/12 15:36 | CÓDIGO nos episódios novos | D05 |
| V5 | Sem pés e sem nudez; logo fora do rosto | 22/12 | MANUAL, olhando prévia e vídeo | D05, D22 |
| V6 | Abertura: movimento e título no quadro 0, novidade antes de 1 s, troca perto de 2 s, fim responde ao começo | 25/12 | CÓDIGO no plano; AVISO na conferência | D05, D22 |
| V7 | 62 a 72 s; gancho; versículo-âncora inteiro e conhecido; sem promessa milagrosa | 21/11 em diante | CÓDIGO e revisor | D05, D04 |
| V8 | Legenda 76 px, base em y 1344, até 2 linhas; só a palavra falada muda de cor | 24/12 | CÓDIGO e AVISO | D05, `motores/README.md` |
| V9 | Som composto para as cenas, nunca repetido, com o porquê de cada cena (FORA 31, DORES 31 e HISTÓRIAS 16 em diante) | 27/12 17:26 | CÓDIGO | D05, `som/INSTRUCOES.md` |
| V10 | Marca: logo B, selo de 189 px no alto, medalhão dourado no fim; o roxo não volta | 28/12 19:40 | CÓDIGO (digital dos arquivos) | D05 |
| V11 | Texto e teologia: revisor independente, com título final; nunca forjar nem reescrever o selo | 21/11 | CÓDIGO (selo por hash) | D05, D17 |
| V12 | Antes de dizer "pronto": 1 quadro por segundo visto, áudio por máquina, capa no portão | 07/12 | parte CÓDIGO, parte MANUAL | D09 |
| V13 | Aprovação final do vídeo: só o dono, assistindo | sempre | CÓDIGO (guardar exige aprovação) | D05, D20 |
| V15 | Topo limpo: sem faixa nem mancha escura atrás da logo; imagem até o topo; borda da pintura e fita não cruzam a logo | 29/12 21:06 | CÓDIGO no FORA (`tests/test_vnc_topo_limpo.py`); borda e pés: MANUAL na prévia | D05, `motores/fora_mesa/INSTRUCOES.md` |
| V16 | Tira do FORA não é segunda legenda: desenho das cenas dos FORA 17 a 30, nas seis montagens | 29/12 19:16 | CÓDIGO do FORA 33 em diante (`desenho_das_cenas`) | D05, `motores/fora_mesa/INSTRUCOES.md` |
| V14 | Vídeos já aprovados não se refazem sem pedido (abertura, trilha, logo) | 25 e 28/12 | MANUAL | D05 |

## 6. Postagem
| Nº | Regra | Trava | Fonte |
|---|---|---|---|
| P1 | As 4 redes iguais: mesmo vídeo, ordem, capa e rótulo de IA; nunca pular número | CÓDIGO na ordem; resto MANUAL | D02 (travas), D05, D23 |
| P2 | `python tools/vnc_postar.py ensaio` com ENSAIO_OK na hora, senão não publica | MANUAL (o navegador não tem trava) | D23 |
| P3 | Título em MAIÚSCULAS, gancho e não o título do episódio, 1 emoji conforme o tom: 🙏 oração ou bênção, 📖 texto bíblico, 👀 provocativo | MANUAL | MEM |
| P4 | Descrição normal; curta no TikTok e no Instagram, completa no YouTube; 4 hashtags no TikTok; convite para as outras redes | convite: CÓDIGO | MEM, D05, D23 |
| P5 | Sem comentário fixo; YouTube sem aviso aos inscritos | MANUAL | MEM (23/11) |
| P6 | Conferir status real, título e capa em cada rede; rede que falhou se completa antes da próxima | MANUAL | D02 (travas), D23 |
| P7 | Drive: pronto vai para ESTOQUE; com as 4 redes confirmadas, POSTADOS | parte CÓDIGO | D05, D18 |
| P8 | Login caído, verificação ou CAPTCHA: parar e avisar; nunca digitar senha | MANUAL | D23 |
| P9 | Contas do trabalho imobiliário nunca se misturam com o canal | MANUAL | MEM (23/11) |

## 7. HISTÓRIA NO CHÃO (longo)
| Nº | Regra | Fonte |
|---|---|---|
| L1 | 10 a 12 minutos; 1 por semana é a meta dada pelo dono; hoje parado no EP02 | MEM, D01 |
| L2 | Gravuras e pinturas com profundidade; cada obra uma vez, recorte conta como repetição; sem nudez; sem foto em preto e branco | D11 |
| L3 | Rosto visível em todo plano com pessoas | D11, MEM |
| L4 | Legenda v4: branca, sem karaokê, até 2 linhas e 42 caracteres, sem ponto final | D05, MEM |
| L5 | Narração gratuita (Chatterbox) aprovada pelo dono; não refazer por erro visual | D11, MEM |
| L6 | Mix único em −16 LUFS, música sem reiniciar entre blocos | D11 |

## 8. Encerrado
ORANDO COM O VERBO: encerrado pelo dono em 29/12/2026 09:33. Não produzir nem postar; o que está no ar fica (D05).

## 9. Regras SUBSTITUÍDAS (guardadas como história: não seguir)
| Antes | Hoje | Mudou em | Onde o texto antigo ainda aparece |
|---|---|---|---|
| Só paisagem filmada (Mixkit, Wikimedia) | Motores com pinturas e gravuras | 22 e 23/12 | MEM; docs do projeto MOTOR_UNIVERSAL, REGRAS_TRAVADAS, INSTRUCOES_DO_PROJETO; docs/03 |
| Pintura em tela cheia nos três | Um motor por quadro | 23/12 14:55 | MEM |
| Modelo único do DORES 1; finais C, D e E em rodízio | Estilo e montagem do quadro (V1, V2) | 23 e 26/12 | MEM; FINAIS_DE_CINEMA |
| 65 a 70 s | 62 a 72 s | tolerância adotada na revisão | MEM |
| Karaokê lilás em tudo | Cor por quadro (seção 4) | 22/11 | MEM |
| Trilha sorteada de banco pronto | Trilha composta por vídeo (V9) | 27/12 17:26 | instruções do claude.ai; MEM |
| Logo roxo de 210 px | Logo B de 189 px (V10) | 28/12 19:40 | REGRAS_TRAVADAS; MEM |
| 12:00 e 19:00; depois 13:00, 18:30 e 22:00; depois 3 por dia | Grade de 1 por dia, horário sorteado | 25/12 | MEM; docs/12; INSTRUCOES_DO_PROJETO |
| Buffer, API da Meta, armar Instagram por gatilho | Na hora, pelo Chrome do dono (A1, A2) | 25/12 16:05 | docs/02 (fluxo e travas), docs/12, docs/18 seção 4 |
| Claude escolhe tema sozinho e faz merge com testes verdes | A7 e A6 | 23/12 | MEM (21 e 23/11) |
| Voz livre em todos os quadros, inclusive ORANDO | A3, A4 e seção 8 | 24 e 29/12 | MEM; instruções do claude.ai |
| Voz de HISTÓRIAS só até a 10 | Até a 20 (A4) | 25 a 28/12 | instruções do claude.ai |

## 10. Conflitos e lacunas conhecidos em 29/12/2026
| Nº | O quê | Situação |
|---|---|---|
| C1 | As instruções no claude.ai são de 26/12 (trilha sorteada, voz de HISTÓRIAS até a 10, ORANDO na voz, sem marca) | aguarda o ok do dono; adendo pronto na seção 11. **RESOLVIDO em 29/12:** adendo acrescentado no claude.ai com o ok do dono (10:44) |
| C2 | docs/10 cita 53 obras no HISTÓRIA NO CHÃO EP02; a memória cita 45; o registro real tem 49 desde 21/12 | vale o registro `hnc/ep02_obras.json` do repositório de render |
| C3 | docs/10 sugere alternar com fotos preto e branco; o dono vetou em 09/12 | vale L2 |
| C4 | V5, P2 e A8 dependem de quem executa: não há trava de código | anotado; criar trava só com pedido |
| C5 | O e-mail do dono aparece em PRIVACIDADE.md e num arquivo histórico deste repositório público | decisão do dono |
| C6 | As 3 skills da conta foram atualizadas em 29/12; as cópias antigas seguem em `docs/skills/<nome>/SKILL.md` | versão nova ao lado, em `SKILL_20261229.md` |

## 11. Adendo pronto para as instruções do claude.ai (acrescentar no fim, sem tirar nada)
```
## 8. ADENDO DE 29/12/2026 (vale sobre as linhas mais antigas acima)
- NUNCA EXCLUIR, SÓ AGREGAR: memória, instruções, documentos e motores só recebem acréscimo; tirar algo exige ordem minha.
- SOM: trilha COMPOSTA para as cenas de cada vídeo, no estilo do quadro (FORA = Investigação, DORES = Colo, HISTÓRIAS = Cinema bíblico), nunca repetida (som/INSTRUCOES.md). Substitui a trilha sorteada.
- MARCA: logo B; nos vídeos, selo de 189 px no alto e medalhão dourado no fim. O roxo não se usa mais.
- Não repetir a mesma imagem dentro do vídeo sem motivo no contexto; cada pintura aparece em um único episódio.
- Voz de HISTÓRIAS DA BÍBLIA: autorizada até a 20; da 21 em diante, perguntar.
- ORANDO COM O VERBO: encerrado; não produzir, gerar voz nem postar.
- Mapa de todas as regras, vigentes e substituídas: docs/24_MAPA_DE_REGRAS.md do repositório.
```

## 12. Como manter
Regra nova do dono: escrever em docs/05 com data e frase, acrescentar aqui e na memória. Regra que perdeu a validade: não apagar; acrescentar uma linha na seção 9.

## Acréscimo de 30/12/2026, 20:39
- LOGO NOVA mandada pelo dono: `marca/v6/`. Substitui a logo B (28/12) em toda montagem nova. Trava: `contracts/vnc_style_lock_v1.json`. Fonte: docs/05, LOGO NOVA.
- 30/12, 21:33 e 23:07: SEM FADE cobrindo o vídeo e NÍVEL do FORA 17 em todos (docs/05). No FORA, mesa forrada (`estampa`).
- 31/12, 05:28: TELA CHEIA nas seis montagens dos três quadros, motores v20 (DORES e HISTÓRIAS) e v19 (FORA); refazer TODOS os não postados nesse nível, na ordem da grade e depois os de fora dela; cada um vai ao dono antes da troca. Trava: `tela_cheia` em `motores/travas.py` e `tests/test_vnc_dores_tela_cheia.py`. Substitui o que as INSTRUCOES diziam de valer só na Cena a cena.

## Acréscimo de 31/12/2026 12:42 (grade)
- A grade inclui todo o estoque: mais 35 vídeos, 15/01 a 18/02, mesma regra de 1 por dia (docs/14). A liberação de postagem NÃO cresceu com ela: vale até 14/01 (`liberada_ate` em `data/grade_atual.json`; trava em `tools/vnc_postar.py`).
- Regras da grade com trava (31/12, 12:47): sem relógio repetido, 12 min de distância no mesmo quadro, quadro nunca em dias seguidos, número nunca pula, texto e mídia prontos. CÓDIGO: `python tools/vnc_grade.py auditar` e `tests/test_vnc_grade.py`.
- **31/12 13:17: o dono LIBEROU a postagem de 15/01 a 18/02** (35 vídeos, 1 por dia, 4 redes, pelo Chrome dele). A liberação vigente vai de 25/12 a 18/02 e atualiza a regra A1.
