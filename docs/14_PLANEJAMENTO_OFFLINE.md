# Planejamento de Shorts sem mexer na fila real

## Problema observado em 13/12/2026

O exportador antigo iniciava em novembro, pegava horários vencidos do contrato histórico e escrevia por cima do pacote consumido pelo motor de publicação. Também considerava só três redes quando verificava publicação anterior. Não havia separação nítida entre uma sugestão de horário e uma fila real.

## Candidato

- A grade vigente (Brasília) está declarada para os três quadros: Fora do Contexto às 13:00, Dores da Vida às 18:30 e Histórias da Bíblia às 22:00.
- O exportador produz propostas dos dois quadros que seu contrato conhece. Histórias da Bíblia tem fluxo próprio; declarar 22h não importa ativos, autoriza publicar ou cria agendamento.
- O início é explícito, não pode estar no passado e a saída deve ser nova/vazia e fora do repositório. Arquivos operacionais e gatilhos não mudam.
- As quatro redes aparecem separadas. Sem evidência vira `nao_verificado`. Se já houver publicação ou agendamento parcial no registro, o episódio não ganha horário novo: exige conferência antes de qualquer ação.
- O registro histórico é um insumo incompleto, não prova atual. Rascunhos, status incertos e ausência de links devem ser conferidos nas próprias redes. Sugestões são planejamento e nunca liberam publicação.

Uso depois de autorizado e integrado:

    python tools/vnc_publisher.py --inicio AAAA-MM-DD --saida /tmp/vnc-plano-novo

**Sem uma fila verificada**, a saída lista pendências mas não atribui horários. Para propor horas, passe `--fila-verificada /caminho/fila.json`, com mapa de episódio para as quatro redes (`youtube`, `instagram`, `tiktok`, `facebook`) e estados checados. Horário só é sugerido quando todos estão explicitamente `nao_agendado` e não há registro histórico contrário. Conflito vira `conflito_revisar`. A saída tem CSV e JSON de planejamento. **Não copie esses arquivos para `publicacao/` nem execute workflow a partir deles.**

Validação direcionada: 11 testes passaram, incluindo os horários vigentes, a recusa de saída sobre arquivos operacionais, o avanço de um horário já passado para o próximo dia e o tratamento de publicação parcial.
