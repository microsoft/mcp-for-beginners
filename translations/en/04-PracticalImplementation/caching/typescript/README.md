# Cache a catalog in TypeScript

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This port of the [caching lesson](../README.md) serves the same catalog with
the TypeScript SDK. Its tests count the requests that reach the server in each
scenario from the
[fetch-count table](../README.md#count-the-requests-that-reach-the-server),
so finish the Python lesson first.

## Prerequisites and setup

Use Node.js 26.14.0. In this directory:

```powershell
npm ci
npm run build
```

The modular client, server and core packages are pinned to 2.4.0, Zod to
4.6.7, `@types/node` to 26.0.0 and TypeScript to 6.0.3.

The `cross-spawn` override pins the upstream 7.1.1 release commit
`f408280b07671b1c24d22c7282259016da80403a`, following the repository convention
for the patched Windows process-spawning dependency. npm verifies the
lockfile's archive integrity; no TLS bypass is needed.

## Run

```powershell
npm run client
```

The client starts the server over stdio and prints what each read returned.
As in the Python lesson, a repeated response number means the client served
that read from its cache:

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

The real output is indented across more lines. Each report read takes two
requests: an `input_required` round, then a retry that carries the answer.
Neither is cached, so the numbers skip.

`npm start` serves the same catalog over stdio for any MCP client.

## Understand the files

| File | What it does |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | The catalog server, a `RequestLog` of every request that reaches it, and an in-process Streamable HTTP endpoint behind fixture bearer tokens. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` for an authorization context, `createCatalogClient()`, and `readWithInput()` for MRTR rounds. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) and [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | The stdio demo above. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | One test per fetch-count scenario. |

The server uses the low-level `Server` because the catalog controls its own
pages. It sets the list hint server-wide with `cacheHints` and returns
`ttlMs` and `cacheScope` on each read, like the Python server.

`createCatalogClient()` pins `2026-07-28`, passes `cachePartition` and an
optional shared `responseCacheStore`, and turns off MRTR auto-fulfilment.
The next section explains why.

## How the TypeScript client caches

The TypeScript client caches by default, with a private in-memory store per
client. It differs from the Python client in ways the tests make visible:

| Behavior | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| List without a cursor | Caches the first page only. | Walks every page and caches one aggregate under the first page's hints. A cold list sends two requests here. |
| List with a cursor, including `""` | Always reaches the server. A `-32602` error evicts the cached first page. | Always reaches the server. A `-32602` error doesn't evict anything, so the lab passes `cacheMode: 'refresh'` to start again. |
| Private partition | `CacheConfig(partition=...)` | The `cachePartition` option. |
| Clock | `CacheConfig(clock=...)` | `Date.now`, read when you construct the client. The tests mock `Date` first. |
| List change or resource update on a `subscriptions/listen` stream | The SDK evicts the entry automatically. | The SDK evicts the entry automatically. |
| A result reached through `input_required`, or a seeded retry | Never cached. | `readResource()` caches the final result of an auto-fulfilled exchange, keyed by URI alone, and serves that entry to a later seeded retry. |

The specification says results from a retry that carries `inputResponses` or
`requestState` **MUST NOT** be cached. It also says clients **MUST NOT** serve
a cached response for a request whose method or parameters differ from the
request that produced it. The last row breaks both rules. The canary test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` proves it: a seeded `json` retry gets the cached `csv` report.

So the lab client sets `inputRequired: { autoFulfill: false }`. Then
`readResource()` rejects an `input_required` result with
`UNSUPPORTED_RESULT_TYPE`, and `readWithInput()` drives every round through
`client.request()`, which never reads or writes the response cache. If the
canary starts failing after an SDK upgrade, check the release notes before
you remove this guard.

The specification describes each page as an independently cacheable response.
The aggregate is the SDK's design choice; it stays safe here because the
server applies one `cacheScope` to every page, as the specification
requires.

## Verify

```powershell
npm test
```

Expect `pass 8` and `fail 0`. The tests run the server in process over
Streamable HTTP with a custom `fetch`, so nothing listens on a port. The
fixture tokens `Bearer local-alice` and `Bearer local-bob` stand in for
validated credentials; they aren't real authentication.

As a practice check, make `cachePartition()` return a constant and run the
tests again. The caller-switch test fails because Bob is served Alice's
cached profile:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restore the hash before you continue.

## Source provenance

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` and
  `ClientResponseCache` in the published `dist` bundle.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` and `acceptedContent()`.
- [Caching specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  and [pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->