# TypeScript-এ একটি ক্যাটালগ ক্যাশ করুন

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এর এই পোর্ট [ক্যাশিং পাঠের](../README.md) একই ক্যাটালগ পরিবেশন করে
TypeScript SDK। এর পরীক্ষাগুলো প্রতিটি
পরিস্থিতিতে সার্ভারে পৌঁছানো অনুরোধের সংখ্যা গুনে
[আনার-সংখ্যার সারণি](../README.md#count-the-requests-that-reach-the-server),
তাই আগে Python পাঠটি শেষ করুন।

## পূর্বশর্ত ও সেটআপ

Node.js 26.14.0 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
npm ci
npm run build
```

মডিউলার client, server এবং core প্যাকেজগুলো 2.4.0-এ, Zod
4.6.7, `@types/node` 26.0.0-এ এবং TypeScript 6.0.3-এ নির্দিষ্ট করা আছে।

এই `cross-spawn` override-টি upstream 7.1.1 release commit নির্দিষ্ট করে
`f408280b07671b1c24d22c7282259016da80403a`, repository-র রীতি অনুসরণ করে
সংশোধিত Windows process-spawning dependency-টির জন্য। npm
lockfile-এর archive integrity যাচাই করে; TLS bypass-এর প্রয়োজন নেই।

## চালান

```powershell
npm run client
```

client-টি stdio-র মাধ্যমে server চালু করে এবং প্রতিটি read-এর ফলাফল দেখায়।
Python পাঠের মতোই, একই response নম্বরের পুনরাবৃত্তি বোঝায় যে client তার
cache থেকে ওই read পরিবেশন করেছে:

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

আসল আউটপুট আরও কয়েকটি লাইনে ইন্ডেন্ট করা। প্রতিটি report read-এ দুটি
অনুরোধ লাগে: একটি `input_required` round, এরপর উত্তরসহ একটি retry।
কোনোটিই ক্যাশ করা হয় না, তাই নম্বরগুলো বাদ পড়ে।

`npm start` যেকোনো MCP client-এর জন্য stdio-র মাধ্যমে একই ক্যাটালগ পরিবেশন করে।

## ফাইলগুলো বুঝুন

| ফাইল | এর কাজ |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | ক্যাটালগ server, একটি `RequestLog` সেখানে পৌঁছানো প্রতিটি অনুরোধের, এবং fixture bearer token-এর পেছনে একটি in-process Streamable HTTP endpoint। |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` একটি authorization context-এর জন্য, `createCatalogClient()`, এবং `readWithInput()` MRTR round-এর জন্য। |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) এবং [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | উপরের stdio demo। |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | প্রতিটি fetch-count পরিস্থিতির জন্য একটি করে পরীক্ষা। |

server-টি low-level `Server` ব্যবহার করে, কারণ ক্যাটালগ নিজেই তার
page নিয়ন্ত্রণ করে। এটি server-জুড়ে list hint সেট করে `cacheHints` এবং
`ttlMs` ও `cacheScope` প্রতিটি read-এ ফেরত দেয়, Python server-এর মতো।

`createCatalogClient()` নির্দিষ্ট করে `2026-07-28`, পাস করে `cachePartition` এবং একটি
ঐচ্ছিক শেয়ার করা `responseCacheStore`, এবং MRTR auto-fulfilment বন্ধ করে দেয়।
পরের অংশে এর কারণ ব্যাখ্যা করা হয়েছে।

## TypeScript client কীভাবে ক্যাশ করে

TypeScript client ডিফল্টভাবেই ক্যাশ করে; প্রতিটি
client-এর জন্য আলাদা in-memory store থাকে। পরীক্ষাগুলোতে দৃশ্যমান এমন কিছু দিক থেকে এটি Python client থেকে আলাদা:

| আচরণ | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| cursor ছাড়া list | শুধু প্রথম page ক্যাশ করে। | সব page ধরে এগিয়ে যায় এবং প্রথম page-এর hint-এর অধীনে একটি aggregate ক্যাশ করে। এখানে cold list-এ দুটি অনুরোধ যায়। |
| cursor-সহ list, যার মধ্যে `""` | সবসময় server-এ পৌঁছায়। একটি `-32602` ত্রুটি ক্যাশ করা প্রথম page সরিয়ে দেয়। | সবসময় server-এ পৌঁছায়। একটি `-32602` ত্রুটি কিছুই সরায় না, তাই ল্যাবটি পাস করে `cacheMode: 'refresh'` আবার শুরু করতে। |
| ব্যক্তিগত partition | `CacheConfig(partition=...)` | এই `cachePartition` option। |
| Clock | `CacheConfig(clock=...)` | `Date.now`, client তৈরি করার সময় পড়া হয়। পরীক্ষাগুলো mock করে `Date` প্রথমে। |
| কোনো `subscriptions/listen` stream-এ list পরিবর্তন বা resource update | SDK স্বয়ংক্রিয়ভাবে entry-টি সরিয়ে দেয়। | SDK স্বয়ংক্রিয়ভাবে entry-টি সরিয়ে দেয়। |
| এর মাধ্যমে পাওয়া একটি ফলাফল `input_required`, অথবা seeded retry | কখনো ক্যাশ করা হয় না। | `readResource()` auto-fulfilled exchange-এর চূড়ান্ত ফলাফল শুধু URI-কে key হিসেবে নিয়ে ক্যাশ করে এবং পরবর্তী seeded retry-তে সেই entry পরিবেশন করে। |

specification বলেছে, যে retry-তে `inputResponses` অথবা
`requestState` **অবশ্যই নয়** বহনকারী ফলাফল ক্যাশ করা। আরও বলা হয়েছে, client-গুলো **অবশ্যই নয়** পরিবেশন করতে পারে
এমন অনুরোধের জন্য ক্যাশ করা response, যার method বা parameter আলাদা
যে অনুরোধে সেটি তৈরি হয়েছিল তার থেকে। শেষ সারিটি এই দুই নিয়মই ভঙ্গ করে। canary test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` এটি প্রমাণ করে: seeded `json` retry-তে ক্যাশ করা `csv` report পাওয়া যায়।

তাই ল্যাবের client সেট করে `inputRequired: { autoFulfill: false }`. এরপর
`readResource()` একটি `input_required` ফলাফল প্রত্যাখ্যান করে
`UNSUPPORTED_RESULT_TYPE`, এবং `readWithInput()` প্রতিটি round পরিচালনা করে
`client.request()`দিয়ে, যা কখনো response cache পড়ে না বা লেখে না। যদি
SDK upgrade-এর পরে canary ব্যর্থ হতে শুরু করে, এই guard সরানোর আগে
release note দেখে নিন।

specification-এ প্রতিটি page-কে স্বাধীনভাবে ক্যাশযোগ্য response হিসেবে বর্ণনা করা হয়েছে।
aggregate হলো SDK-এর নকশাগত পছন্দ; এখানে এটি নিরাপদ থাকে, কারণ
server প্রতিটি page-এ একই `cacheScope` প্রয়োগ করে, যেমন specification
নির্দেশ দেয়।

## যাচাই করুন

```powershell
npm test
```

প্রত্যাশা করুন `pass 8` এবং `fail 0`. পরীক্ষাগুলো server-কে in-process-এ চালায়
একটি custom `fetch`সহ Streamable HTTP-র মাধ্যমে, তাই কোনো port-এ কিছু listen করে না।
fixture token-গুলো `Bearer local-alice` এবং `Bearer local-bob` এর বিকল্প হিসেবে কাজ করে
যাচাইকৃত credential-এর; এগুলো আসল authentication নয়।

অনুশীলন হিসেবে, `cachePartition()` একটি ধ্রুবক ফেরত দিতে বাধ্য করুন এবং
আবার চালান। caller-switch test ব্যর্থ হবে, কারণ Bob-কে Alice-এর ক্যাশ করা
profile পরিবেশন করা হয়:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

এগোনোর আগে hash-টি আগের অবস্থায় ফিরিয়ে আনুন।

## উৎসের উৎস-সংক্রান্ত তথ্য

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` এবং
  `ClientResponseCache` প্রকাশিত `dist` bundle-এ।
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` এবং `acceptedContent()`.
- [ক্যাশিং specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  এবং [pagination specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->