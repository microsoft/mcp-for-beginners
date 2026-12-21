# Java တွင် old-peer လေ့ကျင့်ခန်း

> ဤသင်ခန်းစာ၏ ရည်ရွယ်ချက်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤသည် သင်ခန်းစာပါ old-peer/modern-peer လေ့ကျင့်ခန်း၏ Java ဗားရှင်းဖြစ်သည်။ သင်
တရားဝင်
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ကို [Python ဖြေရှင်းချက်](../python/README.md) အသုံးပြုထားသည့် တူညီသော မပြောင်းလဲထားသည့် peer များနှင့် ချိတ်ဆက်ပြီး
ဝိုင်ယာမှတစ်ဆင့် မည်သည့် ပရိုတိုကောဗားရှင်းကို အသုံးပြုခဲ့ကြောင်း သက်သေပြမည်။ ၎င်းတွင် အဓိကလုပ်ဆောင်ချက်များ
သာ ပါဝင်သည်။ Java အတွက် extension လေ့ကျင့်ခန်းများ မရှိပါ။

Java SDK 2.2.0 တွင် အလိုအလျောက် fallback မရှိပါ။ ၎င်း၏ modern client သည်
(`io.modelcontextprotocol.modern.client`) 2026-07-28 ကိုသာ အသုံးပြုပြောဆိုပြီး မည်သည့်အခါမျှ
မပို့ပါ `initialize`။ ၎င်း၏ legacy client သည် (`io.modelcontextprotocol.client`)
2025 ဗားရှင်းများကို အသုံးပြုပြောဆိုပြီး အမြဲတမ်း `initialize`ဖြင့် စတင်သည်။ ၎င်းတို့ထဲမှ မည်သည့်တစ်ခုမျှ
အခြားတစ်ခုသို့ ပြောင်းမသုံးပါ။ ထို့ကြောင့် ဤဖြေရှင်းချက်တွင် downgrade ကို အတိအလင်း
ရွေးချယ်မှသာ အသုံးပြုစေပြီး၊ 2026-07-28 ကို မဖြစ်မနေလိုအပ်သည့် ကလိုင်းယင့်သည်
2025-11-25 ကို တိတ်တဆိတ်အသုံးပြုမည့်အစား peer အဟောင်းတွင် ရှင်းလင်းစွာ အမှားဖြစ်ကြောင်း စမ်းသပ်မှုများက ပြသသည်။

အရင်ဆုံး ဖတ်ပါ [သင်ခန်းစာ](../../README.md) နှင့်
[Java ပြောင်းရွှေ့အသုံးပြုမှုကတ်](../../cards/java.md) တို့ကို။ ၎င်းတို့တွင် ဤ
စမ်းသပ်မှုအစုက စစ်ဆေးသည့် စည်းမျဉ်းများကို ရှင်းပြထားသည်။

## လိုအပ်ချက်များ

- Temurin JDK 25 (25.0.5.1+2 ဖြင့် စစ်ဆေးထားသည်) နှင့် Maven 3.9.x (အောက်ပါဗားရှင်းဖြင့် စစ်ဆေးထားသည်
  3.9.11).
- Python 3.10 နှင့်အထက်ကို သင့် `PATH` အဖြစ် `python`။ peer များသည်
  Python standard library ကိုသာ အသုံးပြုသောကြောင့် ၎င်းတို့အတွက် မည်သည့်အရာမျှ ထည့်သွင်းရန် မလိုပါ။ သင့်
  interpreter တွင် အခြားအမည်ရှိပါက `PYTHON` ပတ်ဝန်းကျင် variable ကို သတ်မှတ်ပါ၊ ဥပမာ
  အနေဖြင့် `$env:PYTHON = "python3"`.

ပရောဂျက်တွင် သတ်မှတ်ထားသည်မှာ `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
ဖြစ်ပြီး log များအတွက် 2.0.20 နှင့် JUnit 6.1.3 ကို အသုံးပြုသည်။

## စမ်းသပ်မှုများကို လုပ်ဆောင်ရန်

ဤဖိုလ်ဒါမှ

```powershell
mvn -B -ntp verify
```

အောက်ပါတို့ကို မျှော်လင့်ပါ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` နှင့်
`BUILD SUCCESS` စက္ကန့် ၂၀ ခန့်အတွင်း။ စမ်းသပ်မှုတစ်ခုစီသည် ၎င်း၏ကိုယ်ပိုင် peer လုပ်ငန်းစဉ်ကို စတင်ပြီး
စမ်းသပ်မှုပြီးဆုံးသည့်အခါ ရပ်တန့်ပေးသည်။ အတန်းတစ်ခုတည်းကို လုပ်ဆောင်ရန် ထည့်ပါ
`-Dtest=SilentDowngradeTest`.

