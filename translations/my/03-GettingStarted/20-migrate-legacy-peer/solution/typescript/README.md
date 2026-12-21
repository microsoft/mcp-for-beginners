# TypeScript ဖြင့် peer အဟောင်းကို စမ်းသပ်ခြင်း

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤသည် သင်ခန်းစာရှိ peer အဟောင်း/peer အသစ် လေ့ကျင့်ခန်း၏ TypeScript ဗားရှင်းဖြစ်သည်။
သင်သည် တရားဝင် TypeScript client ကို
[Python ဖြေရှင်းချက်](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) အသုံးပြုသည့် တူညီသော သတ်မှတ်ထားပြီးသား peer များနှင့် ချိတ်ဆက်ပြီး၊ wire trace မှ
မည်သည့် protocol
ဗားရှင်းကို အသုံးပြုခဲ့ကြောင်း သက်သေပြပါ။ စမ်းသပ်မှုများက SDK 2.4.0 သည် 2025-11-25 သို့ မည်သည့်နေရာတွင် ပြန်လည်ကျသွားသည်၊ မည်သည့်နေရာတွင် ငြင်းပယ်သည်၊ နှင့် တိတ်တဆိတ် အဆင့်လျှော့ချမှုကို မည်သို့ အမှားဖြစ်စေနိုင်သည်ကို ပြသသည်။

အရင်ဆုံး [သင်ခန်းစာ](../../README.md) နှင့်
[TypeScript ပြောင်းရွှေ့ရေး ကတ်](../../cards/typescript.md) ကို ဖတ်ပါ။ ၎င်းတို့တွင်
ဤ test suite က စစ်ဆေးမည့် စည်းမျဉ်းများကို ရှင်းပြထားသည်။

## လိုအပ်သောအရာများ

- Node.js 26.14.0။
- သင့် `PATH` as `python`တွင် Python 3.10 နှင့်အထက်။ peer များသည်
  Python ၏ စံစာကြည့်တိုက်ကိုသာ သုံးသောကြောင့် ၎င်းတို့အတွက် မည်သည့်အရာကိုမျှ ထည့်သွင်းစရာမလိုပါ။ သင့်
  interpreter ကို `python3`ဟု ခေါ်ပါက `PYTHON=python3` ကို မလုပ်ဆောင်မီ သတ်မှတ်ပါ။
  tests။

client ကို `@modelcontextprotocol/client` 2.4.0 သို့ သတ်မှတ်ထားသည်။ TypeScript ကို
6.0.3 သို့၊ `@types/node` ကို 26.0.0 သို့ သတ်မှတ်ထားသည်။ `cross-spawn` override သည်
အထက်ပိုင်း 7.1.1 ထုတ်ဝေမှု၏ commit ကို `f408280b07671b1c24d22c7282259016da80403a`,
တူညီသော repository စံနှုန်းအတိုင်း သတ်မှတ်ထားပြီး [stateless core ဖြေရှင်းချက်က](../../../17-stateless-core/solution/typescript/README.md)
အသုံးပြုသည်။ npm သည် lockfile ထဲရှိ archive ၏ integrity ကို စစ်ဆေးသည်။

## tests များကို လုပ်ဆောင်ပါ

ဤဖိုင်တွဲမှ စတင်ပါ။

```powershell
npm ci
npm run build
npm test
```

မျှော်လင့်ရမည့်ရလဒ်မှာ `tests 30`, `pass 30` နှင့် `fail 0` သည် ၁၅ စက္ကန့်အောက်တွင် ပြီးဆုံးခြင်းဖြစ်သည်။ test တစ်ခုစီသည်
ကိုယ်ပိုင် peer process ကို စတင်ပြီး test ပြီးဆုံးသောအခါ ၎င်းကို ရပ်တန့်သည်။

## test suite အလုပ်လုပ်ပုံ

tests များတွင် MCP server မပါဝင်ပါ။ ၎င်းတို့သည်
`../python` မှ Python peer များကို `python <peer>.py`:

