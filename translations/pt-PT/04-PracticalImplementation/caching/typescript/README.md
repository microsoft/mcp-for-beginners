# Colocar um catálogo em cache em TypeScript

> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptação da [lição sobre colocação em cache](../README.md) serve o mesmo catálogo com o
SDK de TypeScript. Os testes contam os pedidos que chegam ao servidor em cada
cenário da
[tabela de contagem de pedidos](../README.md#count-the-requests-that-reach-the-server),
por isso, conclua primeiro a lição de Python.

## Pré-requisitos e configuração

Utilize o Node.js 26.14.0. Neste diretório:

```powershell
npm ci
npm run build
```

Os pacotes modulares de cliente, servidor e núcleo estão fixados na versão 2.4.0, e o Zod na versão
4.6.7, `@types/node` 4.6.7, o Node.js na versão 26.0.0 e o TypeScript na versão 6.0.3.

A `cross-spawn` substituição fixa a confirmação da versão upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, seguindo a convenção do repositório
para a dependência corrigida de criação de processos no Windows. O npm verifica a
integridade do arquivo do lockfile; não é necessário contornar o TLS.

## Execute

```powershell
npm run client
```

O cliente inicia o servidor através de stdio e apresenta o resultado de cada leitura.
Tal como na lição de Python, um número de resposta repetido significa que o cliente serviu
essa leitura a partir da cache:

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

A saída real ocupa mais linhas, com indentação. Cada leitura de relatório requer dois
pedidos: uma `input_required` ronda, seguida de uma nova tentativa que transporta a resposta.
Nenhum deles fica em cache, por isso os números saltam.

`npm start` serve o mesmo catálogo através de stdio para qualquer cliente MCP.

## Compreender os ficheiros

| Ficheiro | Função |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | O servidor do catálogo, um `RequestLog` de todos os pedidos que lhe chegam, e um endpoint HTTP Streamable em processo, protegido por tokens bearer de teste. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` para um contexto de autorização, `createCatalogClient()`, e `readWithInput()` para rondas MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) e [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | A demonstração stdio acima. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Um teste por cenário de contagem de pedidos. |

O servidor utiliza o `Server` de baixo nível porque o catálogo controla as suas próprias
páginas. Define a indicação de listagem para todo o servidor com `cacheHints` e devolve
`ttlMs` e `cacheScope` em cada leitura, tal como o servidor de Python.

`createCatalogClient()` fixa `2026-07-28`, passa `cachePartition` e um
partilhado opcional `responseCacheStore`, e desativa o preenchimento automático MRTR.
A secção seguinte explica porquê.

## Como o cliente de TypeScript coloca dados em cache

Por predefinição, o cliente de TypeScript coloca dados em cache, com um armazenamento privado em memória por
cliente. Difere do cliente de Python de formas que os testes tornam visíveis:

| Comportamento | Python `mcp` 2.3.0 | Cliente de TypeScript 2.4.0 |
| --- | --- | --- |
| Listagem sem cursor | Coloca em cache apenas a primeira página. | Percorre todas as páginas e coloca um agregado em cache, associado às indicações da primeira página. Neste caso, uma listagem sem cache envia dois pedidos. |
| Listagem com cursor, incluindo `""` | Chega sempre ao servidor. Um erro de `-32602` remove da cache a primeira página. | Chega sempre ao servidor. Um erro de `-32602` não remove nada da cache, pelo que o laboratório passa `cacheMode: 'refresh'` a tentar novamente. |
| Partição privada | `CacheConfig(partition=...)` | A opção `cachePartition` . |
| Relógio | `CacheConfig(clock=...)` | `Date.now`, lido ao criar o cliente. Os testes simulam primeiro `Date` a hora. |
| Alteração de listagem ou atualização de recurso num `subscriptions/listen` fluxo | O SDK remove automaticamente a entrada da cache. | O SDK remove automaticamente a entrada da cache. |
| Um resultado obtido através de `input_required`, ou de uma nova tentativa com semente | Nunca é colocado em cache. | `readResource()` coloca em cache o resultado final de uma troca preenchida automaticamente, usando apenas o URI como chave, e serve essa entrada numa nova tentativa posterior com semente. |

A especificação diz que os resultados de uma nova tentativa que transporta `inputResponses` ou
`requestState` **NÃO PODEM** ser colocados em cache. Também diz que os clientes **NÃO PODEM** servir
uma resposta em cache para um pedido cujo método ou parâmetros sejam diferentes dos do
pedido que a produziu. A última linha viola ambas as regras. O teste canário
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` demonstra-o: uma nova tentativa com semente `json` recebe o relatório `csv` em cache.

Por isso, o cliente do laboratório define `inputRequired: { autoFulfill: false }`. Em seguida,
`readResource()` rejeita um resultado `input_required` com
`UNSUPPORTED_RESULT_TYPE`, e `readWithInput()` encaminha cada ronda através de
`client.request()`, que nunca lê nem escreve na cache de respostas. Se o
teste canário começar a falhar após uma atualização do SDK, consulte as notas de versão antes de
remover esta proteção.

A especificação descreve cada página como uma resposta que pode ser colocada em cache de forma independente.
O agregado é uma opção de conceção do SDK; neste caso, continua a ser seguro porque o
servidor aplica uma única `cacheScope` a cada página, tal como a especificação
exige.

## Verificar

```powershell
npm test
```

Espere `pass 8` e `fail 0`. Os testes executam o servidor em processo através de
HTTP Streamable com um `fetch`personalizado, por isso nada fica à escuta numa porta. Os
tokens de teste `Bearer local-alice` e `Bearer local-bob` substituem
credenciais validadas; não são autenticação real.

Como exercício prático, faça com que `cachePartition()` devolva um valor constante e execute novamente os
testes. O teste de mudança de utilizador falha porque Bob recebe o perfil de Alice
em cache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restaure o hash antes de continuar.

## Proveniência do código-fonte

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` e
  `ClientResponseCache` no pacote `dist` publicado.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` e `acceptedContent()`.
- [Especificação de colocação em cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  e [especificação de paginação](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->