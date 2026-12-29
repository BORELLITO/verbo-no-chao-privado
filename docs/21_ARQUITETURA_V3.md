# 21 — ARQUITETURA V3: relatório, manual e evidências (24/12/2026)
> Retrato de 24/12/2026 (auditoria e testes daquele dia). Versões vigentes dos motores: docs/22. O que valia como pendência foi exercitado depois: episódios novos do tema ao vídeo, disparo ao fim da voz, `guardar` e registro no main (FORA 20 em diante). Estado de hoje: docs/01.
Pedido do dono: "Prompt Master V3.0" (24/12/2026 17:03). Guia curto: `AGENTS.md`. Aqui fica o detalhe: auditoria, manutenção e evolução.

## 1. Conclusão
- **Funciona:** com texto, plano e voz prontos, um gatilho leva até o vídeo conferido, sem toque. Provado nos três motores (DORES e HISTÓRIAS nesta versão; FORA no run 51652586675, antes dos portões novos).
- **Principal risco restante:** o caminho inteiro de um episódio **novo**, do tema ao vídeo, ainda não rodou de ponta a ponta. Exige gerar voz, e nenhum crédito foi gasto nesta missão.
- **Como iniciar:** dizer a uma IA "produza o próximo vídeo" (`python tools/vnc_producao.py iniciar`).
- **Menor intervenção do dono:** assistir e aprovar. Em HISTÓRIAS DA BÍBLIA, também autorizar a voz.
- **Limite honesto:** o GitHub sozinho não escreve roteiro. Texto, revisão e plano são de uma IA em sessão; o resto continua no GitHub mesmo com a conversa fechada.

## 2. Os três motores: especializações por quadro, não etapas em sequência
| | FORA DO CONTEXTO | DORES DA VIDA | HISTÓRIAS DA BÍBLIA |
|---|---|---|---|
| Motor (versão vigente: docs/22) | `fora_mesa` | `dores_luz` | `historias_pintura` |
| Ideia | Mesa de investigação | Uma luz | Dentro da pintura |
| Entrada | `contracts/arte_<EP>.json` + palavras com tempo + obras | igual | igual |
| Saída | vídeo mudo, efeitos, capa | igual | igual |
| Código | `motores/fora_mesa/` | `motores/dores_luz/` | `motores/historias_pintura/` |
| Consumidor | `agents/vnc_master_build.py` | igual | igual |

Base comum: `motores/nucleo/` (versão em `trava.json`) (tempo por palavra, legenda, logo, som, render, portão da capa). Nenhum motor importa outro.

## 3. Problemas encontrados
| Gravidade | Problema | Causa | Situação |
|---|---|---|---|
| CRÍTICO | Vídeo cortado pela metade era aprovado | a conferência lia a duração do cabeçalho | corrigido: decodifica até o fim |
| ALTO | Capa dos motores sem teste de legibilidade nem de semelhança | o portão antigo só valia para o visual antigo | corrigido: contraste e tamanho medidos na imagem; compara a composição |
| ALTO | Pré-voz não aceitava os motores novos | conferia clipes do visual bloqueado | corrigido no PR #5 |
| ALTO | Fala omitida ou legenda fora do tempo só eram vistas na voz isolada | ninguém conferia o arquivo final | corrigido: `tools/vnc_ouvir.py` |
| ALTO | Linha parada aparecia verde no GitHub | o último passo sempre dava certo | corrigido: fica vermelha |
| ALTO | Interrupção perdia tudo | o registro não rodava em execução cancelada | corrigido: retoma do ponto válido |
| ALTO | Drive guardava uma capa redesenhada, não a assistida | o envio refazia a capa | corrigido |
| MÉDIO | Mudar a capa ou a legenda da postagem derrubava o vídeo inteiro | uma impressão só para tudo | corrigido: impressão por parte |
| MÉDIO | `capa_motor.y` ignorado; mais de 30 parâmetros mortos em 3 planos | sobras do visual antigo, sem aviso | corrigido: `motores/campos.py` reprova |
| MÉDIO | Mesmo erro podia rodar sem fim | sem contador | corrigido: bloqueia na 3ª vez |
| MÉDIO | HISTÓRIAS 5 seria dado a outro tema | roteiro de Davi e Golias só existia no Drive | corrigido: número reservado |
| MÉDIO | Documentos contraditórios (voz, cores, FORA 16, numeração, ordem plano e voz) | textos de datas diferentes | corrigido |
| BAIXO | "VERBO", roxo na logo, tem contraste 1,1 a 1,6 em todo fundo escuro do FORA (inclui petróleo e vinho) | cor da marca | **decisão do dono** |
| BAIXO | `PRIVACIDADE.md` mostra um e-mail de contato num repositório público | página de privacidade | **decisão do dono** |

