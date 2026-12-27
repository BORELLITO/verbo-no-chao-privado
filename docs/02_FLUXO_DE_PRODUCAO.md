> 23/12/2026: os passos de clipes, runflow e folha de paisagem são HISTÓRICO. Receita vigente: docs/09 (motores por quadro). Vale daqui só a seção "Pre-voz em um comando" e a ordem texto → revisão → voz (o PLANO do motor vem antes da voz). A seção "Publicação" também é HISTÓRICO: postar é por docs/23, na hora, sem agendar nem usar a API.

# FLUXO DE PRODUÇÃO — "traz o EP N" (um vídeo por vez)

Este fluxo de motor descreve DORES/FORA, com notas do ORANDO onde indicado. HISTÓRIAS DA BÍBLIA tem fluxo editorial separado em `docs/05_REGRAS_DO_DONO.md` e não usa os gatilhos desses quadros. O motor opera por push em `main`. O Claude escreve o roteiro no chat, dispara e acompanha. Custo de token baixo: esperar com `gh run watch`, ler só o log do job necessário. Rodar `gh` DENTRO do clone; `gh repo view` não funciona (GraphQL bloqueado): usar `gh api repos/BORELLITO/verbo-no-chao-privado/...`. A sessão não apaga branch/repo pela API.

## Sequência (ordem importa: nada de gastar voz antes de provar que a linha fecha)
1. **Roteiro** `episodes/<EP>.json` (12 cenas, `posting`, `cta` com 2 textos, `cover`), registrar em `contracts/vnc_numeracao_v1.json` (+ `python -m agents.vnc_naming doc --write`) e versículo-âncora em `contracts/versiculos_ancora.json`.
2. **Dossiê teológico** `episodes/<EP>_teologia.json` (alegações, fontes, omissões) → `python -m agents.vnc_theology_gate seal <EP>`.
3. **Revisão automática** `python -m agents.vnc_script_review <EP>` (gancho ≤12 palavras com "você", 62–72 s ≈ 0,41 s/palavra + 9,5 s de final, sem hedge, sem repetir abertura/fecho).
4. **Revisão independente** (subagente que não viu a produção) → `episodes/<EP>_revisao_independente.json` com `roteiro_sha` do texto FINAL e veredito APROVADO. Nunca escrever esse arquivo antes do revisor aprovar.
5. **Clipes** `run/curate.json` (select) → `contracts/eNN_scene_clip_selection.json` (Mixkit/Wikimedia; ledger anti-repetição). Ao refazer só o texto, reaproveitar a seleção.
   - **QA visual automático (07/12):** a curadoria roda um detector de pessoas real (torchvision Faster R-CNN, CPU, grátis) nos clipes ESCOLHIDOS; clipe com pessoa vai para a recuperação e é trocado sozinho (`VNC_CURATE_RECUPERA`). Calibrado no CI: o clipe com turistas do FORA 9 foi detectado (score 0,99) e 12 clipes bons deram 0 detecções. `VNC_PEOPLE_SCAN=0` desliga. Para medir clipes avulsos: `run/curate.json` `{"mode":"visualqa","dry_run":true,"fixtures":[{"id","preview_url"}]}`. NÃO substitui olhar a folha (texto/marca/neve/interior ainda são só do olho).
   - **5b. VER A FOLHA DA CURADORIA ANTES DE QUALQUER OUTRA COISA** (lição do FORA 9, que perdeu ~35 min por não olhar): o log traz `VNC_CURATE_SHEETB64` (4x3, 400x225 por cena). Juntar as linhas em ordem, decodificar o JPG, LER. Reprovar cena com pessoa (mesmo pequena), texto, marca, neve/inverno fora do tom, interior. Para trocar clipes SEM mexer no resto: `run/curate.json` `{"episode","mode":"select","veto":["mixkit:123","wikimedia:commons-456"],"nonce"}` (nova seleção sem eles; ~6–9 min). Cena sem candidato (`BLOQUEADO … sem candidato válido`): trocar o `visual` dessa cena (novo `meaning`/`queries`) e rodar de novo.
   - Música: `python tools/vnc_trilha.py sortear <EP>` (banco por quadro, docs/05 e docs/09) e depois `mode: music`. A lista antiga (`music_list`, `vnc_music_candidates.json`) não se usa mais para DORES, FORA e HISTÓRIAS.
