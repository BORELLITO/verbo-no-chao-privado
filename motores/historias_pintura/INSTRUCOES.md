# HISTÓRIAS DA BÍBLIA: motor "Dentro da pintura"
**Sensação:** a câmera entra no quadro e a história acontece lá dentro. Cor plena, luz de vela, dourado.
**Ritmo:** abre num rosto, atravessa a figura e sai na cena seguinte; o foco passa de um personagem a outro.

## Estrutura (5 momentos)
Gancho com o nome atrás da figura, escalada, virada, desfecho completo e só então o convite. Pergunta aberta é respondida no próprio episódio.

## Plano
- 1ª cena: `revelar`, com `titulo` e `frente`. O rosto já aparece no primeiro quadro (nunca abrir em preto).
- `foco`: `frente` (figura recortada) + `foco: "S02:rei-0.8"`, instante em que a nitidez vai para o fundo.
- `passeio`: `pontos` [[x, y, zoom], ...] na pintura.
- `saida`: `fusao`; `atravessar` (exige `frente`; até 3 vezes); `vela` (a luz fecha e reabre na cena seguinte: noite, passagem de tempo, virada).
- Câmera por `pontos`: aproximar, afastar e atravessar de lado. A trava reprova 4 cenas seguidas iguais, um movimento em mais de 70% ou uma saída só.
- Capa: sai sozinha (`capa.py`): rosto da abertura com o nome atrás e `title_lines` embaixo. Ajuste fino em `capa_motor`.
- `frente`: limiar, faixa, fecho, apagar, ancora, x0, x1, y0, y1, z0, z1, passa.
- `fogo` (true ou força 0 a 1), `harpa` (notas), `galo` (instante; exige `posting.credito`): som ligado ao que se vê.
- `frente.cheio: true` (com `perto`): barco, casa ou outro objeto inteiriço; o miolo do contorno nunca fica vazado. O contorno tem de estar certo.
- Pintura escura: `luz` na obra ([gama, preto, branco], ex. [.7,.09,.6]) abre a figura sem lavar o fundo.
- `suave: true` na cena: câmera acelera e freia entre os pontos (passar rápido com o rosto pelo logo).
- Rosto entre y 390 e 1000; se encostar no logo, aumentar o zoom com o ponto mais alto (y perto de .28).
- Figura difícil de recortar: `frente.perto` com contorno. Para o foco chegar nítido ao fundo, `desfoque: 0`.
- Capa: se o nome atrás da figura já faz parte do título, usar `capa_motor.linhas` só com o resto (PEDRO + negou Jesus).
- `passagem` e `passagem_em` obrigatórios.

## Montagem (dono, 26/12/2026): sempre sorteada
O estilo é um só (pintura em cor plena, nome dourado atrás da figura, câmera que entra na cena); a MONTAGEM alterna. `montagem` é obrigatória do episódio 67 (id interno) em diante, sorteada por `python tools/vnc_montagem.py escolher <EP>` (o `iniciar` já grava) e nunca igual a nenhuma das 3 últimas. Catálogo: `contracts/vnc_montagens_historias_v1.json`. As cenas são as mesmas (`revelar`, `foco`, `passeio`, `frente`, `pontos`); muda a passagem de uma para a outra. Fora da original não existe `saida` (`vela` e `atravessar` são dela).

| `montagem` | O que é próprio dela | Abertura |
|---|---|---|
| `dentro` | a original | padrão da seção Abertura |
| `galeria` | nada a mais: cada cena é um quadro na parede, na ordem; a última recua e mostra a moldura | nome dentro do primeiro quadro |
| `teatro` | `cortina: true` na cena que vem depois da cortina fechar (2 a 5 no vídeo, contando a S01b, só nas viradas); nas outras, `cenario`: `sobe`, `esquerda` ou `direita` | S01b sempre com cortina |
| `retabulo` | `painel` em toda cena: `esq`, `dir` ou `centro`. Um lado da história em cada painel (filho e pai, Davi e Golias); o centro fica fechado e se abre na virada (depois da S03); mínimo 2 cenas por painel; a última é no centro e a câmera mostra os três | S01 e S01b em painéis diferentes |
| `mergulho` | `olho: [x, y]` em toda cena menos a última: o ponto DA PINTURA em que a câmera entra. Escolher olho, cabelo, sombra, boca de gruta; nunca fundo vazio. O ponto tem de estar visível no fim da cena | `olho` da S01 no rosto |
| `profundidade` | nada obrigatório: a distância sai sozinha da pintura; o fundo muda primeiro e a figura sai por último, inteira. Opcional: `arco: [x, y]` (lado do movimento), `fundura` (força, padrão 1), `nitido` (foco de 0 longe a 1 perto). Preferir pintura com figura clara na frente; gravura ganha sépia sozinha. Monta em até 30 min | nome atrás da figura; perto de 2 s o fundo vira outra cena |
| `mosaico` | APOSENTADA, não usar. `onda: [x, y]` (opcional): de onde a troca começa na tela, de preferência no assunto da fala. Sem `fogo` | as pedras se encaixam em volta do nome |