## 4. Fluxo implementado
```mermaid
flowchart TD
  A[iniciar: tema, número, cor] --> B[Roteiro: IA]
  B --> C[Teologia e revisão: outra IA]
  C --> D[Música] --> E[Plano do motor: IA]
  C --> E
  E --> F{Pré-voz OK?}
  D --> F
  F -->|sim| G[Voz: 1 geração]
  F -->|não| B
  G -->|dispara sozinha| H[Preparo]
  H --> I[Prévia] -->|zero avisos| J[Montagem e capa]
  J --> K[Conferência, escuta e ficha]
  K --> L[Registro]
  L --> M[Dono assiste] -->|aprovou| N[Drive ESTOQUE]
  H -.só a capa mudou.-> O[Só a capa] --> K
  H -.prévia já valia.-> J
  H -.montagem já valia.-> K
  I & J & K -.falhou.-> P[Para, vermelho, com motivo]
```

## 5. Matriz de integração
| Etapa do pedido | Quem executa | Gatilho | Entrada > saída | Revisor | Evidência |
|---|---|---|---|---|---|
| E00 início | `vnc_producao.py iniciar` | pedido | pauta > `data/linha/<EP>.json` | um por vez, pedido repetido | testes `Entrada` |
| E01 curadoria | `data/pautas.json` | E00 | banco > tema livre | não repete referência nem título | testes `Entrada` |
| E02, E03 roteiro e narração | IA | painel | tema > `episodes/<EP>.json` | `vnc_script_review`, `vnc_theology_gate`, revisor independente, selo por hash | T05 |
| E04 voz | `vnc-voice` ou conector + `vnc-ingest-voice` | pré-voz OK | texto > mp3 com sha | alinhamento com dois modelos | produções anteriores |
| E05 arte, cor e montagem | `vnc_cores.py`, `vnc_montagem.py` + IA | E00 | atmosfera > cor e plano | `vnc_cores conferir`, travas | T08 |
| E06 cenas | IA + `motores.travas` | roteiro | plano por palavra falada | repetição, montagem engessada, campos ignorados | T09 |
| E07 visual | `vnc-arte` (prévia) | fim da voz | plano > 36 quadros, recortes, capa | avisos medidos na página | T01, T03 |
| E08 legenda | núcleo + `vnc_align` | montagem | voz > palavras com tempo | tipografia, área segura, escuta final | T01, T05 |
| E09 som | `vnc_master_build` | montagem | voz + trilha + efeitos | `vnc_audio_qa` | T01 |
| E10 capa | `motores/<m>/capa.py` | montagem ou só capa | plano > jpg | contraste, tamanho, área, semelhança | T05, T06 |
| E11, E12 montagem e render | `vnc-arte` | prévia limpa | tudo > mp4 | formato travado | T01, T03 |
| E13 auditoria | `vnc_conferir`, `vnc_ouvir`, `vnc_ficha` | montagem | mp4 > relatório | independente da montagem | T05, T07 |
| E14 entrega | registro; `guardar` | conferência; ok do dono | > PRONTO_PARA_ASSISTIR; Drive | só o vídeo assistido | registro: T01. guardar: pendente |

PRONTO_PARA_ASSISTIR é o "PRONTO_PARA_ENTREGA" do pedido; o nome lembra que falta o dono.