| Peer | အမျိုးအစား |
| --- | --- |
| `auth_error_peer.py` | တင်းကျပ်သော 2026-07-28 stdio server။ `get_forecast` လိုအပ်သည်၊ မဟုတ်လျှင် `WEATHER_TOKEN=let-me-in`ကို ပြန်ပေးသည်။ ၎င်းသည် `-32010`ကို `initialize` ဖြင့် ပြန်ဖြေသည်။ `-32022`. |
| `legacy_peer.py` | သတ်မှတ်ထားသော 2025-11-25 stdio server။ `--discover-error` မည်သို့ပြန်ဖြေရမည်ကို `server/discover`. |
| `broken_peer.py` | တုံ့ပြန်မှုမရှိသော သို့မဟုတ် အမှိုက်ဒေတာရေးသားသည့် peer သေ။ |
| `http_peer.py` | 400၊ 401 သို့မဟုတ် 403 ဖြင့် ပြန်ဖြေသော သတ်မှတ်ထားသည့် 2025-11-25 Streamable HTTP server။ `server/discover` ဖြင့် ပြန်ဖြေသည်။ |

အတွင်းရှိ helper များက `src` ဤလက်တွေ့စမ်းသပ်မှု၏ အလုပ်များကို လုပ်ဆောင်ပေးသည်။

- `trace.ts` stdio တွင် JSON-RPC မက်ဆေ့ချ်အားလုံးကို မှတ်တမ်းတင်သည် (`recordTransport`) သို့မဟုတ်
  HTTP။ (`recordingFetch`). `proveRevision()` trace တစ်ခုတည်းကိုကြည့်ပြီး
  မည်သည့်ဗားရှင်း အသုံးပြုခဲ့သည်ကို ဆုံးဖြတ်သည်။ `requireModern()` မအောင်မြင်ပါက `SilentDowngradeError` မှတစ်ပါး
  အောင်မြင်သော `server/discover` ရှိကြောင်းနှင့် နောက်ပိုင်းတောင်းဆိုမှုတိုင်း
  ကို သယ်ဆောင်ခဲ့ကြောင်း `2026-07-28` အတွင်းတွင် `_meta`ပစ်ချသည်။ ၎င်းကို CI စစ်ဆေးကာကွယ်မှုအဖြစ် အသုံးပြုပါ။
- `peers.ts` peer များကို စတင်ပေးသည်။ `InPlaceStdioClientTransport` သည် အလွတ်
  ၏ subclass ဖြစ်သည် `StdioClientTransport`ဖြစ်သည်။ SDK 2.4.0 သည် base class အတွက်သာ stdio probe ကို
  ခဏတာသုံး sibling process တွင် လုပ်ဆောင်သဖြင့် subclass က
  probe ကို session ၏ process ပေါ်တွင် ဆက်ထားပြီး trace က ၎င်းကို မြင်နိုင်သည်။
- `outcomes.ts` အစီရင်ခံသည် `unsupported` peer က
  စွမ်းရည်တစ်ခုကို ကြော်ငြာမထားခြင်း သို့မဟုတ် tool တစ်ခုကို စာရင်းမပြုထားခြင်းကို၊ တောင်းဆိုမှုမပို့ဘဲ အစီရင်ခံသည်။ ၎င်းသည်
  `failed` တောင်းဆိုမှု ပို့ပြီးနောက် ပျက်သွားသည့်အခါ
