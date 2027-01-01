# HISTÓRIA NO CHÃO 2: direção da montagem (proposta de 31/12/2026, NÃO aprovada pelo dono)
Nível pedido pelo dono: documentário premium, acima dos Shorts. Substitui, neste episódio, as ideias de pedras na tela, lista numerada e troca fixa a cada 4 a 6 s.
1. A câmera conta: começa perto e revela (o gigante, depois o rapaz; o rapaz, depois os dois).
2. O corte segue a emoção: 6 a 10 s na espera e na conversa, 1 a 3 s na corrida e na pedra, um respiro longo na resposta.
3. Cor com sentido: gravura em luz quente e baixa para memória e medo; pintura colorida só nos momentos de virada (a corrida, a resposta).
4. Som antes da imagem: vento, tímpano, silêncio de verdade na queda. Trilha composta só para o vídeo.
5. Tela limpa: só legenda branca (v4). Sem selo o tempo todo, sem contador, sem caixas. Marca no cartão do título e no fim.
6. Lugar real, mapa simples do vale e objetos de museu entram uma vez cada, onde o texto pede.
7. Fica fora: golpe final, cabeça cortada, nudez, espada na mão de Davi quando a voz diz "sem espada".
8. Uma obra, uma aparição. Obras já usadas na abertura: HEEMSKERCK-CAO, FRANCKEN (só o exército em fuga, à esquerda), FUGEL, ARTBIBLE-DAVI-RIACHO, FETTI, ARTBIBLE-PASTOR.
Teste: amostra_estilo/abertura/ (cena.py, som.py, cap.json). 37 s, 1920x1080, sem voz. Efeitos do Mixkit baixados na hora, nunca no repositório.
Pendente: decidir o FUGEL no encontro (bloco 7) ou só na abertura; 15 a 20 obras coloridas novas; redistribuir mapa_obras.json pelos blocos novos.

## Abertura v2 (31/12/2026, 17h; resposta ao "muito cru" do dono às 17:12) — TESTE, NÃO APROVADO
- Muda a direção anterior (só pinturas com câmera): entra filmagem real por baixo e por cima da arte. Vale para o vídeo longo; os Shorts não mudam.
- 41 s, sem voz. Ordem: gigante em silhueta contra a tempestade; olhar dele em brasas; Davi correndo com a câmera ao lado; exército em fuga (gravura); encontro (Fugel recortado sobre céu filmado); mão no riacho (água filmada); queda de rosto em terra (1 Sm 17:49) e silêncio; rosto de Davi (Fetti) na pergunta; campo ao sol; título no horizonte.
- Clipes Mixkit usados, todos "Stock Video Free License", não guardados no repositório: 5026, 5028, 1944, 4059, 1962, 1968, 50947, 50951, 4426, 51585. Descartados por licença restrita: 27438, 14899, 9704, 35524, 45298, 47285, 5943.
- Som: trilha composta para as cenas, passos do gigante e da corrida no compasso da imagem, trovão, multidão, rio, silêncio após a queda. -15,8 LUFS, pico -1,3.
- Scripts: `amostra_estilo/abertura_v2/`.

## ESTILO APROVADO PELO DONO (31/12/2026 18:38, "Autorizo") e abertura v3 com voz
- Aprovado: filmagem real + pinturas em camadas (abertura v2) como estilo de montagem do Davi e Golias. Vale para este vídeo longo; os Shorts não mudam.
- Autorizada a voz gratuita (Chatterbox) SÓ da abertura. O resto da narração depende de novo ok do dono.
- Voz: 54 tomadas (6 linhas, 3 intensidades, 3 cada), workflow `hnc-voz-tomadas` no repo do vídeo longo, run 53042606834, ramo `voz-ep02v3-abertura`. Escolhidas: L1_C2, L2_B1, L3_A1, L4_B1, L5_C0, L6_C1 (Whisper médio ouviu todas as palavras certas; timbre entre 93 e 111 Hz). Texto selado sem mudar palavra.
- v3: 41 s; legendas no tempo da fala; "a queda" dita junto com o tombo; pernas de Davi articuladas; estalo de fogo alto demais (v2, 3,8 s) corrigido. Voz 11,5 dB acima da música; -16,1 LUFS, pico -1,9.
- Estado: v3 TESTADA por máquina e vista quadro a quadro; NÃO aprovada pelo dono ainda. Scripts em `amostra_estilo/abertura_v3/`.

