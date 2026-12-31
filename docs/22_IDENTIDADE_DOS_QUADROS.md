# 22. Identidade dos quadros (ficha única)

> Gerada de `contracts/vnc_identidade_v1.json` por `python -m motores.identidade`. Não editar à mão.

**Ordem do dono:** 25/12/2026 11:21: nunca se perder nem desviar dos estilos visuais durante as produções.

**Regra:** O estilo de cada quadro é o que está aqui e na prancha-modelo. Motor com código diferente do aprovado NÃO monta, a não ser no único episódio aberto em `em_teste`. Só o ok do dono, com a frase dele, muda o aprovado.

**Antes de escrever qualquer plano:** abrir a prancha do quadro, ler esta ficha e as INSTRUCOES do motor. **Antes de entregar:** pôr os quadros do vídeo ao lado da prancha. Se parecer outro quadro, está errado.

## FORA DO CONTEXTO: "Mesa de investigação"
![modelo](img/modelo_FORA.jpg)

- **Motor:** `fora_mesa` v19. Aprovado: 30/12/2026 23:07, FORA 17: "Simplesmente perfeito, quero todos com esse nível de execução e montagem e profissionalismo". Episódio-modelo: `contracts/arte_E37.json`.
- **Sempre igual:** foto em preto e branco com meio-tom, borda branca e fita; tiras de papel rasgado em maiúsculas; caneta vermelha; uma tira laranja por ideia; página de papel com o versículo e marca-texto; legenda em cartão claro, palavra falada em laranja.
- **Muda a cada episódio:** montagem (6, sempre sorteada, nunca igual às 3 últimas): mesa, julgamento, quebra-cabeça, mural, uma pintura só, dossiê; cor de fundo (12 paletas, sorteada); objeto-símbolo; caminho das estações; gesto da caneta; o que cai na virada; trilha.
- **Nunca:** pintura colorida; pintura em tela cheia fora da montagem 'uma pintura só' (sempre em preto e branco com meio-tom); paisagem filmada; fundo sempre branco; tira que repete a legenda inteira; faixa ou mancha escura no alto, atrás da logo (dono, 29/12/2026 21:06); duas tiras coladas em cima da legenda repetindo a fala (dono, 29/12/2026 19:16).
- **Abertura:** padrão aprovado, com trava (INSTRUCOES do motor).

## DORES DA VIDA: "Uma luz"
![modelo](img/modelo_DORES.jpg)

- **Motor:** `dores_luz` v20. Aprovado: 31/12/2026 05:28: "Aprovado, ja vamos aproveitar e ajustar todos videos que não foram atualizados". Episódio-modelo: `contracts/arte_E45.json`.
- **Sempre igual:** mundo em preto e branco frio; um único ponto dourado, sempre no mesmo lugar da tela; a luz amanhece no versículo; pessoa na frente da luz, com profundidade; versículo em letra serifada; o resto em letra lisa; legenda branca, palavra falada em lilás.
- **Muda a cada episódio:** montagem (6, sempre sorteada, nunca igual às 3 últimas): cena a cena, caminhada, uma pintura só, a porta, vitral, de costas; posição da luz a cada episódio; fonte do ouro (água, porta, janela, vela); câmera e passagens; trilha.
- **Nunca:** segunda cor de destaque; papel, tiras ou caneta; tela preta nos primeiros 10 s; rosto escuro demais para o celular; faixa escura no alto por causa da logo (dono, 29/12/2026 21:06).
- **Abertura:** padrão aprovado, com trava (INSTRUCOES do motor).

## HISTÓRIAS DA BÍBLIA: "Dentro da pintura"
![modelo](img/modelo_HISTORIAS.jpg)

- **Motor:** `historias_pintura` v20. Aprovado: 31/12/2026 05:28: "Aprovado, ja vamos aproveitar e ajustar todos videos que não foram atualizados". Episódio-modelo: `contracts/arte_E43.json`.
- **Sempre igual:** pintura em cor plena ou gravura da própria história; câmera que entra na pintura (atravessa a figura na montagem original); nome grande dourado atrás da figura na abertura; legenda branca, palavra falada em dourado; história em terceira pessoa.
- **Muda a cada episódio:** montagem (6, sempre sorteada, nunca igual às 3 últimas): dentro da pintura, galeria, teatro, retábulo, mergulho, profundidade (aprovada em 30/12/2026 no lugar do mosaico, aposentado); figura da abertura e a segunda pintura em que a câmera cai; caminho da câmera; travessias e saídas; sons ligados à cena; trilha.
- **Nunca:** preto e branco com ponto dourado (é do DORES); papel e tiras (é do FORA); personagem de outra história com o nome trocado; faixa escura no alto por causa da logo (dono, 29/12/2026 21:06).
- **Abertura:** padrão aprovado, com trava (INSTRUCOES do motor).

## Igual nos três
Legenda 76 px com base em y 1344, logo novo (selo gravado, 189 px) no topo e medalhão dourado no cartão final, público idoso (letra grande, rosto legível), sem pés, sem nudez, obra de domínio público usada uma vez, final padrão, som do quadro (FORA Investigação, DORES Colo, HISTÓRIAS Cinema bíblico; `som/INSTRUCOES.md`), trilha composta por vídeo e nunca repetida.

## Tela cheia (dono, 30/12/2026 21:33 e 31/12/2026 05:28)
Faz parte da identidade dos três quadros: a pintura ocupa o vídeo inteiro, do topo ao pé, nas seis montagens de cada quadro (no FORA, a mesa é forrada com `estampa`). Modelos aprovados: DORES 20 a 23, FORA 17 a 19, HISTÓRIAS 5 a 7.

## Se precisar mudar um estilo
1. `python -m motores.identidade testar <QUADRO> <EP> "o que muda"` (um por vez). 2. Montar e mostrar o antes e agora. 3. Só com o ok do dono: `aprovar` com a frase dele. Sem ok: `encerrar` e voltar o código.

**Teste aberto agora:** DORES em E51: vitral: janela maior, para a pintura ocupar o video
