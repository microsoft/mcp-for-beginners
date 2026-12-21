# Núcleo sem estado em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda negociação moderna, metadados por chamada, identificadores explícitos e roteamento round-robin
Leia a [lição e o aviso sobre identidade somente local](../../README.md)
antes de executar o modo HTTP.

## Pré-requisitos e configuração

Use Node.js 26.14.0 e Python 3.13.17 para o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
npm ci
npm run build
```

Cliente modular/servidor/os pacotes core estão fixados na versão 2.4.0, o adaptador Node na versão
2.1.2, Zod na versão 4.6.7 e TypeScript na versão 6.0.3. O piso de suporte do SDK modular
é 2.0.0; o exemplo usa o alvo mais recente do repositório.

O `cross-spawn` override fixa o commit de lançamento upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos do Windows. O npm verifica a
integridade do arquivo compactado do lockfile; não é necessário contornar o TLS.

## Execute

```powershell
npm run client
```

O cliente testa um servidor STDIO real com negociação automática que usa apenas recursos modernos.
Espere ver a descoberta, os dois nomes de ferramentas e um resultado que contenha `guide`.

Para HTTP, mantenha este servidor em execução:

```powershell
npm start -- --http
```

Em outro terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Espere `guide` no resultado. Os testes verificam que a réplica retornada difere
da réplica de criação. Pare o servidor com Ctrl+C.

## Verifique

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Espere cinco testes aprovados de `test_protocol.py`, depois um teste aprovado de
o compartilhado `test_transcript.py`, e duas ferramentas listadas. Os testes iniciam e encerram
seus próprios servidores. A origem da API e os limites das evidências estão na [lição](../../README.md#inspector-and-source-provenance).

## Por que o servidor encapsula o transporte stdio

A especificação diz que um servidor **DEVE** responder a uma solicitação cuja versão do protocolo
não implementa com `UnsupportedProtocolVersionError` (`-32022`), e que
aceita ou rejeita cada solicitação de forma independente
([Negociação da versão do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
O `serveStdio` verifica a versão somente quando a conexão é aberta.
Após a primeira solicitação moderna, ele encaminha as solicitações posteriores sem verificá-las.

`server.ts` portanto, repassa um pequeno `VersionCheckedStdio` transporte para
`serveStdio`. Ele retorna `-32022` para qualquer solicitação que declare uma versão não suportada
e encaminha todo o resto. A etapa do transcript compartilhado
`unsupported-version` falha sem ele. O manipulador HTTP já verifica cada
solicitação, então não precisa de wrapper. O
[cartão de migração do TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
contém os detalhes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->