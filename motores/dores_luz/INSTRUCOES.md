# DORES DA VIDA: motor "Uma luz"
**Sensação:** alguém no escuro que ainda não viu a luz. Mundo em preto e branco frio; um único ponto dourado.
**Ritmo:** poucas cenas, fusões lentas, névoa e poeira. Nada pula, nada gira.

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

## Não fazer
Segunda cor de destaque; cabeça atrás da logo; rosto ilegível de tão escuro (a prévia tem de ser lida no celular); prometer cura ou solução.
