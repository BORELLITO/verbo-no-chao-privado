# 18 — Operação depois da produção (Drive, hospedagem, agendamento, conferência)

> IG_TOKEN: renovado em 23/12, mas NÃO VERIFICADO desde a suspensão da conta em 24/12. Instagram e Facebook parados até o dono liberar (docs/01, parte 4).

Vale a partir de 23/12/2026. Ordem única; a produção em si está em docs/09. Nada aqui publica sem liberação explícita do dono.

## 1. Guardar (automático, assim que o vídeo fica pronto)
- Drive: `VERBO NO CHÃO/ESTOQUE/QUADRO - <NOME>/<QUADRO n - TÍTULO>/` com vídeo, .srt, capa e LEGENDAS DE POSTAGEM (docs/09, passo 11). Conferir a pasta.
- Versão antiga que não se posta: subpasta `VERSÃO ANTIGA - NÃO POSTAR`. Nunca apagar nem sobrescrever o aprovado, salvo quando o dono aprova a troca daquele vídeo: aí o arquivo novo entra no lugar e o caminho de volta (run e `public_id` anteriores) fica em docs/01.

## 2. Hospedar (o artefato da montagem expira em 3 dias; fazer no mesmo dia)
- Copiar a capa conferida para `publicacao/capas_arte/<EP>.jpg` (ela sai do log: `tools/vnc_extrair_log.py`).
- `run/media.json`: {"mode":"upload","episodes":[..],"runs":{"<EP>":"<run arte>"},"artefato":"arte-build","nonce":..}
- Depois, outro push: {"mode":"upload_capa","episodes":[..],"artefato":"arte-build","nonce":..}
- Anotar os `public_id` do log em `publicacao/midia_v1.json`. Hospedar não é publicar.

## 3. Antes de agendar (todas obrigatórias)
1. Liberação explícita do dono (quais episódios e quando). Aprovar vídeo ou grade não basta.
2. Acesso válido nas 4 redes: `run/instagram.json` e `run/facebook.json` em modo probe; YouTube Studio e TikTok Studio logados (PC do dono ligado).
3. Listar o que já está agendado ou publicado (sem duplicar, sem pular número).
4. Horários: docs/14 (grade). Data já passada = sortear de novo com `tools/vnc_grade_random.py` e mostrar ao dono.

> Desde 25/12/2026 a postagem dos Shorts é na hora, por docs/23. A seção 4 fica como técnica de cada rede.

## 4. Agendar as 4 redes no mesmo ato (mesma capa, legenda, horário e rótulo de IA)
- YouTube e TikTok: navegador, técnica em docs/12.
- Facebook: `run/facebook.json` {"mode":"agendar","liberado_pelo_dono":true,"itens":[{"episodio":..,"quando":"AAAA-MM-DDTHH:MM:00-03:00"}],"nonce":..}; rótulo de IA pela web logo depois.
- Instagram: a API não agenda. `run/instagram.json` {"mode":"publish","episodio":..,"publicar_em":"…Z","liberado_pelo_dono":true,"nonce":..}; armar até 5 h 30 antes, um por vez (docs/02_TRAVAS_E_LICOES). Para dias seguidos é preciso uma tarefa agendada que arme cada Reel, criada só com liberação.
- Se uma rede falhar, o episódio fica PENDENTE nas 4.

## 5. Conferir e mover
- Conferir status real, título e capa em cada rede (nunca "Rascunho").
- Só com as 4 confirmadas: mover a pasta para `POSTADOS/QUADRO - …` com `run/drive.json` {"mode":"arrumar","mover":[["VERBO NO CHÃO/ESTOQUE/…","VERBO NO CHÃO/POSTADOS/…"]],"liberado_pelo_dono":true,"nonce":..}. Ler antes com {"mode":"listar"}.
- Histórias da Bíblia: regra própria em docs/05 (registrar quais redes faltam).
- Registrar em docs/01, `vnc_neutralizar --check`, `vnc_inicio --fim`.

## Fora deste fluxo
- Vídeo longo HISTÓRIA NO CHÃO e ORANDO: repositório BORELLITO/historia-no-chao-render (docs/10 e 11). ORANDO fora da grade.
- Histórias da Bíblia curtas: código em `series/historias-da-biblia/`; o fluxo de ponta a ponta no main ainda não foi exercitado.
