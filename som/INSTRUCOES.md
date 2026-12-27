# SOM DOS TRÊS QUADROS (regra do dono, 27/12/2026 17:26)
"Cada quadro deve ter o seu estilo musical, que encaixe com o tema, e cada vídeo deve ter uma trilha sonora diferente." Modelo aprovado: FORA 31. Vale do FORA 31, DORES 31 e HISTÓRIAS 16 em diante. Os aprovados antes ficam como estão.

## Como funciona
A trilha não é mais escolhida num site: é **composta para as cenas do vídeo**, com instrumentos reais gravados (CC0, `assets/instrumentos/`). Os efeitos são gravações reais (Mixkit, baixados na hora). A voz passa por equalização. Tudo se junta na mesa de som (`som/mesa.py`), sem tocar na imagem.

| Quadro | Estilo (não muda) | Conjuntos (sorteados) |
|---|---|---|
| FORA DO CONTEXTO | **Investigação**: pulso firme, assertivo, grave afinado; silêncio no versículo; a dúvida aperta, a verdade abre | cordas, madeira, fagote, pizzicato, metais |
| DORES DA VIDA | **Colo**: um instrumento perto, devagar, sem percussão e sem suspense; tom menor que chega à esperança sem euforia | piano, harpa, violoncelo, órgão, vibrafone |
| HISTÓRIAS DA BÍBLIA | **Cinema bíblico**: conta a história; cresce até a virada e pousa; a cor muda com o lugar | épico, deserto, mar, palácio, casa, noite |

## Raciocínio antes de compor (obrigatório, escrito no contrato)
1. Ler o roteiro inteiro. Em uma frase: **de onde sai e aonde chega a emoção?** Isso é a `ideia`.
2. Achar a virada (a frase que muda tudo). É a única cena `abre` ou `vitoria`. Antes dela a música prepara; depois ela descansa.
3. Para cada cena: o que a pessoa deve sentir AQUI? Escolher a `funcao` e escrever o `porque` com algo da cena, não genérico.
4. O versículo lido é sempre `versiculo`: o pulso para e a voz fica limpa.
5. Contraste é o que prende: depois de `aperto` vem `quieto`; depois de `quieto`, algo que ande. Nunca três cenas seguidas com a mesma função.
6. Luto, culpa, medo: não dramatizar. Em DORES a música acolhe, nunca empurra o choro.
7. HISTÓRIAS: o conjunto pode ser escolhido pelo lugar da história (`--conjunto mar`), desde que não esteja nos 2 últimos. Ambiente (mar, vento, chuva, noite) só onde a cena pede, bem baixo.
8. O fim responde ao começo: `volta` ou `caminho` na S12. `final`: `maior` (paz), `menor` (a pergunta fica), `aberto`.

Funções: `python tools/vnc_som.py estilo`.

## Passo a passo
1. `python tools/vnc_som.py estilo FORA` (o que já foi usado).
2. `python tools/vnc_som.py criar <EP>`: sorteia conjunto, tom, andamento, desenho, melodia, harmonia e efeitos.
3. Editar `contracts/som_<EP>.json`: `ideia`, `funcao` e `porque` das 12 cenas; se precisar, `extras` ({"id":3195,"em":"S06:escreveu+0.55"}) e `ambientes` ({"id":1200,"de":"S04","ate":"S09"}).
4. `python tools/vnc_som.py assinar <EP>` e `validar <EP>` = SOM_OK. Vem ANTES da voz.
5. A montagem compõe e mistura sozinha. Escutar outra versão sem remontar: `vnc_som.py ouvir`.
6. Dono pediu outra música: `sortear <EP> --nonce b` (mantém o raciocínio) ou mudar as funções.

## Travas (pré-voz, painel e montagem)
Conjunto fora dos 2 últimos do quadro; tom diferente do vídeo anterior; melodia nunca repetida nos três quadros; combinação conjunto + tom + desenho nunca repetida; efeitos de papel e caneta diferentes do vídeo anterior; porquê escrito em toda cena; versículo sem pulso; DORES sem percussão. No som pronto: música 9,5 a 15 dB abaixo da voz, abertura e pausas nunca mudas, efeitos discretos; fora disso a montagem para.

## Mesa aprovada (não mexer sem o dono ouvir)
Voz: menos abafado (135 e 280 Hz), mais clareza (3 kHz), −16,6 LUFS. Música: abre espaço só na faixa da voz e só enquanto ele fala; 12 dB abaixo (DORES 12,5; HISTÓRIAS 11,5). Efeito cai no instante do movimento na tela. Final −16 LUFS. Nada de "grave" sintético: o peso vem do tímpano afinado no tom.

## Ampliar o banco
Instrumento: só CC0, gravação por nota, afinação MEDIDA antes de entrar (uma do clarinete veio com o nome errado). Efeito: medir e pôr id + sha em `contracts/vnc_efeitos_v1.json`; o arquivo do Mixkit nunca vai para o repositório (a licença não permite redistribuir).
