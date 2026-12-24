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

## Não fazer
Segunda cor de destaque; cabeça atrás da logo; rosto ilegível de tão escuro (a prévia tem de ser lida no celular); prometer cura ou solução.
