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

## Não fazer
Nome de personagem em pintura de outra história; repetir obra com recorte diferente; travessia que mostra máscara mal cortada; pés em primeiro plano.

## Abertura (padrão aprovado pelo dono em 25/12/2026, FORA 20)
No TikTok, a maioria saía aos 2 s. Todo episódio novo: (1) quadro 0 já com imagem forte e título ou frase legível, e com câmera em movimento; (2) algo novo na tela antes de 1 s; (3) **troca de imagem perto de 2 s**, na pausa da voz, com som; (4) o fim responde à abertura. Texto na tela só do roteiro ou do título revisado. Muda a ideia a cada episódio: o padrão é o ritmo, não o truque. A conferência mede (`abertura`) e avisa.
Como fazer aqui (v9, APROVADO pelo dono no HISTÓRIAS 9 em 25/12 12:15, com trava): `S01` com `aceso: true` (nome e figura prontos no quadro 0), `frente.sombra: .5` (escurece o fundo para o nome dourado ler) e `saida: atravessar`; logo depois `S01b`, com outra obra e `em: "S01:palavra-0.1"` na pausa da voz. A pessoa abre, o assunto da frase entra em seguida. A capa pode continuar com outra cena: `capa_motor.cena`.

**Trilha:** a do quadro, por `python tools/vnc_trilha.py sortear <EP>` (docs/05). Nunca pelo nome da faixa.
