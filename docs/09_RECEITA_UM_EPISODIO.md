# RECEITA VIGENTE — os 3 quadros nos MOTORES INDEPENDENTES (23/12/2026; modelos: FORA 17 e DORES 20)
> **Ordem automática desde 24/12: `docs/20_LINHA_INTEIRA.md`.** O plano do motor (passo 5) vem ANTES da voz (passo 6). Terminada a voz, os passos 7 a 9 rodam sozinhos; também há um botão único. Em dúvida: `python tools/vnc_producao.py status <EP>`.

| # | Passo | Como | Trava |
|---|---|---|---|
| 1 | Escolher tema (docs/13), cadastrar número e título oficial, versículo-âncora ARA (2 fontes), `episodes/<EP>.json` com 12 cenas | `python -m agents.vnc_naming doc --write` | numeração |
| 2 | Teologia + revisão de roteiro + revisor independente (texto, direitos, decoro) com título final | agents.vnc_theology_gate, agents.vnc_script_review, agents.vnc_prevoice | selo por hash |
| 3 | **Som do episódio (dono, 27/12): ler `som/INSTRUCOES.md`.** `python tools/vnc_som.py criar <EP>`; escrever a ideia, a função e o porquê de cada cena em `contracts/som_<EP>.json`; `assinar` e `validar`. A trilha é composta para as cenas na montagem | local | SOM_OK: estilo do quadro, nada repetido, versículo sem pulso |
| 4 | `python -m agents.vnc_prevoice <EP>` até OK | local | pré-voz |
| 5 | **Abrir docs/22 e a prancha do quadro.** Plano do MOTOR do quadro em `contracts/arte_<EP>.json` (campos `motor`, `quadro`, `variacao`, `obras`, `cenas`): ler `motores/README.md` + INSTRUCOES e MEMORIA do motor | `python -m motores.travas plano contracts/arte_<EP>.json` = PLANO_OK (quadro certo, sem repetir episódio anterior, câmera e transições variadas) | licença no Commons (só links do Commons; museus: conferir à mão) |
| 6 | Voz: 1 geração (Johnes Bittar). No config: `audio_link_file`="run/audio_link_<EP>.txt" e `audio_sha256`="PREENCHER". Depois do link, `run/ingest_voice.json` {"episode":..} | conector ElevenLabs + push; o link é temporário e o repo é público | sha |
| 7 | Prévia (~4 min): `run/arte.json` {"episode":..,"only":"previa","nonce":..}; `python tools/vnc_extrair_log.py <run_id>`: placas_0 = pinturas com grade, placas_1 = 36 quadros, placas_2 = capa, placas_3 = recortes ampliados; ler os VNC_MOTOR_AVISO | push | obra repetida, licença |
| 8 | Montagem e conferência: `run/linha.json` {"episodio":..,"nonce":..}. `run/arte.json` monta mas NÃO faz a escuta nem mede a abertura: só para comparar versões | push | QA de áudio, escuta, abertura; capa reprovada derruba o run |
| 9 | Ver todos os quadros, ao lado da prancha do quadro (docs/22): `ffmpeg -i video.mp4 -vf "fps=1,scale=180:320,tile=8x4" quadros_%d.jpg` | local | cortes, pés, logo no rosto |
| 10 | Entregar vídeo, capa e quadros no chat | | |
| 11 | Drive ESTOQUE: `gh api -X POST repos/BORELLITO/verbo-no-chao-privado/actions/workflows/vnc-drive.yml/dispatches -f ref=main -f "inputs[run_id]=<run arte>" -f "inputs[arte_run_id]=<run arte>" -f "inputs[episodio]=<EP>"` ou a etapa "guardar" do botão único (docs/20). Artefato dura 3 dias. Só a capa: mesmo workflow com `so_capa=1`, depois do `upload_capa` | conferir na pasta: vídeo, srt, capa e LEGENDAS | pasta completa |
| 12 | Hospedar, postar (docs/23) e mover: `docs/18_OPERACAO_POS_PRODUCAO.md` (artefato expira em 3 dias) | | |
| 13 | docs/01; `vnc_neutralizar --check`; `vnc_inicio --fim` | | FIM_OK |

HISTÓRIAS DA BÍBLIA usa a mesma receita: quadro `HDB` no cadastro (1 a 3 são do fluxo antigo). O roteiro é história contada em terceira pessoa: sem pergunta nem "você" no gancho, S12 sempre "Qual história da Bíblia você quer ver aqui? ...", `versiculo_chave` {"ref","traducao":"ARA"} no lugar de `anchor_verse` (conferido, não declamado). Voz: só número autorizado pelo dono (docs/05). **Antes de gerar voz, procurar no Drive se já existe** (o 5 já tinha).
**Achar pinturas (qualquer quadro):** `run/qa.json` {"task":"acervo","por_tema":54,"buscas":{"noe":["Noah's Ark painting","cat:Paintings of Noah's Ark"]},"nonce":".."}; `tools/vnc_extrair_log.py <run>` traz as pranchas numeradas e as linhas VNC_ACERVO dão o arquivo. Só domínio público/CC0 e nunca usada. Conferir o ASSUNTO da pintura, não só o título.
**Refazer um vídeo já aprovado (abertura, trilha):** mesma voz, sem crédito. Testar com plano e `episodes/<EP>.json` novos, devolver os aprovados ao main logo depois do gatilho, mostrar o antes e agora; só com o ok do dono trocar `contracts/`, `episodes/`, `data/linha/`, registrar a trilha, guardar e hospedar. Uma versão por vez.
Receita antiga de paisagem e do ORANDO: `docs/arquivo/RECEITA_PAISAGEM_E_ORANDO_HISTORICO.md`.

**Lições de 28/12 (HISTÓRIAS 17 a 20):** voz acima de 62,3 s passa do limite de 72 s: encurtar só as pausas (a fala fica intacta) e remontar, sem gerar outra voz. Nome bíblico que a máquina grafa em inglês (Ruth, Boas, Emmaus) entra na lista de `agents/e01_v2_caption_pipeline.py` ANTES da montagem. Exclamação é barrada na pré-voz (tom sóbrio): escrever sem ela já no texto que vai ao revisor.
