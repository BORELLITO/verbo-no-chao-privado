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

## Cor de fundo (dono, 24/12/2026)
`paleta` obrigatória no plano: uma das 12 de `paletas.json`. Não se escolhe à mão: `python tools/vnc_cores.py escolher <EP> <atmosfera>` sorteia entre as que servem à história, foge das 2 últimas e prefere as menos usadas; `iniciar` já deixa gravada. Quando usar cada uma: `contracts/vnc_cores_v1.json`. Vale para vídeo e capa. Não pode repetir a dos dois episódios anteriores do quadro; a trava confere. Só a cor alterna: legenda, karaokê laranja, tiras e logo seguem iguais em posição e tamanho (nos fundos escuros a logo usa a versão clara).

## Não repetir
Mudar a cada episódio o caminho das estações, o gesto da caneta, a peça que abre e o que cai na virada. A trava compara com os episódios anteriores do quadro.

## Não fazer
Mais de um laranja por ideia; tira repetindo a legenda inteira; paráfrase apresentada como citação (usar etiqueta com a referência, sem aspas); recorte que corta queixo, mão ou topo da cabeça.

## Abertura (padrão aprovado pelo dono em 25/12/2026, FORA 20)
No TikTok, a maioria saía aos 2 s. Todo episódio novo: (1) quadro 0 já com imagem forte e título ou frase legível, e com câmera em movimento; (2) algo novo na tela antes de 1 s; (3) **troca de imagem perto de 2 s**, na pausa da voz, com som; (4) o fim responde à abertura. Texto na tela só do roteiro ou do título revisado. Muda a ideia a cada episódio: o padrão é o ritmo, não o truque. A conferência mede (`abertura`) e avisa.
Como fazer aqui: tiras do título com `em: "S01-0.5"`, câmera com `foco` de zoom 1.1 para 1.0 em 0,75 s, tira laranja em +0,45 s, `foto` nova em `"S01:palavra-0.4"` com `som`, e a antiga com `sai` e `som_sai`.

**Trilha:** a do quadro, por `python tools/vnc_trilha.py sortear <EP>` (docs/05). Nunca pelo nome da faixa.
