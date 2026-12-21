# Armazenar um catálogo em cache no TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptação da [lição sobre cache](../README.md) oferece o mesmo catálogo com
o SDK do TypeScript. Os testes contam as solicitações que chegam ao servidor em cada
cenário da
[tabela de contagem de requisições](../README.md#count-the-requests-that-reach-the-server),
portanto, conclua primeiro a lição de Python.

## Pré-requisitos e configuração

Use o Node.js 26.14.0. Neste diretório:

```powershell
npm ci
npm run build
```

Os pacotes modulares de cliente, servidor e núcleo estão fixados na versão 2.4.0, e o Zod na versão
4.6.7, `@types/node` 26.0.0, e o TypeScript na versão 6.0.3.

O `cross-spawn` override fixa o commit de lançamento upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos no Windows. O npm verifica a
integridade do arquivo do lockfile; não é necessário ignorar o TLS.

## Execute

```powershell
npm run client
```

O cliente inicia o servidor por stdio e mostra o que cada leitura retornou.
Assim como na lição de Python, um número de resposta repetido significa que o cliente atendeu
àquela leitura a partir do cache:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

A saída real é distribuída por mais linhas indentadas. Cada leitura do relatório exige duas
solicitações: uma `input_required` rodada, seguida de uma nova tentativa que carrega a resposta.
Nenhuma das duas é armazenada em cache, por isso os números saltam.

`npm start` oferece o mesmo catálogo por stdio para qualquer cliente MCP.

## Entenda os arquivos

| Arquivo | O que faz |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | O servidor do catálogo, um `RequestLog` de cada solicitação que chega até ele, e um endpoint Streamable HTTP no processo, protegido por tokens bearer de fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` para um contexto de autorização, `createCatalogClient()`, e `readWithInput()` para rodadas MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) e [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | A demonstração por stdio acima. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Um teste para cada cenário de contagem de requisições. |

O servidor usa o `Server` de baixo nível porque o catálogo controla as próprias
páginas. Ele define a indicação de lista para todo o servidor com `cacheHints` e retorna
`ttlMs` e `cacheScope` em cada leitura, como o servidor Python.

`createCatalogClient()` fixa `2026-07-28`, passa `cachePartition` e um
compartilhado opcional `responseCacheStore`, e desativa o preenchimento automático de MRTR.
A próxima seção explica o motivo.

## Como o cliente TypeScript armazena em cache

O cliente TypeScript armazena dados em cache por padrão, com um armazenamento privado em memória por
cliente. Ele difere do cliente Python de maneiras que os testes deixam visíveis:

| Comportamento | Python `mcp` 2.3.0 | Cliente TypeScript 2.4.0 |
| --- | --- | --- |
| Lista sem cursor | Armazena em cache somente a primeira página. | Percorre todas as páginas e armazena um agregado em cache sob as indicações da primeira página. Uma lista sem cache envia duas solicitações aqui. |
| Lista com cursor, incluindo `""` | Sempre chega ao servidor. Um erro de `-32602` remove a primeira página armazenada em cache. | Sempre chega ao servidor. Um erro de `-32602` não remove nada do cache, então o laboratório passa `cacheMode: 'refresh'` para começar de novo. |
| Partição privada | `CacheConfig(partition=...)` | A `cachePartition` opção. |
| Relógio | `CacheConfig(clock=...)` | `Date.now`, lido ao construir o cliente. Os testes simulam o `Date` primeiro. |
| Alteração na lista ou atualização de recurso em um `subscriptions/listen` fluxo | O SDK remove a entrada automaticamente do cache. | O SDK remove a entrada automaticamente do cache. |
| Um resultado recebido por meio de `input_required`, ou uma nova tentativa iniciada com semente | Nunca é armazenado em cache. | `readResource()` armazena em cache o resultado final de uma troca preenchida automaticamente, usando somente o URI como chave, e fornece essa entrada a uma nova tentativa posterior iniciada com semente. |

A especificação diz que os resultados de uma nova tentativa que carrega `inputResponses` ou
`requestState` **NÃO DEVEM** ser armazenados em cache. Ela também diz que os clientes **NÃO DEVEM** fornecer
uma resposta em cache para uma solicitação cujo método ou parâmetros sejam diferentes da
solicitação que a produziu. A última linha viola as duas regras. O teste canário
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` comprova isso: uma nova tentativa iniciada com semente `json` recebe o relatório `csv` armazenado em cache.

Por isso, o cliente do laboratório define `inputRequired: { autoFulfill: false }`. Então,
`readResource()` rejeita um resultado `input_required` com
`UNSUPPORTED_RESULT_TYPE`, e `readWithInput()` conduz todas as rodadas por meio de
`client.request()`, que nunca lê nem grava o cache de respostas. Se o
teste canário começar a falhar após uma atualização do SDK, confira as notas da versão antes de
remover esta proteção.

A especificação descreve cada página como uma resposta que pode ser armazenada em cache independentemente.
O agregado é uma escolha de design do SDK; ele continua seguro aqui porque o
servidor aplica um único `cacheScope` a cada página, conforme a especificação
exige.

## Verificação

```powershell
npm test
```

Espere `pass 8` e `fail 0`. Os testes executam o servidor no mesmo processo por
Streamable HTTP com um `fetch`personalizado, então nenhuma porta fica em escuta. Os
tokens de fixture `Bearer local-alice` e `Bearer local-bob` substituem
credenciais validadas; eles não são autenticação real.

Como exercício prático, faça com que `cachePartition()` retorne uma constante e execute os
testes novamente. O teste de troca de chamador falha porque Bob recebe o perfil de Alice
armazenado em cache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restaure o hash antes de continuar.

## Proveniência das fontes

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` e
  `ClientResponseCache` no pacote `dist` publicado.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` e `acceptedContent()`.
- [Especificação de cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  e [especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->