- `policy.ts` ဤလက်တွေ့စမ်းသပ်မှု၏ ခွင့်ပြုချက်စည်းမျဉ်းကို ထိန်းသိမ်းထားသည်။ ၎င်းကို
  [SDK တွင် တွေ့ရှိထားသော အပြုအမူ](#observed-sdk-behavior).

## test တစ်ခုစီက သက်သေပြသည့်အရာ

Test အမည်များကို `suite > test`.

| Test | သက်သေပြသည့်အရာ | စည်းမျဉ်း |
| --- | --- | --- |
| auto mode ရှိ 2026-07-28 peer တစ်ခု > သည် 2026-07-28 ကို ရှာဖွေတွေ့ရှိပြီး initialize ကို လုံးဝမပို့ဘဲ schema နှင့်ကိုက်ညီသော structured content ကို ရရှိသည် | `mode: 'auto'` ကို ပေးသည် `getProtocolEra() === 'modern'` နှင့် `2026-07-28`။ trace သည် `server/discover`, `tools/list`, `tools/call`ဖြစ်ပြီး၊ တောင်းဆိုမှုတိုင်းတွင် `2026-07-28` အတွင်းရှိပြီး `_meta`က `requireModern()` အောင်မြင်သည်။ | stdio: ခေတ်နှစ်မျိုးစလုံးကို ကိုင်တွယ်နိုင်သော client "**လုပ်သင့်သည်** ဖြင့် probe လုပ်ရန် `server/discover` အခြားတောင်းဆိုမှုတစ်ခုခု မပို့မီ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| auto mode ရှိ 2026-07-28 peer တစ်ခု > သည် base StdioClientTransport ဖြင့် sibling process တစ်ခုပေါ်တွင် probe လုပ်သဖြင့် session trace က ခေတ်ကို သက်သေမပြနိုင် | base `StdioClientTransport`ကို အသုံးပြုသောအခါ session trace သည် `tools/list`မှ စတင်သဖြင့် `proveRevision()` က `unproven` ဟု ဆိုသော်လည်း `requireModern()` ပစ်ချသည်။ သို့သော် `getProtocolEra()` က `modern`. | လေ့ကျင့်ရန် - သင်မှတ်တမ်းတင်ထားသည့် wire trace မှ ခေတ်ကို သက်သေပြပါ |
| auto mode ရှိ 2025-11-25 peer တစ်ခု > server/discover သည် method-not-found၊ invalid-params၊ implementation-defined သို့မဟုတ် အလွတ်ရလဒ် ပြန်ရသောအခါ initialize သို့ ပြန်လည်ကျသည် (test ၄ ခု) | `-32601`, `-32602`, `-32000` နှင့် အလွတ်ရလဒ်တို့ကလည်း `initialize` တွင် `2025-11-25`သို့ ပြန်လည်ကျစေသည်။ ခေါ်ဆိုမှုက အလုပ်လုပ်ဆဲဖြစ်ပြီး `requireModern()` ပစ်ချသည်။ | stdio: "ပြန်လည်အစားထိုးအသုံးပြုခြင်း **မဖြစ်ရ** သီးခြားအမှားကုဒ်တစ်ခုတည်းကို အခြေခံ၍" |
| auto mode ရှိ 2025-11-25 peer တစ်ခု > base StdioClientTransport က sibling process တစ်ခုပေါ်တွင် probe လုပ်သောအခါ probe မပါဘဲ initialize ကို ပြသသည် | sibling probe ဖြင့် session trace တွင် `initialize` နှင့် `notifications/initialized` ပါရှိပြီး `server/discover`. | အထက်ပါအတိုင်း လေ့ကျင့်ရန် |
| တိတ်တဆိတ် အဆင့်လျှော့ချမှု မအောင်မြင်ရ > pin mode သည် initialize မလုပ်မီ 2025-11-25 peer ကို ငြင်းပယ်သည် | `{ pin: '2026-07-28' }` ဖြင့် ငြင်းပယ်သည် `SdkError` ကုဒ် `EraNegotiationFailed`ဖြစ်သည်။ `server/discover` သာ ပို့ခဲ့သည်။ | [ဗားရှင်းသတ်မှတ်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)၊ ခေတ်သစ် client နှင့် server အဟောင်း တွဲသုံးခြင်း: "stdio တွင် client များ **လုပ်သင့်သည်** ပို့ရန် `server/discover` အရင်ဆုံး၊ သို့မှသာ အမှားဖြစ်ကြောင်းကို တိတိကျကျ သတ်မှတ်နိုင်မည်" |
| တိတ်တဆိတ် အဆင့်လျှော့ချမှု မအောင်မြင်ရ > sibling probe ပါသော pin mode သည် session ၏ ကိုယ်ပိုင် process ကို ဘယ်တော့မှ မစတင် | sibling probe ပါသောအခါ session process က ဘာမှမပို့မီ pin mode မအောင်မြင်ပါ။ | အထက်ပါအတိုင်း ဗားရှင်းသတ်မှတ်ခြင်း |
| တိတ်တဆိတ် အဆင့်လျှော့ချမှု မအောင်မြင်ရ > မူလ mode သည် probe မလုပ်ဘဲ 2025-11-25 ကို အသုံးပြုပြီး trace guard က ၎င်းကို ဖမ်းမိသည် | မူလ mode သည် (`'legacy'`) ကို ပို့ပြီး `initialize` တွင် ချိတ်ဆက်ကာ `2025-11-25`ခေါ်ဆိုမှု အလုပ်လုပ်သည်။ `requireModern()` ကသာ သတိပြုမိသည်။ | လေ့ကျင့်ရန် - လက်တွေ့စမ်းသပ်မှု၏ trace guard |
| တိတ်တဆိတ် အဆင့်လျှော့ချမှု မအောင်မြင်ရ > မူလ mode သည် 2026-07-28 သာခွင့်ပြုသော peer ကို ရင်ဆိုင်သောအခါ အသံကျယ်ကျယ်ဖြင့် မအောင်မြင်ကြောင်း ပြသည် | တင်းကျပ်သော peer သည် `initialize` ကို `UnsupportedProtocolVersionError` (`-32022`) နှင့်အတူ ငြင်းပယ်သဖြင့် `supported: ['2026-07-28']`က `connect()` ငြင်းပယ်သည်။ | [ဗားရှင်းသတ်မှတ်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): client အဟောင်းနှင့် server အသစ် တွဲသုံးရာတွင် မအောင်မြင်ပြီး အမှားကုဒ်ကို implementation က သတ်မှတ်သည်။ ခေတ်သစ် server သာသုံးသည့်အခါ "**လုပ်သင့်သည်** ပြန်ပေးသည့် မည်သည့် error မဆို ပံ့ပိုးသည့် protocol ဗားရှင်းများကို ဖော်ပြရန် `initialize` တောင်းဆိုမှု" |
| probe ကို ဘယ်တော့မှ မဖြေသော peer > auto mode ရှိ 500 ms probe timeout ပြီးနောက် stdio တွင် legacy ဟု သတ်မှတ်ခံရသည် | အတွင်း အကြောင်းပြန်မှုမရှိပါက `probe.timeoutMs` သို့ ပြန်လည်ကျသည် `initialize`. | stdio: "သင့်လျော်သော timeout အတွင်း မတုံ့ပြန်ပါက server သည် legacy ဖြစ်သည်" |
| probe ကို ဘယ်တော့မှ မဖြေသော peer > ပြန်လည်အစားထိုးသုံးမည့်အစား pin mode တွင် မအောင်မြင်သည် | တူညီသော တုံ့ပြန်မှုမရှိခြင်းက `EraNegotiationFailed` ဖြင့် pin mode တွင် ငြင်းပယ်စေသည်။ | အထက်ပါအတိုင်း ဗားရှင်းသတ်မှတ်ခြင်း: အမှားကို တိတိကျကျ သတ်မှတ်ပါ |
| probe ကို ဘယ်တော့မှ မဖြေသော peer > peer သေဆုံးနေပါက သတ်မှတ်ထားသော အချိန်အတွင်း မအောင်မြင် (တုံ့ပြန်မှုမရှိ၊ အမှိုက်ဒေတာ) | peer သေဆုံးနေပါက `SdkError` ကုဒ် `RequestTimeout` ဖြင့် probe နှင့် တောင်းဆိုမှု timeout များအတွင်း ငြင်းပယ်သည်။ trace သည် `unproven`. | လေ့ကျင့်ရန် - စောင့်ဆိုင်းချိန်တိုင်းကို ကန့်သတ်ပါ |
| auth သည် Streamable HTTP တွင် ခေတ်တစ်ခုကို ဘယ်တော့မှ မရွေးချယ် > probe တွင် 401 ရရှိပါက connect ကို ငြင်းပယ်သည်() နှင့် initialize ကို ဘယ်တော့မှ မပို့ | 401 သည် `SdkHttpError` ကုဒ် `ClientHttpAuthentication`ဖြင့် ငြင်းပယ်သည်။ status 401 ဖြစ်သည်။ HTTP ဆက်သွယ်မှုတစ်ခုတည်းမှာ probe ဖြစ်သည်။ | လေ့ကျင့်ရန် - 401 နှင့် 403 သည် [ခွင့်ပြုချက်စစ်ဆေးမှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)မှလာပြီး ဗားရှင်းသတ်မှတ်ခြင်းမှ မဟုတ် |
| auth သည် Streamable HTTP တွင် ခေတ်တစ်ခုကို ဘယ်တော့မှ မရွေးချယ် > ပါသော 403 insufficient_scope သည် InsufficientScopeError အဖြစ် ထွက်ပေါ်လာပြီး initialize ကို ဘယ်တော့မှ မပို့ | ပါသော 403 သည် `WWW-Authenticate: Bearer error="insufficient_scope"` ဖြင့် ငြင်းပယ်သည်၊ ၎င်းသည် `InsufficientScopeError`မဟုတ်ပါ။ `SdkError`မရှိပါ `initialize`. | အထက်ပါအတိုင်း |
| auth သည် Streamable HTTP တွင် ခေတ်တစ်ခုကို ဘယ်တော့မှ မရွေးချယ် > probe တွင် header မပါသော 403 သည် ClientHttpForbidden ဖြင့် ငြင်းပယ်သည် | ထို header မပါသော 403 သည် `SdkHttpError` ကုဒ် `ClientHttpForbidden`ဖြင့် ငြင်းပယ်သည်။ test သည် probe ကို local `fetch` stub ဖြင့် ဖြေကြားသည်။ | အထက်ပါအတိုင်း |
| Streamable HTTP တွင် outage ဖြစ်ခြင်းသည် ခေတ်သက်သေ မဟုတ် > probe တွင် 500 ရရှိပါက EraNegotiationFailed ဖြင့် ငြင်းပယ်သည် | 500 သည် `SdkHttpError` ကုဒ် `EraNegotiationFailed`ဖြင့် ငြင်းပယ်သည်၊ status 500 ဖြစ်သည်။ stub ကို သုံးသည်။ | လေ့ကျင့်ရန် - outage ဖြစ်ခြင်းသည် ခေတ်သက်သေ မဟုတ် |
| Streamable HTTP တွင် outage ဖြစ်ခြင်းသည် ခေတ်သက်သေ မဟုတ် > probe timeout အတွင်း အကြောင်းပြန်မှုမရှိပါက RequestTimeout ဖြင့် ငြင်းပယ်သည် | တုံ့ပြန်မှုမရှိသော probe သည် `SdkError` ကုဒ် `RequestTimeout` ဖြင့် HTTP တွင် ငြင်းပယ်သည်။ ပြန်လည်အစားထိုးအသုံးမပြုပါ။ stub ကို သုံးသည်။ | အထက်ပါအတိုင်း |
| probe တွင် 400 အလွတ်တစ်ခု > auto mode တွင် 2025-11-25 သို့ ပြန်လည်ကျသည် | 400 အလွတ်တစ်ခုသည် `initialize`သို့ ပြန်လည်ကျပြီးနောက် `tools/list` နှင့် `tools/call` အလုပ်လုပ်သည်။ | Streamable HTTP: 400 တွင် client သည် "**လုပ်သင့်သည်** တုံ့ပြန်ချက်၏ body ကို စစ်ဆေးရန်"; body အလွတ်ဖြစ်ပါက "ပြန်လည်အစားထိုးအသုံးပြုရန် `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| probe တွင် 400 အလွတ်တစ်ခု > ပြန်လည်အစားထိုးသုံးမည့်အစား pin mode တွင် မအောင်မြင် | တူညီသော 400 သည် `EraNegotiationFailed` ဖြင့် pin mode တွင် ငြင်းပယ်သည်။ | အထက်ပါအတိုင်း |
| unsupported ဖြစ်ခြင်းသည် failed ဖြစ်ခြင်း မဟုတ် > ပျောက်နေသော capability နှင့် tool ကို unsupported ဟု အစီရင်ခံပြီး ၎င်းတို့ကို မပို့ | `resources` နှင့် `get_alerts` တို့သည် `unsupported`ဖြစ်သည်။ `resources/list` လည်း `tools/call` မပို့ပါ။ | လေ့ကျင့်ရန် - unsupported နှင့် failed အတွက် ပြင်ဆင်နည်း မတူညီပါ |
| ခွင့်ပြုချက်အမှားသည် မအောင်မြင်ခြင်းဖြစ်ပြီး အဆင့်လျှော့ချခြင်း မဟုတ် > tools တစ်ခုကို/ခေါ်ဆိုခွင့် ငြင်းပယ်ခံရပါက failed ဖြစ်ပြီး session သည် 2026-07-28 တွင်ပင် ဆက်ရှိနေသည် | `-32010` တွင် `tools/call` သည် `failed`ဖြစ်ပြီး ခေတ်သည် `modern`အတိုင်း ဆက်ရှိကာ `initialize` ကို မပို့ပါ။ token ဖြင့် ခေါ်ဆိုမှုသည် `ok`. | လေ့ကျင့်ရန် - အထောက်အထားများကို ပြင်ဆင်ပါ၊ အဆင့်မလျှော့ချပါနှင့် |
| ခွင့်ပြုချက်အမှားသည် မအောင်မြင်ခြင်းဖြစ်ပြီး အဆင့်လျှော့ချခြင်း မဟုတ် > SDK 2.4.0 auto mode သည် ငြင်းပယ်ခံရသော stdio probe ကို legacy ဟုယူဆကာ initialize ပို့သည် | ဖြင့် `--guard-discover`probe သည် `-32010`ရရှိပြီး `'auto'` က မည်သို့ပင်ဖြစ်စေ `initialize` ပို့သည်။ SDK ၏ အပြုအမူကို မှတ်တမ်းတင်သည်။ | stdio ၏ စာသားအတိုင်းအဓိပ္ပာယ်: "အခြားမည်သည့် error မဆို ... server သည် legacy ဖြစ်သည်" |
| ခွင့်ပြုချက်အမှားသည် မအောင်မြင်ခြင်းဖြစ်ပြီး အဆင့်လျှော့ချခြင်း မဟုတ် > လက်တွေ့စမ်းသပ်မှု guard သည် initialize မလုပ်မီ ငြင်းပယ်ခံရသော stdio probe ကို ရပ်တန့်သည် | `refusePermissionFallback()` ကို ငြင်းပယ်ပြီး `connect()` ဖြင့် `PermissionDeniedError` မတိုင်မီ `initialize` ကို ပို့သည်။ | လေ့ကျင့်ရန် - စာသားအတိုင်းဖော်ပြချက်မှ လက်တွေ့စမ်းသပ်မှုက ရည်ရွယ်ချက်ရှိရှိ ခွဲထွက်ခြင်း |
| ခွင့်ပြုချက်အမှားသည် မအောင်မြင်ခြင်းဖြစ်ပြီး အဆင့်လျှော့ချခြင်း မဟုတ် > pin mode သည်လည်း initialize မလုပ်မီ ငြင်းပယ်ခံရသော stdio probe ကို ရပ်တန့်သည် | Pin mode သည် `EraNegotiationFailed`ဖြင့် ငြင်းပယ်ပြီး `server/discover` သာ ပို့ခဲ့သည်။ | အထက်ပါအတိုင်း ဗားရှင်းသတ်မှတ်ခြင်း: အမှားကို တိတိကျကျ သတ်မှတ်ပါ |
| output schema ကို မကိုက်ညီစေသော structured content > ကို client က ပယ်ချပြီး မအောင်မြင်ကြောင်း သတ်မှတ်သည် (ခေတ်သစ်၊ အဟောင်း) | အသုံးပြုလျှင် `--bad-output`, `callTool()` ဖြစ်စေသည် `ProtocolError` `-32602` နှစ်ခေတ်စလုံးတွင် “Structured content does not match the tool's output schema” ဟူ၍ဖြစ်သည်။ မမှန်ကန်သော content သည် wire ပေါ်တွင် ရှိနေသောကြောင့် tool သည် အမှန်တကယ် လုပ်ဆောင်ခဲ့သည်။ | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)”: “ဆာဗာများ **မဖြစ်မနေ** ဤ schema နှင့် ကိုက်ညီသော structured ရလဒ်များကို ပေးရမည်” နှင့် “Clients **သင့်** structured ရလဒ်များကို ဤ schema နှင့် ကိုက်ညီမှု ရှိမရှိ အတည်ပြုစစ်ဆေးသင့်သည်” |
| output schema ကို မကိုက်ညီစေသော structured content > callTool က() listTools မတိုင်မီ လုပ်ဆောင်သောအခါ SDK 2.4.0 က စစ်ဆေးခြင်းမရှိ() | အစောပိုင်း `listTools()`, `callTool()` ခေါ်ဆိုမှုမရှိဘဲ မှားယွင်းသော content ကို အမှားမပြဘဲ ပြန်ပေးသည်။ SDK ၏ လုပ်ဆောင်ပုံကို မှတ်တမ်းတင်ထားသည်။ | အထက်ပါအတိုင်း |

## လက်တွေ့တွေ့ရှိရသော SDK အပြုအမူ

ဤရလဒ်များသည် 2026-12-05 တွင် SDK 2.4.0၊ Node.js 26.14.0
နှင့် Windows ပေါ်ရှိ Python 3.13.14 တို့ဖြင့် စမ်းသပ်လုပ်ဆောင်မှုများမှ ရရှိသည်။

- **stdio probe သည် sibling process တစ်ခုတွင် လုပ်ဆောင်သည်.** အခြေခံ
  `StdioClientTransport` သက်တမ်းတိုသော ဒုတိယ process တစ်ခုတွင် probe လုပ်ဆောင်သောကြောင့် သင့်
  session ၏ trace တွင် မည်သည့်အခါမျှ မပေါ်ပါ `server/discover`ကဲ့သို့ subclass တစ်ခုကို အသုံးပြုပါ
  `InPlaceStdioClientTransport`probe ကို trace တစ်ခုတည်းတွင် လိုအပ်ပါက
- **HTTP တွင် Auth က မည်သည့်ခေတ်ကိုမျှ ရွေးချယ်မပေးပါ.** 401 ဖြစ်လျှင်
  `SdkHttpError(ClientHttpAuthentication)` အလွတ် 403 ဖြစ်လျှင်
  `SdkHttpError(ClientHttpForbidden)`နှင့်အတူရှိသော 403 သည်
  `error="insufficient_scope"` ကိုပေးသည် `InsufficientScopeError` ထိုအစား။
  သင်သည် OAuth provider တစ်ခုကို မသတ်မှတ်ထားပါက transport ၏ scope step-up လမ်းကြောင်းက ၎င်းကို ဖြစ်စေပြီး၊ အမှားသည်
  ထံသို့ `connect()` မပြောင်းလဲဘဲ ရောက်ရှိသည်။ 403 ကို ကိုင်တွယ်ပါက နှစ်မျိုးစလုံးကို ဖမ်းယူပါ။
  Python SDK 2.3.0 သည် အလွတ် 401 တွင် fallback လုပ်သည်။ TypeScript SDK
  2.4.0 သည် ထိုသို့မလုပ်ပါ။
- **stdio probe တွင် permission error ဖြစ်ပါက ခေတ်ကို ရွေးချယ်ပေးသည်.** `'auto'`
  ကို `-32010` အခြားမသိရှိသော error များကဲ့သို့ သဘောထားပြီး `initialize`.
  ပေးပို့သည်။
  ဤအပြုအမူသည် stdio စည်းမျဉ်း၏ စာသားအတိုင်းဖြစ်သော်လည်း တကယ့်ပြဿနာကို ဖုံးကွယ်ထားသည်။ `refusePermissionFallback()`.
- **Output validation အတွက် cache ကို ကြိုတင်ဖြည့်ထားရန် လိုအပ်သည်.** `callTool()` စစ်ဆေးမှုကို
  `structuredContent` နှင့် နှိုင်းယှဉ်သည် `outputSchema` အစောပိုင်းက
  `listTools()`က cache လုပ်ထားသောအရာကို နှစ်ခေတ်စလုံးတွင် အသုံးပြုသည်။ ထိုခေါ်ဆိုမှုမရှိပါက အတည်ပြုစစ်ဆေးခြင်း မပြုပါ။ ထို့ကြောင့်
  က `tryTool()` tools များကို အရင်စာရင်းပြုစုသည်။
- **stdio peer တစ်ခု ပျက်နေပါက `initialize`.** stdio probe တွင် တုံ့ပြန်မှုမရှိခြင်း
  သည် legacy ဟု ဆိုလိုသောကြောင့် `'auto'` ပေးပို့ပြီး `initialize` ထို့နောက် အချိန်ကုန်ဆုံးကာ
  `RequestTimeout`ဖြစ်သည်။ စောင့်ဆိုင်းချိန်ကို `{ timeout }` သို့ `connect()` ကန့်သတ်ရန်

## မပါဝင်သည့်အချက်များ

**အတည်မပြုရသေး:**

- **Linux နှင့် macOS.** test suite ကို Windows တွင်သာ လုပ်ဆောင်ခဲ့သည်။ နမူနာ CI က ၎င်းကို
  Linux တွင် လုပ်ဆောင်သော်လည်း၊ ယခုအချိန်အထိ မည်သည့် CI လုပ်ဆောင်မှုတွင်မျှ မစမ်းသပ်ရသေးပါ။
- **ထို `-32022` ပြင်ဆင်ရန် retry.** client တစ်ခုက
  အပြန်အလှန်သဘောတူညီသော version ဖြင့် တစ်ကြိမ် ထပ်မံကြိုးစားကြောင်းကို Python suite က စစ်ဆေးသည် `-32022`ပြီးနောက်။ ဤ port တွင် ထိုသို့မလုပ်ပါ၊ အကြောင်းမှာ
  အမည်မသိ version တစ်ခုကို အရင်ကမ်းလှမ်းသည့် client တစ်ခု လိုအပ်မည်ဖြစ်သောကြောင့်ဖြစ်သည်။ SDK ၏
  `supportedProtocolVersions` ရွေးချယ်စရာက ထိုသို့ပြုလုပ်နိုင်စေမည်ဖြစ်သော်လည်း စမ်းသပ်မကြည့်ခဲ့ပါ။
- **`-32020` နှင့် `-32021` probe တွင်.** ရပ်တန့်ထားသော peer တစ်ခုက ၎င်းတို့ကို မပို့သောကြောင့်
  SDK က ၎င်းတို့ကို မည်သို့ကိုင်တွယ်သည်ကို မစမ်းသပ်ခဲ့ပါ။
- **အများသုံး `npm ci`.** lockfile တွင်၊
  အခြား commit လုပ်ထားသော lockfile များက အသုံးပြုသည့် internal npm proxy ကို မှတ်တမ်းတင်ထားသည်။ `npm ci` အများသုံး registry မှ
  ကို မစမ်းသပ်ခဲ့ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->