## Abertura v4, acabamento (31/12/2026, pedido do dono às 19:21: "Gostei, só falta refinar acabamento, harmonia, sincronia, montagem")
Virou o padrão técnico do vídeo inteiro, se ele aprovar:
- SINCRONIA: tudo na grade de 0,3 s da trilha (cortes, passos do gigante a cada 0,9 s, corrida a cada 0,3 s, tombo em 21,60 s com a batida e o tremor de câmera).
- HARMONIA: trilha em ré menor; o tímpano gravado soa em dó sustenido (138,3 Hz) e estava meio tom fora. Reafinado para ré; graves dos efeitos em ré (73,4 e 36,7 Hz). Voz ganhou ambiente curto.
- COR: uma paleta só (sombra fria, luz âmbar); as brasas vermelhas viraram âmbar.
- PASSAGENS: clarão quente, chicote com borrão dos dois lados do corte, fusões; prato que cresce até o corte.
- NITIDEZ: FUGEL (886 px) e a mão no riacho ampliadas 4x com Real-ESRGAN (BSD-3, workflow `hnc-nitidez` do repo do vídeo longo, ramo `ep02-nitidez`), mescladas com o original para não mudar feições.
- MONTAGEM: rosto de Davi em dois planos (corta para o olhar em "correu para onde ninguém"); Davi parado contra o sol no lugar do campo vazio; título com Davi pequeno e o gigante no horizonte.
- Medidas: -16,1 LUFS, pico -1,8, voz 11,5 dB acima da música. NÃO aprovada pelo dono ainda.

## Abertura v5: a queda refeita (31/12/2026, dono às 19:52 reprovou a queda e o preto da v4)
- REGRA DO DONO para este vídeo: nada de tela preta nem de música que para e volta do nada. Toda virada de cena tem ponte de imagem e de som.
- O dono pediu queda suave e realista. Golias agora é boneco articulado: a pedra acerta (20,7 s), ele cambaleia, os joelhos cedem, o corpo tomba como pêndulo e assenta (22,8 s); a lança cai à parte. Queda de rosto em terra (1 Sm 17:49).
- Ponte: a poeira do tombo sobe, clareia o quadro e o rosto de Davi nasce de dentro dela (fusão de 1,7 s).
- Som: cordas em ré menor atravessam a queda até depois da pergunta; tombo com ataque macio, bronze abafado, terra assentando e cauda longa. Entre 17 e 36 s o som nunca some.
- Duração 42,5 s. NÃO aprovada pelo dono ainda.

## Abertura v6: refeita do zero (31/12/2026, dono às 20:32: "nível amador", "narração horrível, de I.A.")
- ABANDONADO (não repetir): figura recortada colada sobre filmagem, silhueta e boneco articulado (v2 a v5). Causa do aspecto amador.
- NOVO ESTILO, em teste: obra inteira em alta, com relevo estimado (Depth Anything V2, ramo `ep02-relevo`); câmera 3D e luz andam dentro da pintura; objetos reais de museu; nenhuma figura recortada. Cada obra aparece uma vez.
- Planos: elmo coríntio (Cleveland, CC0), Schindler, Goya "O Colosso", Fugel, relevo de Laquis com fundeiros (CC0), Michelangelo na Sistina, Tanzio da Varallo (foto CC BY 3.0: CRÉDITO OBRIGATÓRIO na descrição), Elizabeth Gardner "David the Shepherd", horizonte filmado (Mixkit 1944). Fontes em `amostra_estilo/abertura_v6/obras.json`.
- O elmo é grego e o Colosso não é Golias: uso ilustrativo, não dizer que são.
- Voz: Gemini 3.8 Flash TTS gratuito, voz Enceladus, com direção de ator (workflow `vnc-voz-ator`, ramo `voz-ator`). Gravação inteira, só os silêncios entre blocos cresceram; respiração realçada. Limite de 10 pedidos por dia. Alternativa paga com créditos já existentes: Johnes Bittar, 148 créditos estimados nesta abertura (saldo 2.570 em 31/12), só com ok do dono.
- 40,2 s, -16,1 LUFS, pico -1,7. NÃO aprovada pelo dono ainda.

## ABERTURA v6 APROVADA PELO DONO (31/12/2026 21:21, "Aprovado")
- Vira o padrão do vídeo: obras inteiras com relevo, câmera e luz dentro da pintura, sem recorte; voz Enceladus com direção de ator. Lido como aprovação da abertura com esta voz; os 148 créditos do ElevenLabs NÃO foram gastos.
- Pronto e NÃO disparado: direção de voz dos blocos 2 a 9 (`voz_direcao.py` gera `tools/voz_ator_cenas.json`; 8 pedidos, cabem nos 10 por dia). Disparo: novo nonce em `run/voz_ator.json`, depois das 5h (cota renova) e com o ok do dono.
