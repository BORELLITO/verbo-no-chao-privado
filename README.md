# Verbo no Chão

Motor audiovisual cristão original e independente.

## Onde começar

- A operação está na `main` deste repositório. O repositório `verbo-no-chao-engine` é histórico e arquivado; não é entrada operacional.
- [Fluxo de produção](docs/RUNFLOW_CENTRAL_PRIVADO.md): curadoria, montagem, voz, capa e entrega. Os arquivos em `run/` são entradas operacionais, não exemplos de configuração.
- [Identidade e travas](docs/ENGINE_LOCK.md): regras de direitos, não repetição, qualidade e autorização. Para a execução atual, consulte também `agents/vnc_gates.py`, os contratos em `contracts/` e os testes.
- [CI de testes](.github/workflows/vnc-tests.yml): revisão de alterações sem segredos, sem escrita no repositório e sem publicação. Um teste verde não é comprovante de vídeo publicado.
- [Pacote de publicação](publicacao/pacote_v1.json): metadados e estados por plataforma. Confirme YouTube pelo vídeo no canal ou no Studio e registre a evidência; o Runflow sozinho não publica no YouTube.

O acesso a mídias, voz e integração com Drive segue [as regras de privacidade](README_PRIVADO.md). Não inclua credenciais nem URLs temporárias de acesso em arquivos, commits ou logs.
