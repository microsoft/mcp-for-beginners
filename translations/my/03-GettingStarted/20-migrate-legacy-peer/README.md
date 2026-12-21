# နိုဝင်ဘာလ peer ကို migrate လုပ်ပြီး မည်သည့် protocol အသုံးပြုခဲ့သည်ကို သက်သေပြပါ

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK ကို အဆင့်မြှင့်ခြင်းဖြင့် သင့် connection က မည်သည့် protocol ကို အသုံးပြုနေသည်ကို မသိနိုင်ပါ။
2026-07-28 အတွက် တည်ဆောက်ထားသော client သည် အဟောင်း
server တစ်ခုနှင့် 2025-11-25 ကို ဆက်လက်အသုံးပြုနေနိုင်ပြီး၊ ဘာမှလည်း အမှားမဖြစ်ပါ။ ဤ lab တွင် peer အဟောင်းနှင့် အသစ်များကို စမ်းသပ်ပြီး၊ ခွင့်ပြုထားမှသာ
နိုဝင်ဘာလ revision သို့ ပြန်လှည့်ကာ၊ မည်သည့် revision ကို အသုံးပြုခဲ့ကြောင်း သက်သေပြသည့် wire trace
တစ်ခုကို မှတ်တမ်းတင်ပါ။

ဖုန်းခေါ်ဆိုမှုတစ်ခုလို စဉ်းစားကြည့်ပါ။ အစမှာ “ဘာသာစကားပုံစံအသစ်ကို ပြောတတ်သလား” ဟု မေးပါ။
အဲဒီပုံစံနဲ့ ဖြေတယ်ဆိုရင် ဆက်ပြောပါ။ “တတ်ပါတယ်၊ ဒါပေမဲ့ ဒီ
version တွေကိုပဲ” လို့ ပြောရင် အဲဒီထဲက တစ်ခုကို ရွေးပြီး ပုံစံအသစ်ကိုပဲ ဆက်သုံးပါ။ သူတို့က
နားမလည်တာ၊ ဒါမှမဟုတ် မဖြေတာဆိုရင် ပုံစံအဟောင်းကို ပြောင်းသုံးပါ၊ ဒါပေမဲ့ ခွင့်ပြုထားမှသာ။
“ဒီနံပါတ်ကို ခေါ်ခွင့်မရှိဘူး” လို့ ပြောရင်တော့
ဘာသာစကားပုံစံကို မပြောင်းပါနဲ့။ ခွင့်ပြုချက်သွားယူပါ။

## သင်ယူမှုရည်မှန်းချက်များ

- wire ပေါ်တွင် 2025-11-25 connection နှင့် 2026-07-28 connection ကို နှိုင်းယှဉ်ပါ။
- စမ်းသပ်ရန် `server/discover` ကို အသုံးပြုပြီး specification တွင် သတ်မှတ်ထားသည့် ရလဒ်အားလုံးကို ကိုင်တွယ်ပါ။
- 2026-07-28 ကို မဖြစ်မနေလိုအပ်သော client တစ်ခုကို downgrade မလုပ်ဘဲ အမှားကို ထင်ရှားစွာပြစေပါ။
- ခွင့်ပြုချက်ဆိုင်ရာ အမှားများကို fallback logic ထဲ မထည့်ပါနှင့်။
- မပံ့ပိုးသော feature ကို မအောင်မြင်သော feature နှင့် ကွဲပြားစွာ ဖော်ပြပါ။
- Python၊ TypeScript၊ C#၊ Java နှင့် Rust အတွက် migration ကွာခြားချက်များကို ရှာဖွေပြီး
  တူညီသော wire transcript တစ်ခုဖြင့် တစ်ခုချင်းစီကို စစ်ဆေးပါ။

## လိုအပ်ချက်များ

ဦးစွာ [stateless requests and explicit handles](../17-stateless-core/README.md)
ကို ပြီးအောင်လုပ်ပါ။ ၎င်းတွင် `server/discover`၊ request တစ်ခုချင်းစီအတွက် `_meta`နှင့် ဤ lab က ပြန်လည်အသုံးပြုမည့် မျှဝေထားသော
wire transcript ကို မိတ်ဆက်ပေးထားသည်။

