# 20 — LINHA INTEIRA: um gatilho puxa o outro (24/12/2026)
Pedido do dono: terminou um passo, o próximo dispara; qualquer IA consegue tocar. **Entrada única (pessoa, IA ou GitHub): `python tools/vnc_producao.py`** com `iniciar`, `status`, `retomar`, `refazer`, `cancelar`, `validar`, `resultado`.

## Visão geral
| # | Etapa | Quem | O que entra | O que sai | Trava | Gatilho da próxima |
|---|---|---|---|---|---|---|
| 1 | Cadastro e roteiro | IA | pauta (docs/13), regras (docs/05) | `episodes/<EP>.json`, 12 cenas | numeração, 12 cenas | o painel aponta |
| 2 | Teologia e revisão | IA diferente de quem escreveu | roteiro | dossiê e revisão, selados por hash | mudou o texto, cai a revisão | o painel aponta |
| 3 | Som do episódio | IA (raciocínio) e máquina (sorteio e composição) | `tools/vnc_som.py criar <EP>` + `som/INSTRUCOES.md` | `contracts/som_<EP>.json` | SOM_OK: estilo do quadro, porquê por cena, nada repetido | o painel aponta |
| 4 | Plano de montagem | IA | `--pacote` | `contracts/arte_<EP>.json` | PLANO_OK | o painel aponta |
| 5 | Voz | IA (DORES e FORA: autorização permanente, 1 geração, pré-voz OK); **HISTÓRIAS: dono autoriza** | tudo acima OK | `assets/voice/<EP>.mp3` | pré-voz | **dispara a 6 sozinha** |
| 6a | Preparo | máquina | texto, voz, plano | segue ou para com o motivo | portão completo | automático |
| 6b | Prévia | máquina | plano | 36 quadros, capa, recortes | zero avisos | automático |
| 6c | Montagem | máquina | voz, trilha, obras | vídeo, legenda, capa | motor, licença, áudio, capa | automático |
| 6d | Conferência | máquina | vídeo pronto | relatório, folha de quadros, ficha por cena | formato, duração, tela preta; **escuta do vídeo final** (fala omitida, legenda fora do tempo) | automático |
| 6e | Registro | máquina | resultado | `data/linha/<EP>.json` | impressão de texto, voz, plano e capa; versões dos motores; tentativas | avisa que está pronto |
| 7 | Aprovação | **dono assiste** | arte-build | ok ou ajuste | só vale para aquele vídeo | botão, etapa "guardar" |
| 8 | Drive ESTOQUE | máquina | vídeo aprovado | pasta do episódio | mesmo vídeo que foi assistido | docs/18 |

**O plano vem ANTES da voz** (mudou em 24/12). Assim o crédito só é gasto quando o resto já fecha, e a voz pronta vira vídeo sem ninguém apertar nada. Prévia avulsa antes da voz: `run/arte.json` com `"only":"previa"` (tempo estimado). Sem avisos, ela vale para a linha.

## Como apertar
1. https://github.com/BORELLITO/verbo-no-chao-privado/actions/workflows/vnc-linha.yml
2. **Run workflow**, digite o episódio (ex.: E37) e confirme. Para a IA que só faz push: `run/linha.json` {"episodio":"E37","nonce":"<novo>"}.
3. Resultado no resumo da página. Um episódio por vez: a fila do GitHub guarda só um pedido esperando.

## Onde está cada detalhe de edição (fonte única; não copiar para cá)
| Camada | FORA `fora_mesa` | DORES `dores_luz` | HISTÓRIAS `historias_pintura` |
|---|---|---|---|
| Sensação, estrutura, peças, câmera, transições | `INSTRUCOES.md` do motor | idem | idem |
| Decisões do dono e erros que não voltam | `MEMORIA.md` do motor | idem | idem |
| Código e aparência | `motor.js`, `motor.css`, `capa.py` | idem | idem |
| Legenda, logo, grão, som, tempo por palavra | `motores/nucleo/` e regras em `motores/README.md` | igual | igual |
| Contra repetição e montagem engessada | `motores/travas.py` | igual | igual |
| Finais, trilha e mistura | `agents/vnc_endings.py`, `agents/vnc_master_build.py` | igual | igual |

O `--pacote` junta tudo isso na hora, sempre da versão vigente.

## Menor trabalho que falta (a linha decide sozinha)
| O que mudou desde o último vídeo | O que roda |
|---|---|
| nada | nada: avisa que já está pronto |
| texto da postagem | nada |
| só a capa (título, `capa_motor`) | só a capa + conferência; o vídeo montado é reaproveitado (até 60 h) |
| parou depois da prévia aprovada | montagem em diante |
| parou depois da montagem | só a conferência |
| roteiro, voz ou plano | tudo, desde a prévia; aprovação antiga não vale |
| prévia avulsa deste mesmo plano já passou sem avisos | montagem direto: a prévia não se repete (`data/linha/previas/<EP>.json`; 28/12) |
`refazer` ignora essa economia, menos a da prévia avulsa. Pedido repetido (mesmo `nonce`) não roda duas vezes. Linha parada fica **vermelha** no GitHub.

## Se parar
| Estado em `data/linha/<EP>.json` | O que fazer |
|---|---|
| PAROU_NA_PREVIA | ler o log; quase sempre obra, licença ou internet. Rodar de novo |
| PAROU_NOS_AVISOS | abrir o artefato previa-quadros, corrigir o plano, rodar de novo. "Aceitar avisos" só depois de olhar os quadros |
| PAROU_NA_MONTAGEM | ler o log: capa, áudio ou alinhamento da voz |
| PAROU_NA_CONFERENCIA | ler conferencia.txt |
| PRONTO_PARA_ASSISTIR | a IA olha os quadros (no mínimo 1 por segundo) e entrega ao dono. **Não é aprovação** |
| PAROU_NA_CAPA | a capa nova reprovou; o vídeo continua valendo |
| INTERROMPIDA | rodar de novo: continua do último ponto válido |
| BLOQUEADO | mesmo defeito 3 vezes (1 + 2 correções), mesmo com versões diferentes. Corrigir a causa e marcar refazer |
| EM_CRIACAO | falta texto, revisão, plano ou voz: `status <EP>` diz qual |
| CANCELADA | nada dispara; `retomar` reabre |
| FEITO_ANTES_DA_LINHA | não refazer; situação em docs/01 |

**Vídeo FEITO_ANTES_DA_LINHA aprovado agora** (ex.: FORA 16): guardar pelo passo 11 de docs/09, dentro de 3 dias da montagem. **Só a capa mudou depois de guardado:** `so_capa=1` (docs/18), sem prazo e sem tocar no vídeo.

## O que a linha não faz
Não escreve roteiro nem plano (isso é da IA), não gera voz, não gasta, não publica, não agenda, não hospeda no Cloudinary (docs/18) e não aprova. ORANDO e vídeos longos ficam fora: são de outro repositório.
