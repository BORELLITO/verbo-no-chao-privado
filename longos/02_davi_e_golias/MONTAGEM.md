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
