# FORA DO CONTEXTO: motor "Mesa de investigação"
**Sensação:** um investigador monta e corrige uma frase sobre a mesa. Papel claro, recorte em meio-tom com borda branca, caneta vermelha, marca-texto laranja.
**Ritmo:** peças a 12 quadros/s, câmera a 30. Cada ideia numa estação; a câmera voa até a próxima. Voltar à primeira estação = virada.

## Estrutura do episódio
1. **Frase popular** montada em tiras, palavra por palavra, sobre um recorte.
2. **Dúvida:** caneta circula, depois risca.
3. **Página:** o versículo inteiro, com karaokê dentro da página e marca-texto no trecho esquecido.
4. **Virada:** volta à mesa; o que estava errado cai, o que faltava entra em laranja. A frase que sobra tem de estar no versículo (`frase_final`, a trava confere).
5. **Desdobramentos:** uma estação por ideia, com 1 recorte e 1 a 3 tiras.
6. **Pergunta final** em laranja, circulada.

## Peças (`elementos` de cada cena)
| `e` | Campos | Uso |
|---|---|---|
| `recorte` | obra, x, y, w, rot, caixa, limiar, apagar | figura recortada; rosto inteiro, sem pés |
| `foto` | obra, x, y, w, rot, caixa | pintura inteira com fita, quando o recorte não fica limpo |
| `tira` | id, texto (MAIÚSCULAS), y, dx, fs, cor `laranja`, em, sai, desce | palavra-chave; y entre 315 e 1128 contando a altura da tira; máximo 3 na tela |
| `pagina` | fs, alt, cena, apos (palavras a pular), linhas, marca, marca_em, ref, ref_em | versículo |
| `caneta` | forma circulo/risco/sublinhado/x/seta, alvo **ou** `caixa` [x,y,w,h] (marca uma palavra dentro da `pagina`), em, dur | marca uma tira; a tira precisa de `z` menor que 50, senão cobre a caneta |
| `etiqueta` | texto, x, y, em | referência bíblica |

**Som por peça (v8, opcional):** `som` multiplica o volume da entrada; `som_sai` põe um grave na saída. Usar só em 1 ou 2 momentos fortes.

`em` aceita `"S05:pão"`, `"S05-0.4"`, `"S12:comando@fim"`. Câmera: `zoom [início, fim]`, `giro`, `foco`.

**Ritmo da última palavra:** a câmera sai 0,4 s antes da cena seguinte; a última tira precisa entrar pelo menos 0,8 s antes do fim da cena, e a caneta 0,5 s, senão ninguém lê. A prévia usa tempo estimado: conferir no vídeo montado.

**Entrada das peças:** ao trocar de estação, a peça nova entra pelo lado OPOSTO ao da estação anterior (`de`: esq/dir/cima/baixo), senão cruza a cena que ainda está na tela. **Capa:** `capa_motor` aceita `x`, `y`, `w`, `rot`, `caixa` e `dx` (deslocamento das tiras do título).

## Montagem (dono, 26/12/2026): sempre sorteada
O estilo é um só; a MONTAGEM alterna. `montagem` é obrigatória do episódio 67 (id interno) em diante, sorteada por `python tools/vnc_montagem.py escolher <EP>` (o `iniciar` já grava) e nunca igual a nenhuma das 3 últimas. Catálogo: `contracts/vnc_montagens_v1.json`. Tudo o que está neste arquivo (peças, áreas, legenda, som, tempo por palavra) vale igual nas seis; muda o que segue:

| `montagem` | `estacoes` | O que é próprio dela | Abertura |
|---|---|---|---|
| `mesa` | `"A": [col, lin]` | a original | padrão da seção Abertura |
| `julgamento` | `"A": {"lado": "dito"}`, `"B": {"lado": "texto", "corte": 742}` | cada estação é uma folha que sobe rasgando a anterior; `lado` troca a cor (o que dizem × o que está escrito); `corte` para a folha no meio e deixa a anterior em cima, para comparar (1 a 4 vezes; peças abaixo de corte+40 e sem foto) | foto na estação de baixo e título na folha com `corte`, com `vai` em `"S01-0.07"` |
| `quebracabeca` | `"A": {}` | cada estação é um papel que encaixa sobre o anterior; o versículo é `quebra` (campos da `pagina`, sem `ref_em`): as linhas chegam rasgadas, junto com a voz | primeira `foto` com `"pedacos": true` |
| `mural` | `[col, lin]`, até 3 × 4 | as fotos já estão presas; o fio vermelho liga na ordem da visita; na última cena `camera.geral: {"em": "S12@fim-1.5", "tira": "id"}` mostra tudo e a tira cresce | `camera.zoom [0.7, 0.7]` com `foco` até 1.0 em 1 s |
| `pintura` | `"A": {"ponto": [x, y], "zoom": 2.5}` | uma obra só: `{"e": "tela", "obra": ..}` na S01, sem foto nem recorte; a câmera viaja entre detalhes; as tiras caem sozinhas na troca; `caneta` com `detalhe` [x0,y0,x1,y1] marca a obra; a última cena mostra tudo (zoom até 1.1) | `zoom [1.16, 1.0]` num detalhe e `vai` para outro perto de 2 s |
| `dossie` | `"A": {}` | pasta com páginas que viram; voltar a uma estação desvira | capa da pasta com foto e título; `vai` abre a pasta perto de 2 s |

- `camera.vai: [{"em", "estacao", "zoom"}]` leva a câmera a outra estação no meio da cena (é assim que a segunda imagem da abertura entra). `estacao` numa peça diz em qual ela mora.
- Em `julgamento`, `quebracabeca` e `dossie`, a ordem da primeira visita é a ordem da pilha. Voltar a uma anterior tira as de cima: usar isso na virada.
- `pintura`: escolher obra grande (3000 px ou mais) com pelo menos 5 detalhes diferentes que a fala cite; nada de pés nem nudez em nenhum ponto; tira nunca em cima da boca ou dos olhos.
- `python tools/vnc_montagem.py exemplo <EP> <montagem> <arquivo>` converte um plano `mesa` em outra montagem, para ver o formato. É ponto de partida: caminho, detalhes e virada são sempre próprios do episódio.

## Cor de fundo (dono, 24/12/2026)
`paleta` obrigatória no plano: uma das 12 de `paletas.json`. Não se escolhe à mão: `python tools/vnc_cores.py escolher <EP> <atmosfera>` sorteia entre as que servem à história, foge das 2 últimas e prefere as menos usadas; `iniciar` já deixa gravada. Quando usar cada uma: `contracts/vnc_cores_v1.json`. Vale para vídeo e capa. Não pode repetir a dos dois episódios anteriores do quadro; a trava confere. Só a cor alterna: legenda, karaokê laranja, tiras e logo seguem iguais em posição e tamanho (nos fundos escuros a logo usa a versão clara).

## Não repetir
Mudar a cada episódio o caminho das estações, o gesto da caneta, a peça que abre e o que cai na virada. A trava compara com os episódios anteriores do quadro.

## Não fazer
Mais de um laranja por ideia; tira repetindo a legenda inteira; paráfrase apresentada como citação (usar etiqueta com a referência, sem aspas); recorte que corta queixo, mão ou topo da cabeça.

## Abertura (padrão aprovado pelo dono em 25/12/2026, FORA 20)
No TikTok, a maioria saía aos 2 s. Todo episódio novo: (1) quadro 0 já com imagem forte e título ou frase legível, e com câmera em movimento; (2) algo novo na tela antes de 1 s; (3) **troca de imagem perto de 2 s**, na pausa da voz, com som; (4) o fim responde à abertura. Texto na tela só do roteiro ou do título revisado. Muda a ideia a cada episódio: o padrão é o ritmo, não o truque. A conferência mede (`abertura`) e avisa.
Como fazer aqui: tiras do título com `em: "S01-0.5"`, câmera com `foco` de zoom 1.1 para 1.0 em 0,75 s, tira laranja em +0,45 s, `foto` nova em `"S01:palavra-0.4"` com `som`, e a antiga com `sai` e `som_sai`.

**Som:** estilo Investigação, trilha composta para as cenas do vídeo (`som/INSTRUCOES.md`, `python tools/vnc_som.py criar <EP>`). A hora de cada efeito sai deste motor; o som é o gravado.