6. **CHECKLIST ANTES DE GERAR VOZ** (cada geração ≈ 833 créditos; quatro já foram gastas no DORES 11):
   a) `python -m agents.vnc_script_review <EP>` e COMMITAR `episodes/<EP>_roteiro_review.json` (árvore limpa; o workflow de voz falha ao persistir se estiver suja);
   b) simular a tipografia com `agents.e01_v2_caption_pipeline.make_cues` e tempos fictícios (limite: ≤2 legendas com violação; o build aborta acima disso);
   c) sem frases repetidas no fim (o alinhamento falha com >3 palavras de borda);
   d) revisão independente com o sha do texto final;
   e) `run/voice.json` `check` primeiro. `generate` só se `assets/voice/<EP>.mp3` não existir e o dono tiver autorizado (não presumir liberação por quadro ou por agenda; não regenerar sem autorização explícita).
7. **Voz** `run/voice.json` {"episode","mode":"generate"} → mp3 + `audio_sha256` persistidos por commit.
8. **Runflow** `run/runflow.json` {"episode","selection","music","stages":["gates","build","cover"],"nonce"} → ~8–18 min. O Drive (`vnc-drive`) roda sozinho depois e sobe mp4, srt, CAPA e LEGENDAS DE POSTAGEM para `ESTOQUE/QUADRO - …/<QUADRO> <n> - <TÍTULO>/` (re-subida substitui o arquivo de mesmo nome, não duplica).
9. **Tempos medidos (FORA 9, 07/12)**: curadoria 6–13 min; voz <1 min; Runflow 8–11 min (build ~9 min; log `VNC_TIME` por etapa); Drive ~1 min. Caminho feliz ≈ 30 min; o resto foi retrabalho. Aguardar com `gh run watch <id>` (ID completo via `--json databaseId`), nunca com polling curto.
   **QA obrigatório antes de dizer "pronto"** (regra do dono, 07/12): extrair a folha de contato do log do build (linhas `VNC_MASTER_SHEETB64 <n> <b64>`, juntar em ordem, decodificar JPG 1440x1281), LER a imagem, conferir 12 cenas de paisagem real sem rosto/texto/marca, legenda legível, logo, cartão final e CTA (sem urgência falsa); enviar a folha ao dono. Áudio: `VNC_AUDIO_QA` (−19 a −12 LUFS, TP ≤ −0,5, silêncio ≤ 1,6 s) e relatório de alinhamento (0 interpoladas). Registrar "verificado por amostra / por máquina", nunca "assistido/ouvido".
10. **Aprovação final = do dono, assistindo.** Só depois, com liberação específica: hospedagem (`run/media.json` upload_seguro e upload_capa com `runs`), `publicacao/midia_v1.json`, agendamento nas 4 redes.

## Publicação (HISTÓRICO; vigente: docs/23)
- Títulos TODOS EM MAIÚSCULAS com emoji, descrição normal; mesma capa e rótulo de IA nas 4 redes; ordem igual nas 4.
- Instagram: `run/instagram.json` (publish, `publicar_em` UTC até 5h30 antes). Facebook: `run/facebook.json` (agendar) + rótulo de IA pela web logo depois. YouTube e TikTok: seletor de arquivos oficial no painel autorizado, com conferência de vídeo e capa no próprio painel.
- Depois de usar, voltar gatilhos a probe/listar/check.
- Quem posta e agenda é o Claude; ao dono só o que for decisão ou login.


