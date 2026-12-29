# TRAVAS E SEGURANÇA (o que bloqueia, onde e por quê)

## Travas em código (falha = não entrega)
| Trava | Onde | Regra |
|---|---|---|
| Estilo travado | `vnc_style.py`, `contracts/vnc_style_lock_v1.json`, build exit 8 | logo, final de cinema, legenda (Atkinson Hyperlegible Next 107, MarginV 576), cadeia de filtros por assinatura; karaokê só na palavra falada (lilás DORES, laranja FORA) |
| Tipografia | `vnc_master_build.py` (`len(bad) > 2`) | até 2 legendas com violação; dono NÃO autorizou afrouxar |
| 12 cenas, 62–72 s, gancho | `vnc_script_review.py` | gancho ≤12 palavras com "você", sem hedge, versículo-âncora inteiro nas 3 primeiras cenas, sem repetir abertura |
| Revisão independente | `episodes/<EP>_revisao_independente.json` | amarrada ao `roteiro_sha`; precisa APROVADO |
| Selo teológico | `vnc_theology_gate.py` | dossiê com alegações/fontes/omissões; versículos buscados no CI |
| Voz autorizada | `vnc_pipeline_gate.voz_autorizada` | HISTÓRIAS DA BÍBLIA sem o número em `historias_autorizadas` não passa na pré-voz nem na entrada da voz pelo conector, que também não troca uma voz já existente |
| Voz única | `vnc_voice.py` | `generate` bloqueado se `assets/voice/<EP>.mp3` existe; persistência exige árvore limpa; único chamador do ElevenLabs (proibido no resto do código, e proibido gerar imagem/vídeo lá) |
| Alinhamento | `vnc_align.py` | Whisper small × base; máx. 3 palavras de borda; 0 interpoladas |
| Áudio | `vnc_audio_qa.py` | −19 a −12 LUFS, true peak ≤ −0,5 dB, silêncio ≤ 1,6 s |
| Obra repetida | `tools/vnc_obras_repetidas.py`, dentro de `motores/travas.py` | uma pintura só aparece em UM episódio, dos três quadros; compara arquivo, código do museu, autor e título. Roda no plano, antes da voz e na montagem. Exceções antigas: `contracts/vnc_obras_aceitas_v1.json` |
| Licença | `motores/travas.py` e `agents/vnc_arte.py` | plano só aceita domínio público ou CC0; na montagem, a licença é conferida no Commons (museu fora do Commons: à mão, com `licenca_vista` anotada do E73 em diante) |
| Montagem sorteada | `tools/vnc_montagem.py`, `motores/travas.py` | a do sorteio, nunca igual às 3 últimas do quadro |
| Campo sem efeito | `motores/campos.py` | plano com campo que o motor não lê é reprovado |
| Anti-repetição de trilha (e de clipe, no fluxo antigo) | `vnc_memory.py`, `contracts/vnc_media_ledger_v1.json`, `vnc_clip_registry_v1.json` | clipe/trilha nunca repete entre episódios; dúvida = bloqueia; só override humano versionado libera |
| Estilo do quadro | `motores/identidade.py`, `contracts/vnc_identidade_v1.json` | motor ou base comum diferente do aprovado pelo dono não monta (nem pela linha, nem avulso), salvo no episódio de teste aberto; abertura antiga não passa em episódio novo |
| Som do episódio | `tools/vnc_som.py`, pré-voz e linha | do FORA 31, DORES 31 e HISTÓRIAS 16 em diante: `contracts/som_<EP>.json` com o porquê de cada cena, estilo do quadro, nada repetido |
| Trilha pronta (só vídeo antigo refeito) | `tools/vnc_trilha.py`, `contracts/vnc_trilhas_v1.json`, `vnc_prevoice.trilha_do_quadro` | do E50 em diante e em todo episódio refeito com trilha nova, trilha de outro quadro, sem medição, com nota abaixo de 70 ou diferente da registrada bloqueia a voz; que some no meio (mais de 14 dB) também, do E73 em diante |
| Abertura | `tools/vnc_conferir.py` (`abertura`) | mede a mudança na tela no primeiro meio segundo e até 2,6 s; abaixo da referência, AVISO |
| Capas | `vnc_cover_gate.py`, `vnc_cover_registry_v1.json` | sem repetição; capa dos motores: contraste, tamanho e semelhança medidos na imagem |
| Guardar e trocar capa no Drive | `tools/vnc_linha.py guardar`, `agents/vnc_drive.py capa` | só o vídeo que o dono assistiu e aprovou, com texto, voz e plano iguais; só a capa que já está na hospedagem |
| Postagem | `tools/vnc_postar.py` | liberação do dono, 1 por dia, ordem da grade, janela (40 min antes a 90 depois), vídeo aprovado, revisão bíblica independente válida para o texto atual, roteiro, voz e plano iguais aos do vídeo assistido (os 5 mais antigos da grade não têm esse registro), hospedagem do próprio episódio, capa igual à hospedada, convite na legenda, nunca repetir. Trava só se for usada: o `ensaio` é obrigatório antes de publicar pelo navegador |
| Numeração | `vnc_numeracao_v1.json` | dono só vê QUADRO + número + título |
| Publicação pela API (fora de uso) | `liberado_pelo_dono=true`, `publicar_em` | sem a flag não publica/agenda/move; no Instagram atual, a espera inicial valida a janela, mas não é garantia de hora real: conferir publicação e permalink |
| Versões das bibliotecas | `contracts/pip_versoes.txt`, `PIP_CONSTRAINT` | as que montaram os vídeos aprovados; trocar só com prévia comparada. A montagem imprime as reais (`VNC_VERSAO`) |
| Workflows | todos | sem cron; `contents: read`, salvo os que gravam no main (voz, linha, arte, curadoria); timeout, concurrency, checkout por SHA, push sem force |

## Governança (vale para o Claude)
- Não publicar, agendar, cancelar, gastar, apagar de forma irreversível, mergear PR, reexecutar workflow de publicação, contatar terceiros ou mexer em outros canais sem autorização específica. Autorização para um item não vale para o seguinte.
- Voz: gerar só com autorização aplicável e direitos verificados. Rodar `python -m agents.vnc_prevoice <EP>` nos três quadros. Regenerar só com autorização específica do dono.
- Sem vidIQ. Sem CAPTCHA. Sem digitar senha/token. Download pede permissão. Só o assunto VERBO NO CHÃO neste projeto.
- Mídia que não pude ver/ouvir = NÃO VERIFICADO; nunca declarar "100%/perfeito/concluído" sem prova.
- O classificador de segurança do ambiente já barrou: forjar registro de revisão, mover a voz para driblar o bloqueio, afrouxar o portão de tipografia, terceira geração de voz sem autorização. Não tentar contornar; perguntar ao dono em uma frase.

## Repositório público: regras de higiene
Público desde 25/11 (decisão do dono; varredura de histórico não achou segredo em 25/11). Portanto: nada de tokens/chaves/IDs de conta sensíveis; sem dados pessoais do dono; sem mídia com direitos pendentes (os mp4 vão ao Drive/Cloudinary, não ao git); o teste `tests/test_docs_higiene.py` varre `docs/`, `CLAUDE.md` e `README*.md` por padrões de segredo.