## Desenho das cenas (aprovado pelo dono em 29/12/2026: FORA 28 às 12:28, 23 às 13:54, demais às 15:50; cobrado em 29/12 19:16)
Vale para TODO episódio e para as SEIS montagens, não só para a mesa. Modelo: planos do FORA 17 a 30 (`prototipos/fora_variados_29dez/`). FORA 31 e 32 NÃO são modelo: o 31 ficou com o plano de 27/12 e no 32 só mudou o versículo.
- Cada cena com desenho próprio: close no rosto, imagem de lado com a palavra ao lado, cena larga com a câmera andando, palavra gigante, palavra em cima, cena sem palavra.
- A tira não pode ser uma segunda legenda: a palavra que já está na legenda não se repete colada em cima dela, na mesma foto. Uma tira forte por cena; duas só quando há contraste (PEDRAS / EM PÃES), em lugares diferentes da foto.
- Medida dos aprovados (17 a 30): duas tiras empilhadas junto da legenda em 1 a 4 cenas; palavras da fala repetidas em tira, 20% a 32%. Reprovados por isto: FORA 33, 34 e 35 na primeira versão (4, 6 e 10 cenas; 40%, 37% e 38%).
- Antes de montar: medir isto no plano e pôr a prévia ao lado de um dos 14.
- Trava desde 29/12: `motores/travas.py`, `desenho_das_cenas` (do FORA 33 em diante): no máximo 3 cenas com duas tiras empilhadas junto da legenda, pelo menos 1 cena só com a imagem, até 33% das palavras da fala em tira.
- Lições: em `quebracabeca` e `dossie`, tira coberta por outra folha leva `sai` 0,25 s depois da troca, senão a trava dos ícones a acusa mesmo escondida; duas tiras do lado direito cabem com x 672 a 700 e até 5 letras; em `pintura`, zoom de 1,3 a 1,6 no `foco` tira os pés do quadro (a tira cresce junto: conferir a conta da MEMORIA). Linha inteira: um pedido novo cancela o que está na fila; esperar o anterior começar.

## Topo limpo (dono, 29/12/2026 21:06)
A faixa de lado a lado (até y 370, em `mural` e `pintura`) e a mancha redonda atrás da logo (nas paletas escuras) saíram do motor. No lugar, `#veu`: a silhueta da própria logo, na cor da mesa, com desfoque de 7 a 14 px, só em `mural` e `pintura`; some 0,15 s antes de a logo descer.
- Sem a faixa, o que está no alto APARECE. Olhar o topo de cada cena na prévia: pé, perna cortada, borda branca e fita que antes ficavam escondidos.
- Borda da pintura: fora do quadro (y menor que 0) ou abaixo da logo (y 330 ou mais). Conta: `830 + (y da borda - y do foco) x zoom`.
- Pé que não sai com o enquadramento fica atrás de uma tira em cima da imagem, que entra no começo da cena (`Sxx-0.2`).
- Não voltar com faixa, degradê ou mancha para "dar leitura" à logo: `tests/test_vnc_topo_limpo.py` reprova.

## Mesa forrada (dono, 30/12/2026 23:07, modelo FORA 17)
`{"e": "estampa", "obra": "E37-galhos", "ponto": [.5, .5]}` como primeiro elemento da primeira cena de cada estação: a pintura entra impressa em meio-tom na cor da mesa e cobre a tela inteira, por baixo dos recortes. Campos: `ponto` (centro do corte), `caixa` (corte), `w` (1400; 1760 se a câmera anda para o lado), `forca` (.62).
- Uma pintura diferente por estação, ligada à fala (raiz = galhos, armadilhas = jogadores, dores = naufrágio). Paisagem, interior e natureza-morta funcionam melhor que figura inteira.
- Olhar o terço de baixo: é ali que aparecem pés. Cortar com `caixa` antes dos joelhos.
- A capa usa sozinha a primeira estampa do plano. Gerador de exemplo: `prototipos/melhoria_estoque/gera_f17.py`.

## Mesa forrada em TODO vídeo novo ou refeito (dono, 30/12 23:07 e 31/12/2026 05:28)
- Plano leva `"tela_cheia": 1`; a trava (`motores/travas.py`, `tela_cheia`) reprova estação sem `estampa`. Vale nas seis montagens.
- Câmera da página até z 1.02 para nada encostar na logo; tiras acima de y 900, longe da legenda e sem repetir a palavra dela.
- Modelos aprovados: FORA 17, 18 e 19.
