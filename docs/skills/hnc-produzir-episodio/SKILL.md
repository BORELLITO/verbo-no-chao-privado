---
name: "hnc-produzir-episodio"
description: "Produzir um episódio do vídeo longo HISTÓRIA NO CHÃO (quadro VERBO NO CHÃO) do pedido à entrega, com portões, papéis e regras do motor."
---

# HISTÓRIA NO CHÃO — produzir episódio longo

Use só no projeto VERBO NO CHÃO. Não carregar dados de outros projetos.

## Antes de agir
1. Ler no projeto: ESTADO_E_CONTINUIDADE.txt, REGRAS_HNC_MOTOR_V1_20261201.txt, FLUXO_CONTINUO_HNC_V1_20261201.txt.
2. Revalidar o repositório público BORELLITO/historia-no-chao-render (branch main) e os workflows hnc-*.

## Portões (um episódio por vez)
G1 contrato/roteiro por blocos → G2 roteiro + dossiê teológico + revisor independente (subagente separado) → G3 voz (check sem gastar, generate uma vez, alinhamento por palavra) → G4 candidatas de arte e ledger de direitos → G5 planos por bloco + QA de rostos e não repetição ANTES de renderizar → G6 render dos blocos no GitHub (run/proto_bN.json) → G7 QA de quadros, legenda, sincronia, áudio → G8 sequência completa + cartão final (CTA) + capa → G9 entrega no chat e Drive ESTOQUE (dono assiste e aprova) → G10 publicação só com liberação específica.

## Regras fixas do motor
- Legenda v4: Atkinson Hyperlegible Next Bold, branca, sem karaokê, máx. 2 linhas, 42 caracteres, embaixo e centralizada, sem ponto final.
- Rosto visível (terço superior/médio) em todo plano com figuras; nunca só pé ou roupa.
- Nenhuma imagem repetida no vídeo.
- Parallax 2.5D com mapa de profundidade; transições de cinema; sem corte seco gratuito.
- Cartão final de 14 s com logo, CTA e zonas livres para tela final do YouTube.

## Governança
Nunca publicar, agendar, gastar, mesclar ou reexecutar workflow de publicação sem liberação específica do dono. Distinguir implementado / testado / aprovado / publicado; mídia não vista = NÃO VERIFICADO. Nunca mostrar ids internos (E01…): usar QUADRO + número + título. Fechar cada resposta com Onde estamos / Por que este passo / O que melhora / Como confirmo e UM próximo passo prioritário.

## Armadilhas conhecidas
- Não usar sed s/b8/b9/ em workflows (corrompe o SHA de actions/checkout).
- Conflito de rebase em run/proto_bN.json consumido: recriar o arquivo, git add, rebase --continue.
- O canvas da legenda é 2x: conferir tamanho e margem em quadro real.