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
- `fogo`, `harpa` (notas): som ligado ao que se vê. `passagem` e `passagem_em` obrigatórios.

## Não fazer
Nome de personagem em pintura de outra história; repetir obra com recorte diferente; travessia que mostra máscara mal cortada; pés em primeiro plano.
