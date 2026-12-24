# Histórias da Bíblia | Verbo no Chão

> 23/12/2026: produção pelo fluxo central (docs/09), motor `motores/historias_pintura`, quadro `HDB` no cadastro a partir do episódio 4 (refeito). O que segue vale para roteiro, fontes e direitos; a parte de montagem é histórico.
Quadro curto vertical, distinto do formato longo História no Chão. Reaproveitar o motor de gravuras do projeto, não recortar mecanicamente um vídeo longo. O repositório hospeda processo e verificador sem mídia privada, credenciais, links do Drive, contas ou recibos. O material de trabalho e os registros privados ficam no Drive da operação.

## Montagem em camadas (V3)
Antes de montar um episódio novo, consulte [memória editorial](MEMORIA_EDITORIAL.md)
e [fluxo V3 com QA e comando de prévia](MONTAGEM_V3.md). A V3 é específica
deste quadro; não se aplica ao motor central nem modifica entregas anteriores.

## Fluxo de um episódio
1. **Pauta.** Conferir o último número no projeto e no Drive. Abrir uma pasta por episódio, sem duplicar. Anotar passagem bíblica, recorte, candidatos e qualidade da evidência de busca. Não confundir sazonalidade, concorrência e volume.
2. **Roteiro e arte.** Nome da história/personagem no início e na capa. Gancho falado, progressão e desfecho fiel ao texto; não misturar relatos distintos. Planejar função de cada plano, acervo e licença do arquivo realmente usado; novo episódio usa arte pertinente. Legenda de post separada das legendas em tela.
3. **Pré-voz.** Ligar pré-voz e autorização de geração ao hash do roteiro, confirmar direitos da tomada/conta no momento da geração e não comprar nada. Uma geração autorizada por episódio; reutilizar a existente quando couber. Licença não confirmada mantém arquivo privado; não gerar de novo sem liberação.
4. **Produção.** 9:16, 61–65 s já contando o CTA. Composição em camadas, câmera e peças com movimento motivado, ritmo contínuo; trilha cinematográfica abaixo da fala. Legendas de até duas linhas sincronizadas e sem colisão. Logo oficial transparente centralizado no topo, discreto, 90% fora dos fades. História e CTA são separados; logo e convite para seguir com redes verificadas entram só depois da última fala e legenda, com fades e sem tela preta intermediária não intencional.
5. **QA e aprovação.** Decodificar tudo; validar duração, cadência, recortes, paleta, legibilidade, alinhamento, sonoridade, transições e CTA. Confirmar capa vertical e legenda do post. Distinguir inspeção visual, medições, escuta e aprovação. Registrar SHA-256 dos arquivos exatos; dono assiste e aprova essa versão. Nova versão pede readback e revalidação.
6. **Publicação.** Direitos verificados para voz, trilha, imagens e efeitos, aprovação do corte e liberação específica para destino e versão. Não usar a lógica de disparo dos demais quadros. Conferir agendados e publicados antes de qualquer nova tentativa; conferir link e registrar recibo depois. Nunca usar aprovação criativa como autorização de publicar. Destino atual do quadro: somente YouTube. Nenhum cadastro de destino ou disparo é inferido da aprovação criativa.

## Verificador offline (sem rede, automações ou publicação)
`python3 preflight.py manifesto.json roteiro|pre-voz|revisao|publicacao`

O manifesto privado guarda suas evidências; o verificador checa preenchimento, vínculos e coerência, mas não autentica aprovações ou licenças. Anote motivo de bloqueio sem contornar a etapa. Não instale gatilhos GHA sem decisão específica. Não reative destinos legados. Outros quadros não herdam estas regras.

Chaves básicas: `episodio` (inteiro ≥1), `titulo`, `passagem`, `roteiro_sha256`. Para pré-voz acrescente `pre_voz:{roteiro_sha256,evidencia}` e `geracao:{roteiro_sha256,autorizacao,direitos_confirmados}`. Para revisão: `video:{sha256,duracao_s,largura,altura,qa,cta_inicio_s,ultima_fala_s,ultima_legenda_s}`, `capa_sha256`, `legenda_post_sha256`. Para publicação: `licencas:{voz,trilha,imagens,efeitos}` (referências verificadas, não cole tokens), `aprovacao:{video_sha256,evidencia}`, `publicacao:{destino,video_sha256,capa_sha256,legenda_post_sha256,autorizacao,verificacao_sem_duplicata}`. Destino explícito único: Kwai, YouTube, Instagram, TikTok ou Facebook.

## Parecer semântico do roteiro curto
O [protocolo original](../../agents/AUTONOMOUS_REVIEW_PROTOCOL.md) orienta análise de oito pilares; o formato antigo de doze cenas e as durações antigas não se aplicam ao quadro. Para o episódio de seis blocos, consulte as fontes e registre um parecer **interno de IA**, não um recibo de agente independente. Valide o vínculo ao texto exato:

`python3 revisao_semantica.py manifesto.json roteiro.txt parecer.json`

O verificador confere SHA-256 do arquivo e de cada bloco, oito pilares, trecho literal por bloco e fontes em dois domínios. O teste é estrutural, não autentica as fontes nem prova independência. Em seguida rode o `preflight.py` na etapa correspondente; o parecer não substitui pré-voz, licença, autorização de geração, QA de mídia nem liberação de publicação. Não há workflow automático neste quadro.