- Quando evitar, mesmo sorteada: `teatro` em cena de cruz ou luto (soa encenado) e `retabulo` em história sem dois lados. Nesse caso, dizer ao dono e sortear de novo com motivo escrito; nunca trocar em silêncio.
- Título: as montagens já diminuem o nome para caber na moldura; `corpo` continua sendo o da original.
- `python tools/vnc_montagem.py exemplo <EP> <montagem> <arquivo>` converte um plano `dentro` para ver o formato. É ponto de partida.
- Ouro, veludo e parede são desenhados no preparo: nenhuma imagem de terceiros. Capa: segue a da original.

## Não fazer
Nome de personagem em pintura de outra história; repetir obra com recorte diferente; travessia que mostra máscara mal cortada; pés em primeiro plano.

## Abertura (padrão aprovado pelo dono em 25/12/2026, FORA 20)
No TikTok, a maioria saía aos 2 s. Todo episódio novo: (1) quadro 0 já com imagem forte e título ou frase legível, e com câmera em movimento; (2) algo novo na tela antes de 1 s; (3) **troca de imagem perto de 2 s**, na pausa da voz, com som; (4) o fim responde à abertura. Texto na tela só do roteiro ou do título revisado. Muda a ideia a cada episódio: o padrão é o ritmo, não o truque. A conferência mede (`abertura`) e avisa.
Como fazer aqui (v9, APROVADO pelo dono no HISTÓRIAS 9 em 25/12 12:15, com trava): `S01` com `aceso: true` (nome e figura prontos no quadro 0), `frente.sombra: .5` (escurece o fundo para o nome dourado ler) e `saida: atravessar`; logo depois `S01b`, com outra obra e `em: "S01:palavra-0.1"` na pausa da voz. A pessoa abre, o assunto da frase entra em seguida. A capa pode continuar com outra cena: `capa_motor.cena`.

**Som:** estilo Cinema bíblico, trilha composta para as cenas do vídeo (`som/INSTRUCOES.md`, `python tools/vnc_som.py criar <EP>`). A hora de cada efeito sai deste motor; o som é o gravado.

## Topo limpo (dono, 29/12/2026 21:06; vale para os três quadros)
Nada de faixa ou mancha escura no alto para a logo aparecer. Conferido em 29/12: a pintura já vai até o topo e não há faixa. Manter assim. Logo sem leitura: trocar enquadramento ou claridade da cena, nunca cobrir a imagem.

## Capa por montagem (dono, 30/12/2026)
A capa segue `montagem`: dentro (original), galeria (moldura na parede), teatro (cortina), retabulo (arco dourado), mergulho (círculo de luz com a figura saindo dele), profundidade (título à esquerda com filete). `capa_motor.modelo` força outra só com motivo escrito. O nome se ajusta à largura.

## Pintura até o fim da tela (dono, 30/12/2026 15:43 e 17:19, APROVADO no HISTÓRIAS 16)
O dono: "Esse fade preto em baixo, não perde muito espaço aproveitado?". Antes a pintura parava em 69% da altura e 31% da tela ficava preta. Na `profundidade` ela agora cobre os 1920 px, com um escurecido leve no rodapé só para a legenda ler. A legenda não muda de lugar.
Ao escrever o plano, com mais pintura à mostra:
- rosto acima de y 1090 (57% da altura): a legenda fica entre 1165 e 1310. Subir com `caixa` (cortar o alto da pintura) ou com zoom;
- conferir a metade de baixo: pé, bebê sem roupa e decote que antes o preto escondia. Reenquadrar ou trocar a pintura;
- figura que sai inteira: preferir pessoa inteiriça na frente. Conferir cada troca de cena em quadros seguidos, não só o meio da cena (recorte com degrau foi reprovado pelo dono).
As outras montagens ainda usam a altura antiga: levar o formato para elas só com teste e ok do dono.

## Tela cheia nas SEIS montagens (dono, 31/12/2026 05:28)
- Motor v20: a pintura ocupa os 1920 px em todas as montagens (moldura, palco, arco e círculo também crescem) e o pé fica visível. Trava: `tests/test_vnc_dores_tela_cheia.py`.
- Plano novo ou refeito leva `"tela_cheia": 1`. Pés e nudez saem no corte da obra, antes do cadastro.
- Uma pintura por ideia, ligada à fala; o último ponto de cada cena não pode levar cabeça até a logo.
- Capa: figura recortada tem de chegar até a base. Recorte que termina em linha reta reprova. Capa diferente das vizinhas do quadro.
- `profundidade` leva de 29 a 45 min para montar: não é travamento, não cancelar.
- Som: se `vnc_som validar` acusar efeitos iguais aos do episódio vizinho, sortear de novo com outro `--nonce` e validar os vizinhos também.
- Modelos aprovados: HISTÓRIAS 5 (dentro da pintura), 6 (mergulho), 7 (galeria).
