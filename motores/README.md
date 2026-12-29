# Motores independentes por quadro (aprovados pelo dono em 23/12/2026)

| Quadro | Motor | Ideia | Estado |
|---|---|---|---|
| FORA DO CONTEXTO | `fora_mesa` | Mesa de investigação | FORA 17 inteiro APROVADO pelo dono (23/12); abertura e trilha novas APROVADAS no FORA 20 (25/12) |
| DORES DA VIDA | `dores_luz` | Uma luz | DORES 20 inteiro APROVADO pelo dono (23/12); abertura e trilha novas APROVADAS no DORES 23 (25/12) |
| HISTÓRIAS DA BÍBLIA | `historias_pintura` | Dentro da pintura | HISTÓRIAS 4 inteiro APROVADO pelo dono (23/12 e 24/12); abertura e trilha novas APROVADAS no HISTÓRIAS 9 (25/12) |

## Como cada motor é formado
- `INSTRUCOES.md`: como montar um episódio. Ler antes de escrever o plano.
- `MEMORIA.md`: decisões do dono, erros já cometidos, versões. Ler antes e atualizar depois.
- `trava.json`: selo do código. Código mudou sem selo novo = teste reprova.
- `motor.js`, `motor.css`, `preparo.py`: o motor. `exemplo.json`: plano que reproduz o estilo aprovado (quando houver).
- `capa.py`: capa no estilo do motor (pronta nos três).
- `nucleo/`: só encanamento comum (tempo por palavra, legenda, grão, som, render). Um motor nunca importa outro.

## Fluxo de um episódio
> Automático desde 24/12: escreva o plano ANTES da voz (`python tools/vnc_linha.py <EP> --pacote`); depois da voz, prévia, montagem e conferência rodam sozinhas (`docs/20_LINHA_INTEIRA.md`). Os passos 4 e 5 abaixo continuam valendo para rodar à mão.

1. Roteiro, teologia, revisão, música e voz: como em `docs/09` (nada mudou).
2. Ler INSTRUCOES e MEMORIA do motor do quadro. Escrever `contracts/arte_<EP>.json` com `motor`, `quadro`, `variacao`, `obras`, `cenas`.
3. `python -m motores.travas plano contracts/arte_<EP>.json` até PLANO_OK.
4. Prévia (1 a 3 min, sem vídeo): `run/arte.json` {"episode":"<EP>","only":"previa","nonce":".."}; `python tools/vnc_extrair_log.py <run_id>`: placas_0 = pinturas com grade; placas_1 = 36 quadros; placas_2 = capa; placas_3 = recortes ampliados. Ler também os `VNC_MOTOR_AVISO` (logo apagada, legenda fora da área, cena parada). Corrigir até ficar limpo.
5. Vídeo: `run/arte.json` {"episode":"<EP>","nonce":".."}. Sai com voz, trilha composta, efeitos, logo, final e QA de áudio.
6. Olhar no mínimo 1 quadro por segundo (3 nas passagens) e só então entregar. Drive, docs/01 e FIM_OK como sempre.

## Travas (valem para os três)
- **Abertura (dono, 25/12/2026):** movimento desde o quadro 0, novidade antes de 1 s e troca de imagem perto de 2 s. Como fazer em cada motor: seção Abertura das INSTRUCOES. A conferência mede e avisa.
- **Som (dono, 27/12/2026):** trilha composta por vídeo, no estilo do quadro, e efeitos gravados: pasta `som/`. Do FORA 31, DORES 31 e HISTÓRIAS 16 em diante a pré-voz e a linha exigem `contracts/som_<EP>.json`. As faixas prontas (`tools/vnc_trilha.py`) ficam só para vídeo antigo refeito.
- **Motor do quadro obrigatório:** plano sem motor, ou com motor de outro quadro, não monta (`travas exigir`, primeiro passo do workflow).
- **Montagem sorteada nos três quadros (dono, 26/12/2026):** seis montagens por quadro, no mesmo estilo, nunca igual às 3 últimas (`tools/vnc_montagem.py`, `contracts/vnc_montagens_v1.json`, `vnc_montagens_dores_v1.json` e `vnc_montagens_historias_v1.json`). `travas exigir` barra plano sem montagem, repetida ou diferente da sorteada.
- **Imagem não se repete no vídeo (dono, 28/12/2026):** obra em mais de uma cena, ou montagem que mostra uma imagem só (`pintura` no FORA e no DORES, `costas`), só passa com `repete`: {"obra": "por que a fala pede"} no plano (do 84, id interno, em diante).
- **Contra montagem engessada:** compara movimento, passagem e ideias da `variacao` dentro do episódio e com os anteriores do mesmo quadro.
- **Parâmetro que o motor não lê reprova** (`motores/campos.py`, 24/12/2026): erro de digitação ou ajuste sem efeito não passa em silêncio.
- **Comparação só com o passado:** episódio novo nunca reprova um antigo aprovado.
- **Medido na página antes de montar:** legenda até 2 linhas e acima dos botões; texto da capa dentro da área e sem cobrir o rosto.
- **Desenho real nos testes:** `tests/test_motores_render.py` abre os três motores no Chrome a cada push.
- Tempo sempre por palavra falada (`"S04:amor"`), nunca em segundos escritos à mão.
- **Posição oficial da legenda (dono, 24/12/2026), igual nos três motores:** 76 px, entrelinha 107, base em y 1344 (576 px de baixo), como nos Shorts antigos, por causa dos ícones dos apps. Fica só em `nucleo.css`; nenhum motor redefine posição ou tamanho. No FORA, tiras e etiquetas terminam até y 1128 e a página do versículo até ~1390.
- **Ícones da direita (24/12/2026):** abaixo de y 800, nenhum texto passa de x 930, nem legenda nem tira (no plano, borda da tira até x 890, por causa do zoom). A montagem mede e avisa.
- Nada importante nos 380 px de baixo; logo novo (selo gravado) 189 px, y 105, 80%, nada fixo por baixo dele; no cartão final vira o medalhão dourado.
- Atkinson na narração; serifada só para texto bíblico. Karaokê só na palavra falada.
- `variacao` obrigatória: objeto-símbolo, abertura, transição e virada próprios de cada episódio (política de conteúdo inautêntico do YouTube).
- Obra só com licença conferida; mesma obra só volta na mesma estação ou no mesmo grupo, e nunca em outro episódio de nenhum quadro (`tools/vnc_obras_repetidas.py`: arquivo, código do museu, autor e título; pinturas diferentes do mesmo tema: olhar as duas e registrar em `contracts/vnc_obras_aceitas_v1.json`).
- Mudou um motor: abrir teste (`python -m motores.identidade testar`), `python -m motores.travas selar <motor> "motivo"`, montar, mostrar ao dono e só com o ok dele `aprovar`. Selar NÃO é aprovar. Mudou o núcleo: rever os três e pedir o ok.
