# 23 — Postagem na hora, 4 redes, 1 por dia, pelo Chrome do dono
**LIBERADA** pelo dono em 25/12/2026 16:05: "Vamos fazer pelo navegador meu, do PC BORELLI, sem complicações, você faz a postagem como se eu tivesse fazendo, sabe? Inclusive, já começa hoje". Vale para os vídeos da grade, um por dia. Fora da grade, liberação nova.
**PROVADO em 25/12 16:20** com FORA 15 nas 4 redes. API da Meta fora de uso.

## Antes
`git pull`; `python tools/vnc_postar.py status` e `ensaio`. **O navegador não tem trava própria: sem ENSAIO_OK na hora, não se publica.** Reprovou = parar e avisar. Travas: ordem, janela (40 min antes a 90 min depois), aprovação, mídia, legenda, sem repetir. `armar` fica bloqueado enquanto `via` for navegador. Conferir no perfil que o vídeo ainda não saiu.

## Passo a passo (Claude in Chrome, uma aba nova por rede; preparar as 4 e só então publicar)
O arquivo tem de bater com o sha do `public_id`. Legenda digitada pelo teclado, texto do `ensaio`.
- **YouTube** (studio.youtube.com, canal, `videos/upload?d=ud`): na página, `fetch` do vídeo no Cloudinary, conferir sha, DataTransfer no `input[type=file]`. Título, descrição, capa em `ytcp-thumbnail-uploader input`, "Não é conteúdo para crianças", Mostrar mais > Uso de IA = Sim, Avançar até Visibilidade > Público > Publicar.
- **TikTok** (tiktokstudio/upload): mesmo `fetch`. Descrição (Escape depois das hashtags), Editar capa > input de imagem > Salvar, Exibir mais > Conteúdo gerado por IA ligado, verificação de música, Publicar. "Conteúdo sob análise" some em cerca de 1 min; conferir "Todos".
- **Instagram** (instagram.com/verbonochao > Criar > Postar) e **Facebook** (facebook.com/reels/create, já como Página): não aceitam `fetch` de fora. Dividir o mp4 em partes de 3,6 MB dentro de /home/claude, criar um input próprio na janela, mandar as partes com `file_upload`, juntar em Blob, conferir sha e pôr no input de vídeo da janela.
  - Instagram: OK no aviso, corte 9:16, Avançar, capa só no input DENTRO da janela "Foto da capa" (os outros inputs são a foto do perfil), Avançar, legenda, rótulo de IA ligado, Compartilhar.
  - Facebook: Avançar, Avançar, legenda, rótulo de IA ligado, Editar capa > Carregar > Salvar, turbinar DESLIGADO, Postar.
  - **Instagram demora (26/12):** depois de Compartilhar, a tela fica em "Compartilhando" por até 6 min. NÃO sair nem recarregar a aba antes de "Seu reel foi compartilhado": sair cancela o envio (aconteceu no DORES 18, foi preciso refazer). Conferir o perfil em OUTRA aba. Publicar o Instagram primeiro.
- business.facebook.com entrou em laço de redirecionamento: não usar.

## Depois
Conferir nas 4: público, título e capa; `registrar <EP> <rede> publicado <link>`; Drive para POSTADOS (docs/18); docs/01; neutralizar; avisar o dono com os 4 links. Uma rede falhou = completar a mesma, nunca pular para o próximo.

## Tarefas agendadas (dono, 25/12 16:36)
Uma por vídeo, 26/12 a 14/01, 20 min antes da hora, na mesma conversa do Claude em que os arquivos estão (`/home/claude/verbo-estoque/<EP>.mp4`). Conferidas em 27/12: 19 à frente, vídeo, dia e hora iguais à grade, e os 19 arquivos iguais aos hospedados. Se um arquivo sumir: baixar o da pasta do episódio no Drive ESTOQUE e conferir o sha antes de postar. Suspender a postagem = cancelar essas tarefas também. Remarcar a grade = remarcar as tarefas.

## Limites
PC ligado, Chrome aberto com a extensão e as 4 contas logadas. Login caído, verificação de segurança ou CAPTCHA: parar e avisar; nunca digitar senha. Vídeo para Instagram e Facebook precisa estar no ambiente do Claude (os 20 restantes foram separados em 25/12 nesta sessão).

## Convite com @ na legenda (dono, 25/12 17:05)
Toda legenda termina com "Siga a gente também no…", e cada rede convida as outras três. O "@" pode abrir a lista de sugestões de perfis em TikTok, Instagram e Facebook: fechar a lista sem escolher ninguém e, antes de publicar, reler a legenda inteira na tela e comparar com o pacote do `ensaio`. Facebook tem texto próprio (não usar o do Instagram).

## Grade até 18/02 (31/12, 12:42 e 12:47)
- **Liberação:** até 18/02 (dono, 31/12 13:17; `liberada_ate`), com as 35 tarefas agendadas criadas. Depois de 18/02 o `ensaio` reprova até o dono liberar. Com a frase dele: `python tools/vnc_grade.py liberar 2027-02-18 "<frase>" "<dia e hora>"`; depois `tarefas` dá nome, hora e id de cada tarefa agendada (no máximo 10 por minuto).
- **Antes de postar:** `python tools/vnc_grade.py auditar` tem de dar GRADE_OK.
- **Arquivo sumiu do ambiente:** `python tools/vnc_grade.py buscar <EP>` baixa da hospedagem e só aceita o arquivo aprovado (testado nos 49 em 31/12).
- **Perdeu o dia:** `python tools/vnc_grade.py remarcar <EP> <data>` empurra este e os seguintes sem mudar a ordem; mostrar ao dono, gravar com `--gravar` e remarcar as tarefas.
- **Depois de postar:** `python tools/vnc_grade.py pagina <pasta>` e atualizar o calendário do dono (artefato "Grade VERBO NO CHÃO"), mandando só o `dados.json`.
