# TypeScript ပြောင်းရွှေ့ရေး လမ်းညွှန်ကတ်

> ဤသင်ခန်းစာသည် [MCP သတ်မှတ်ချက် 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤကတ်ကို အသုံးပြုပြီး TypeScript MCP server နှင့် client ကို v1
`@modelcontextprotocol/sdk` ပက်ကေ့ချ် (2025-11-25 နှင့် ထိုထက်စောသော) မှ v2.4.0
မော်ဂျူလာပက်ကေ့ချ်များ (2026-07-28)သို့ ပြောင်းရွှေ့ပါ။ ဤနေရာရှိ API အမည်တိုင်းကို
[v2.4.0 tag](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ရှိ SDK source နှင့် တိုက်စစ်ထားသည်။

> [!IMPORTANT]
> အဆင့် 5 ကို Node.js 26.14.0 နှင့် Python 3.13.14 ဖြင့် လုပ်ဆောင်ခဲ့သည် (2026-12-04)။
> အခြား code နမူနာများကို သီးခြားစီ မလုပ်ဆောင်ခဲ့ပါ။ ၎င်းတို့၏ API အမည်များနှင့် ကိုးကားထားသော အပြုအမူများသည်
> ကဏ္ဍတစ်ခုစီတွင် လင့်ခ်ချိတ်ထားသည့် tag ပါ source နှင့် docs များမှ ရယူထားသည်။

တရားဝင်လမ်းညွှန်နှစ်ခုမှာ-

- [v1.x မှ v2 သို့ အဆင့်မြှင့်ခြင်း](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ပက်ကေ့ချ်ပြောင်းရွှေ့ခြင်းအကြောင်း။
- [2026-07-28 ဗားရှင်းကို ပံ့ပိုးခြင်း](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ပရိုတိုကောပြောင်းရွှေ့ခြင်းအကြောင်း။ အောက်ပါလိုင်းနံပါတ်များသည် ဖော်ပြထားခြင်းမရှိလျှင် ဤဖိုင်ကို ရည်ညွှန်းသည်။

## အဆင့် 1: v1 monolith ကို မသုံးတော့ပါ

v1 တွင် အရာအားလုံးကို `@modelcontextprotocol/sdk`တွင် ထည့်သွင်းပေးထားသည်။ v2 တွင် ၎င်းကို ခွဲထားသည်-

| ပက်ကေ့ချ် | ဗားရှင်း | ၎င်းမှ import လုပ်သောအရာ |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`။ Stdio ကို `./stdio` subpath မှ ရယူသည်- `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`။ Stdio ကို `./stdio` subpath မှ ရယူသည်- `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ကိန်းသေများ။ |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`။ Node adapter တွင် ကိုယ်ပိုင်ဗားရှင်းအစီအစဉ် ရှိသည်။ |

codemod ကို ပက်ကေ့ချ်၏ root တွင် လုပ်ဆောင်ပါ၊ `./src`တွင် မဟုတ်ပါ၊ အကြောင်းမှာ ၎င်းသည်
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

ကိုလည်း ပြန်လည်ရေးသားသောကြောင့် ဖြစ်သည်။ codemod သည် အမည်ပြောင်းလဲမှုအများစုကို ကိုင်တွယ်ပေးသည်။ သင် သတိပြုမိမည့်အရာများမှာ-

- **Stdio import များကို subpath သို့ ရွှေ့ထားသည်**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` သည်
  `@modelcontextprotocol/client/stdio`.
- **အမျိုးမျိုးသော argument လက်ခံသည့် `server.tool()` ကို ဖယ်ရှားထားသည်**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)။ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` သည် ယခု `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)ဖြစ်သည်။ Local error များသည် `SdkError`ဖြစ်ပြီး HTTP error များသည်
  `SdkHttpError` ဖြစ်ကာ type သတ်မှတ်ထားသော `.status`.

## အဆင့် 2: အဆင့်မြှင့်ရုံဖြင့် 2025-11-25 ကိုသာ ပြောဆိုနေဆဲဖြစ်သည်

ပက်ကေ့ချ်များ ပြောင်းရွှေ့ခြင်းက wire protocol ကို မပြောင်းလဲစေပါ။ အဆင့်မြှင့်တင်မှုလမ်းညွှန်၏ အဆင့် 7 တွင်လည်း ထိုသို့ဖော်ပြထားသည်
(`SKILL.md` L38-44)။ ထို့ကြောင့်
`server.connect(new StdioServerTransport())` ကို ဆက်လက်ခေါ်သုံးနေသော server သည် 2025 ခေတ် client များကိုသာ ဝန်ဆောင်မှုပေးပြီး၊
“2026-07-28 တွင် သတ်မှတ်ထားသော client သည် ၎င်းနှင့် ချိတ်ဆက်၍မရပါ”။ Client ဘက်တွင်
“ပုံမှန်အားဖြင့် `Client.connect()` သည် v1.x ကဲ့သို့ 2025 `initialize` လက်ဆွဲညှိနှိုင်းမှုကို
byte တစ်ခုချင်းစီ တူညီစွာ လုပ်ဆောင်သည်” (L43-44).

ထို့ကြောင့် ပုံမှန်သတ်မှတ်ချက်ဖြင့် ကိုယ်တိုင်တည်ဆောက်ထားသော client သည် legacy client အဖြစ် ရှိနေဆဲဖြစ်သည်-

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## အဆင့် 3: Client တွင် ရွေးချယ်ဖွင့်ပါ

ထည့်ပါ `versionNegotiation` client ရွေးချယ်စရာများထဲသို့ (L47-58;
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

`VersionNegotiationMode` သည် `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
နှင့် `getNegotiatedProtocolVersion()` ကို `client.ts` L1397 နှင့် L1386 တွင် တွေ့နိုင်သည်။

| `mode` | 2025 သာပံ့ပိုးသော peer နှင့် ဆက်သွယ်သောအခါ ဖြစ်ပျက်ပုံ |
| --- | --- |
| မရှိခြင်း သို့မဟုတ် `'legacy'` (ပုံမှန်တန်ဖိုး) | စမ်းသပ်ချက် မလုပ်ပါ။ `initialize`၊ v1 ကဲ့သို့ပင်။ |
| `'auto'` | စမ်းသပ်ပြီး `server/discover`၊ ထို့နောက် အစားထိုးသုံးရန် ပြန်လည်ဆုတ်ခွာသည် `initialize`. `getProtocolEra()` သည် `'legacy'`. |
| `{ pin: '2026-07-28' }` | ပြန်လည်ဆုတ်ခွာမှု မရှိပါ။ `connect()` ဖြင့် ငြင်းပယ်သည် `SdkError(EraNegotiationFailed)` (L57-58; “pin mode တွင် ပြန်လည်ဆုတ်ခွာမှု မရှိ” ဟူသည် `versionNegotiation.ts` L528-530). |

Pin အတန်းသည် ဤလက်တွေ့ခန်း၏ “တိတ်တဆိတ် အဆင့်လျှော့ချခြင်း မအောင်မြင်ရ” စည်းမျဉ်းဖြစ်ပြီး SDK တွင် ထည့်သွင်းထားသည်။

### သည် `'auto'` ခေတ်အထောက်အထားအဖြစ် သတ်မှတ်သည်

လမ်းညွှန်ရှိ စမ်းသပ်မူဝါဒသည် (L68-89) သတ်မှတ်ချက်၏
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
နှင့်
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
နောက်ပြန်လိုက်ဖက်မှုစည်းမျဉ်းများနှင့် ကိုက်ညီပြီး auth အပိုင်းတွင် Python SDK 2.3.0 ထက် ပိုမိုတင်းကျပ်သည်-

- **Auth သည် ခေတ်ကို ဘယ်တော့မှ မရွေးချယ်ပါ.** “HTTP `401` သို့မဟုတ် `403` စမ်းသပ်ချက်ကို ငြင်းပယ်ခြင်းသည်
  ခေတ်အထောက်အထား ဘယ်တော့မှ မဖြစ်ပါ”။ `connect()` သည် `SdkHttpError` ကုဒ်မှာ
  `ClientHttpAuthentication` သို့မဟုတ် `ClientHttpForbidden`ဖြင့် ငြင်းပယ်ပြီး အစားထိုးသုံးရန် ပြန်လည်ဆုတ်ခွာခြင်း မလုပ်ပါ
  (L75-82)။ Source တွင် စမ်းသပ်မှုက ၎င်းကို `'auth-required'`
  (`versionNegotiation.ts` L410).
- **အဖြစ် သတ်မှတ်သည်။ 5xx သည်လည်း ခေတ်အထောက်အထား မဟုတ်ပါ.** ၎င်းကို
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ဖြင့် ငြင်းပယ်သည်။ Timeout များသည် transport အပေါ် မူတည်သည်.** stdio တွင် `timeoutMs`
  အတွင်း အဖြေမရပါက legacy ဟု သတ်မှတ်ပြီး client သည် အစားထိုးသုံးရန် ပြန်လည်ဆုတ်ခွာသည်။ HTTP တွင် ၎င်းကို
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ဖြင့် ငြင်းပယ်သည်။
  `versionNegotiation.ts` သည်
- **L53 တွင် ရှိသည်။ Stdio စမ်းသပ်မှုသည် အနီးကပ်လုပ်ဆောင်နေသော သီးခြား process တစ်ခုတွင် လုပ်ဆောင်သည်.** တွင် `StdioClientTransport`SDK သည် အချိန်တိုသာ အသက်ဝင်သော ဒုတိယ process တစ်ခုမှ စမ်းသပ်သည်။ သင့် session ၏ ကိုယ်ပိုင် process သည်
  စမ်းသပ်မှုများကို
  L91-98 `server/discover` (ဘယ်တော့မှ မမြင်ရပါ။ လမ်းညွှန်၏ အကြောင်းပြချက်မှာ rmcp server များသည်)ဖြစ်သည်။ ထို့ကြောင့်
  မတိုင်မီ ရောက်လာသော မည်သည့်တောင်းဆိုမှုမဆို လက်ခံရရှိပါက ထွက်သွားသည် `initialize`။ ထို့ကြောင့် TypeScript wire
  ၏ မှတ်တမ်းတွင် အစားထိုးသုံးရန် ပြန်လည်ဆုတ်ခွာမှုကို ဤလက်တွေ့ခန်း၏ Python trace ကဲ့သို့ စမ်းသပ်မှုကို ပြသမည်မဟုတ်ပါ။
  သီးခြား process ကို မှတ်တမ်းတင်ပါ၊ သို့မဟုတ် `getProtocolEra()`.

ကို စစ်ဆေးပါ။ မည်သူများသည် ပုံမှန်အားဖြင့် `'auto'`ကို မသုံးသင့်ကြောင်းကိုလည်း လမ်းညွှန်က ဖော်ပြထားသည်- invocation တစ်ကြိမ်စီတွင် process အသစ်ဖွင့်သော CLI
နှင့် debugging tool များ၊ အကြောင်းမှာ စမ်းသပ်မှုက မှတ်တမ်းတင်ထားသော transcript များကို ပြောင်းလဲစေသောကြောင့် ဖြစ်သည် (L118-123).

## အဆင့် 4: Server တွင် ခေတ်နှစ်မျိုးလုံးကို ဝန်ဆောင်မှုပေးပါ

ပေါ်တွင် တည်ဆောက်ထားသော server သည် `McpServer` မပြောင်းလဲပါ။ ၎င်း၏ entry point သာ ပြောင်းလဲသည်။

**Stdio.** ကို `await server.connect(new StdioServerTransport())` ဖြင့် အစားထိုးပါ
`serveStdio(() => buildServer())` မှ `@modelcontextprotocol/server/stdio`
(L197-213)ကို ထည့်ပေးပါ `{ legacy: 'reject' }` ဖြင့် 2025 ခေတ် connection စတင်မှုများကို ငြင်းပယ်နိုင်သည်။
ရွေးချယ်စရာကို `legacy?: 'serve' | 'reject'` အဖြစ် ကြေညာထားပြီး
`packages/server/src/server/serveStdio.ts` L98 တွင် ရှိသည်။ `serveStdio` သည် L375 တွင် ရှိသည်။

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

**HTTP.** ကို အသုံးပြုပါ `createMcpHandler(factory)` မှ `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682)။ ၎င်း၏ ပုံမှန်သတ်မှတ်ချက်သည် `legacy: 'stateless'`
session မပါဘဲ 2025 ခေတ်တောင်းဆိုမှုများကို ဝန်ဆောင်မှုပေးပြီး `'reject'` ၎င်းတို့ကို
(`createMcpHandler.ts` L168)တွင် ငြင်းပယ်သည်။ Node တွင် ၎င်းကို `toNodeHandler(handler)`
ဖြင့် တစ်ကြိမ်ပတ်၍ သုံးပါ `@modelcontextprotocol/node` (မှ `packages/middleware/node/src/toNodeHandler.ts`
L176; L129)။ session ပါသော v1 HTTP server ရှိပါက 2025 traffic ကို ၎င်းထံသို့ လမ်းကြောင်းပေးရန်
`isLegacyRequest(request)` ကို `{ legacy: 'reject' }` handler
(L157-174).

ရှေ့တွင် သုံးပါ။ SDK ကိုယ်တိုင်၏
[ခေတ်နှစ်မျိုးလုံးသုံး ဥပမာ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
တွင် နှစ်မျိုးလုံးကို ပြသထားသည်- `serveStdio(buildServer)` (`server.ts` L47) နှင့်
`createMcpHandler(buildServer)` (`server.ts` L50)၊ client တစ်ခုက
ဖြင့် တစ်ကြိမ် `mode: 'legacy'` ဖြင့် တစ်ကြိမ် `mode: 'auto'` (`client.ts` L24-43).

## ချိတ်ဆက်ထားသည်။ အဆင့် 5: မျှဝေထားသော transcript ကို လုပ်ဆောင်ပါ

သည် [stateless core သင်ခန်းစာ၏ TypeScript ဖြေရှင်းချက်](../../17-stateless-core/solution/typescript/README.md)
ကို အသုံးပြုထားပြီး `serveStdio(..., { legacy: 'reject' })` နှင့်
`createMcpHandler(..., { legacy: 'reject' })` ပက်ကေ့ချ်များကို 2.4.0 တွင် သတ်မှတ်ထားသည်
Node adapter ကို 2.1.2 တွင် သတ်မှတ်ထားသည်။ Node.js 26.14.0 နှင့် Python 3.13.17 ကို အသုံးပြုပါ။ အောက်ပါနေရာမှ
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

မျှော်လင့်ရမည့်အရာမှာ `Ran 1 test` နှင့် `OK`. `npm test` သည် ဤ transcript ကို
သင်ခန်းစာ၏ ကိုယ်ပိုင် `test_protocol.py`ပြီးနောက် လုပ်ဆောင်ပြီး၊ CI နမူနာများက `npm test`လုပ်ဆောင်သည်။ စမ်းသပ်မှုသည်
မျှဝေထားသော
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)ကို ပြန်လည်လုပ်ဆောင်သည်။
အခြားဘာသာစကားတိုင်း ပြန်လည်လုပ်ဆောင်သည့် transcript တစ်ခုတည်းဖြစ်သည်။

### သိရှိထားသော ပြဿနာ- SDK 2.4.0 stdio သည် ဖွင့်ချိန်တွင်သာ ဗားရှင်းကို စစ်ဆေးသည်

သတ်မှတ်ချက်အရ server သည် တောင်းဆိုထားသော ဗားရှင်းကို မပံ့ပိုးပါက
**မဖြစ်မနေ** ဖြင့် တုံ့ပြန်ရမည်ဖြစ်ပြီး “server သည် `UnsupportedProtocolVersionError`တောင်းဆိုချက်တစ်ခုချင်းစီကို သီးခြားစီ လက်ခံသည် သို့မဟုတ် ငြင်းပယ်သည်” ဟု သတ်မှတ်ထားသည်
။
([ပရိုတိုကောဗားရှင်း ညှိနှိုင်းမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 တွင် `serveStdio` သည် အဖွင့်စာတိုများကိုသာ အမျိုးအစားခွဲသည်။
ပထမဆုံး ခေတ်သစ်တောင်းဆိုမှုသည် `server/discover`မဟုတ်ပါက connection ကို သတ်မှတ်ပိတ်ထားပြီး
နောက်ပိုင်းတောင်းဆိုမှုများသည် ဗားရှင်းစစ်ဆေးမှုမရှိဘဲ server ထံ တိုက်ရိုက်ရောက်သွားသည်။
Transcript ၏ `unsupported-version` အဆင့်က ဤအချက်ကို ဖမ်းမိခဲ့သည်- `tools/list` အချိန်တွင်
`2026-07-28`တောင်းဆိုချက်တစ်ခုက `tools/list` ဟု ဆိုသော်လည်း `1900-01-01` ရလဒ်တစ်ခုကို ပြန်ပေးခဲ့သည်၊
အစား `-32022`။ HTTP handler တွင် ဤပြဿနာ မသက်ရောက်ပါ၊ အကြောင်းမှာ ၎င်းသည် တောင်းဆိုချက်တိုင်းကို စစ်ဆေးသောကြောင့် ဖြစ်သည်။

သင်ခန်းစာ၏ server သည် အသေးစား `VersionCheckedStdio`
transport `serveStdio`၏ `transport` ရွေးချယ်စရာမှတစ်ဆင့် ပေးပို့ခြင်းဖြင့် ဤပြဿနာကို ဖြေရှင်းထားသည်။ transport သည်
ပံ့ပိုးမထားသော ဗားရှင်းကို တောင်းဆိုသည့် မည်သည့်တောင်းဆိုမှုကိုမဆို `-32022` ဖြင့် ဖြေကြားကာ
`supported` နှင့် `requested` တန်ဖိုးများကို ပြန်ပေးပြီး ကျန်အရာအားလုံးကို ဆက်လက်လွှဲပို့သည်။
SDK ဗားရှင်းတစ်ခုက stdio တောင်းဆိုမှုတိုင်းကို စစ်ဆေးလာသည်နှင့် ၎င်းကို ဖယ်ရှားပါ။ **အတည်မပြုရသေး:** နောက်ပိုင်း SDK ဗားရှင်းတစ်ခုက ဤပြဿနာကို ဖြေရှင်းထားခြင်းရှိမရှိ။
ဤသင်တန်းမှ upstream issue တစ်ခုမျှ တင်ထားခြင်း မရှိပါ
။

## အဆင့် 6: peer အဟောင်းနှင့် လက်တွေ့လေ့ကျင့်ခန်းကို လုပ်ဆောင်ပါ

သည် [TypeScript peer အဟောင်းအတွက် ဖြေရှင်းချက်](../solution/typescript/README.md) ကို
`@modelcontextprotocol/client` တူညီသော အေးခဲထားသည့် Python peer များနှင့် ယှဉ်၍ 2.4.0 ကို လုပ်ဆောင်သည်
Python ဖြေရှင်းချက်ကဲ့သို့ပင် wire ပေါ်ရှိ မက်ဆေ့ချ်တိုင်းကို မှတ်တမ်းတင်သည်။ Node.js
26.14.0 နှင့် Python 3.10 သို့မဟုတ် ထိုထက်နောက်ကျသောဗားရှင်းကို သုံးပါ။ အောက်ပါနေရာမှ
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

မျှော်လင့်ရမည့်အရာမှာ `tests 30` နှင့် `pass 30`။ စမ်းသပ်မှုများက အဆင့် 3 ရှိ mode ဇယားကို အတည်ပြုသည်-
`'auto'` သည် 2026-07-28 peer နှင့် ခေတ်သစ်အတိုင်း ဆက်လက်လုပ်ဆောင်ပြီး၊ legacy စမ်းသပ်မှုအဖြေအားလုံးအတွက် `initialize`
သို့ ပြန်လည်ဆုတ်ခွာကာ `{ pin: '2026-07-28' }` ဖြင့် ငြင်းပယ်သည်
`EraNegotiationFailed` မတိုင်မီ `initialize`။ ထို့အပြင် ၎င်းတို့က အောက်ပါအသေးစိတ်များကိုလည်း တွေ့ရှိခဲ့သည်၊
အဆင့် 3 ရှိ အချက်များတွင် အပြည့်အစုံမဖော်ပြထားသောအရာများမှာ-

- **သီးခြား process ၏ စမ်းသပ်မှုကြောင့် သင့်ကိုယ်ပိုင် trace တွင် ခေတ်အချက်အလက် ပျောက်ကွယ်နေသည်.** ဖြင့်
  `StdioClientTransport`အသုံးပြုသောအခါ session ၏ trace တွင် `server/discover`မပါသောကြောင့်
  မည်သည့်အရာကိုမျှ သက်သေမပြနိုင်ပါ။ `2026-07-28` ၏ ဗလာ subclass တစ်ခုက
  `StdioClientTransport` session ၏ ကိုယ်ပိုင် process တွင် စမ်းသပ်ပေးသဖြင့်
  ၎င်းကို မှတ်တမ်းတင်နိုင်သည်။
- **403 သည် `InsufficientScopeError`.** အဖြစ် ပေါ်လာနိုင်သည်
  `SdkHttpError(ClientHttpForbidden)`သီးသန့် 403 တစ်ခုက
  `error="insufficient_scope"` ကို ပေးသော်လည်း
  `InsufficientScopeError`နှင့် OAuth provider မရှိသော 403 တစ်ခုက `SdkError`ကို ပေးသည်၊ ၎င်းသည် an မဟုတ်ပါ။ နှစ်ခုစလုံးက မပို့ပါ
  `initialize`.
- **stdio တွင် probe လုပ်ရာ၌ ခွင့်ပြုချက်ဆိုင်ရာ အမှားဖြစ်ခြင်းက era တစ်ခုကို ရွေးချယ်သတ်မှတ်ပေးသည်.** အကယ်၍
  probe က ရရှိပါက `-32010`, `'auto'` ၎င်းကို legacy အဖြစ် သတ်မှတ်ပြီး ပို့သည် `initialize`.
  pin mode ကိုသုံးပါ၊ သို့မဟုတ် ဖြေရှင်းချက်၏
  `refusePermissionFallback()` အတိုင်း fallback ကို ကိုယ်တိုင် ငြင်းပယ်ပါ။ ထို guard သည် ဤ lab ၏ လက်တွေ့ကျင့်သုံးမှုဖြစ်ပြီး
  spec စည်းမျဉ်း မဟုတ်ပါ။
- **Output validation အတွက် `listTools()` ကို ဦးစွာ လိုအပ်သည်။.** `callTool()` ပယ်ချသည်
  tool ၏ စည်းမျဉ်းကို ချိုးဖောက်သည့် ဖွဲ့စည်းပုံပါ အကြောင်းအရာ `outputSchema`ကို era နှစ်ခုစလုံးတွင်၊ သို့သော်
  အစောပိုင်းက `listTools()` schema ကို cache လုပ်ထားသည့်အခါမှသာ။

သို့ ပြန်သွားရန် [သင်ခန်းစာ၏ အနှစ်ချုပ်](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->