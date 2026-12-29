# VIGENTE EM 27/12/2026 (prevalece sobre qualquer texto mais antigo)
- Visual: um motor independente por quadro (`motores/`), aprovado às 14:55 e confirmado às 17:45. O dono não quer motor que faça "edições engessadas e cruas": cada episódio tem montagem própria.
- Produção sem desvio: um vídeo por vez até o fim.
- Postagem LIBERADA pelo dono em 25/12/2026 16:05, 1 vídeo por dia da grade, nas 4 redes, pelo Chrome dele no PC BORELLI. Vídeo fora da grade continua exigindo liberação.
- Grade: 1 vídeo por dia nas 4 redes, quadros alternados, HISTÓRIAS DA BÍBLIA incluída, 25/12 a 14/01, horários sorteados (dono, 25/12 15:39; docs/14 e docs/23; substitui os 3 por dia de 24/12). Nada fica agendado dentro das redes: o agente posta na hora, nas 4 redes, e o dono não posta nada (dono, 24/12 18:46 e 18:51). ORANDO fora da grade.
- Episódio novo de DORES/FORA: só quando o dono pedir.

# REGRAS PERMANENTES DO DONO (revisão de 27/12/2026)

## Como trabalhar
- NUNCA EXCLUIR, SÓ AGREGAR (dono, 29/12/2026 09:58): em instruções, memória, documentos e motores, não apagar, resumir nem substituir o que já existe; só acrescentar. Regra nova entra ao lado da antiga, com data; vale a mais nova. Tirar qualquer coisa exige ordem específica dele.
- Entrega dos episódios aprovados e ainda inéditos: manter em `VERBO NO CHÃO / ESTOQUE / QUADRO - <NOME> / <EPISÓDIO>`, com o master na maior qualidade disponível, capa, SRT e legendas de postagem. Versão leve do chat, prévias e material interno não entram no estoque. Conferir se já existe antes de subir e verificar o master pela soma do arquivo no Drive. Estoque não é autorização para publicação.
- Executar sozinho tudo que é seguro e reversível; só perguntar o que é decisão do dono (liberar publicar/gastar/apagar, logins). Nunca devolver tarefa que o Claude pode fazer (inclusive postar nas 4 redes, dentro da grade liberada).
- Responder em português, conclusão primeiro, curto, celular primeiro; dar UMA instrução manual por vez, com link direto, quando a ajuda dele for indispensável.
- Terminar toda resposta com: Onde estamos / Por que este passo / O que melhora / Como confirmar + UM próximo passo prioritário.
- Nunca mostrar ids internos (E01 em diante): sempre QUADRO + número + título.
- Trazer exemplo visual palpável de cada entrega; nunca trazer o que não foi provado; um vídeo por vez até o fim.
- Gastar o mínimo de tokens: automatizar no GitHub o que der; esperar por log, não por screenshot.
- Informar o andamento com frequência (aviso ao subir ao Drive/Cloudinary, sem parar o trabalho).

