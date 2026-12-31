# DORES DA VIDA: motor "Uma luz"
**Sensação:** alguém no escuro que ainda não viu a luz. Mundo em preto e branco frio; um único ponto dourado.
**Ritmo:** calmo, com névoa e poeira; nada pula, nada gira. Calmo não é igual: a câmera e as passagens mudam ao longo do episódio.

## Estrutura
1. Pessoa cansada, de costas ou de lado para a luz.
2. A luz aparece disfarçada (janela, vela, lua, fogo, horizonte): a fonte é pintada de ouro.
3. **Versículo:** cena com `verso`; o ponto vira amanhecer. Texto bíblico em letra serifada.
4. Conselho e oração: a luz recua um pouco, mas não some.
5. Última cena: luz plena.

## Plano
- `luz: [x, y]`: posição fixa do ponto na tela o episódio todo (ex.: [790, 470]). Mudar entre episódios.
- `figura`: obra, x, y (onde fica o ponto cx, cy da pintura), larg, z0, z1, gama, claro, `contraluz` (silhueta).
- `janela`: `ponto` [x,y] da fonte na pintura (vai para a posição da luz) e `fonte` [x0,y0,x1,y1], área que ganha ouro.
- `paisagem`: `ponto` na pintura; para respiro.
- `verso: "S03:O"` na cena do versículo. `amanhecer_dur` em segundos.

- `recuo` (0 a 1): a luz enfraquece só nessa cena (ex.: o vale). `base: 1`: a parte de baixo da pintura some no escuro.
- Capa: sai sozinha (`capa.py`), usa a cena do versículo com luz plena e `title_lines`. Trocar a cena com `capa_motor: {"cena": "S05"}`.
- Pintura escura ou figura misturada ao fundo: usar `paisagem`, não `figura`.
- Conta rápida do enquadramento: altura = 1080 × larg × proporção; o topo não pode passar de 0 (ponto y × altura ≥ y da luz). Rosto em y 440 a 620, x por volta de 430.

- **Passagem (`entra`)**: `fusao`; `escuro` (o mundo apaga e sobra só o ponto de luz: antes do versículo ou de um momento pesado); `clarao` (a luz toma a tela: alívio, chegada). Usar pelo sentido, 2 ou 3 especiais por episódio.
- **Câmera:** aproximar (`z0` < `z1`), afastar (`z0` > `z1`), lado (`dx`/`dy` na paisagem, `x1` na figura). A trava reprova 4 cenas seguidas iguais, um movimento em mais de 70% do vídeo ou uma passagem só.

- **Profundidade (`perto`)**: contorno aproximado da pessoa na pintura (pontos 0 a 1, depois da `caixa`). O motor recorta, põe a luz atrás dela e a faz andar mais que o fundo (`prof`, padrão 2,1). `macio: true` para pintura quase preta. No máximo 2 paisagens sem `perto` por episódio.
- `raios: 1`: raios suaves saindo da luz; só no versículo e nos momentos de alívio.
- Conferir placas_3 da prévia (recortes ampliados): borda quadrada, halo escuro ou membro cortado = refazer o contorno ou tirar o `perto`. A figura cresce com `prof`: a cabeça não pode subir até a logo.

- **`margem`** [esq, topo, dir, base] em fração da pintura: aumenta a parede ou o céu, desfocados, para pôr a pessoa ao lado da luz sem cortar a cabeça nem encostar no logo. Só onde a borda é lisa; tirar antes a moldura com `caixa`.
- **`silhueta`** (limite de claridade, 80 a 120) junto com `perto`: recorta árvore, rocha ou gente de costas contra céu claro, guardando galho e cabelo. O contorno deve ir até as duas laterais e a base; se parar no meio do chão, aparece um bloco borrado.
- **Pintura que já tem sol** (mar, nascente): a luz do motor soma com a da pintura e lava a cena. Usar `recuo` (.3 a .7), que afasta a luz naquele trecho.