လုပ်ဆောင်မှုတွင် SDK log စာကြောင်းအချို့ကို ရည်ရွယ်ချက်ရှိရှိ ထုတ်ပြသည်။ ၎င်းတို့သည် မျှော်လင့်ထားသည့်အရာများဖြစ်သည်

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy peer က probe ကို အောက်ပါအရာဖြင့် ပြန်ဖြေသည် `{}`.
- `Ignoring a malformed message from the server` နှင့်
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage peer ကို modern transport မှတစ်ဆင့် အရင်၊ ထို့နောက် legacy transport မှတစ်ဆင့် မြင်ရသည့်အတိုင်း။
- `Tool call result validation failed`: legacy client က ပယ်ချသည်
  `--bad-output`.
- `MCP server process failed with code 1`: Windows က ဤထွက်ကုဒ်ကို ပြသည်
  legacy client က peer ကို ရပ်တန့်သည့်အခါ။

## စမ်းသပ်မှုအစု၏ လုပ်ဆောင်ပုံ

စမ်းသပ်မှုအစုတွင် MCP server မပါဝင်ပါ။ စမ်းသပ်မှုများက Python peer များကို စတင်သည်
ဤနေရာမှ `../python` ဖြင့် `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | ၎င်းက ဘာလဲ |
| --- | --- |
| `auth_error_peer.py` | တင်းကျပ်သော 2026-07-28 stdio server ဖြစ်သည်။ `get_forecast` လိုအပ်သည် `WEATHER_TOKEN=let-me-in`သို့မဟုတ်ပါက ၎င်းက ပြန်ပေးသည် `-32010`။ ၎င်းက ဖြေသည် `initialize` ဖြင့် `-32022`။ token ပါရှိလျှင် ၎င်းသည် modern peer ဖြစ်သည်။ |
| `legacy_peer.py` | မပြောင်းလဲထားသော 2025-11-25 stdio server ဖြစ်သည်။ `--discover-error` မည်သို့ဖြေမည်ကို ရွေးချယ်သည် `server/discover`: `-32601`, `-32602`, `-32000`, `{}`သို့မဟုတ် တိတ်ဆိတ်နေသည်။ |
| `broken_peer.py` | တုံ့ပြန်မှုမရှိဘဲ တိတ်ဆိတ်နေသော သို့မဟုတ် garbage ရေးပို့သော peer ဖြစ်သည်။ |
| `http_peer.py` | အေးခဲထားသော 2025-11-25 Streamable HTTP server ဖြစ်ပြီး အောက်ပါအရာဖြင့် ဖြေသည် `server/discover` 400၊ 401 သို့မဟုတ် 403 ဖြင့်။ |
<!-- markdownlint-enable MD013 -->

အတွင်းရှိ class များသည် `src/main/java/com/microsoft/mcp/sample/migration` စမ်းသပ်ခန်း၏ အလုပ်ကို လုပ်ဆောင်သည်
:

- `Negotiator` သည် ချိတ်ဆက်မှုမူဝါဒဖြစ်သည်။ ၎င်းက `server/discover`
  ကို modern client မှတစ်ဆင့် စမ်းသပ်မေးမြန်းပြီး ပြန်စာမှ ခေတ်ကာလကို ဆုံးဖြတ်သည်။ ၎င်းသည်
  မှန်သည့်အခါမှသာ legacy client သို့ `Options.allowLegacy()` fallback လုပ်သည်။
  `Options.strict()` fallback လုံးဝ မလုပ်ပါ။
- `RecordingTransport` နှင့် `RecordingLegacyTransport` တို့သည် SDK ၏ ကိုယ်ပိုင်
  transport များကို ထုပ်ပိုးကာ JSON-RPC မက်ဆေ့ချ်တိုင်းကို တစ်ခုတည်းသော `WireTrace`.
- `RevisionProof.prove()` ထဲတွင် မှတ်တမ်းတင်သည်။
  `requireModern()` trace တစ်ခုတည်းမှ မည်သည့်ဗားရှင်းကို အသုံးပြုခဲ့ကြောင်း ဆုံးဖြတ်သည်။ `SilentDowngrade` trace တွင်
  အောင်မြင်ကြောင်း မပြပါက `server/discover` နှင့် နောက်ပိုင်းတောင်းဆိုမှုတိုင်းတွင် `2026-07-28`
  ပါဝင်နေခြင်း မရှိလျှင် `_meta`ကို ပစ်သည်။ CI စစ်ဆေးမှုအဖြစ် အသုံးပြုပါ။
- `Exercise.tryTool()` နှင့် `tryResources()` တစ်ခုကို ပြန်ပေးသည် `Outcome`:
  `unsupported` peer က လုပ်ဆောင်နိုင်စွမ်းတစ်ခုကို ကြေညာထားခြင်း သို့မဟုတ် tool တစ်ခုကို စာရင်းပြုစုထားခြင်း မရှိသည့်အခါ
  (ဘာမျှ မပို့ပါ), `failed` တောင်းဆိုမှုတစ်ခု ပို့လိုက်ပြီး အမှားဖြစ်သွားသည့်အခါ၊ သို့မဟုတ် `ok`.
- `NegotiationException` တွင် မူဝါဒရလဒ်တစ်ခုစီအတွက် subclass တစ်ခုစီ ရှိသည်
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, နှင့် `SilentDowngrade`။ စမ်းသပ်မှုများသည် တစ်ခုခုအမှားဖြစ်ခဲ့ရုံကိုသာမက အမျိုးအစားကိုပါ အတည်ပြုသည်
  ။

### ဝိုင်ယာပေါ်က အချက်အလက်များကို မှတ်တမ်းတင်ပုံ

SDK client နှစ်ခုစလုံးသည် သင်တည်ဆောက်ပြီး ထည့်သွင်းပေးသော transport တစ်ခုကို လက်ခံသည်။ modern
`McpClientTransport` တွင် method တစ်ခုရှိသည်၊ `exchange()`၊ ထို့ကြောင့် `RecordingTransport`
တောင်းဆိုမှုကို အမှန်တကယ် transport သို့ မပေးပို့မီ တောင်းဆိုမှုတစ်ခုစီကို မှတ်တမ်းတင်ပြီး
ပြန်လာသည့် မက်ဆေ့ချ်တစ်ခုစီကို မှတ်တမ်းတင်သည်။ `RecordingLegacyTransport` သည်
legacy အတွက်လည်း အလားတူလုပ်ဆောင်သည် `sendMessage()` ၏ `connect()` method များတွင်။

ကလိုင်းယင့်ပို့သည့် မက်ဆေ့ချ်တိုင်းသည် wrapper မှတစ်ဆင့် ဖြတ်သန်းသွားသဖြင့် ပို့လိုက်သော
method များစာရင်းမှာ ပြည့်စုံသည်။ စမ်းသပ်မှုတစ်ခုက ကလိုင်းယင့်သည် အတိအကျ
`server/discover`, `tools/list`ကို ပို့ခဲ့ကြောင်း အတည်ပြုသည့်အခါ၊ နှင့် `tools/call`၊ ထိုအချက်က မည်သည့်
`initialize` မျှ ထွက်မသွားကြောင်း သက်သေပြသည်။ peer က ပူးပေါင်းဆောင်ရွက်ရန် မလိုပါ။

## စမ်းသပ်မှုတစ်ခုစီက သက်သေပြသည့်အရာ

စမ်းသပ်မှုအမည်များကို `Class.method`အဖြစ် ပြထားသည်။ class တစ်ခုစီသည် Python class
ရှိ [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ဖြင့်အဆုံးသတ်သော အမည်အစား
`Tests` ကို အသုံးပြုထားသည်။ ဥပမာ `Test`သည် `StdioCompatibilityTest` ကို အလားတူပုံစံဖြင့် စမ်းသပ်သည်
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| စမ်းသပ်မှု | သက်သေပြသည့်အရာ | စည်းမျဉ်း |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | modern peer ကို အသုံးပြုရာတွင် တင်းကျပ်သော client သည် `2026-07-28`ကို ညှိနှိုင်းသတ်မှတ်သည်။ ကလိုင်းယင့်က အတိအကျ `server/discover`, `tools/list`, `tools/call`ကို ပို့သဖြင့် မည်သည့် `initialize`. `structuredContent` မျှ မပါဝင်ပါ။ ၎င်းသည် `outputSchema`နှင့် ကိုက်ညီပြီး `requireModern()` အောင်မြင်သည်။ | ခေတ်နှစ်မျိုးစလုံးကို ပံ့ပိုးသော ကလိုင်းယင့်တစ်ခုသည် "**သင့်သည်** ဖြင့် စမ်းသပ်မေးမြန်းရန် `server/discover` အခြားတောင်းဆိုမှုတစ်ခုခု မပို့မီ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | တစ်ခု `-32022` ကို စာရင်းပြုစုထားသော `2026-07-28` ကြောင့် SDK သည် တစ်ကြိမ် ပြန်လည်ကြိုးစားသည်။ legacy ကို ခွင့်ပြုထားသည့်အခါတွင်ပင် fallback မဖြစ်ဘဲ ရလဒ်မှာ modern ဖြစ်သည်။ stub transport ကို အသုံးပြုသည်။ `server/discover` က | ကလိုင်းယင့်သည် **သင့်သည်** မှ အပြန်အလှန်ပံ့ပိုးနိုင်သော ဗားရှင်းတစ်ခုကို ရွေးချယ်ပြီး `supported` တောင်းဆိုမှုကို ပြန်လည်ကြိုးစားရန် ([ဗားရှင်းသတ်မှတ်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | တစ်ခု `-32022` ကိုသာ စာရင်းပြုစုထားသော `2099-01-01` သည် `NoMutualVersion`ကို ပစ်သည်၊ legacy ကို ခွင့်ပြုထားသည့်အခါတွင်ပင်။ stub ကို အသုံးပြုသည်။ | ဗားရှင်းသတ်မှတ်မှု။ “ကိုက်ညီသော ဗားရှင်းမရှိပါက အသုံးပြုသူထံ အမှားတစ်ခု ပြသပါ”၊ stdio။ “ **မ** သို့ fallback `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` နှင့် `-32021` ပစ်သည် `ModernPeer`။ stub ကို အသုံးပြုသည်။ | “အသိအမှတ်ပြုထားသော modern JSON-RPC အမှားတစ်ခု ... သည် modern server ကို ခွဲခြားသတ်မှတ်ပေးသည်” ([ဗားရှင်းသတ်မှတ်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`၊ နှင့် `{}` အားလုံးသည် `initialize` သို့ fallback လုပ်သည် `2025-11-25` legacy ကို ခွင့်ပြုထားသည့်အခါ။ trace သည် `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ဖြစ်ပြီး `requireModern()` ၎င်းကို `legacy`. | အဖြစ် ပယ်ချသည်။ “fallback သည် **မ** အမှားကုဒ်တစ်ခုတည်းအပေါ် မူတည်ရ (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | ၁ စက္ကန့်ကြာ probe timeout အတွင်း ပြန်စာမရပါက ခွင့်ပြုထားသည့်အခါ fallback လုပ်သည်။ တင်းကျပ်သော client သည် `DowngradeRefused` (“server/ရှာဖွေမှုအတွက် 1s အတွင်း ပြန်စာမရ”) ဟု ပစ်သည်။ | “သင့်လျော်သော timeout အတွင်း တုံ့ပြန်မှုမရှိပါက server သည် legacy ဖြစ်သည်” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | တိတ်ဆိတ်နေသော သို့မဟုတ် garbage peer တစ်ခုသည် `PeerUnavailable` fallback ဖြစ်ပြီးသည့်နောက်တွင်ပင် ၇ စက္ကန့်အတွင်း အမှားပစ်သည်။ trace သည် `unproven`. | လေ့ကျင့်ရန်။ စောင့်ဆိုင်းမှုတိုင်းကို အချိန်ကန့်သတ်ပါ |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | တင်းကျပ်သော client ကို အသုံးပြု၍ `legacy_peer` (`-32601` နှင့် `-32000`) သည် `DowngradeRefused` “server/ရှာဖွေမှု မအောင်မြင်ပါ -32601 (Method not found)” ဟူသော မက်ဆေ့ချ်ဖြင့် အမှားပစ်သည်။ peer သည် 2025-11-25 server ဖြစ်နိုင်သော်လည်း ဤ client သည် 2026-07-28 ကို လိုအပ်ပြီး initialize သို့ fallback မလုပ်ပါ။ အောက်ပါအရာသာ `server/discover` ထွက်သွားခဲ့သည်။ | legacy server နှင့် modern client။ “stdio တွင် client များသည် **သင့်သည်** ကို ပို့ရမည် `server/discover` သို့မှသာ အမှားကို ကြိုတင်သတ်မှတ်ထားသည့်အတိုင်း ဖြစ်စေနိုင်မည်။ ထို့နောက် client သည် အသုံးပြုသူအတွက် လုပ်ဆောင်နိုင်သော အမှားတစ်ခုကို ပြသမည်” ([ဗားရှင်းသတ်မှတ်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | probe မလုပ်သော အခြေခံ modern client သည် `tools/call` ကို `legacy_peer`သို့ ပို့သည်။ peer သည် 2025 စည်းမျဉ်းများအောက်တွင် ၎င်းကို လုပ်ဆောင်ပြီး SDK က forecast ကို အမှားမရှိဘဲ ပြန်ပေးသည်။ အောက်ပါအရာသာ `requireModern()` သတိပြုမိသည်။ “trace အရ သက်သေမပြနိုင်ပါ။ တောင်းဆိုမှုများကို အဖြေပေးခဲ့သော်လည်း handshake သို့မဟုတ် discovery မအောင်မြင်ခဲ့ပါ”။ | “probe လုပ်ခြင်းသည် ယခုတိုင် **အကြံပြုထားဆဲဖြစ်သည်**: အချို့သော legacy server များသည် ... ခေတ်ကာလအလိုက် အဓိပ္ပာယ်ကွဲနိုင်သော method တစ်ခုကို လုပ်ဆောင်နိုင်သောကြောင့် (ဥပမာ `tools/call`) ကို legacy စည်းမျဉ်းများအောက်တွင် လုပ်ဆောင်နိုင်သည်” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK ၏ legacy client သည် `initialize` နှင့် `notifications/initialized` ကို ပို့ပြီး `2025-11-25`ကို ရရှိသည်။ ထို package ကို ရွေးချယ်မှသာ 2025 ကို အသုံးပြုနိုင်သည်။ `requireModern()` သည် trace ကို `legacy`. | အဖြစ် ပယ်ချနေဆဲဖြစ်သည်။ လေ့ကျင့်ရန်။ downgrade ကို ထင်ရှားစွာ ရွေးချယ်စေပါ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | နှင့် `server/discover` နှစ်ခုစလုံး `initialize` အောင်မြင်သည့် trace သည် `conflict`ကို သက်သေပြပြီး `requireModern()` ၎င်းကို ပယ်ချသည်။ | လေ့ကျင့်ရန်။ စမ်းသပ်ခန်း၏ trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe တွင် (`--guard-discover`) သည် `PermissionDenied`ကို ပစ်သည်၊ legacy ကို ခွင့်ပြုထားသည့်အခါတွင်ပင်။ | သတ်မှတ်ချက်ပါ စကားလုံးအတိုင်း လိုက်နာခြင်းမှ စမ်းသပ်ခန်းက ရည်ရွယ်ချက်ရှိရှိ သွေဖည်ထားခြင်း။ ကြည့်ရန် [မည်သည့်အချိန်တွင် fallback လုပ်မည်ကို ဆုံးဖြတ်ပါ](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token မပါလျှင် ခေတ်ကာလသည် modern အဖြစ်ရှိနေပြီး `get_forecast` သည် `failed` “JSON-RPC error -32010: ခွင့်ပြုချက်မရှိပါ။ သတ်မှတ်ပါ WEATHER_TOKEN". `requireModern()` ရှိနေသော်လည်း အောင်မြင်သည်။ | လေ့ကျင့်ရန်။ အထောက်အထားများကို ပြင်ဆင်ပါ၊ downgrade ဘယ်တော့မှ မလုပ်ပါနှင့် |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe တွင် HTTP 401 နှင့် 403 ဖြစ်ပါက `PermissionDenied`ကို ပစ်ပြီး၊ `server/discover` သာ ထွက်သွားသည်။ SDK ၏ `McpHttpStatusException` သည် `WWW-Authenticate` စိန်ခေါ်ချက်ကို ထိန်းသိမ်းထားသည် (`resource_metadata=` သို့မဟုတ် `insufficient_scope`). | လေ့ကျင့်ရန်။ 401 နှင့် 403 သည် [ခွင့်ပြုချက်](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)မှ လာခြင်းဖြစ်ပြီး ဗားရှင်းသတ်မှတ်မှုကြောင့် မဟုတ်ပါ။ |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | အလွတ် 400 တစ်ခုကြောင့် strict client သည် exception ပစ်သည် `DowngradeRefused`။ legacy ကို ခွင့်ပြုထားလျှင် legacy HTTP client သည် URL တစ်ခုတည်းတွင် fallback လုပ်ပြီး၊ `get_forecast` အထောက်အထားအချက်အလက် လုံးဝမရှိဘဲလည်း အလုပ်လုပ်သည်။ ထို့ကြောင့် fallback ကို opt-in လုပ်ရခြင်းဖြစ်သည်။ | " `400 Bad Request`တွင်၊ client သည် **SHOULD** fallback မလုပ်မီ response body ကို စစ်ဆေးသင့်သည်"၊ "body သည် အလွတ်ဖြစ်နေလျှင် သို့မဟုတ် အသိအမှတ်ပြုထားသော modern JSON-RPC error မဟုတ်လျှင်၊ အောက်ပါတို့ထံသို့ fallback လုပ်ပါ- `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | မှန်ကန်သော `structuredContent` သည် `ok` ခေတ်နှစ်မျိုးစလုံးတွင် အကျုံးဝင်သည်။ | "ဆာဗာများသည် **MUST** ဤ schema နှင့်ကိုက်ညီသော ဖွဲ့စည်းပုံပါရလဒ်များကို ပေးရမည်" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | နှင့်အတူ `--bad-output`၊ modern client သည် မှားယွင်းနေသော content ကို မစစ်ဆေးဘဲ ပြန်ပေးသဖြင့် `Exercise` ၎င်းကို အတည်ပြုပြီး အောက်ပါအတိုင်း ဖော်ပြသည်- `failed` ("Invalid structured content: ...")။ legacy client က ၎င်းကို ကိုယ်တိုင်ပယ်ချသည် ("Tool call result validation failed")။ မှားယွင်းသော content သည် wire ပေါ်တွင် ရှိနေသောကြောင့် tool သည် အမှန်တကယ် လုပ်ဆောင်ခဲ့သည်။ | "Client များသည် **SHOULD** ဖွဲ့စည်းပုံပါရလဒ်များကို ဤ schema နှင့်တိုက်ဆိုင်စစ်ဆေးသင့်သည်" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | ခေတ်နှစ်မျိုးစလုံးတွင်၊ `resources` နှင့် `get_alerts` tool တို့သည် `unsupported`။ ချိတ်ဆက်ပြီးနောက် ပို့လိုက်သည့် တစ်ခုတည်းသော request သည် `tools/list`ဖြစ်ပြီး၊ `resources/list` နှင့် `tools/call` တို့ကို ပို့မည်မဟုတ်ပါ။ | လက်တွေ့အကြံပြုချက်- မပံ့ပိုးထားခြင်းနှင့် မအောင်မြင်ခြင်းတို့အတွက် ပြင်ဆင်ရမည့်နည်းလမ်း မတူပါ။ ကြည့်ရန်- [မပံ့ပိုးထားခြင်းသည် မအောင်မြင်ခြင်း မဟုတ်ပါ](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java trace guard သည် အောက်ပါ transcript များအတွက် Python trace guard နှင့် ကိုက်ညီသည်- `../python/traces`: `before` သည် `legacy` တွင် `2025-11-25`, `after` ဖြတ်သန်းသည် `requireModern()` မရှိဘဲ `initialize`နှင့် `fallback` သည် `legacy` တစ်ခုသော `-32601` စမ်းသပ်မှု reply ပြီးနောက်။ | လက်တွေ့အကြံပြုချက်- ဘာသာစကားတိုင်းကို transcript တစ်ခုတည်းဖြင့် စစ်ဆေးပါ |
<!-- markdownlint-enable MD013 -->

## လက်တွေ့တွေ့ရှိထားသော SDK အပြုအမူ

ဤအချက်များကို 2026-12-05 တွင် Java SDK 2.2.0၊ JDK
25.0.5.1+2၊ Maven 3.9.11 နှင့် Windows ပေါ်ရှိ Python 3.13.14 တို့ကို အသုံးပြုပြီး စမ်းသပ်မှုများမှ ရရှိထားသည်။

- **အလိုအလျောက် fallback မရှိခြင်း.** modern client သည် `initialize`ကို မည်သည့်အခါမျှ မပို့သလို၊
  ၎င်း၏ version စာရင်းကိုလည်း ပြောင်းလဲ၍မရပါ- `protocolVersions()` builder method
  သည် package-private ဖြစ်သည် (`McpClient.java` L165)ဖြစ်ပြီး စာရင်း၏ မူလတန်ဖိုးမှာ
  `[2026-07-28]` (L91)ဖြစ်သည်။ legacy client က အမြဲတမ်း `initialize`ကို ပို့သည်။
  ခေတ်နှစ်မျိုးစလုံးကို ပံ့ပိုးရန် သင့် code က client ကို ရွေးချယ်ရပြီး၊ `Negotiator` လည်း ထိုနည်းအတိုင်း လုပ်ဆောင်သည်။
- **အလိုအလျောက် probe မရှိခြင်း.** modern client သည် `server/discover` ကို ခေါ်သည်။
  သင် `discover()`ကို ခေါ်သည့်အခါမှသာ ဖြစ်သည်။ ၎င်းမရှိလျှင် peer အဟောင်းတစ်ခုထံ ခေါ်ဆိုမှုသည်
  က ပြသသည့်အတိုင်း၊ `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` တိတ်တဆိတ် အောင်မြင်သွားနိုင်သည်။
- **မရှိသော `resultType` ကို `complete`.** ဟု သတ်မှတ်သည်
  `resultType`ဖြစ်ပြီး modern client က ၎င်းကို လက်ခံသည်။
  [သင်ခန်းစာ 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  တွင်လည်း အလားတူကွာဟချက်ကို ဖော်ပြထားသည်။
- **A `{}` reply သည် `DiscoverResult`.** အဖြစ် decode လုပ်သည်။ SDK သည် မူလတန်ဖိုးများကို ဖြည့်ပေးပြီး
  သတိပေးချက်တစ်ခုကို log လုပ်သည်။ `Negotiator` သည် raw reply ထဲရှိ
  `supportedVersions`ကို စစ်ဆေးသောကြောင့် `{}` ကို legacy အဖြစ် သတ်မှတ်သည်။
- **modern client သည် `outputSchema`.** `Exercise` ကို စစ်ဆေးသည်
  `structuredContent` SDK ၏ ကိုယ်ပိုင် `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **legacy client သည် `outputSchema`** ကို ဖွင့်ထားသည့်အခါ စစ်ဆေးသည်
  `enableCallToolSchemaCaching(true)`။ ထို့နောက် ၎င်းသည်
  `IllegalArgumentException` ("Tool call result validation failed")ကို ပစ်သည်။
  caching ကို ဖွင့်ထားလျှင် ၎င်းသည် `tools/list` အတွင်းတွင် `initialize()`ကိုလည်း ပို့သည်။ ထို့ကြောင့်
  fallback trace သည် အဆုံးတွင် `tools/list`.
- **`-32022` တစ်ကြိမ် ပြန်လည်ကြိုးစားသည်** client ၏ version များထဲမှ ပထမဆုံး version ဖြင့်
  error ၏ `supported` စာရင်းတွင် ပါဝင်သည်။ မဟုတ်လျှင် client သည်
  `McpException`. `-32021` အဖြစ် ရောက်လာသည် `McpMissingClientCapabilityException`,
  ၏ subclass တစ်ခု `McpException`.
- **HTTP error များတွင် ၎င်းတို့၏ အသေးစိတ်အချက်အလက်များ ပါရှိသည်.** `McpHttpStatusException` တွင်
  `statusCode()`, `headers()`နှင့် `body()`တို့ ပါရှိသောကြောင့်
  `WWW-Authenticate` challenge ကို ဖတ်ရှုပြီး auth flow ကို စတင်နိုင်သည်။
- **modern stdio transport သည် JSON-RPC မဟုတ်သော စာကြောင်းများကို ဖယ်ရှားသည်**, ထို့ကြောင့်
  အမှိုက်ဒေတာပို့သော peer သည် တိတ်ဆိတ်နေသည့် peer နှင့် မခြားနားသကဲ့သို့ ဖြစ်သည်- probe သည် အဆုံးတွင်
  `McpTimeoutException`.
- **stdio fallback သည် peer ကို ပြန်လည်စတင်သည်.** client နှစ်ခုသည် transport တစ်ခုတည်းကို မျှဝေမသုံးပါ
  ထို့ကြောင့် legacy client သည် process အသစ်တစ်ခုကို စတင်သည်။ HTTP တွင်တော့ ၎င်းသည် URL ကို ပြန်သုံးသည်။
  URL ကို ပြန်သုံးသည်။

## မျှော်လင့်ထားသော မပံ့ပိုးမှုများ

ဤအရာများကို Java SDK 2.2.0 က မပေးဆောင်ပါ။ စမ်းသပ်မှုများတွင် ၎င်းတို့ကို
မအောင်မြင်မှုများအဖြစ်မဟုတ်ဘဲ မျှော်လင့်ထားသည့်အရာများအဖြစ် သတ်မှတ်သည်-

- **ခေတ်နှစ်မျိုးလုံးအတွက် အလိုအလျောက် mode.** Python ၏ `mode="auto"` နှင့် TypeScript ၏
  `versionNegotiation: { mode: 'auto' }` တို့နှင့် တူညီသော Java လုပ်ဆောင်ချက် မရှိပါ။
  အထောက်အထားကို [လက်တွေ့တွေ့ရှိထားသော SDK အပြုအမူ](#observed-sdk-behavior)တွင် တွေ့နိုင်သည်။ ထို့ကြောင့်
  Python ၏ `test_sdk_auto_mode_downgrades_on_a_bare_401` တွင် Java
  နှင့် တူညီသောအရာ မရှိပါ- downgrade လုပ်မည့် auto mode မရှိပါ။
- **modern client တွင် protocol version ရွေးချယ်ခြင်း.**
- **modern client တွင် output-schema ကို အတည်ပြုခြင်း.** `Exercise` က ထိုအလုပ်ကို လုပ်ပေးသည်။
- **မရှိသော `resultType`.** ကို ပယ်ချခြင်း
  decode လုပ်ထားသောရလဒ်တွင် field မရှိခဲ့ကြောင်း မဖော်ပြသောကြောင့် trace guard သာလျှင် စစ်ဆေးနိုင်သည်။
- **Tasks အပါအဝင် extensions.** ကြည့်ရန်
  [ကတ်](../../cards/java.md#tier-and-extensions).

## LangChain4j မဟုတ်ဘဲ တရားဝင် SDK

ဤ test suite သည် `io.modelcontextprotocol.sdk:mcp`ကို အသုံးပြုသည်။ ၎င်းသည်
ရှိ တရားဝင် Java SDK ဖြစ်သည် [SDK စာရင်း](https://modelcontextprotocol.io/docs/sdk)။ LangChain4j သည်
တရားဝင် MCP SDK မဟုတ်သလို၊ LangChain4j နမူနာတစ်ခုကလည်း 2026-07-28 နှင့် ကိုက်ညီမှုရှိကြောင်း မပြသပါ။
Spring AI 2.1.0 သည် တရားဝင် SDK ကို အခြေခံထားသော်လည်း
သင်က `protocol: MODERN`ကို သတ်မှတ်မထားလျှင် legacy protocol ကိုသာ အသုံးပြုသည်။ ကြည့်ရန်-
[ကတ်](../../cards/java.md#choose-the-library).

## အတည်မပြုရသေး

- **နမူနာ CI.** ဖိုလ်ဒါကို `.github/samples.json`တွင် မှတ်ပုံတင်ထားပြီး၊
  `python .github/scripts/samples_ci.py --run` ဒေသတွင်းတွင် အောင်မြင်ခဲ့သည် (စမ်းသပ်မှု 19 ခု).
  ၎င်းကို GitHub Actions တွင် မစမ်းသပ်ရသေးပါ။ peer များကို စတင်ရန် Maven job သည်
  runner ပေါ်တွင် Python လိုအပ်သည်။
- **macOS နှင့် Linux.** Windows တစ်ခုတည်းတွင်သာ စမ်းသပ်ခဲ့သည်။ peer များနှင့် timeout များသည် OS ပေါ် မူတည်ခြင်းမရှိသော်လည်း
  log စာကြောင်းများမှာ ကွဲပြားနိုင်သည်။
- **Spring AI `protocol: MODERN`.** ဤ suite သည် SDK ကို တိုက်ရိုက်အသုံးပြုသည်။
- **`-32022`, `-32020`နှင့် `-32021` တကယ့် peer တစ်ခုမှ.** ၎င်းတို့ကို မပို့သောကြောင့် ဤစမ်းသပ်မှုများတွင် stub transport ကို အသုံးပြုသည်။
  ၎င်းတို့ကို မပို့သောကြောင့် ဤစမ်းသပ်မှုများတွင် stub transport ကို အသုံးပြုသည်။
- **HTTP 5xx၊ 405၊ 3xx နှင့် HTTP timeout များ.** `Negotiator` ၎င်းတို့ကို
  ဝန်ဆောင်မှုပြတ်တောက်မှု (`PeerUnavailable`)အဖြစ် သတ်မှတ်သော်လည်း frozen peer တစ်ခုမျှ ၎င်းတို့ကို မပို့သောကြောင့် စမ်းသပ်မှုတစ်ခုမျှ
  ၎င်းတို့ကို မစစ်ဆေးပါ။
- **trace ထဲရှိ အမှိုက်စာကြောင်း.** modern stdio transport က ၎င်းကို
  မတိုင်မီ `RecordingTransport` မြင်လိုက်သောကြောင့် trace တွင် ၎င်းကို မပြနိုင်ပါ။
- **`modern_peer.py`.** ၎င်းအတွက် Python SDK လိုအပ်သည်။ ဤ suite သည်
  standard-library `auth_error_peer.py` ကို token ဖြင့် modern peer အဖြစ် အသုံးပြုထားသောကြောင့်
  Python အတွက် မည်သည့်အရာမျှ ထည့်သွင်းရန် မလိုပါ။
- **Python ၏ အခြားစစ်ဆေးမှုများ.** `RegistrationTests` သည် Python server တစ်ခု၏
  `x-mcp-header` မှတ်ပုံတင်မှုကို စစ်ဆေးပြီး
  `test_fresh_captures_match_the_committed_traces` transcript များကို ပြန်လည်မှတ်တမ်းတင်သည်
  Python SDK ဖြင့်။ ဤ suite သည် client-only ဖြစ်ပြီး ၎င်းတို့နှစ်ခုစလုံး မပါဝင်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->