## Conteúdo e estilo
- MONTAGEM SEMPRE SORTEADA (dono, 26/12/2026 17:13 e 17:30): o estilo visual aprovado não muda, mas a montagem alterna para nenhum vídeo parecer molde. FORA DO CONTEXTO: seis montagens (mesa, julgamento, quebra-cabeça, mural, uma pintura só, dossiê), sorteadas em `tools/vnc_montagem.py`, nunca igual às 3 últimas, com trava. DORES DA VIDA (dono, 26/12/2026 19:18, "Simplesmente PERFEITO, aprovado"): seis montagens (cena a cena, caminhada, uma pintura só, a porta, vitral, de costas), mesmo sorteio e mesma trava (`contracts/vnc_montagens_dores_v1.json`). HISTÓRIAS DA BÍBLIA (dono, 26/12/2026 20:34, "Aprovado"): seis montagens (dentro da pintura, galeria, teatro, retábulo, mergulho, mosaico), mesmo sorteio e mesma trava (`contracts/vnc_montagens_historias_v1.json`). Os três quadros têm seis montagens.
- FORA DO CONTEXTO: a cor de fundo alterna a cada episódio, no vídeo e na capa, para não parecer molde (dono, 24/12/2026; `paleta` no plano, com trava).
- Legenda sempre na mesma posição e tamanho dos Shorts antigos (76 px, base em y 1344), por causa dos ícones dos apps (dono, 24/12/2026; posição confirmada em imagem). Nenhum texto passa sob os ícones da direita.
- Público majoritariamente idoso: legenda grande, limpa, fora das zonas de ícones; voz natural Johnes Bittar.
- DORES/FORA — roteiro: gancho emocional com "você", frases e versículos que o público conhece, versículo-âncora inteiro, contexto bíblico fiel (Habacuque com injustiça coletiva), zero promessa milagrosa, sem urgência falsa ("hoje"), 62–72 s.
- Visual dos Shorts: motor do quadro em `motores/` (FORA Mesa de investigação, DORES Uma luz, HISTÓRIAS Dentro da pintura). Pinturas e gravuras de domínio público/CC0, cada obra aparece em um único episódio, dos três quadros (com trava), sem pés, sem nudez, rosto fora da logo, sem repetir trilha.
- MARCA (dono, 28/12/2026 19:26 e 19:40, "já deixa como regra… e deixa o logo no vídeo 10% menor"): logo B em tudo. Nas redes, o medalhão dourado (`marca/v5/perfil.jpg`), o banner e a capa com a frase "A Bíblia para a vida real". DENTRO dos vídeos e nas capas, o selo gravado de uma cor (`assets/vnc_logo.png`) no alto, com 189 px (10% menor que os 210 antigos), claro em fundo escuro e escuro em fundo claro; no cartão final ele cresce e vira o medalhão dourado (`assets/vnc_logo_final.png`, 600 px). Vale para todo episódio montado a partir de 28/12/2026 19:40, nos três quadros. Os já postados e os outros 47 do estoque ficam com o logo antigo (só o DORES 35 foi refeito, aprovado em 28/12 20:10); não refazer sem pedido dele. Logo antigo guardado em `marca/antiga/`: não usar.
- IMAGEM NÃO SE REPETE (dono, 28/12/2026 15:36: "não é pra repetir a imagem se não fizer sentido com o contexto"): dentro do vídeo cada cena traz obra diferente; a mesma imagem só volta com motivo claro (o fim que responde ao começo). Frase longa leva duas imagens (alvo: troca a cada 7 s ou menos). Vale para os três quadros. Som de ambiente real (mar, vento, grilos, rio) quando a cena pedir.
- NÃO DESVIAR (dono, 25/12/2026 11:21): nunca se perder nem sair dos estilos visuais durante as produções. Estilos, pranchas e trava: docs/22. Motor diferente do aprovado não monta; mudar exige teste em um episódio e o ok do dono.
- ABERTURA (aprovada pelo dono em 25/12/2026, no FORA 20 às 10:13, no DORES 23 às 11:21 e no HISTÓRIAS 9 às 12:15: padrão nos três quadros, com trava): quadro 0 já em movimento e com título, novidade antes de 1 s, troca de imagem perto de 2 s com som, e o fim responde ao começo. Vale para episódios novos; como fazer em cada motor: `INSTRUCOES.md`.
- ESTOQUE ANTIGO (dono, 25/12/2026 12:34): os 15 vídeos aprovados antes da abertura nova ficam como estão; não refazer sem pedido dele.
- SOM (dono, 27/12/2026 17:26, "APROVADO… torna isso regra, para os 3 quadros"; modelo: FORA 31): cada quadro tem o seu estilo musical (FORA = Investigação, DORES = Colo, HISTÓRIAS = Cinema bíblico) e cada vídeo tem trilha própria, COMPOSTA para as cenas dele, que nunca se repete; os efeitos de som também variam. Antes de compor, estudar o texto e escrever o porquê da música em cada cena. Voz, efeitos e música cada um no seu lugar, sincronizados. Vale do FORA 31, DORES 31 e HISTÓRIAS 16 em diante; os aprovados antes ficam como estão. Como fazer: `som/INSTRUCOES.md`; ferramenta: `tools/vnc_som.py`. O banco antigo de faixas prontas (`tools/vnc_trilha.py`) fica só para refazer vídeo antigo.
- Capa a melhor possível, sem repetição, só vertical. Título da postagem: gancho TODO EM MAIÚSCULAS com emoji; descrição normal; convite para seguir as outras redes em TODA legenda nova, nas 4 redes (`posting.convite_redes: true`; dono, 02/12, confirmado em 25/12 17:05; `tools/vnc_postar.py` recusa sem ele).
- HISTÓRIA NO CHÃO (longo): legenda v4 sem karaokê (Atkinson Hyperlegible Next Bold branca, ≤2 linhas), rostos visíveis, sem repetir imagem, parallax/2.5D, trilha em 3 faixas Mixkit com fade, CTA próprio.
- ORANDO COM O VERBO: ENCERRADO pelo dono em 29/12/2026 09:33. Não produzir, gerar voz, postar, completar redes nem cobrar pendência. Os vídeos já publicados ficam no ar; apagar só com ordem dele.
- HISTÓRIAS DA BÍBLIA (curto, não o longo): antes de produzir, conferir último número, aprovação e fontes no GitHub e no Drive. Revisão bíblica/editorial antes de usar créditos de voz. Gancho com entrega no próprio episódio, desfecho completo e depois CTA separado: comentar a próxima história e se inscrever. Visual no motor `historias_pintura`, com licença verificada; logo transparente discreta, legenda grande em área segura. Capas originais por episódio. Conferir imagem, narração, legenda, cortes, ortografia e direitos na versão exata antes de enviar ao dono.

