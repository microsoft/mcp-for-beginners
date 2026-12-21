# TypeScript মাইগ্রেশন কার্ড

> এই পাঠের লক্ষ্য [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP সার্ভার ও ক্লায়েন্টকে v1
`@modelcontextprotocol/sdk` প্যাকেজ (2025-11-25 এবং তার আগের সংস্করণ) থেকে v2.4.0-এর
মডুলার প্যাকেজে স্থানান্তর করতে এই কার্ড ব্যবহার করুন (2026-07-28)। এখানকার প্রতিটি API নাম যাচাই করা হয়েছে SDK সোর্সের
[v2.4.0 ট্যাগের](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
বিরুদ্ধে।

> [!IMPORTANT]
> ধাপ ৫ চালানো হয়েছে Node.js 26.14.0 এবং Python 3.13.14 দিয়ে (2026-12-04)।
> অন্যান্য স্নিপেট আলাদাভাবে চালানো হয়নি। সেগুলোর API নাম ও উদ্ধৃত আচরণ
> প্রতিটি বিভাগে লিঙ্ক করা ট্যাগযুক্ত সোর্স ও ডকুমেন্টেশন থেকে নেওয়া হয়েছে।

দুটি অফিশিয়াল গাইড হলো:

- [v1.x থেকে v2-তে আপগ্রেড](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  প্যাকেজ স্থানান্তর।
- [2026-07-28 সংশোধন সমর্থন](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  প্রোটোকল স্থানান্তর। অন্যথায় উল্লেখ না থাকলে নিচের লাইন নম্বরগুলো এই ফাইলের।

## ধাপ ১: v1 মনোলিথ ছেড়ে আসুন

v1-এ সবকিছু ছিল `@modelcontextprotocol/sdk`-এ। v2-তে তা ভাগ করা হয়েছে:

| প্যাকেজ | সংস্করণ | যা থেকে ইমপোর্ট করবেন |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`। Stdio রয়েছে `./stdio` সাবপাথে: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`। Stdio রয়েছে `./stdio` সাবপাথে: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod-এর `*Schema` কনস্ট্যান্ট। |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`। Node অ্যাডাপ্টারের নিজস্ব সংস্করণক্রম রয়েছে। |

কোডমড প্যাকেজের রুটে চালান, এখানে নয়: `./src`, কারণ এটি আরও পুনর্লিখন করে
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

কোডমড অধিকাংশ নাম পরিবর্তন সামলায়। যেগুলো আপনার চোখে পড়বে:

- **Stdio ইমপোর্ট সাবপাথে চলে যায়**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` হয়ে যায়
  `@modelcontextprotocol/client/stdio`.
- **ভ্যারিয়াডিক `server.tool()` সরানো হয়েছে**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)। ব্যবহার করুন `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` এখন `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)। লোকাল ব্যর্থতাগুলো হয় `SdkError`, আর HTTP ব্যর্থতাগুলো হয়
  `SdkHttpError` যার সঙ্গে একটি টাইপযুক্ত `.status`.

## ধাপ ২: শুধু আপগ্রেড করলেও 2025-11-25 প্রোটোকলই ব্যবহৃত হয়

প্যাকেজ স্থানান্তর করলে ওয়্যার প্রোটোকল বদলায় না। আপগ্রেড গাইডের ধাপ ৭-এ বলা হয়েছে
(`SKILL.md` L38-44): যে সার্ভার এখনও কল করে
`server.connect(new StdioServerTransport())` তা শুধু 2025 যুগের ক্লায়েন্টকে সেবা দেয়, এবং
“2026-07-28-এ পিন করা ক্লায়েন্ট তাতে সংযোগ করতে পারে না”। ক্লায়েন্টের দিকে,
“ডিফল্টভাবে `Client.connect()` একই 2025 `initialize` হ্যান্ডশেক সম্পাদন করে
যা v1.x-এর মতো, বাইটে বাইটে অভিন্ন” (L43-44).

তাই হাতে তৈরি ডিফল্ট ক্লায়েন্ট এখনও একটি লিগ্যাসি ক্লায়েন্ট:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ধাপ ৩: ক্লায়েন্টে অপ্ট ইন করুন

যোগ করুন `versionNegotiation` ক্লায়েন্ট অপশনে (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` হলো `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
এবং `getNegotiatedProtocolVersion()` রয়েছে `client.ts` L1397 ও L1386-এ।

| `mode` | শুধু 2025 সমর্থনকারী পিয়ারের সঙ্গে যা ঘটে |
| --- | --- |
| অনুপস্থিত বা `'legacy'` (ডিফল্ট) | কোনো প্রোব নেই। `initialize`, v1-এর মতো। |
| `'auto'` | প্রোব করে `server/discover`, তারপর ফলব্যাক করে `initialize`. `getProtocolEra()` রিটার্ন করে `'legacy'`. |
| `{ pin: '2026-07-28' }` | কোনো ফলব্যাক নেই। `connect()` দিয়ে প্রত্যাখ্যান করে `SdkError(EraNegotiationFailed)` (L57-58; “পিন মোডে ফলব্যাক নেই” রয়েছে `versionNegotiation.ts` L528-530). |

পিন সারিটি এই ল্যাবের “নীরব ডাউনগ্রেড ব্যর্থ হয়” নিয়ম, যা SDK-তে অন্তর্নির্মিত।

### যা `'auto'` যুগের প্রমাণ হিসেবে বিবেচনা করে

গাইডের প্রোব নীতি (L68-89) স্পেসিফিকেশনের
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
এবং
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
পশ্চাৎ-সামঞ্জস্যের নিয়মের সঙ্গে মেলে, আর প্রমাণীকরণে এটি Python SDK 2.3.0-এর চেয়ে কঠোর:

- **প্রমাণীকরণ কখনও যুগ নির্বাচন করে না.** “একটি HTTP `401` বা `403` প্রোব প্রত্যাখ্যান করলে তা
  কখনও যুগের প্রমাণ নয়”। `connect()` দিয়ে প্রত্যাখ্যান করে একটি `SdkHttpError` যার কোড
  `ClientHttpAuthentication` বা `ClientHttpForbidden`, এবং ফলব্যাক করে না
  (L75-82)। সোর্সে প্রোব এটিকে শ্রেণিবদ্ধ করে `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx-ও যুগের প্রমাণ নয়.** এটি প্রত্যাখ্যান করে
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **টাইমআউট ট্রান্সপোর্টের ওপর নির্ভর করে.** stdio-তে, এর মধ্যে উত্তর না এলে `timeoutMs`
  তা লিগ্যাসি বোঝায়, তাই ক্লায়েন্ট ফলব্যাক করে। HTTP-তে এটি প্রত্যাখ্যান করে
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` রয়েছে
  `versionNegotiation.ts` L53-এ।
- **stdio প্রোব একটি সমান্তরাল প্রক্রিয়ায় চলে.** যখন `StdioClientTransport`, তখন
  SDK একটি স্বল্পস্থায়ী দ্বিতীয় প্রক্রিয়া থেকে প্রোব করে। আপনার সেশনের নিজস্ব প্রক্রিয়া
  কখনও দেখতে পায় না `server/discover` (L91-98)। গাইডের কারণ: rmcp সার্ভার বন্ধ হয়ে যায়
  এর আগে আসা যেকোনো অনুরোধে `initialize`। তাই ফলব্যাকের TypeScript ওয়্যার
  রেকর্ডিংয়ে এই ল্যাবের Python ট্রেসের মতো প্রোব দেখা যাবে না।
  সমান্তরাল প্রক্রিয়াটি রেকর্ড করুন, অথবা পরীক্ষা করুন `getProtocolEra()`.

গাইডে আরও বলা হয়েছে, কাদের ডিফল্ট হিসেবে ব্যবহার করা উচিত নয় `'auto'`: প্রতি ইনভোকেশনে প্রক্রিয়া তৈরি করে এমন CLI
ও ডিবাগিং টুলের, কারণ প্রোব রেকর্ড করা ট্রান্সক্রিপ্ট বদলে দেয় (L118-123).

## ধাপ ৪: সার্ভারে উভয় যুগকে সেবা দিন

যে সার্ভার তৈরি হয়েছে `McpServer` দিয়ে, তা বদলায় না। এর এন্ট্রি পয়েন্ট বদলায়।

**Stdio.** প্রতিস্থাপন করুন `await server.connect(new StdioServerTransport())` দিয়ে
`serveStdio(() => buildServer())` যা এসেছে `@modelcontextprotocol/server/stdio`
(L197-213)। পাস করুন `{ legacy: 'reject' }` যাতে 2025 যুগের সংযোগ শুরু প্রত্যাখ্যান করা হয়।
অপশনটি ঘোষণা করা হয়েছে `legacy?: 'serve' | 'reject'` হিসেবে, অবস্থান
`packages/server/src/server/serveStdio.ts` L98, এবং `serveStdio` রয়েছে L375-এ।

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** ব্যবহার করুন `createMcpHandler(factory)` যা এসেছে `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682)। এর ডিফল্ট `legacy: 'stateless'`
সেশন ছাড়াই 2025 যুগের অনুরোধে সেবা দেয়, আর `'reject'` সেগুলো প্রত্যাখ্যান করে
(`createMcpHandler.ts` L168)। Node-এ এটিকে একবার র‍্যাপ করুন `toNodeHandler(handler)`
দিয়ে, যা এসেছে `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129)। আপনার সেশনযুক্ত v1 HTTP সার্ভার থাকলে 2025 ট্রাফিক তাতে রাউট করুন
`isLegacyRequest(request)` ব্যবহার করে, যা থাকবে একটি `{ legacy: 'reject' }` হ্যান্ডলারের সামনে
(L157-174).

SDK-এর নিজস্ব
[দ্বৈত-যুগের উদাহরণ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
দুটিই দেখায়: `serveStdio(buildServer)` (`server.ts` L47) এবং
`createMcpHandler(buildServer)` (`server.ts` L50), এমন একটি ক্লায়েন্টসহ যা সংযোগ করে
একবার `mode: 'legacy'` দিয়ে এবং একবার `mode: 'auto'` (`client.ts` দিয়ে L24-43).

## ধাপ ৫: শেয়ার করা ট্রান্সক্রিপ্ট চালান

এই [স্টেটলেস কোর পাঠের TypeScript সমাধান](../../17-stateless-core/solution/typescript/README.md)
আগেই ব্যবহার করে `serveStdio(..., { legacy: 'reject' })` এবং
`createMcpHandler(..., { legacy: 'reject' })` যেখানে প্যাকেজগুলো 2.4.0-এ পিন করা
এবং Node অ্যাডাপ্টার 2.1.2-এ। Node.js 26.14.0 এবং Python 3.13.17 ব্যবহার করুন। এখান থেকে
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

প্রত্যাশিত `Ran 1 test` এবং `OK`. `npm test` এই ট্রান্সক্রিপ্ট চালায় পাঠটির নিজস্ব
পাঠের নিজস্ব `test_protocol.py`-এর পরে, আর নমুনা CI চালায় `npm test`। পরীক্ষাটি
শেয়ার করা
[ওয়্যার ট্রান্সক্রিপ্ট](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)পুনরায় চালায়, একইটি
অন্য সব ভাষাও পুনরায় চালায়।

### জ্ঞাত সমস্যা: SDK 2.4.0 stdio শুধু সংযোগ শুরুর সময় সংস্করণ পরীক্ষা করে

স্পেসিফিকেশন বলে, সার্ভার অনুরোধ করা সংস্করণ বাস্তবায়ন না করলে তাকে
**অবশ্যই** উত্তর দিতে হবে `UnsupportedProtocolVersionError`দিয়ে, এবং “সার্ভার
প্রতিটি অনুরোধ স্বাধীনভাবে গ্রহণ বা প্রত্যাখ্যান করে”
([প্রোটোকল সংস্করণ নেগোশিয়েশন](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0-এ, `serveStdio` শুধু শুরুর বার্তাগুলো শ্রেণিবদ্ধ করে। প্রথম
আধুনিক অনুরোধের পরে, যেটি নয় `server/discover`, সংযোগ পিন করা হয়
এবং পরবর্তী অনুরোধগুলো সংস্করণ পরীক্ষা ছাড়াই সরাসরি সার্ভারে যায়।
ট্রান্সক্রিপ্টের `unsupported-version` ধাপে এটি ধরা পড়েছে: `tools/list` এর পরে, অবস্থান
`2026-07-28`, একটি `tools/list` যা দাবি করে `1900-01-01` একটি ফলাফল ফিরিয়েছে,
এর পরিবর্তে `-32022`। HTTP হ্যান্ডলার এতে প্রভাবিত নয়, কারণ সেটি প্রতিটি অনুরোধ পরীক্ষা করে।

পাঠের সার্ভার একটি ছোট `VersionCheckedStdio`
ট্রান্সপোর্ট দিয়ে সমস্যাটি এড়ায়, যা পাস করা হয় `serveStdio`-এর `transport` অপশনের মাধ্যমে। ট্রান্সপোর্টটি
অসমর্থিত সংস্করণ দাবি করা যেকোনো অনুরোধের উত্তর দেয় `-32022` এবং
`supported` ও `requested` মান দিয়ে, আর বাকি সবকিছু পাস করে দেয়। এটি সরান
যখন কোনো SDK সংস্করণ প্রতিটি stdio অনুরোধ পরীক্ষা করবে। **যাচাই করা হয়নি:** কোনো
পরবর্তী SDK সংস্করণ এটি ঠিক করে কি না। এই
কোর্স থেকে আপস্ট্রিমে কোনো ইস্যু দায়ের করা হয়নি।

## ধাপ ৬: পুরোনো পিয়ার অনুশীলন চালান

এই [TypeScript পুরোনো-পিয়ার সমাধান](../solution/typescript/README.md) চালায়
`@modelcontextprotocol/client` 2.4.0 দিয়ে, একই অপরিবর্তিত Python পিয়ারগুলোর বিরুদ্ধে যেগুলো ব্যবহার করে
Python সমাধান, এবং ওয়্যারের প্রতিটি বার্তা রেকর্ড করে। Node.js
26.14.0 এবং Python 3.10 বা পরবর্তী সংস্করণ ব্যবহার করুন। এখান থেকে
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

প্রত্যাশিত `tests 30` এবং `pass 30`। পরীক্ষাগুলো ধাপ ৩-এর মোড টেবিল নিশ্চিত করে:
`'auto'` 2026-07-28 পিয়ারের সঙ্গে আধুনিক থাকে, ফলব্যাক করে `initialize`
প্রতিটি লিগ্যাসি প্রোব উত্তরের জন্য, এবং `{ pin: '2026-07-28' }` প্রত্যাখ্যান করে
`EraNegotiationFailed` দিয়ে, এর আগে `initialize`। তারা আরও এই বিবরণগুলো পর্যবেক্ষণ করেছে,
যা ধাপ ৩-এর বুলেটগুলোতে স্পষ্ট করে বলা নেই:

- **সমান্তরাল প্রোব আপনার নিজস্ব ট্রেস থেকে যুগ আড়াল করে.** যখন
  `StdioClientTransport`, সেশনের ট্রেসে থাকে না `server/discover`, তাই সেটি
  প্রমাণ করতে পারে না `2026-07-28` -ও। এর একটি খালি সাবক্লাস
  `StdioClientTransport` সেশনের নিজস্ব প্রক্রিয়ায় প্রোব করে, যেখানে আপনি
  তা রেকর্ড করতে পারেন।
- **একটি 403 বেরিয়ে আসতে পারে এভাবে: `InsufficientScopeError`.** একটি সাধারণ 403 দেয়
  `SdkHttpError(ClientHttpForbidden)`, কিন্তু একটি 403 যার সঙ্গে আছে
  `error="insufficient_scope"` এবং কোনো OAuth প্রদানকারী নেই, তা দেয়
  `InsufficientScopeError`, যা একটি নয় `SdkError`। কোনোটিই পাঠায় না
  `initialize`.
- **stdio-তে, প্রোবের ওপর অনুমতি-সংক্রান্ত ত্রুটি হলে একটি প্রোটোকল-পর্যায় নির্বাচন করা হয়.** যদি
  প্রোবটি পায় `-32010`, `'auto'` তাহলে এটিকে legacy হিসেবে ধরে পাঠায় `initialize`.
  পিন মোড ব্যবহার করুন, অথবা সমাধানটির মতো নিজেই fallback প্রত্যাখ্যান করুন
  `refusePermissionFallback()` যেমনটি করে। এই সুরক্ষাটি এই ল্যাবের অনুশীলন, কোনো
  স্পেসিফিকেশনের নিয়ম নয়।
- **আউটপুট যাচাইকরণে দরকার `listTools()` প্রথমে.** `callTool()` প্রত্যাখ্যান করে
  যে কাঠামোবদ্ধ বিষয়বস্তু টুলের `outputSchema`নিয়ম ভাঙে, উভয় প্রোটোকল-পর্যায়েই, তবে
  শুধুমাত্র তখনই, যখন আগে কেউ `listTools()` স্কিমাটি ক্যাশ করেছিল।

আরও জানতে দেখুন [পাঠের সারসংক্ষেপ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->