## 6. Agentes e revisores: quem é código, quem é IA
| Responsabilidade | Como | Acionamento comprovado |
|---|---|---|
| Orquestrar, retomar, bloquear | código: `vnc_producao`, `vnc_linha`, `vnc-linha.yml` | T01, T03, T06 |
| Pesquisar, escrever, planejar cenas, direção de arte | IA em sessão, com `--pacote` | episódios de 22 a 24/12 |
| Revisar texto e teologia | código + **outra IA** sem contato com quem escreveu | T05: achou a contradição plantada |
| Cor | código | T08 |
| Continuidade, movimento, repetição | código: `motores/travas.py` | testes a cada push |
| Áudio, legenda, vídeo final | código + Whisper aberto | T01, T05 |
| Capa | código | T05, T06 |
| Aprovação final | **dono**, assistindo | sempre |
`agents/registry.json` e `orchestrator/` são da fase E01: descritivos, **não acionados** por este fluxo.

## 7. Memórias (fonte única de cada uma)
| Memória | Onde | Atualiza quando |
|---|---|---|
| Institucional | `docs/05`, `docs/17`, `CLAUDE.md` | regra nova do dono |
| Editorial | `contracts/vnc_numeracao_v1.json`, `data/pautas.json`, `episodes/*_revisao_independente.json` | cadastro, rejeição (`rejeitada`: motivo) |
| Visual e cinematográfica | `motores/<m>/MEMORIA.md`, `contracts/arte_*.json`, `contracts/vnc_cores_v1.json`, `publicacao/capas_arte/` | cada episódio ou decisão |
| Sonora | `contracts/vnc_voice_policy_v1.json`, `som/` e `contracts/som_<EP>.json` (trilha composta, desde 27/12); `contracts/vnc_trilhas_v1.json` só para vídeo antigo | som assinado antes da voz |
| Técnica | `motores/*/trava.json`, este documento | código mudou |
| Qualidade | `motores/*/MEMORIA.md` (erros que não voltam), `tests/` | defeito corrigido vira teste |
| Execução | `data/linha/<EP>.json`: estado, etapas, versões, tentativas, histórico | a cada execução, pela máquina |
Teste e reprovado não entram no histórico de cor nem de capa. Mídia: Drive. Segredo: só no cofre.

## 8. Cores do FORA DO CONTEXTO
![12 cores na cena e na capa](img/cores_fora.jpg)

`python tools/vnc_cores.py catalogo` mostra HEX, atmosferas, contraste e uso. As sete novas entraram com a junção autorizada pelo dono em 24/12 às 18:08, depois de receber a prancha. A escolha: atmosfera > compatíveis > tira as 2 últimas > pesa pelas menos usadas nas 10 últimas > sorteio que se repete igual na retomada.
DORES (preto e branco com um ponto dourado) e HISTÓRIAS (cor da pintura) **não usam paleta**: é a identidade aprovada em 23/12.

## 9. Perfil de edição (valores vigentes; a fonte é o código)
| | FORA | DORES | HISTÓRIAS |
|---|---|---|---|
| Ritmo | peças a 12 quadros/s, câmera a 30 | contínuo | contínuo |
| Câmera | zoom por estação, giro, foco | aproxima, afasta, desloca; profundidade | pontos na pintura; figura separada |
| Passagens | voo entre estações, volta | fusão, escuro, clarão | fusão, atravessar (até 3), vela |
| Virada | peça cai, laranja entra | amanhece no versículo | foco troca de personagem |
| Limites | 5 estações ou mais; caneta com 2 gestos ou mais | até 2 pinturas chapadas | abre com rosto |
Comum: 1080x1920, 30 quadros/s, 62 a 72 s; legenda 76 px com base em y 1344; som entre −19 e −12 LUFS, pico até −0,5 dB; trilha sem repetir. Cena por cena: `ficha.md` em cada execução.

