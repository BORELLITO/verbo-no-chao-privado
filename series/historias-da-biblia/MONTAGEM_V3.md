# Produção visual V3 | Histórias da Bíblia

Este módulo estende o fluxo existente do quadro, sem substituir o Runflow central,
o revisor, a identidade aprovada ou o controle de publicação. A referência e o
alcance da aprovação estão em [memória editorial](MEMORIA_EDITORIAL.md).

## Briefing antes da timeline

Confirme o projeto, a última versão, a numeração e a fila. Defina a passagem e a
pergunta que o próprio episódio responde. Escreva os cinco momentos **gancho →
escalada → virada → desfecho → CTA**. A história tem de se resolver antes do
convite; não sugerir continuação inexistente. Para cada plano, registre o que
precisa ficar claro sem áudio. Não misture relatos, não improvise fontes, não
gere voz sem liberação e não troque um material aprovado sem necessidade.

| Composição | Função | O que reprova |
|---|---|---|
| Macro de objeto | Estabelecer situação com um detalhe legível | Zoom genérico no mesmo fundo |
| Cenário construído | Mostrar lugar, ação e distâncias | Fundo, sujeito e frente movendo juntos |
| Ficha com marca | Revelar a informação em uma peça concreta | Flecha ou círculo que escorrega sobre o objeto |
| Contraplano ou passagem | Mudar o que o espectador sabe | Transição chamativa sem relação com a ação |
| Retorno do desfecho | Mostrar contraste compreensível com o começo | Repetição do quadro anterior sem nova informação |

Ritmo nasce da ação: dar tempo para ler a ficha, cortar nos momentos de decisão,
deixar respirar o desfecho. Não padronizar segundos por plano ou copiar o mesmo
arco visual em todos os temas. Conservar arte, paleta e luz coerentes entre planos.
Tipografia de registro não deve disputar com a legenda; testar o preview em celular.

## Comando local, sem rede e sem promoção de estado

Python 3.11+, Pillow, DejaVu Sans, FFmpeg e FFprobe no PATH. Recorte os elementos
antes (PNG RGBA para frente e personagens), prepare a narração/trilha já mixadas,
e mantenha todos os arquivos dentro do pacote privado. Não existe downloader,
chamada de geração de voz, cobrança ou gatilho novo.

```bash
python series/historias-da-biblia/montagem_v3.py /caminho/privado/plano.json
python series/historias-da-biblia/montagem_v3.py /caminho/privado/plano.json --saida /caminho/privado/previa.mp4
python -m unittest discover -s series/historias-da-biblia -p 'test_*.py'
```

Contrato (exemplo completo gerado no teste `test_montagem_v3.py`):
- Topo: `projeto: verbo-no-chao`, `motor: historias-da-biblia/montagem-v3`,
  `estado: PREVIA_INTERNA`, `publicacao_autorizada: false`, `escopo: teste|episodio`,
  `titulo`, `passagem`, `pergunta`, `entrega`, `resolucao: [720,1280]` ou
  `[1080,1920]`, `fps: 60`, `quadros`, `assets` e `audio` (ID do mix).
- Asset: `projeto`, `tipo: imagem|audio`, `path` relativo, `sha256`, `origem`,
  `direitos: PENDENTES|VERIFICADOS`. Esse campo não autentica direitos; nada
  sai do escopo privado deste comando. Não registrar o mesmo arquivo com IDs
  diferentes. Eventual reaparição narrativa de uma peça não substitui a política
  de antirrepetição do master.
- Plano: `id`, `modo`, `funcao`, `inicio` inclusivo, `fim` exclusivo em
  quadros. Sem buracos. Camada: `id`, `asset`, `papel`,
  `rect: [x,y,largura,altura]`, `mov: [dx,dy]`; coordenadas normalizadas da
  tela. Desenha do fundo à frente. `marcas: [{camada,uv:[u,v],texto}]` seguem
  a peça e podem ser ocultadas por um objeto à frente. `wipe` é um ID de
  textura para uma curta passagem na entrada do plano. Legendas opcionais por
  plano carregam `inicio`, `fim` e `texto`. Conferir visualmente;
  não é um gerador de legendas nem reconhece fala.
- No escopo episódio: cinco entradas `arco: [{etapa,funcao},...]` em ordem
  (gancho, escalada, virada, desfecho, cta) e 61–65 s. Validar o roteiro no
  revisor existente e não converter automaticamente a prévia em master.

## Travas para passar da prévia ao corte completo

O render produz um recibo do hash e da checagem de decodificação, quantidade de
quadros, tamanho, fps e duração com áudio. Não sobrescreve a versão anterior.
O recibo não prova que o plano é bonito, fiel, licenciado ou sincronizado. Revise
o vídeo do primeiro ao último quadro em reprodução, e confira os trechos críticos
quadro a quadro: máscaras, foco e oclusões, marca em movimento, recortes, luz,
transições e arte sem som. Depois com áudio: fala, mix, legenda, ortografia,
tempo do CTA, legibilidade e área segura. Verifique logo e fades na finalização.

Vincule essas evidências e a avaliação criativa ao hash do arquivo, não ao título.
A prévia não pode ser enviada ao preflight de publicação como master. O episódio
final requer pacote separado no fluxo vigente, com fontes, direitos, capa,
legenda, aprovação do arquivo exato e autorização explícita de destino.
