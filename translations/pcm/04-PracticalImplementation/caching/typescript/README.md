# Cache catalog for TypeScript

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis port of di [lesson wey dey cache](../README.md) dey serve di same catalog wit
di TypeScript SDK. E tests dey count requests wey reach di server for each
scenario from di
[fetch-count table](../README.md#count-the-requests-that-reach-the-server),
so make you first finish di Python lesson.

## Wetin you need and setup

Use Node.js 26.14.0. For dis directory:

```powershell
npm ci
npm run build
```

Di modular client, server and core packages dey pinned to 2.4.0, Zod to
4.6.7, `@types/node` to 26.0.0 and TypeScript to 6.0.3.

Di `cross-spawn` override pins di upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, as di repository convention dey do
for di patched Windows process-spawning dependency. npm dey verify di
lockfile archive integrity; no need to bypass TLS.

## Run

```powershell
npm run client
```

Di client dey start di server over stdio and print wetin each read return.
Like for di Python lesson, if response number repeat, e mean say di client serve
dat read from im cache:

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

Di real output spread across more lines. Each report read need two
requests: one `input_required` round, then one retry wey carry di answer.
Dem no dey cached, so di numbers skip.

`npm start` dey serve di same catalog over stdio for any MCP client.

## Understand di files

| File | Wetin e dey do |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Di catalog server, one `RequestLog` for every request wey reach am, plus one in-process Streamable HTTP endpoint wey dey behind fixture bearer tokens. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` for one authorization context, `createCatalogClient()`, and `readWithInput()` for MRTR rounds. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) and [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Di stdio demo wey dey above. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | One test for each fetch-count scenario. |

Di server dey use di low-level `Server` because di catalog dey control im own
pages. E dey set list hint for di whole server wit `cacheHints` and e dey return
`ttlMs` and `cacheScope` for each read, like di Python server.

`createCatalogClient()` pins `2026-07-28`, e pass `cachePartition` and one
optional shared `responseCacheStore`, and e dey turn off MRTR auto-fulfilment.
Di next section explain why.

## How di TypeScript client dey cache

Di TypeScript client dey cache by default, wit one private in-memory store for each
client. E different from di Python client for ways wey di tests dey show:

| Behaviour | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| List wey no get cursor | E dey cache only di first page. | E dey go through every page and cache one combined result under di first page hints. If list cold, e send two requests here. |
| List wey get cursor, including `""` | E always reach di server. One `-32602` error dey remove di cached first page. | E always reach di server. One `-32602` error no dey remove anything, so di lab dey pass `cacheMode: 'refresh'` to start again. |
| Private partition | `CacheConfig(partition=...)` | Di `cachePartition` option. |
| Clock | `CacheConfig(clock=...)` | `Date.now`, wey e read wen you construct di client. Di tests dey mock `Date` first. |
| List change or resource update on one `subscriptions/listen` stream | Di SDK dey remove di entry automatically. | Di SDK dey remove di entry automatically. |
| One result wey e get through `input_required`, or one seeded retry | E no dey cached at all. | `readResource()` E dey cache di final result of one auto-fulfilled exchange, keyed by URI alone, and serve dat entry to one later seeded retry. |

Di specification talk say results from one retry wey carry `inputResponses` or
`requestState` **MUST NOT** no dey cached. E still talk say clients **MUST NOT** serve
one cached response for request wey get different method or parameters from di
request wey produce am. Di last row break both rules. Di canary test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` prove am: one seeded `json` retry get di cached `csv` report.

So di lab client dey set `inputRequired: { autoFulfill: false }`. Den
`readResource()` dey reject one `input_required` result wit
`UNSUPPORTED_RESULT_TYPE`, and `readWithInput()` dey push every round through
`client.request()`, wey no dey read or write di response cache. If di
canary start to fail afta one SDK upgrade, check di release notes before
you remove dis guard.

Di specification describe each page as one response wey fit dey cached on im own.
Di aggregate na di SDK design choice; e dey safe here because di
server dey apply one `cacheScope` to every page, as di specification
require.

## Verify

```powershell
npm test
```

Expect `pass 8` and `fail 0`. Di tests dey run di server in process over
Streamable HTTP wit one custom `fetch`, so nothing dey listen on one port. Di
fixture tokens `Bearer local-alice` and `Bearer local-bob` dey stand in for
credentials wey don dey validated; dem no be real authentication.

As practice check, make `cachePartition()` return one constant and run di
tests again. Di caller-switch test go fail because Bob dey get Alice cached
profile:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restore di hash before you continue.

## Source provenance

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` and
  `ClientResponseCache` for di published `dist` bundle.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` and `acceptedContent()`.
- [Caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  and [pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->