| ဘာသာစကား | Runtime | သတ်မှတ်ထားသော SDK | ညွှန်ကြားချက်များ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ဖြေရှင်းချက်](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# ဖြေရှင်းချက်](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust ဖြေရှင်းချက်](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java ဖြေရှင်းချက်](solution/java/README.md) |

ဤ lab ကို offline ဖြင့် လုပ်ဆောင်သည်။ peer တစ်ခုစီသည် local process ဖြစ်ပြီး cloud resource သို့မဟုတ်
အထောက်အထားများ မလိုအပ်ပါ။ အဓိကလမ်းကြောင်းမှာ Python ဖြစ်ပြီး၊ ပုံသေသတ်မှတ်ထားသော Python peer များကို
ထဲရှိ [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) က ဘာသာစကားအားလုံးအတွက် ဆောင်ရွက်ပေးသည်။ TypeScript၊
C#၊ Rust နှင့် Java ဖြေရှင်းချက်များသည် ၎င်းတို့၏ SDK ဖြင့် ထို peer များကိုပင် မောင်းနှင်ပြီး ကိုယ်ပိုင် trace ကို
မှတ်တမ်းတင်သည်။ Java SDK 2.2.0 တွင် အလိုအလျောက် fallback မရှိသဖြင့် Java
ဖြေရှင်းချက်က downgrade ကို ကိုယ်တိုင်ရွေးချယ်စေသည်။ ဘာသာစကားတစ်ခုစီတွင်လည်း
[migration ကတ်](#language-deltas)တစ်ခုစီ ရှိသည်။ Go သည် ကိုးကားမှတ်စုအဖြစ်သာ ဖြစ်သည်။

## Revision နှစ်ခုကြား ဘာတွေပြောင်းလဲသွားသလဲ

ဤ [2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
သည် `initialize` handshake နှင့် sessions (SEP-2575, SEP-2567)ကို ဖယ်ရှားထားသည်။ အောက်ပါ
အတန်းများသည် wire ပေါ်တွင် မြင်ရသော ပြောင်းလဲမှုများဖြစ်သည်။

| | 2025-11-25 (ယခင်) | 2026-07-28 (နောက်ပိုင်း) |
| --- | --- | --- |
| စတင်ချိတ်ဆက်ခြင်း | `initialize`၊ ထို့နောက် `notifications/initialized` | ရွေးချယ်နိုင်သော `server/discover` စမ်းသပ်မှု |
| Version ရှိသည့်နေရာ | handshake ထဲတွင်၊ connection တစ်ခုလျှင် တစ်ကြိမ် | တောင်းဆိုချက် `_meta` တိုင်းတွင် |
| Server identity | `serverInfo` အဖြေ `initialize` ထဲတွင် | `io.modelcontextprotocol/serverInfo` ရလဒ်ထဲတွင် `_meta` |
| အခြေအနေ | connection တစ်ခုလျှင် session တစ်ခု (`Mcp-Session-Id` HTTP ပေါ်တွင်) | မရှိပါ၊ request တစ်ခုစီ သီးခြားလုပ်ဆောင်သည် ([lifecycle](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ရလဒ်များ | သာမန် result object များ | ပါဝင်သည် `resultType`၊ ဥပမာ `"complete"` (SEP-2322); list result များတွင်လည်း `ttlMs` နှင့် `cacheScope` (SEP-2549) |
| Version မကိုက်ညီခြင်း | server က ၎င်း၏ reply ထဲတွင် version တစ်ခုကို ရွေးသည် | `-32022` `UnsupportedProtocolVersionError` နှင့် `data.supported` ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python တွင် server အပြောင်းအလဲသည် သေးငယ်သည်။ `MCPServer` ကို အစားထိုးသည် `FastMCP`၊ ထို့နောက်
တူညီသော process က client အဟောင်း၏ handshake ကို လက်ခံနေဆဲဖြစ်သည်။ ထို့ကြောင့် server တစ်ခုတည်းက
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)၊ အောက်ပါ before
နှင့် after trace များကို ထုတ်ပေးခဲ့ခြင်းဖြစ်သည်။

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Downgrade ဖြစ်ပုံကို ဖုံးကွယ်ထားသည့်နေရာမှာ client အပြောင်းအလဲဖြစ်သည်။ ကိုယ်တိုင်တည်ဆောက်ထားသော layer များသည်
SDK 2.3.0 တွင် 2025-11-25 ကိုပင် ဆက်လက်အသုံးပြုသည်။ `Client` ပုံမှန်အားဖြင့် စမ်းသပ်သည်။

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ဤ [Python ကတ်](cards/python.md) တွင် before နှင့် after အပြည့်အစုံ၊
mode ဇယားနှင့် မှတ်တမ်းတင်ထားသော trace များ ပါဝင်သည်။

## Wire ကိုဖတ်ကြည့်ပါ- before၊ after နှင့် fallback

ဤသည် lab အတွက် မှတ်ချက်ထည့်ထားသော transcript ဖြစ်သည်။ ၎င်းကို commit လုပ်ထားသော trace သုံးခုမှ
တည်ဆောက်ထားသည်၊ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)တွင် ရှိသည်။ တစ်ခုချင်းစီ `→` သို့မဟုတ် `←`
လိုင်းသည် JSON-RPC message တစ်ခုဖြစ်ပြီး၊ `…` ဖြတ်တောက်ထားသော field များကို ဖော်ပြထားသည်။
`→` သည် client မှ server သို့ဖြစ်ပြီး `←` သည် server မှ client သို့ဖြစ်သည်။

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Trace ဖိုင်များတွင်လည်း `event` ကဲ့သို့သော မှတ်တမ်းများ ပါဝင်သည် `probe` နှင့် `negotiated`.
၎င်းတို့သည် client ၏ မှတ်စုများသာဖြစ်ပြီး wire message များ မဟုတ်ပါ။ `prove_revision()` သည်
၎င်းတို့ကို လျစ်လျူရှုပြီး message များကိုသာ ကြည့်၍ ခေတ်ကာလကို ဆုံးဖြတ်သည်။

> [!TIP]
> ဤ transcript သည် ဖတ်ရှုရန်ဖြစ်သည်။ စက်ဖြင့် စစ်ဆေးထားသော transcript ကို
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) တွင်
> stateless core သင်ခန်းစာ၌ တွေ့နိုင်သည်။ [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ၎င်းကို မည်သည့်ဘာသာစကား၏ server နှင့်မဆို ပြန်ဖွင့်စစ်ဆေးသည်၊
> [ဘာသာစကားအားလုံးကို transcript တစ်ခုတည်းဖြင့် စစ်ဆေးပါ](#check-every-language-against-one-transcript).

## မည်သည့်အချိန်တွင် fallback လုပ်မည်ကို ဆုံးဖြတ်ပါ

ဤ [stdio နောက်ပြန်လိုက်ဖက်မှုဆိုင်ရာ စည်းမျဉ်းများ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
အရ ခေတ်နှစ်မျိုးလုံးကို ပံ့ပိုးသော client တစ်ခုသည် **SHOULD** စမ်းသပ်ရန် `server/discover`
အခြား request များ မပို့မီ ဖြစ်ရမည်။ ရလဒ်အရ အသုံးပြုမည့် ခေတ်ကို ဆုံးဖြတ်သည်။

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Fallback သည် **MUST NOT** အမှားကုဒ် တစ်ခုတည်းအပေါ် မူတည်ရ၊ အကြောင်းမှာ legacy
server များသည် အမည်မသိသော pre-`initialize` request ကို “implementation-defined
errors” ဖြင့် ဖြေဆိုလေ့ရှိသည်၊ (အများအားဖြင့် `-32601` သို့မဟုတ် `-32602`) လုံးဝမဖြေဆိုခြင်းလည်း ရှိသည်”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio ရလဒ်များ

| စမ်းသပ်မှုရလဒ် | Specification ၏ ဆုံးဖြတ်ချက် | ဤ lab ၏ `negotiate()` | SDK 2.3.0 `mode="auto"` | စမ်းသပ်မှု |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ခေတ်သစ်ဖြစ်သည်။ Version တစ်ခုကို ရွေးပါ `supportedVersions`. | ခေတ်သစ် | ခေတ်သစ် | `test_discover_success_runs_modern` |
| (b) `-32022` အပြန်အလှန် ပံ့ပိုးထားသော version ဖြင့် | ခေတ်သစ်ဖြစ်သည်။ စာရင်းထဲရှိ version ကို သုံးပါ၊ fallback မလုပ်ပါနှင့်။ | ထို version ဖြင့် တစ်ကြိမ် ပြန်ကြိုးစားသည် | တစ်ကြိမ် ပြန်ကြိုးစားသည် | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`၊ အပြန်အလှန်ကိုက်ညီသော version မရှိပါ | ခေတ်သစ်ဖြစ်သည်။ Fallback မလုပ်ပါနှင့်။ | `NoMutualVersionError` | သည် `supported` ခေတ်သစ် version များကိုသာ စာရင်းပြုထားလျှင် အမှားပေးသည်၊ မဟုတ်လျှင် fallback လုပ်သည် | `test_no_mutual_version_never_falls_back` |
| `-32020` သို့မဟုတ် `-32021` | အသိအမှတ်ပြုထားသော ခေတ်သစ်အမှားများက ခေတ်သစ် server ဖြစ်ကြောင်း ဖော်ပြသည် | `ModernPeerError` | Fallback လုပ်သည် | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`၊ အခြားအမှားတစ်ခု သို့မဟုတ် `DiscoverResult` | Legacy ဖြစ်သည်။ Fallback လုပ်ပါ။ | ခွင့်ပြုထားမှသာ fallback လုပ်သည် | Fallback လုပ်သည် | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) အချိန်ကုန်ဆုံးသည်အထိ reply မရခြင်း | Legacy ဖြစ်သည်။ Fallback လုပ်ပါ။ | ခွင့်ပြုထားမှသာ fallback လုပ်သည်၊ timeout ကို သတ်မှတ်ပေးနိုင်သည် | 10 စက္ကန့်အကြာတွင် fallback လုပ်သည် | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ခွင့်ပြုချက်အမှား (`-32010`၊ ဤ lab တွင် အသုံးပြုထားသော implementation-defined code) | စကားလုံးအတိုင်းဆိုလျှင် “အခြားအမှားတစ်ခုခု” ဖြစ်သောကြောင့် legacy | `PermissionDeniedError`; fallback ကို ဘယ်တော့မှ မလုပ်ပါ | Fallback လုပ်သည် | `test_permission_error_on_the_probe_never_falls_back` |

SDK ကော်လံသည် `negotiate_auto` ရှိ
`mcp/client/_probe.py` (L52-114)မှ ဖြစ်သည်။ SDK သည် အပြန်အလှန်ကိုက်ညီသော `-32022` (L72-77)
တွင် တစ်ကြိမ် ပြန်ကြိုးစားပြီး `initialize` အခြား JSON-RPC အမှားတိုင်းအတွက် (L80-81)ကို ပို့သည်။ ၎င်း၏ စမ်းသပ်မှု
timeout သည် `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ခွင့်ပြုချက်အတန်းသည် specification ၏ စာသားအတိုင်းလိုက်နာခြင်းမှ ဤ lab က တမင်တကာ ခွဲထွက်ထားသည့် တစ်ခုတည်းသော အချက်ဖြစ်သည်။
Specification ၏
[versioning စာမျက်နှာ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
တွင် အသိအမှတ်ပြုထားသော ခေတ်သစ်အမှား မဟုတ်သည့်အရာအားလုံးသည် “legacy
server ဖြစ်ကြောင်း ဖော်ပြသည်” ဟု ဆိုထားသည်။ ဤ lab က ခွင့်ပြုချက်အမှားကို ဘယ်ဘက်ကိုမှ သက်သေမပြနိုင်သောအရာဟု သတ်မှတ်ပြီး
ရပ်လိုက်သည်။ မည်သည့် client မဆို ထိုသို့လုပ်နိုင်သည်။ ခေတ်သစ်သီးသန့် client သည် မည်သို့ပင်ဖြစ်စေ ဤနေရာတွင် အမှားပေးမည်
ဖြစ်ပြီး၊ ခွင့်ပြုချက်မရှိဘဲ ပို့လိုက်သော `initialize` သည်
ခွင့်ပြုချက်ပြဿနာကို ဖြေရှင်းမပေးပါ။

### Streamable HTTP ရလဒ်များ

HTTP ပေါ်တွင် ခေတ်နှစ်မျိုးလုံးသုံးနိုင်သော client သည် **MAY** ခေတ်သစ် request ကို ဦးစွာ စမ်းသပ်နိုင်သည်။
`400 Bad Request`တွင် **SHOULD** body ကို စစ်ဆေးသင့်သည်။ အသိအမှတ်ပြုထားသော ခေတ်သစ်အမှားဖြစ်လျှင်
request ကို ပြန်ကြိုးစားရန် သို့မဟုတ် ပြင်ဆင်ရန် ဆိုလိုပြီး၊ body ဗလာဖြစ်ခြင်း သို့မဟုတ် အသိအမှတ်မပြုထားခြင်းဖြစ်လျှင်
fallback လုပ်ပါ
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| တုံ့ပြန်မှု | ဤ lab | စမ်းသပ်မှု |
| --- | --- | --- |
| body ဗလာဖြင့် 400 | Legacy ဖြစ်နိုင်သည်။ ခွင့်ပြုထားမှသာ fallback လုပ်သည်။ | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 သို့မဟုတ် 403 | `PermissionDeniedError`၊ legacy ကို ခွင့်ပြုထားသည့်အခါတွင်ပင် | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx၊ 405၊ 3xx သို့မဟုတ် timeout | `PeerUnavailableError`. ဝန်ဆောင်မှု тасалдах нь ခေတ်ကာလကို သက်သေမပြပါ။ | မူဝါဒကုဒ်ဖြင့် ဖုံးလွှမ်းထားသည်၊ ပုံသေသတ်မှတ်ထားသော peer မရှိပါ |

HTTP စည်းမျဉ်းသည် `400` body များနှင့် သက်ဆိုင်သည်။ `401` သို့မဟုတ် `403` သည်
[ခွင့်ပြုချက်](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ဆိုင်ရာဖြစ်ပြီး versioning မဟုတ်ပါ၊ ထို့ကြောင့် lab သည် ၎င်းကို ခေတ်ကာလပြောင်းလဲမှုဟု ဘယ်တော့မှ မဖတ်ပါ။ TypeScript SDK ၏
စမ်းသပ်မှုမူဝါဒကလည်း အလားတူ ဆုံးဖြတ်သည်။ SDK 2.3.0 ၏ `mode="auto"` ကတော့ ထိုသို့မလုပ်ပါ။ HTTP ပေါ်တွင်
သီးသန့် 401 တစ်ခုသည် JSON-RPC အမှားဖြစ်သွားပြီး client က downgrade လုပ်သည်။
`test_sdk_auto_mode_downgrades_on_a_bare_401` သည် ထိုအပြုအမူကို မှတ်တမ်းတင်ထားသဖြင့်
lab က ဘာကြောင့် ၎င်းကို wrapper ဖြင့် ဖုံးအုပ်ထားသည်ကို မြင်နိုင်သည်။

> [!IMPORTANT]
> Token မရှိခြင်းကြောင့် downgrade ဖြစ်လျှင် တကယ့်ပြဿနာကို ဖုံးကွယ်သွားစေသည်။ Client သည်
> 2025-11-25 ဖြင့် ချိတ်ဆက်ပြီး နောက်မှ အမှားဖြစ်နိုင်သည်၊ သို့မဟုတ် feature နည်းနည်းဖြင့် အလုပ်လုပ်နိုင်သည်။ ထို့နောက်
> မည်သူမျှ အထောက်အထားများကို မစစ်ဆေးတော့ပါ။ ခေတ်ကာလကို မစဉ်းစားမီ ခွင့်ပြုချက်အမှားများကို
> တင်ပြပါ။

## တိတ်တဆိတ် downgrade ဖြစ်ခြင်းကို အမှားဖြစ်စေပါ

Specification ၏ compatibility matrix အရ ခေတ်သစ်သီးသန့် client သည် legacy
server နှင့်ဆို အလုပ်မလုပ်ဘဲ၊ client က **SHOULD** ဦးစွာ စမ်းသပ်သင့်သဖြင့် အမှားသည်
တိကျစွာ ဖြစ်ပေါ်ပြီး “အသုံးပြုသူအတွက် လုပ်ဆောင်နိုင်သော အမှားအချက်အလက်ကို ဖော်ပြပေးသည်”
([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ဤ lab က ၎င်းကို နှစ်နေရာတွင် အတည်ပြုသည်။

1. **ချိတ်ဆက်သည့်အချိန်တွင်.** `negotiate(allow_legacy=False)` သည် အမှားပေးသည်
   `DowngradeRefusedError` စမ်းသပ်မှုက legacy ဟုဆိုလျှင်။
2. **Trace မှတစ်ဆင့်.** `require_modern(records)` သည် အမှားပေးသည် `SilentDowngradeError`
   wire ပေါ်တွင် အောင်မြင်သော `server/discover` တစ်ခုနှင့် နောက်ပိုင်း
   request တိုင်းတွင် `2026-07-28` ပါဝင်ကြောင်း `_meta`တွင် မပြသပါက။ ၎င်းကို CI guard အဖြစ် သုံးပါ။

`test_client_requiring_modern_fails_loudly_on_old_peer` နှစ်ခုလုံးကို လွှမ်းခြုံထားသည်။
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` က
ဒုတိယ guard ဘာကြောင့် အရေးကြီးသည်ကို ပြသည်။ `Client(mode="2026-07-28")` စမ်းသပ်မှုမပို့ဘဲ
peer အဟောင်းက `tools/call` ကို လုပ်ဆောင်ပြီးနောက်မှ SDK က reply ကို ပယ်ချသည်။ Trace
ခေါ်ဆိုမှုကို လုပ်ဆောင်ခဲ့ကြောင်း ပြသပြီး `require_modern` ၎င်းကို အမှတ်အသားပြုသည်။

## မပံ့ပိုးခြင်းသည် မအောင်မြင်ခြင်း မဟုတ်ပါ

peer တစ်ခုက capability ကို မကြေညာသောအခါ၊ သို့မဟုတ် tool တစ်ခုကို စာရင်းမပြုသောအခါ၊ lab က
အစီရင်ခံချက်များ `unsupported` နှင့် မည်သည့်အရာမျှ မပို့ပါ။ `failed` ရလဒ်ဆိုသည်မှာ တောင်းဆိုချက်
ပို့လိုက်ပြီးနောက် တစ်ခုခုမှားယွင်းသွားခြင်းကို ဆိုလိုသည်၊ ဥပမာ JSON-RPC အမှား၊ `isError`သို့မဟုတ်
tool ၏ `outputSchema`ကို ချိုးဖောက်သော ရလဒ်ဖြစ်သည်။ နှစ်မျိုးလုံးကို ပြုပြင်ပုံ မတူပါ။ မပံ့ပိုးထားခြင်း
ဆိုသည်မှာ အခြားနည်းလမ်းတစ်ခုကို ရွေးရမည်ဟု ဆိုလိုသည်။ မအောင်မြင်ခြင်းဆိုသည်မှာ အကြောင်းရင်းကို စုံစမ်းရမည်ဟု ဆိုလိုသည်။

သော [tools သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
တွင် ဆာဗာများသည် **မဖြစ်မနေ** output
schema နှင့် ကိုက်ညီသော ဖွဲ့စည်းပုံပါ ရလဒ်များကို ပြန်ပေးရမည်ဟု ဖော်ပြထားပြီး၊ client များသည် **သင့်လျော်သည်** ၎င်းတို့ကို စစ်ဆေးသင့်သည်။ SDK 2.3.0 သည်
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) တွင် စစ်ဆေးပြီး "Invalid structured content returned by tool" ကို ထုတ်ပေးသည် (L1154)။
ဓာတ်ခွဲခန်းအစီရင်ခံစာတွင် ၎င်းကို `failed`အဖြစ် ဖော်ပြထားပြီး ခေတ်နှစ်ခေတ်လုံးတွင် အတူတူဖြစ်သည်။

| အခြေအနေ | ရလဒ် | စမ်းသပ်မှု |
| --- | --- | --- |
| `structuredContent` ကိုက်ညီသည် `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` မကိုက်ညီပါ `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources စွမ်းရည်မရှိသော Legacy peer | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ဘာသာစကားအလိုက် ကွာခြားချက်များ

SDK တစ်ခုစီတွင် 2025-11-25 ကို မူလတန်ဖိုးအဖြစ် တစ်နေရာရာ၌ ဆက်လက်ထားရှိသည်။ ထို့ကြောင့် အဆင့်မြှင့်တင်ရုံဖြင့်
သင်သည် revision အဟောင်းတွင်ပင် ရှိနေနိုင်သည်။ ဤဇယားတွင် ပြောင်းလဲရမည့်အရာများကို ဖော်ပြထားသည်။ ကတ်တစ်ခုစီတွင်
အသေးစိတ်အချက်အလက်များနှင့် မူရင်းကုဒ်လိုင်းများ ပါရှိသည်။

| ဘာသာစကား | မတိုင်မီ (2025-11-25 ပုံစံ) | ပြီးနောက် (2026-07-28) | အဆင့်နိမ့်ပြောင်းလဲမှုကြောင့် ဖြစ်နိုင်သည့် ပြဿနာ | မူရင်း | ကတ် |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` နှင့် `mode="auto"` သို့မဟုတ် `mode="2026-07-28"` | HTTP မှတစ်ဆင့်ဆိုလျှင်၊ `mode="auto"` 401 သက်သက်ဖြင့် အဆင့်နိမ့်သို့ ပြောင်းသည်။ pin သတ်မှတ်ထားလျှင် probe မပို့ပါ | [v2 သို့ ပြောင်းရွှေ့ခြင်း](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client၊ server နှင့် core 2.4.0 အပြင် `@modelcontextprotocol/node` 2.1.2; `serveStdio()` သို့မဟုတ် `createMcpHandler()` နှင့် `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | မူလတန်ဖိုးသည် `connect()` 2025 handshake ဖြစ်နေဆဲဖြစ်သည် | [2026-07-28 ကို ပံ့ပိုးမှု](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` အစောပိုင်း revision တစ်ခုတွင် ကျန်ရှိနေသည် | `ProtocolVersion = "2026-07-28"` server နှင့် client ရွေးချယ်စရာများတွင်; `WithHttpTransport(o => o.Stateless = true)` | pin မသတ်မှတ်ထားသော client သည် ၅ စက္ကန့်ကြာပြီးနောက် အဆင့်နိမ့်သို့ ပြန်သွားသည် `DiscoverProbeTimeout`၊ အေးစက်စတင်ချိန်တွင် ၎င်းကို လွတ်သွားနိုင်သည် | [v2.0.0 ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` နှင့် `.client`legacy stateless server အပါအဝင် | `io.modelcontextprotocol.modern.server.McpServer` နှင့် `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Legacy stateless သည် 2026-07-28 မဟုတ်ပါ။ သတ်မှတ်ချက်မပါလျှင် Spring AI သည် legacy အဖြစ်သာ ရှိနေသည် | [v2.2.0 ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` နှင့် `ClientLifecycleMode::Discover` သို့မဟုတ် `Auto`; `with_legacy_session_mode(false)` | `serve()` ဆက်လက်လည်ပတ်သည် `initialize` | [rmcp-v3.0.0 ထုတ်ဝေမှု](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go နှင့် Ruby တို့သည် ဤသင်တန်းတွင် မပါဝင်ပါ။
[Go နှင့် Ruby ကိုးကားမှတ်စုများ](cards/reference-go-ruby.md) တွင် Go 1.9.0 ၏
`StreamableHTTPOptions.Stateless` နှင့် Ruby 1.13.0 ၏ subscription bus ကို ဖော်ပြထားသည်။

> [!NOTE]
> revision တစ်ခုစီအလိုက် ကွာခြားချက်များကို SDK ၏ tagged release မှတ်တမ်းများနှင့် မူရင်းကုဒ်မှ ရယူထားသည်။
> အောက်ပါ တူညီသော transcript ကို 2026-12-04 တွင် ဘာသာစကားအားလုံး၌ လုပ်ဆောင်ခဲ့သည်။ ကတ်တစ်ခုစီတွင်
> ရေးသားသူက အခြားမည်သည့် snippet များကို စမ်းသပ်ခဲ့ကြောင်း ဖော်ပြထားသည်။

### ဘာသာစကားအားလုံးကို transcript တစ်ခုတည်းဖြင့် စစ်ဆေးပါ

ဘာသာစကားတိုင်း၏ stateless core server သည် အဆင့်ကိုးဆင့်ပါသော တူညီသည့်
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ကို
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)ပြန်လည်လုပ်ဆောင်သည်။ တစ်ခုချင်းစီကို
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ဘာသာစကား | ဖိုင်တွဲ | တည်ဆောက်မှု | Transcript စမ်းသပ်မှု | ဤနေရာတွင် လုပ်ဆောင်ရန် |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ရှိသည်: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ထို့နောက် `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ရှိသည်၊ stdio အတွက် ပြင်ဆင်အသုံးပြုထားသည် (အောက်တွင်ကြည့်ပါ) |
| C# | `dotnet` | `dotnet restore` ထို့နောက် `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ရှိသည်: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ရှိသည်: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ရှိသည်: `Ran 1 test`, `OK` |

အမိန့်များတွင် Windows လမ်းကြောင်းများကို သုံးထားသည်။ macOS သို့မဟုတ် Linux တွင် ရှေ့စောင်းမျဉ်းကို သုံးပါ။
နမူနာ CI သည် ဘာသာစကားငါးမျိုးလုံးအတွက် တူညီသည့် transcript ကို လုပ်ဆောင်သည်။

Transcript တွင် SDK တစ်ခု၏ ကွာခြားချက်ကို တွေ့ရှိခဲ့သည်။ TypeScript SDK 2.4.0 ၏ `serveStdio`
သည် ပထမဆုံး modern တောင်းဆိုချက်ပြီးနောက် protocol ဗားရှင်းကို စစ်ဆေးခြင်း ရပ်လိုက်သဖြင့်
မပံ့ပိုးသော ဗားရှင်းတစ်ခုသည် `-32022`ကို ပြန်မပေးဘဲ server ထံ ရောက်ရှိသွားသည်။
TypeScript ဖြေရှင်းနည်းတွင် တောင်းဆိုချက်တစ်ခုချင်းစီအလိုက် အမည်တပ်ထားသော စစ်ဆေးမှုကို ထည့်သွင်းထားသည်။
[TypeScript ကတ်](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
တွင် ရှင်းပြထားသည်။

အဆိုပါ [စွမ်းရည်ဇယား](capability-matrix.md) တွင် လုပ်ဆောင်ချက်တစ်ခုစီနှင့်
ဘာသာစကားအလိုက် သက်သေပြသည့် စမ်းသပ်မှု၊ မပံ့ပိုးနိုင်ဟု မျှော်လင့်ထားသော အခြေအနေများ၊
နှင့် ဆဲလ်တစ်ခုကို UNVERIFIED အဖြစ် သတ်မှတ်ရသည့် အကြောင်းရင်းတို့ကို ဖော်ပြထားသည်။

ရွေးချယ်နိုင်သော [ရက်စွဲပါ အဝေးမှလေ့လာတွေ့ရှိချက်](remote-observations/README.md) သည်
ဤကွာခြားချက်သည် အဘယ်ကြောင့် အရေးကြီးကြောင်း ပြသသည်။ ဒီဇင်ဘာ ၅ ရက်တွင် Microsoft Learn က modern
ရှာဖွေတွေ့ရှိမှုကို ငြင်းပယ်ခဲ့သော်လည်း သီးခြားရွေးချယ်ထားသည့် legacy ချိတ်ဆက်မှုတစ်ခုက 2025-06-18 ကို ညှိနှိုင်းအသုံးပြုခဲ့သည်။
ဤဖမ်းယူမှတ်တမ်းများသည် သင်တန်း၏ ဇူလိုင်လရည်မှန်းချက်ကို မပြောင်းလဲစေပါ။ ပုံမှန်ဓာတ်ခွဲခန်းကို အင်တာနက်မချိတ်ဘဲ ဆက်လုပ်နိုင်သည်။

## အဆင့်သတ်မှတ်ချက်များနှင့် ကိရိယာများသည် မတူညီသောမေးခွန်းများကို ဖြေဆိုသည်

- **SDK အဆင့်များ.** ရှိ [SDK စာရင်း](https://modelcontextprotocol.io/docs/sdk),
  တွင် Rust နှင့် Ruby သည် Tier 1 ဖြစ်ပြီး Java သည် Tier 2 ဖြစ်သည်။ အဆင့်သတ်မှတ်ချက်သည်
  extension များကို ပံ့ပိုးမည်ဟု အာမမခံပါ။ [SDK အဆင့်များ စာမျက်နှာ](https://modelcontextprotocol.io/community/sdk-tiers)
  တွင် Tasks ကဲ့သို့သော extension များသည် "မည်သည့်အဆင့်အတွက်မျှ မဖြစ်မနေလိုအပ်သည်မဟုတ်" ဟု ဖော်ပြထားသည်။
- **စစ်ဆေးမှုသုံးခု၊ မေးခွန်းသုံးခု.** package ကို restore လုပ်ခြင်းက "ပင်ထားသော
  ဗားရှင်းများကို ဖြေရှင်းနိုင်ပါသလား" ကို ဖြေသည်။ [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  အောင်မြင်မှုက "ဤ server သည် ဤ client တစ်ခုကို တုံ့ပြန်ခဲ့ပါသလား" ကို ဖြေသည်။ အောင်မြင်သော
  [အထက်ပိုင်း conformance](https://github.com/modelcontextprotocol/conformance)
  အခြေအနေက "server သည် ထိုအခြေအနေ မျှော်လင့်ထားသည့်အတိုင်း အလုပ်လုပ်ပါသလား" ကို ဖြေသည်။
  Conformance v0.1.16 ကို 2026-07-28 revision မတိုင်မီ 2026-03-27 တွင် ထုတ်ဝေခဲ့သည်။
  ထို့ကြောင့် သင်ရည်ရွယ်ထားသော revision ကို အခြေအနေတစ်ခုက လွှမ်းခြုံထားကြောင်း စစ်ဆေးပါ။ ဤစစ်ဆေးမှုသုံးမျိုးထဲမှ မည်သည့်တစ်ခုမျှ
  သတ်မှတ်ထားသော ချိတ်ဆက်မှုတစ်ခုတွင် မည်သည့် revision ကို အသုံးပြုခဲ့သည်ကို မပြောပြနိုင်ပါ။ trace က
  ပြောပြနိုင်သည်။

## ဓာတ်ခွဲခန်းကို လုပ်ဆောင်ပါ

မှ [`solution/python`](solution/python/README.md)ပင်ထားသော SDK ကို ထည့်သွင်းပြီး
modern peer တစ်ခု၊ ထို့နောက် legacy peer တစ်ခုဖြင့် စမ်းကြည့်ပါ:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

မျှော်မှန်းထားသော output:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

ဒုတိယအမိန့်သည် ရည်ရွယ်ချက်ရှိရှိ exit code 1 ဖြင့် ထွက်သည်။
[Python ဖြေရှင်းနည်း](solution/python/README.md) တွင် အခြား peer များကို ဖော်ပြထားသည်။ ၎င်းတို့မှာ အသံတိတ်နေသည့်တစ်ခု၊
မမှန်ကန်သောဒေတာပေးသည့်တစ်ခုနှင့် ခွင့်ပြုချက်အမှားဖြင့် ငြင်းပယ်သည့်တစ်ခုတို့ ဖြစ်သည်။

## အတည်ပြုစစ်ဆေးပါ

မှ `solution/python`ကို လုပ်ဆောင်ပါ:

```powershell
python -W error -m unittest -v test_migration
```

မျှော်လင့်ထားသည်မှာ `Ran 25 tests` နှင့် `OK`ဖြစ်သည်။ စမ်းသပ်မှုအစုံသည် ကွန်ရက်မလိုအပ်ဘဲ စမ်းသပ်မှုများ
သည် အသံတိတ်နေသော peer ကို စောင့်ရသည့်အခါ အိပ်စောင့်မည့်အစား 0.5 စက္ကန့် timeout ဖြင့် အောင်မြင်သည်။ ၎င်း
သည် အောက်ပါအချက်များကိုလည်း စစ်ဆေးသည်:

- commit လုပ်ထားသော before၊ after နှင့် fallback trace များသည် 2025-11-25၊
  2026-07-28 နှင့် ရည်ရွယ်ချက်ရှိရှိ အဆင့်နိမ့်သို့ ပြောင်းခြင်းတို့ကို သက်သေပြပြီး အသစ်ဖမ်းယူထားသော trace သည် ၎င်းတို့နှင့် ကိုက်ညီသည်
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 သည် `x-mcp-header` annotation ကို `float` ပါရာမီတာတစ်ခုတွင်
  tool ကို စာရင်းသွင်းသည့်အခါ (`test_x_mcp_header_is_validated_at_registration`).
  ပယ်ချသည်။ [tools သတ်မှတ်ချက်](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  အရ annotation ကို integer၊ string နှင့် boolean ပါရာမီတာများတွင်သာ ခွင့်ပြုထားသည်။

အဆိုပါ [Python ဖြေရှင်းနည်း၏ README](solution/python/README.md#verify) တွင် စမ်းသပ်မှု ၂၅ ခုလုံးကို
၎င်းတို့ သက်သေပြသည့်အရာများနှင့် တွဲပြထားသည်။

## မူရင်းရင်းမြစ်များ

- Specification 2026-07-28:
  [stdio နောက်ပြန်လိုက်ဖက်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP နောက်ပြန်လိုက်ဖက်မှု](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ဗားရှင်းသတ်မှတ်ခြင်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [လုပ်ဆောင်မှုဘဝစက်ဝန်း](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  နှင့် [ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`နှင့်
  `src/mcp/server/mcpserver/tools/base.py`။
  [v2.3.0 ထုတ်ဝေမှုမှတ်စုများ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  စာရင်းသွင်းချိန်တွင် ပြုလုပ်သော `x-mcp-header` စစ်ဆေးမှုကို ဖော်ပြထားသည် (#3620).
- TypeScript၊ C#၊ Java၊ Rust၊ Go နှင့် Ruby ၏ မူရင်းကုဒ်များကို ကတ်တစ်ခုစီတွင် ဖော်ပြထားသည်
  [ကတ်](#language-deltas).
- အတွင်းရှိ အေးခဲထားသော peer များ `solution/python` သည် ၎င်းတို့၏ wire bytes အတွက် standard library ကိုသာ အသုံးပြုသောကြောင့်
  SDK ကို အဆင့်မြှင့်တင်သော်လည်း ၎င်းတို့ပို့သည့်အရာသည် မပြောင်းလဲနိုင်ပါ။

သို့ ပြန်သွားရန် [သင်ခန်းစာယူရန် လမ်းကြောင်း](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->