## Montagem (dono, 26/12/2026): sempre sorteada
O estilo é um só (preto e branco, um ponto dourado fixo, amanhecer no versículo); a MONTAGEM alterna. `montagem` é obrigatória do episódio 67 (id interno) em diante, sorteada por `python tools/vnc_montagem.py escolher <EP>` (o `iniciar` já grava) e nunca igual a nenhuma das 3 últimas. Catálogo: `contracts/vnc_montagens_dores_v1.json`. As cenas são as mesmas de sempre (`paisagem`, `janela`, `perto`, `recuo`, `raios`); muda o que segue:

| `montagem` | O que é próprio dela | Abertura |
|---|---|---|
| `cenas` | a original | padrão da seção Abertura |
| `caminhada` | `rumo` em cada cena (`direita`, `esquerda`, `sobe`, `desce`): a câmera anda de uma pintura para a outra; variar o rumo pelo sentido (subir no alívio, descer no vale). `entra` escuro ou clarão continuam valendo por cima | S01 acesa e S01b já é a primeira caminhada |
| `pintura` | uma obra só: todas as cenas `tipo: "detalhe"`, mesma `obra` e mesmo `grupo`, com `ponto` [x,y] na obra, `zoom` (1 a 3), `tela` [x,y] onde o ponto aparece, `abre` (0 escuro, 1 aberto) e `brilho` (1.6 em detalhe escuro). `vai: [{"em", "ponto", "zoom", "abre", "dur"}]` move no meio da fala. Antes do versículo `abre` até .35; no versículo vai a 1 e revela quem já estava na obra; no fim, zoom até 1.35 | rosto iluminado; S01b em outro detalhe |
| `porta` | S01 `tipo: "porta"`: pintura com porta, `vao` [x0,y0,x1,y1] da porta na obra, `ponto` (cai na posição da luz, DENTRO do vão), `larg`, `dobradica: "esquerda"` se precisar, `folha: false` se a porta já está aberta; pessoa diante dela com `contorno`, `silhueta` ou `macio`, `centro`, `base_pessoa`. `fora: true` = visto pelo vão; sem ele, já do lado de dentro. S02 costuma ser `fora`; a última cena é sempre `fora` | S01b sem `entra`: aparece quando a folha abre |
| `vitral` | `vitral: {"forma": "ogiva" ou "redonda" ou "reta", "colunas": 2 ou 4, "linhas": 2 ou 3}` (variar entre episódios). A janela abre no versículo e nas cenas com `aberta: true`; a última é vista pela janela. Rosto no meio de um vidro, nunca atrás da grade | S01 acesa; os vidros trocam na S01b |
| `costas` | `pessoa`: obra, `contorno`, `silhueta` ou `macio`, `centro` [x,y] na obra, `tela` [x,y], `larg`, `base_pessoa`. Ela fica do lado oposto à luz; as cenas são o mundo que ela vê (paisagem, anjo, mar), com o assunto do lado da luz. `sem_pessoa: true` quando o rosto da cena precisa aparecer inteiro (até metade do vídeo) | piscar na S01b: o mundo já é outro |

- Obra da `porta` e da `pessoa` conta como obra usada: nunca volta em outro episódio. Procurar interiores com porta (Ilsted, Hammershøi, Holsøe) e figuras de costas (Friedrich, Hammershøi).
- `pintura`: obra grande (3000 px ou mais), em pé, com 6 detalhes ou mais que a fala cite e alguém que só se revele no versículo. Sem pés nem nudez em nenhum ponto.
- `base_pessoa`: altura em que a pessoa some no escuro, sempre ANTES dos pés.
- `python tools/vnc_montagem.py exemplo <EP> <montagem> <arquivo>` converte um plano `cenas` para ver o formato. É ponto de partida: rumo, detalhes e virada são sempre próprios do episódio.
- Capa: `pintura` usa a obra aberta e `costas` leva a pessoa junto; as outras seguem a cena do versículo (ou `capa_motor.cena`).

## Não fazer
Mesma imagem em várias cenas sem motivo na fala (dono, 28/12): `pintura` e `costas` mostram uma obra o tempo todo por natureza; se sair uma delas e o texto não pedir, trocar `montagem` em `data/linha/<EP>.json` por outra das livres, com `motivo` escrito (como no DORES 35), e avisar o dono.
Segunda cor de destaque; cabeça atrás da logo; rosto ilegível de tão escuro (a prévia tem de ser lida no celular); prometer cura ou solução.

