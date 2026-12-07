# AUDITORIA DO MOTOR — 07/12/2026 (após o FORA 9)

## 1. Integração na main
- `main` é a única linha operacional; testes 435 passando.
- Branches abertas (histórico, NÃO operacionais): `producao/dores11`, `producao/dores11-texto-v3` (conteúdo já na main), `lote-6-roteiros` (histórico do lote 6, divergente), `audit/vnc-confiabilidade-20261202` (PR #1).
- PR #1: o ganho real (persistência que FALHA em vez de falhar calado; artefatos obrigatórios; Drive só após Runflow da main; CI em PR) foi PORTADO para a main em 07/12 por commit comum (sem merge do PR). O PR #1 continua aberto: fechar é decisão do dono.

## 2. Motor único (duplicatas)
- Fluxo operacional (alcançável pelos workflows): somente `agents.vnc_*` (+ `e01_sync_check`). Teste `test_workflows_so_chamam_o_motor_vnc` trava isso.
- LEGADO (não roda produção; mantido só porque testes de integridade/travas ainda o importam): `orchestrator/`, `engine/`, `qa/` (release_gate, clean_room_gate), `rights/`, `media/` (validators, probe), `editorial/`, `agents/e01_*` (experimentos do E01), `agents/onnx_byte_audit.py`, `agents/wav_normalization.py`, `tools/contract_lint.py`, `tools/vnc_publisher.py`.
- Remoção do legado = refatoração dos ~25 testes que os importam: NÃO feita agora (risco de perder travas). Proposta: tarefa própria, depois de aprovar o FORA 9.

## 3. Por que o FORA 9 levou ~80 min (medido pelos runs)
| Causa | Perda |
|---|---|
| Curadoria 1 falhou só no FIM (cena 8 sem candidato; 13,5 min) | ~13 min |
| Eu NÃO olhei a folha da curadoria: turistas na cena 9 só apareceram após o build; refazer curadoria + Runflow 2 | ~35 min |
| `music_list` + `music` em dois runs; polling curto | ~5 min |
| Tempo de máquina inevitável (curadoria 9 + voz 1 + build 9 + Drive 1) | ~25 min |
Caminho feliz ≈ 30 min.

## 4. Correções feitas
- Folha da curadoria maior (4x3, 400x225): pessoas pequenas aparecem; docs/02 passo 5b obriga a olhar ANTES de música/voz/build.
- `veto` em `run/curate.json`: força nova seleção sem clipes reprovados.
- Listagens de clipes em paralelo (3 threads) na curadoria; logs `VNC_TIME` na curadoria e no build para achar o gargalo real (build ~9 min sem detalhe até hoje).
- Persistência com falha explícita (voz, ingestão de voz, curadoria); artefatos finais obrigatórios.
- CI não fica mais vermelho por episódio em produção (trilha só exigida após a voz persistida).
- `run/curate.json` neutro precisa de `episode` e `dry_run:true` (meu neutro anterior quebrou o workflow).

## 5. Protocolo "memória e instruções primeiro"
Já na main: `CLAUDE.md` (PROTOCOLO OBRIGATÓRIO) + hook SessionStart que imprime CLAUDE.md e docs 00/01/05 + teste que falha se sumir. Limite honesto: o hook só atua em sessões abertas dentro do repositório; em outro chat vale a caixa "Project instructions" (texto sugerido em docs/07) — edição só do dono.

## 6. Próxima medição
Na próxima produção ler os `VNC_TIME` do build e atacar o maior bloco (suspeitas: Whisper small+base na CPU e zoompan 4K da cena 12).

## 7. Agente de QA visual (upgrade 07/12)
- Tentativa 1 (CLIP por blocos) REPROVADA na calibração: paisagem vazia pontuava mais que o clipe com turistas.
- Versão final: detector torchvision (COCO 'person') nos clipes escolhidos; calibrado no CI (turistas 0,99; 12 clipes bons = 0). Integrado na recuperação da curadoria; cache em data/curadoria_cache.json; modo `visualqa` para medir/calibrar. Limite: só pessoas; texto, marca, neve e interior continuam por olho na folha 4x3.

## 8. Segunda auditoria (07/12 12:00-12:20)
Verificado: compilacao e import de todos os modulos OK; 13 workflows com actions fixadas, YAML valido, nenhum gatilho armado (`tools/vnc_neutralizar.py --check`); 20 episodios com 12 cenas, sem clipe reutilizado entre episodios, JSONs validos, nenhum segredo no repo; CI verde; 3 testes pulados sao legitimos (ativos aposentados).
Corrigido: 2 entradas de musica duplicadas no registro (E11/520, E15/682, mesmo episodio, sem reuso); 7 docs com referencias a arquivos inexistentes movidos para docs/arquivo; 2 contratos opcionais marcados como opcionais; ResourceWarning do teste de higiene.
Em aberto (organizacao, nao bug): remover os modulos legados e1_* migrando ~25 testes; PR #1 ja fechada.
