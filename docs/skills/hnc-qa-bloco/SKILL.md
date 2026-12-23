---
name: "hnc-qa-bloco"
description: "Checklist de QA de um bloco ou da sequência do vídeo longo HISTÓRIA NO CHÃO: rostos, repetição, parallax, legenda, sincronia, áudio e direitos."
---

# QA de bloco — HISTÓRIA NO CHÃO

Executar com evidência física (quadros vistos, medições), nunca por suposição.

1. **Rostos**: rodar voz/qa_enquadramento.py hnc/shots_proto_bN.json DIR. Placa ausente = NÃO VERIFICADO. Nenhum plano com pé, roupa ou ombro para baixo.
2. **Repetição**: nenhuma chapa repetida entre blocos; listar repetidas e pedir decisão.
3. **Parallax/2.5D**: conferir no montagem.log que cada chapa diz profundidade: modelo (não gradiente); olhar a folha de contato.
4. **Legenda**: máx. 2 linhas, 42 caracteres, tamanho legível no celular (960x540), sem ponto final, margem inferior ~11%; python voz/teste_legendas.py.
5. **Sincronia**: comparar início de cada palavra do alinhamento com a energia da voz; registrar desvios.
6. **Áudio**: loudness (alvo cerca de -17 a -18 LUFS), sem clipping, trilha sem reiniciar entre blocos.
7. **Direitos**: ledger com fonte, licença exibida e sha256 por obra; nudez em recortes (só rostos).
8. **Resultado**: tabela por bloco com OK / FALHOU / NÃO VERIFICADO, evidência e correção feita; o dono aprova a parte estética assistindo.