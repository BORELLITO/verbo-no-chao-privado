# Auditoria da janela de publicação no Instagram — 13/12/2026

**Candidato isolado. Não está em produção.** Escopo: publicação Instagram de Fora/Dores e modo Instagram de Orando. Não altera `run/*.json`, publicação em outras redes, aprovações, mídia, copies ou fila.

## Achados, evidências e correções

| Achado | Evidência | Correção no candidato |
| --- | --- | --- |
| Disparo adiantado | O fluxo antigo usava 150 s de antecedência para iniciar o preparo e, quando o container já estava pronto, enviava o POST sem esperar a hora-alvo. Reproduzido localmente com rede simulada. | Preparo separado do POST; o último portão espera o alvo e revalida a janela. |
| Janela calculada sobre preparo e sem segunda checagem | Processamento e chamadas externas podem consumir a janela. | Medir pelo horário-alvo, validar antes de sondar de novo e imediatamente antes do envio. Preserva a tolerância de 600 s existente; não promete o instante em que a Meta exibirá o Reel. |
| Dois caminhos publicando com regras parcialmente duplicadas | Instagram de Orando tinha outro loop e seu próprio POST. | Sondagem de container e envio passam pelos mesmos portões nas duas rotas. Container já publicado bloqueia nova tentativa no mesmo fluxo. |
| Retorno ruim era ambíguo | POST pode ser aceito e a leitura do link falhar; corpo inesperado também não é prova de que nada saiu. | Distingue sem confirmação de post aceito com recibo pendente; conserva o identificador disponível para consulta; nenhum reenvio automático. |

## Testes sem rede

Reprodução comparativa no código anterior. Suíte direcionada: 15 testes, incluindo janela expirada durante sondagem, Orando, resposta malformada, comprovante sem confirmação e container já publicado. Executar: `python -m unittest discover -s tests -p test_vnc_instagram_espera.py -v`. A documentação da Meta trata o ID devolvido por `media_publish` como a resposta do envio: https://developers.facebook.com/docs/graph-api/reference/shadow-ig-user/media_publish/.

## Antes de integrar

1. Conferir fila e configurações autorizadas, especialmente qualquer compensação antiga de +150 s. Não reaproveitar nem migrar horários automaticamente. A hora configurada passa a ser o alvo real do envio.
2. Não neutralizar gatilhos de jobs com autorização pendente. Não rodar workflow de publicação para testar.
3. Fazer revisão e rodar a suíte na versão de integração. Merge e primeiro teste real exigem as autorizações aplicáveis. Em teste real autorizado, conferir episódio, mídia, horário, link, capa e rótulo.
4. Se a resposta for ambígua, consultar Studio/perfil e o job. Ausência de link no log não justifica repetir. A trava local não é um registro persistente anti-duplicação entre execuções distintas; não prometer deduplicação global.
