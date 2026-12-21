# TypeScript ਵਿੱਚ ਇੱਕ ਕੈਟਾਲੌਗ ਕੈਸ਼ ਕਰੋ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ [ਕੈਸ਼ਿੰਗ ਪਾਠ](../README.md) ਦਾ ਪੋਰਟ ਉਸੇ ਕੈਟਾਲੌਗ ਨੂੰ
TypeScript SDK ਨਾਲ ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਇਸ ਦੇ ਟੈਸਟ ਹਰ
ਸਥਿਤੀ ਵਿੱਚ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਕਰਦੇ ਹਨ—
[ਫੈਚ-ਗਿਣਤੀ ਸਾਰਣੀ](../README.md#count-the-requests-that-reach-the-server),
ਇਸ ਲਈ ਪਹਿਲਾਂ Python ਪਾਠ ਪੂਰਾ ਕਰੋ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Node.js 26.14.0 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
npm ci
npm run build
```

ਮਾਡਿਊਲਰ ਕਲਾਇੰਟ, ਸਰਵਰ ਅਤੇ ਕੋਰ ਪੈਕੇਜ 2.4.0 ਉੱਤੇ ਪਿੰਨ ਕੀਤੇ ਗਏ ਹਨ, Zod ਨੂੰ
4.6.7, `@types/node` 26.0.0 ਉੱਤੇ ਅਤੇ TypeScript ਨੂੰ 6.0.3 ਉੱਤੇ ਪਿੰਨ ਕੀਤਾ ਗਿਆ ਹੈ।

ਇਹ `cross-spawn` ਓਵਰਰਾਈਡ ਅੱਪਸਟ੍ਰੀਮ 7.1.1 ਰਿਲੀਜ਼ ਕਮਿਟ ਨੂੰ ਪਿੰਨ ਕਰਦਾ ਹੈ
`f408280b07671b1c24d22c7282259016da80403a`, ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰਿਵਾਜ ਅਨੁਸਾਰ
ਪੈਚ ਕੀਤੀ Windows ਪ੍ਰੋਸੈਸ-ਸਪੌਨਿੰਗ ਨਿਰਭਰਤਾ ਲਈ। npm
ਲੌਕਫ਼ਾਈਲ ਦੇ ਆਰਕਾਈਵ ਦੀ ਇਕਸਾਰਤਾ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; TLS ਨੂੰ ਬਾਈਪਾਸ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ।

## ਚਲਾਓ

```powershell
npm run client
```

ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ stdio ਰਾਹੀਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਹਰ ਰੀਡ ਤੋਂ ਕੀ ਵਾਪਸ ਮਿਲਿਆ।
Python ਪਾਠ ਵਾਂਗ, ਜੇ ਜਵਾਬ ਨੰਬਰ ਦੁਹਰਾਇਆ ਜਾਂਦਾ ਹੈ ਤਾਂ ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਕਲਾਇੰਟ ਨੇ
ਉਹ ਰੀਡ ਆਪਣੇ ਕੈਸ਼ ਤੋਂ ਪੇਸ਼ ਕੀਤੀ:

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

ਅਸਲ ਆਉਟਪੁੱਟ ਹੋਰ ਕਈ ਲਾਈਨਾਂ ਵਿੱਚ ਇੰਡੈਂਟ ਕੀਤੀ ਹੁੰਦੀ ਹੈ। ਹਰ ਰਿਪੋਰਟ ਰੀਡ ਲਈ ਦੋ
ਬੇਨਤੀਆਂ ਲੱਗਦੀਆਂ ਹਨ: ਇੱਕ `input_required` ਰਾਊਂਡ, ਫਿਰ ਜਵਾਬ ਲੈ ਕੇ ਆਉਣ ਵਾਲੀ ਇੱਕ ਰੀਟ੍ਰਾਈ।
ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਕੈਸ਼ ਨਹੀਂ ਹੁੰਦੀ, ਇਸ ਲਈ ਨੰਬਰ ਛੱਡ ਕੇ ਅੱਗੇ ਵਧਦੇ ਹਨ।

`npm start` ਕਿਸੇ ਵੀ MCP ਕਲਾਇੰਟ ਲਈ ਉਹੀ ਕੈਟਾਲੌਗ stdio ਰਾਹੀਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ।

## ਫ਼ਾਈਲਾਂ ਨੂੰ ਸਮਝੋ

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਕਰਦੀ ਹੈ |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | ਕੈਟਾਲੌਗ ਸਰਵਰ, ਹਰ ਉਸ ਬੇਨਤੀ ਦਾ `RequestLog` ਜੋ ਇਸ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ, ਅਤੇ ਫਿਕਸਚਰ ਬੇਅਰਰ ਟੋਕਨਾਂ ਪਿੱਛੇ ਇੱਕ ਇਨ-ਪ੍ਰੋਸੈਸ Streamable HTTP ਐਂਡਪੌਇੰਟ। |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` ਇੱਕ ਅਧਿਕਾਰ ਸੰਦਰਭ ਲਈ, `createCatalogClient()`, ਅਤੇ `readWithInput()` MRTR ਰਾਊਂਡਾਂ ਲਈ। |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ਅਤੇ [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | ਉੱਪਰ ਦਿੱਤਾ stdio ਡੈਮੋ। |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ਹਰ ਫੈਚ-ਗਿਣਤੀ ਸਥਿਤੀ ਲਈ ਇੱਕ ਟੈਸਟ। |

ਸਰਵਰ ਹੇਠਲੇ-ਪੱਧਰ ਦਾ `Server` ਵਰਤਦਾ ਹੈ, ਕਿਉਂਕਿ ਕੈਟਾਲੌਗ ਆਪਣੇ
ਪੰਨਿਆਂ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦਾ ਹੈ। ਇਹ ਸੂਚੀ ਹਿੰਟ ਨੂੰ ਸਰਵਰ-ਵਿਆਪੀ ਤੌਰ 'ਤੇ `cacheHints` ਨਾਲ ਸੈੱਟ ਕਰਦਾ ਹੈ ਅਤੇ
`ttlMs` ਅਤੇ `cacheScope` ਹਰ ਰੀਡ ਉੱਤੇ ਵਾਪਸ ਕਰਦਾ ਹੈ, Python ਸਰਵਰ ਵਾਂਗ।

`createCatalogClient()` ਪਿੰਨ ਕਰਦਾ ਹੈ `2026-07-28`, ਪਾਸ ਕਰਦਾ ਹੈ `cachePartition` ਅਤੇ ਇੱਕ
ਵਿਕਲਪਿਕ ਸਾਂਝਾ `responseCacheStore`, ਅਤੇ MRTR ਦੀ ਆਟੋ-ਪੂਰਤੀ ਬੰਦ ਕਰਦਾ ਹੈ।
ਅਗਲਾ ਭਾਗ ਦੱਸਦਾ ਹੈ ਕਿ ਕਿਉਂ।

## TypeScript ਕਲਾਇੰਟ ਕਿਵੇਂ ਕੈਸ਼ ਕਰਦਾ ਹੈ

TypeScript ਕਲਾਇੰਟ ਮੂਲ ਰੂਪ ਵਿੱਚ ਕੈਸ਼ ਕਰਦਾ ਹੈ ਅਤੇ ਹਰ
ਕਲਾਇੰਟ ਲਈ ਵੱਖਰਾ ਇਨ-ਮੈਮੋਰੀ ਸਟੋਰ ਰੱਖਦਾ ਹੈ। ਇਹ Python ਕਲਾਇੰਟ ਤੋਂ ਵੱਖਰਾ ਹੈ; ਟੈਸਟਾਂ ਵਿੱਚ ਇਹ ਫ਼ਰਕ ਸਪਸ਼ਟ ਹੁੰਦੇ ਹਨ:

| ਵਿਹਾਰ | Python `mcp` 2.3.0 | TypeScript ਕਲਾਇੰਟ 2.4.0 |
| --- | --- | --- |
| ਕਰਸਰ ਤੋਂ ਬਿਨਾਂ ਸੂਚੀ | ਸਿਰਫ਼ ਪਹਿਲਾ ਪੰਨਾ ਕੈਸ਼ ਕਰਦਾ ਹੈ। | ਹਰ ਪੰਨੇ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਪਹਿਲੇ ਪੰਨੇ ਦੇ ਹਿੰਟਾਂ ਹੇਠ ਇੱਕ ਇਕੱਠਾ ਨਤੀਜਾ ਕੈਸ਼ ਕਰਦਾ ਹੈ। ਇੱਥੇ ਠੰਢੀ ਸੂਚੀ ਲਈ ਦੋ ਬੇਨਤੀਆਂ ਭੇਜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। |
| ਕਰਸਰ ਨਾਲ ਸੂਚੀ, ਸਮੇਤ `""` | ਹਮੇਸ਼ਾ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ। ਇੱਕ `-32602` ਗਲਤੀ ਕੈਸ਼ ਕੀਤੇ ਪਹਿਲੇ ਪੰਨੇ ਨੂੰ ਹਟਾ ਦਿੰਦੀ ਹੈ। | ਹਮੇਸ਼ਾ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ। ਇੱਕ `-32602` ਗਲਤੀ ਕੁਝ ਵੀ ਨਹੀਂ ਹਟਾਉਂਦੀ, ਇਸ ਲਈ ਲੈਬ ਨੂੰ `cacheMode: 'refresh'` ਮੁੜ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਮਿਲਦਾ ਹੈ। |
| ਨਿੱਜੀ ਭਾਗ | `CacheConfig(partition=...)` | ਇਹ `cachePartition` ਵਿਕਲਪ। |
| ਘੜੀ | `CacheConfig(clock=...)` | `Date.now`, ਕਲਾਇੰਟ ਬਣਾਉਂਦੇ ਸਮੇਂ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ। ਟੈਸਟ `Date` ਪਹਿਲਾਂ ਨਕਲੀ ਬਣਾਉਂਦੇ ਹਨ। |
| ਕਿਸੇ `subscriptions/listen` ਸਟ੍ਰੀਮ ਉੱਤੇ ਸੂਚੀ ਵਿੱਚ ਤਬਦੀਲੀ ਜਾਂ ਸਰੋਤ ਅੱਪਡੇਟ | SDK ਐਂਟਰੀ ਨੂੰ ਆਪਣੇ ਆਪ ਹਟਾ ਦਿੰਦਾ ਹੈ। | SDK ਐਂਟਰੀ ਨੂੰ ਆਪਣੇ ਆਪ ਹਟਾ ਦਿੰਦਾ ਹੈ। |
| ਰਾਹੀਂ ਪ੍ਰਾਪਤ ਨਤੀਜਾ `input_required`, ਜਾਂ ਬੀਜੀ ਹੋਈ ਰੀਟ੍ਰਾਈ | ਕਦੇ ਕੈਸ਼ ਨਹੀਂ ਹੁੰਦਾ। | `readResource()` URI ਨੂੰ ਇਕੱਲੀ ਕੁੰਜੀ ਬਣਾ ਕੇ ਆਟੋ-ਪੂਰੇ ਕੀਤੇ ਅਦਲਾ-ਬਦਲੀ ਦਾ ਅੰਤਿਮ ਨਤੀਜਾ ਕੈਸ਼ ਕਰਦਾ ਹੈ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਬੀਜੀ ਹੋਈ ਰੀਟ੍ਰਾਈ ਨੂੰ ਉਹ ਐਂਟਰੀ ਪੇਸ਼ ਕਰਦਾ ਹੈ। |

ਵਿਸ਼ੇਸ਼ਤਾ ਕਹਿੰਦੀ ਹੈ ਕਿ ਜਵਾਬ ਨਾਲ ਆਉਣ ਵਾਲੀ ਰੀਟ੍ਰਾਈ ਤੋਂ ਪ੍ਰਾਪਤ ਨਤੀਜੇ `inputResponses` ਜਾਂ
`requestState` **ਬਿਲਕੁਲ ਨਹੀਂ** ਕੈਸ਼ ਕੀਤੇ ਜਾਣੇ ਚਾਹੀਦੇ। ਇਹ ਇਹ ਵੀ ਕਹਿੰਦੀ ਹੈ ਕਿ ਕਲਾਇੰਟਾਂ ਨੂੰ **ਬਿਲਕੁਲ ਨਹੀਂ** ਪੇਸ਼ ਕਰਨਾ ਚਾਹੀਦਾ
ਕਿਸੇ ਅਜਿਹੀ ਬੇਨਤੀ ਲਈ ਕੈਸ਼ ਕੀਤਾ ਜਵਾਬ ਜਿਸ ਦੀ ਵਿਧੀ ਜਾਂ ਪੈਰਾਮੀਟਰ ਉਸ
ਬੇਨਤੀ ਤੋਂ ਵੱਖਰੇ ਹੋਣ ਜਿਸ ਨੇ ਉਹ ਜਵਾਬ ਪੈਦਾ ਕੀਤਾ ਸੀ। ਆਖ਼ਰੀ ਕਤਾਰ ਦੋਵੇਂ ਨਿਯਮ ਤੋੜਦੀ ਹੈ। ਕੈਨਰੀ ਟੈਸਟ
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` ਇਸ ਨੂੰ ਸਾਬਤ ਕਰਦਾ ਹੈ: ਬੀਜੀ ਹੋਈ `json` ਰੀਟ੍ਰਾਈ ਨੂੰ ਕੈਸ਼ ਕੀਤੀ `csv` ਰਿਪੋਰਟ ਮਿਲਦੀ ਹੈ।

ਇਸ ਲਈ ਲੈਬ ਕਲਾਇੰਟ ਸੈੱਟ ਕਰਦਾ ਹੈ `inputRequired: { autoFulfill: false }`. ਫਿਰ
`readResource()` ਇੱਕ `input_required` ਨਤੀਜੇ ਨੂੰ
`UNSUPPORTED_RESULT_TYPE`ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ, ਅਤੇ `readWithInput()` ਹਰ ਰਾਊਂਡ ਨੂੰ ਇਸ ਰਾਹੀਂ ਚਲਾਉਂਦਾ ਹੈ
`client.request()`, ਜੋ ਕਦੇ ਵੀ ਜਵਾਬ ਕੈਸ਼ ਨੂੰ ਪੜ੍ਹਦਾ ਜਾਂ ਲਿਖਦਾ ਨਹੀਂ। ਜੇ SDK ਅੱਪਗ੍ਰੇਡ ਤੋਂ ਬਾਅਦ
ਕੈਨਰੀ ਫੇਲ੍ਹ ਹੋਣ ਲੱਗੇ, ਤਾਂ ਇਹ ਗਾਰਡ ਹਟਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
ਰਿਲੀਜ਼ ਨੋਟਸ ਦੇਖੋ।

ਵਿਸ਼ੇਸ਼ਤਾ ਹਰ ਪੰਨੇ ਨੂੰ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਕੈਸ਼ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਜਵਾਬ ਵਜੋਂ ਦਰਸਾਉਂਦੀ ਹੈ।
ਇਕੱਠਾ ਨਤੀਜਾ SDK ਦੀ ਡਿਜ਼ਾਈਨ ਚੋਣ ਹੈ; ਇੱਥੇ ਇਹ ਸੁਰੱਖਿਅਤ ਰਹਿੰਦਾ ਹੈ ਕਿਉਂਕਿ
ਸਰਵਰ ਇੱਕੋ `cacheScope` ਹਰ ਪੰਨੇ ਉੱਤੇ ਲਾਗੂ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ ਵਿਸ਼ੇਸ਼ਤਾ
ਲਾਜ਼ਮੀ ਕਰਦੀ ਹੈ।

## ਪੜਤਾਲ ਕਰੋ

```powershell
npm test
```

ਇਹ ਉਮੀਦ ਰੱਖੋ `pass 8` ਅਤੇ `fail 0`. ਟੈਸਟ ਸਰਵਰ ਨੂੰ ਇਨ-ਪ੍ਰੋਸੈਸ
Streamable HTTP ਨਾਲ ਇੱਕ ਕਸਟਮ `fetch`ਰਾਹੀਂ ਚਲਾਉਂਦੇ ਹਨ, ਇਸ ਲਈ ਕੋਈ ਚੀਜ਼ ਪੋਰਟ 'ਤੇ ਨਹੀਂ ਸੁਣਦੀ।
ਫਿਕਸਚਰ ਟੋਕਨ `Bearer local-alice` ਅਤੇ `Bearer local-bob` ਪ੍ਰਮਾਣਿਤ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਥਾਂ ਵਰਤੇ ਜਾਂਦੇ ਹਨ
; ਇਹ ਅਸਲ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ ਹਨ।

ਅਭਿਆਸ ਵਜੋਂ, `cachePartition()` ਨੂੰ ਇੱਕ ਸਥਿਰ ਮੁੱਲ ਵਾਪਸ ਕਰਨ ਲਈ ਬਣਾਓ ਅਤੇ
ਟੈਸਟ ਮੁੜ ਚਲਾਓ। ਕਾਲਰ-ਸਵਿੱਚ ਟੈਸਟ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ ਕਿਉਂਕਿ Bob ਨੂੰ Alice ਦੀ
ਕੈਸ਼ ਕੀਤੀ ਪ੍ਰੋਫ਼ਾਈਲ ਮਿਲਦੀ ਹੈ:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ ਹੈਸ਼ ਨੂੰ ਮੁੜ ਪਹਿਲਾਂ ਵਾਂਗ ਕਰੋ।

## ਸਰੋਤ ਦਾ ਮੂਲ

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ਅਤੇ
  `ClientResponseCache` ਪ੍ਰਕਾਸ਼ਿਤ `dist` ਬੰਡਲ ਵਿੱਚ।
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ਅਤੇ `acceptedContent()`.
- [ਕੈਸ਼ਿੰਗ ਵਿਸ਼ੇਸ਼ਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ਅਤੇ [ਪੰਨਾ-ਵੰਡ ਵਿਸ਼ੇਸ਼ਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->