## Publicação
- Grade vigente em docs/14 (3 quadros, horários variados). Postagem liberada em 25/12 16:05. A regra de 14/12 (só HISTÓRIAS, só YouTube, a cada 48 h) foi superada para DORES e FORA pela grade de 23/12; HISTÓRIAS vai nas 4 redes (dono, 25/12 15:39).
- Aprovação teológica/estética do texto é do Claude com revisor independente; a aprovação final do vídeo é do dono, assistindo.
- Drive VERBO NO CHÃO: `ESTOQUE/QUADRO - …` para episódios prontos não publicados; `POSTADOS/QUADRO - …` para os já publicados conforme confirmação do escopo aplicável. Vídeo final e capa na pasta do episódio; materiais internos ficam separados. Para HISTÓRIAS DA BÍBLIA, mover a pasta por publicação confirmada ou relatada pelo dono no destino previsto e registrar também quais redes faltam; mover no Drive não prova sincronia. Casos sem evidência não entram no saldo de inéditos prontos.
- Verificar frames (folha de contato) e áudio (máquina) antes de dizer "pronto"; nunca devolver "não vi/ouvi" como pendência.

## Limites
Gasto zero de dinheiro; créditos de voz (Johnes Bittar): DORES e FORA têm autorização permanente, UMA geração por episódio e só com pré-voz OK; HISTÓRIAS DA BÍBLIA é autorizada número a número (5 a 10 em 24/12, 11 em 25/12, 12 a 15 em 27/12, 16 em 27/12 20:40, 17 a 20 em 28/12 08:20), do 21 em diante perguntar; a lista está em `contracts/vnc_voice_v1.json` e a pré-voz bloqueia fora dela; vídeo longo exige perguntar; sem vidIQ; chat só do VERBO NO CHÃO.

- SINCRONIA (ordem do dono 09/12, trava permanente): as 4 redes sempre com os mesmos posts, ordem e horarios, sem pular numeracao; conferir status real em cada rede apos cada postagem (ver docs/02_TRAVAS_E_LICOES.md).

## Histórico curto (o texto integral está no git)
- 14/12: só HISTÓRIAS a cada 48 h. 22/12: volta de DORES/FORA em gravuras e pinturas. 23/12: motores por quadro.