## 10. Testes de aceitação
| Teste | Esperado | Observado | Estado | Evidência |
|---|---|---|---|---|
| T01 comando único | vídeo completo sem toque | DORES 20 em 16 min 22 s, 64,4 s, −17,8 LUFS; 134 de 139 palavras ouvidas; legenda a 0,06 s; capa idêntica byte a byte à aprovada | PASSOU, da voz pronta em diante | run 51660354336 |
| T02 sessão limpa | outra sessão opera só pelo repositório | achou episódio, etapa, cor e comandos; apontou 21 falhas, as graves corrigidas | PASSOU (IA da mesma família; outro cliente: pendente) | seção 11 |
| T03 interrupção | retoma sem refazer | HISTÓRIAS 4 cancelado após a prévia; a retomada pulou a prévia e fechou em 11 min 7 s; 129 de 129 palavras ouvidas; 69,6 s | PASSOU | runs 51664455275 e 51665042812 |
| T04 duplicados | não roda duas vezes | pedido e nonce repetidos recusados; montagem só com entradas válidas | PASSOU em teste automático; fila do GitHub: um por vez | `tests/test_vnc_producao.py` |
| T05 defeitos | cada um é pego | contradição: revisor reprovou a cena exata; 6 s de fala omitidos: pego; legenda 1,2 s atrasada: pega; capa ilegível: pega nos 3 motores | PASSOU | run 51663760012 e testes |
| T06 versões | texto novo derruba; capa preserva | só a capa: 3 min 51 s em vez de 16 min 22 s | PASSOU | run 51663760016 |
| T07 falhas | nunca viram aprovação | arquivo cortado passava: corrigido; ausente, vazio e voz inválida reprovam | PASSOU após correção | testes |
| T08 cores | 8 situações | todas cobertas; prancha com pinturas reais | PASSOU | run 51660354407 |
| T09 parâmetro aplicado | muda só o que devia | cor, câmera e instante mudam o quadro certo; restaurar devolve o mesmo quadro | PASSOU | `tests/test_motores_render.py` |
| T10 reversão | volta ao que era | reverter a junção devolve a árvore idêntica; nada publicado, nada no Drive | PASSOU em clone isolado | seção 11 |

## 11. O que ainda não foi exercitado
| Pendência | Por quê | Impacto |
|---|---|---|
| Episódio novo do tema ao vídeo | gasta uma geração de voz | é a prova final do comando único |
| Disparo ao fim de uma voz nova, etapa `guardar`, gravação do registro no main | só existem depois da junção no main | cobertos por teste, não por uso real |
| Outra IA (ChatGPT, Gemini) operando | não há esse cliente aqui | instruções prontas, não provadas |
| Roteiro escrito pelo próprio GitHub | exigiria modelo de texto automático; o dono definiu que o roteiro é do Claude | sem IA em sessão, a linha espera |
| Voz e música de ouvido humano | a máquina mede, não sente | o dono ouve ao aprovar |
| Familiaridade das histórias com dado | sem métrica gratuita confiável | marcada como HIPÓTESE |

## 12. Eficiência
| Medido | Antes | Depois |
|---|---|---|
| Trocar só a capa | vídeo inteiro (~16 min) | 3 min 51 s |
| Retomar após a prévia | tudo de novo | pula a prévia (~3 min 20 s) |
| Conferência do vídeo final | não havia escuta | 47 s, sem crédito |
| Créditos de voz e dinheiro nesta missão | — | zero |

## 13. Manual
| Quero | Comando | Pelo GitHub |
|---|---|---|
| Iniciar | `iniciar` | Actions > VNC Linha inteira > Run workflow > `iniciar` |
| Escolher tema | `iniciar --quadro FORA --tema "..."` | campos tema e quadro |
| Status | `status [EP]` | resumo da execução |
| Retomar | `retomar <EP>` | `produzir` com o episódio |
| Resultado | `resultado <EP>` | artefato `arte-build` (3 dias) |
| Cancelar | `cancelar <EP> "motivo"` + parar a execução | Cancel workflow |
| Recuperar falha | `status <EP>` mostra o motivo; corrigir; `retomar` | corrigir e `produzir` |
| Desfazer a V3 | `git revert -m 1 <junção>` | botão Revert do PR |
Todos começam com `python tools/vnc_producao.py`.
