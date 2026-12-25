# 23 — Postagem automática (na hora, 4 redes, 1 por dia)
Situação em 25/12/2026: **IMPLEMENTADA e TESTADA em simulação. Nenhum post real foi feito com ela.** Trava fechada.
Dono, 25/12/2026 15:39: 1 vídeo por dia nas 4 redes, 28/12 a 17/01, HISTÓRIAS DA BÍBLIA incluída; montar em modo de teste, sem postar e sem mexer na Meta.

## Travas (todas em `tools/vnc_postar.py`)
1. `data/grade_atual.json`: `postagem_liberada_pelo_dono` + `liberacao.frase` e `liberacao.quando` (a frase dele, com data e hora). Só a IA que recebeu a frase preenche.
2. `meta_liberada_pelo_dono`: enquanto for falso, nenhuma das 4 redes sai (iguais ou nenhuma). Não abrir Instagram nem Facebook no navegador, nem rodar os workflows deles.
3. Ordem da grade; de 40 min antes a 90 min depois da hora; passou disso, remarcar e mostrar ao dono, nunca postar em lote.
4. Vídeo aprovado, hospedado, com capa e legenda; rede já publicada não repete; `nao_verificado` para tudo até olhar o perfil.
5. Só conta como postado com as 4 confirmadas e com link.

## Ensaio (não posta)
`python tools/vnc_postar.py status` e `python tools/vnc_postar.py ensaio [EP] --em <hora da grade> --saida <pasta fora do repo>`.

## Dia de postagem (só com as travas abertas)
Uma tarefa agendada abre uma sessão cerca de 30 min antes da hora. Nada fica agendado dentro das redes.
1. `git pull`, `status`, `ensaio`. Reprovou = parar e avisar o dono.
2. `armar <EP>`, commit e push: Instagram e Facebook sobem o vídeo antes e publicam na hora marcada.
3. YouTube e TikTok pelo navegador do computador dele (técnica em docs/12): enviar o arquivo antes e clicar em publicar na hora. Capa, rótulo de IA ligado, "não é para crianças". Computador desligado, login caído ou verificação de segurança = parar e avisar; nunca digitar senha nem resolver verificação.
4. Conferir nas 4: no ar, título, capa e rótulo de IA. `registrar <EP> <rede> publicado <link>`. Facebook: capa pelo modo `capas` e rótulo de IA pela web.
5. Drive para POSTADOS (docs/18), `vnc_neutralizar`, docs/01, avisar o dono com os 4 links.

## Não verificado
- Meta: chave INVÁLIDA em 25/12 (190/467); falta chave nova. Também sem teste: o modo `publicar` do Facebook contra a rede real.
- Sessão agendada operando o navegador sem ninguém por perto: ensaio só de leitura marcado para 26/12 12:32 (dono, 25/12 15:52).
- Rótulo de IA do Facebook pela web.