## Abertura (padrão aprovado pelo dono em 25/12/2026, FORA 20)
No TikTok, a maioria saía aos 2 s. Todo episódio novo: (1) quadro 0 já com imagem forte e título ou frase legível, e com câmera em movimento; (2) algo novo na tela antes de 1 s; (3) **troca de imagem perto de 2 s**, na pausa da voz, com som; (4) o fim responde à abertura. Texto na tela só do roteiro ou do título revisado. Muda a ideia a cada episódio: o padrão é o ritmo, não o truque. A conferência mede (`abertura`) e avisa.
Como fazer aqui, sem quebrar a calma (v13): `S01` com `aceso: true` (não nasce escura), `z0` 1.2 para `z1` 1.02; logo depois, `S01b` = segunda imagem na MESMA fala, com `em: "S01:palavra-0.12"` e `entra: "piscar"` (o mundo apaga por um instante e só o ponto dourado fica). A segunda imagem funciona melhor como `janela`, com ouro na água, porta ou janela. Nada de `escuro` antes dos 10 s: a tela preta no começo convida a sair. APROVADO pelo dono no DORES 23 (25/12 11:21): é o padrão, com trava.

**Som:** estilo Colo, trilha composta para as cenas do vídeo (`som/INSTRUCOES.md`, `python tools/vnc_som.py criar <EP>`). A hora de cada efeito sai deste motor; o som é o gravado.

## Topo limpo (dono, 29/12/2026 21:06; vale para os três quadros)
Nada de faixa ou mancha escura no alto para a logo aparecer. Conferido em 29/12: não há faixa atrás da logo. O escurecimento suave nas bordas faz parte do estilo Uma luz, aprovado; não aumentar. Logo sem leitura: trocar enquadramento ou claridade da cena, nunca cobrir a imagem.

## Capa por montagem (dono, 30/12/2026)
A capa segue `montagem`: cenas (original), caminhada (troncos e título à esquerda), pintura (só um círculo de luz), porta (duas folhas abertas), vitral (janela em ogiva), costas (título à esquerda). Rosto cortado pela porta ou pela janela: `capa_motor.desloca` (px, positivo vai para a direita).

## Pintura até o fim da tela, montagem Cena a cena (dono, 30/12/2026 21:26)
O motor aumenta a pintura em volta do ponto de luz (a luz não sai do lugar) até a base passar de 1920, no máximo 1,5 vez. No plano: rosto acima de y 1090; conferir a metade de baixo, porque o que antes sumia no preto agora aparece. Pés: cortar a pintura acima deles pela `caixa`, com margem de baixo 0, e deixar o motor crescer. Margem escura embaixo só quando a pintura já passa de 1180 e termina em chão. Modelo: DORES 23. As outras montagens ainda não usam: teste e ok do dono antes.

## Tela cheia nas SEIS montagens (dono, 31/12/2026 05:28; vale sobre "As outras montagens ainda não usam", acima)
- Motor v20: a pintura vai até 1920 nas seis montagens, crescendo em volta da luz até 2,1 vezes. O pé só tem um escurecido leve atrás da legenda (até 60%). Trava: `tests/test_vnc_dores_tela_cheia.py`.
- Plano novo ou refeito leva `"tela_cheia": 1`. Pés: cortar a obra acima deles antes de cadastrar (margem de baixo 0) e deixar o motor crescer. Margem escura embaixo não se usa mais.
- Com o crescimento, conferir em cada cena: rosto entre y 300 e 1090, logo fora do rosto, fundo sem borrão, nada cortado em linha reta.
- Uma pintura por ideia, ligada à fala: 16 a 20 imagens em 62 a 72 s. `paisagem` com gente leva `perto`.
- Capa: rosto grande e nítido, diferente das vizinhas do quadro. Imagem clara atrás da letra se resolve com `capa_motor.ajuste.gama` (1.4 a 1.7).
- Modelos aprovados: DORES 20 (porta), 21 (caminhada), 22 (de costas), 23 (cena a cena).