## Pre-voz em um comando e revisor com regras fixas (07/12/2026)
- `python -m agents.vnc_prevoice <EP>`: roteiro, parecer teologico, revisao independente, simulacao das legendas (build aborta com >2 cues ruins), musica registrada e sem reuso, 12 clipes. Qualquer falha = exit 1. O vnc-voice.yml roda isto em `generate` antes de gastar credito.
- Revisor: `python -m agents.vnc_prevoice prompt <EP>` imprime o prompt fixo (ARA em fonte aberta COM pontuacao, 2 frases sensiveis conferidas). Registro: `review-write <EP> --revisor T --veredito APROVADO --ara-texto "..." --pontuacao sim --fonte URL --sensiveis S03,S08`; recusa se o ARA difere do contrato, se a pontuacao nao foi conferida ou se faltam 2 frases.
- Hash por cena: mudou qualquer texto depois da aprovacao, o gate exige NOVA revisao (nunca "so mudou a forma"). Sem acesso a fonte aberta = reprova, nao aprova "parcial".
- Episodios com voz ja gerada (E20 e anteriores) seguem no formato legado; sem voz exigem protocolo v2.

- Fim de produção: primeiro `python tools/vnc_neutralizar.py --check`, sem escrita. Antes de neutralizar qualquer gatilho, conferir episódio, nonce, job e post real; preservar a programação aprovada de outra etapa. O modo de escrita atua em conjunto e não é ferramenta de cancelamento. Se houver job autorizado em andamento, registrar o fechamento pendente e não forçar `FIM_OK`.

## Licoes do DORES 12 (07/12/2026), agora travas ou regras
- Pre-voz agora tambem mede o titulo da capa (`capa_check`: linha <= 950 px na fonte oficial, `cover` definido). Titulo em linhas curtas (ex.: "Quando a / ansiedade / aperta"); a referencia aparece separada na capa, nao entra em `title_lines`.
- O hash do roteiro inclui `title_lines`: mudar a quebra do titulo DEPOIS da revisao invalida o selo. Definir o titulo final ANTES de pedir a revisao independente. Reescrever o hash a mao e proibido (so o revisor re-sela).
- Runflow para entrega: sempre `stages: ["gates","build","cover"]` juntos. Rodar so `cover` faz o Drive enviar capa e legendas sem o video (aconteceu no E21).
- Workflow de voz precisa de Pillow (o pre-voz simula legendas por pixel); teste `test_workflow_voz_instala_pillow` guarda isso.
- Curadoria: cada selecao leva 13-18 min no CI e o banco de clipes esta ficando curto; consultar a folha de contato e usar `veto` numa unica passada.
- **Banco de clipes (07/12):** medir antes de ampliar. `run/curate.json {"episode":"E21","mode":"bank","dry_run":true,"nonce":"x"}` (so leitura, ~10-18 min) roda `agents/vnc_bank.py`: por tag do Mixkit imprime `VNC_BANK mixkit <tag> <status> total livres usados` (tag inexistente = 404 = falha cedo) e por termo da Wikimedia os CC0/PD >=1280 px; grava `data/vnc_banco_medido.json`. Na reformulacao automatica da curadoria (cena com <3 candidatos) entram PRIMEIRO as tags reais ja medidas com >=3 livres (`VNC_CURATE_SUGESTAO_BANCO`); sem medicao nada muda. Tags/termos a medir e o mapa tema->tags ficam em `contracts/vnc_fontes_clipes.json`.
- **Fonte nova so com prova oficial:** `candidatas` em `contracts/vnc_fontes_clipes.json` (Life of Vids, Dareful, Mazwai, Videezy, Vidsplay, Videvo) estao BLOQUEADAS. Para liberar: licenca lida na pagina OFICIAL do dominio (`licenca_url`, `lida_em`), uso comercial, atribuicao NAO exigida (padrao igual nas 4 redes), rendimento medido >=30 livres de paisagem, trava de licenca por clipe com teste e liberacao do dono (`candidata_liberada` + `tests/test_vnc_bank.py`). Blog de terceiros nao e prova.
