# C# இடம்பெயர்வு வழிகாட்டி

> இந்தப் பாடம் குறிவைப்பது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த வழிகாட்டியைப் பயன்படுத்தி ஒரு C# MCP இணைப்பை 2025-11-25 திருத்தத்திலிருந்து
2026-07-28-க்கு அதிகாரப்பூர்வ C# SDK 2.4.1 மூலம். இது 2.4.0 முதல் 2.4.1 வரையிலான
பேட்ச், stateless HTTP, முதலில் discovery செய்யும் clients, deprecated APIs, மேலும்
Tasks extension எங்கே உள்ளது என்பவற்றை உள்ளடக்குகிறது.

## நூலகத்தைத் தேர்ந்தெடுக்கவும்

- **அதிகாரப்பூர்வ SDK.** C-ஐப் பயன்படுத்தவும்# SDK 2.4.1-ஐ .NET SDK 10.0.404-இல் (runtime 10.0.15-ஐ),
  இலக்காகக் கொண்டு `net10.0`. C# இதில் Tier 1 ஆக உள்ளது
  [SDK பட்டியல்](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection, மற்றும் stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP சேவையகங்கள்
    (`WithHttpTransport` மற்றும் `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 இரண்டு தொகுப்புகள் வழியாகவும் கிடைக்கிறது.
- **ஒரே தொகுப்பு, இரண்டு திருத்தங்கள்.** Java போலல்லாமல், தனியான "modern"
  தொகுப்பு கிடையாது. சேவையகத்தில் `ProtocolVersion` என்பதையும்
  client விருப்பங்களையும் கொண்டு திருத்தத்தைத் தேர்வுசெய்கிறீர்கள்.

## 2.4.0 இலிருந்து 2.4.1-க்கு

[பதிப்பு 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 அன்று வெளியானது. இது serialization பேட்ச்; protocol மாற்றம் அல்ல. இந்த
[ஒப்பீட்டுக் காட்சி](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
client-இன் discovery அல்லது negotiation குறியீட்டைத் தொடவில்லை. மூன்று மாற்றங்கள்:

- **குறிப்புகளுடன் கூடிய உள்ளடக்கம்
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0-இல், `annotations` மற்றும் resource இணைப்புகளைக் கொண்ட உள்ளடக்கம் `icons`
  serialization செய்யத் தவறியது. client-க்கு `-32603` "பிழை ஏற்பட்டது." என்ற செய்தி கிடைத்தது. 2.4.1
  இதைச் சரிசெய்கிறது.
- **Null பண்புகள்
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  இயல்புநிலை serializer விருப்பங்கள் இப்போது எழுதுகின்றன `null` பயனர் வரையறுத்த பண்புகளை,
  இல் `structuredContent` மற்றும் clients அனுப்பும் tool arguments-இலும்கூட. Protocol
  வகைகள் இன்னும் null உறுப்புகளைத் தவிர்க்கின்றன. Tasks சேவையகம் இப்போது எப்போதும் எழுதும் `ttlMs`
  (`null` என்பது வரம்பற்றது என்பதைக் குறிக்கிறது), மேலும் 2.4.0 Tasks client-ஆல் இதைப் படிக்க முடியாது
  `"ttlMs": null`. Tasks clients-ஐ முதலில் மேம்படுத்தவும் அல்லது store-க்கு வரையறுக்கப்பட்ட
  `DefaultTimeToLive`.
- **Sampling ஊடகத் தரவு
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling image மற்றும் audio தரவு இனி base64-ஆக இருமுறை குறியாக்கம் செய்யப்படாது.

இந்த மாற்றங்கள் எதுவும் பாடத்தில் காட்டப்படும் அழைப்புகளைப் பாதிக்காது. ஒவ்வொரு C# மாதிரியும்
இதைக் கொண்டு உருவாக்கப்பட்டது `0 Warning(s)` மற்றும் `0 Error(s)` இரண்டு பதிப்புகளிலும் அதன் சோதனைத் தொகுப்பில் தேர்ச்சி பெற்றது.
இல் உள்ள ஒப்பந்தச் சரிபார்ப்புகள்
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) இரண்டு
திருத்தங்களையும் உறுதிப்படுத்துகின்றன. 2.4.0-இல் அவை சரியான காரணத்தால் தோல்வியடைகின்றன:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## சேவையகம்: stateless HTTP இயல்புநிலையாக உள்ளது

`HttpServerTransportOptions.SessionMode` இயல்புநிலையாக
`HttpServerSessionMode.Stateless` 2026-07-28 நிலவரப்படி (SEP-2567). `Stateless` என்பது
இதன் வசதியான பண்பு `SessionMode`: `Stateless = true` தேர்ந்தெடுக்கிறது
`HttpServerSessionMode.Stateless`. நோக்கம் தெளிவாகத் தெரிய, பாடத்தின் மாதிரிகள் இதை வெளிப்படையாக அமைக்கின்றன:
நோக்கம் தெளிவாகத் தெரிகிறது:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 கோரிக்கைகள் | `initialize` clients |
| --- | --- | --- |
| `Stateless` (இயல்புநிலை) | ஒவ்வொரு கோரிக்கைக்கும் சேவை வழங்கப்படும். அமர்வு இல்லை `Mcp-Session-Id`; GET, DELETE, மற்றும் `/sse` முடக்கப்பட்டுள்ளன. | அமர்வு இல்லை; ஒவ்வொரு கோரிக்கையும் தனித்தனியாகச் செயல்படும். |
| `Stateful` | இதைக் கொண்டு மறுக்கப்படும் `-32022`, எனவே இரட்டை வழி client தாழ்வுப் பதிப்புக்கு மாறும். | அமர்வைப் பெறுகிறது. |
| `StatefulForInitializeClients` | அதே endpoint-இல் ஒவ்வொரு கோரிக்கைக்கும் சேவை வழங்கப்படும். | அமர்வைப் பெறுகிறது. clients-ஐ படிப்படியாக இடம்பெயர்க்க இதைப் பயன்படுத்தவும். |

Stateless பயன்முறையில் சேவையகத்திலிருந்து client-க்கு கோரிக்கைகளை அனுப்ப முடியாது. பல சுற்றுப் பயணக்
கோரிக்கைகளை (`input_required`) அதற்குப் பதிலாகப் பயன்படுத்தவும்; பார்க்கவும்
[பாடம் 18](../../18-multi-round-trip/README.md). அமர்வுகள் இருக்கும்போது மட்டுமே பொருத்தமான
விருப்பங்கள், எடுத்துக்காட்டாக `IdleTimeout`, `MaxIdleSessionCount`, மற்றும்
`EventStreamStore`, ஆகியவை இனி பொருந்தாது; `MCP9006`.

`McpServerOptions.ProtocolVersion` சேவையகம் எதை ஏற்கிறது என்பதைத் தீர்மானிக்கிறது:

- `null`: அனைத்து ஐந்து திருத்தங்களும். `initialize` clients தாங்கள் கோரும் பதிப்பைப் பெறுகின்றன
  அல்லது `2025-11-25`. Discovery clients பெறுவது `2026-07-28`.
- `"2026-07-28"`: சேவையகம் நிராகரிக்கிறது `initialize`.
- முந்தைய பதிப்பு: per-request metadata-வில் 2026-07-28-ஐ சேவையகம் நிராகரிக்கிறது.

## Client: முதலில் discovery, பின்னர் மாற்று வழி

`McpClientOptions.ProtocolVersion` negotiation-ஐக் கட்டுப்படுத்துகிறது:

- **`null` (இயல்புநிலை).** client 2026-07-28-ஐ விரும்பி, இதைப் பயன்படுத்தி சோதனை செய்கிறது
  `server/discover`. சோதனைப் படி பிழை ஏற்பட்டாலோ காலாவதியானாலோ, அது இதற்குத் திரும்புகிறது
  `initialize` handshake-ஐ மேற்கொண்டு, சேவையகம் வழங்கும் பதிப்புக்கு மாறுகிறது.
- **`"2026-07-28"`.** இது கோரப்பட்ட பதிப்பும் குறைந்தபட்சப் பதிப்புமாகும்.
  client ஒருபோதும் முந்தைய பதிப்புக்குத் திரும்பாது; அதற்குப் பதிலாக `McpException` பிழையை எழுப்புகிறது. ஒவ்வொரு
  கோரிக்கையிலும் `io.modelcontextprotocol/protocolVersion` இருக்கும் `_meta`.
- **முந்தைய பதிப்பு, எடுத்துக்காட்டாக `"2025-11-25"`.** client சோதனையைத் தவிர்த்து
  பயன்படுத்துகிறது `initialize`.

சோதனைக்காகக் காத்திருக்கும் நேரம் `DiscoverProbeTimeout`, இயல்பாக 5 விநாடிகள். தொடக்கத்தில் மெதுவாக இயங்கும்
stdio child, எடுத்துக்காட்டாக `dotnet` பரபரப்பான build agent-இல் DLL-ஐ ஏற்றுவது, இந்த நேரத்திற்குள் முடியாமல் போகலாம்
அது. அப்போது pinned client, "The server does not support the requested
protocol version '2026-07-28'" என்று பிழை எழுப்பும்; pinned செய்யப்படாத client அமைதியாக மாறிவிடும்
`initialize`. தொடக்கத்தில் மெதுவாக இயங்கும் peers-க்கு timeout-ஐ அதிகரிக்கவும்:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1-ஐச் சரிபார்க்கும்போது இது நிகழ்ந்தது. ஒரே நேரத்தில் பல சோதனைத் தொகுப்புகள் இயங்கியதால்,
பாடங்கள் 17 மற்றும் 18-இல் உள்ள stdio SDK client சோதனைகள் இந்தப் பிழையுடன் தோல்வியடைந்தன. தனியாக இயக்கியபோது,
இரண்டு தொகுப்புகளும் இருமுறை தேர்ச்சி பெற்றன.

## Deprecated API-கள் தொகுப்பு நேரத்தில் எச்சரிக்கை தரும்

Roots, sampling, மற்றும் logging ஆகியவை diagnostic `MCP9005`ஒன்றைப் பகிர்ந்துகொள்கின்றன. ஒவ்வொரு செய்தியும் இவ்வாறு இருக்கும்
"The *அம்சம்* அம்சம் specification version 2026-07-28 முதல் deprecated ஆக உள்ளது
மேலும் எதிர்காலப் பதிப்பில் நீக்கப்படலாம். மேலும் தகவலுக்கு SEP-2577-ஐப் பார்க்கவும்."
பாதிக்கப்படும் உறுப்புகள்:

- Roots: `McpClientHandlers.RootsHandler` மற்றும் `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, இரண்டும் `McpServer.SampleAsync`
  overloads, `McpServer.AsSamplingChatClient`, மற்றும்
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ஒவ்வொரு எச்சரிக்கையையும் இடம்பெயர்வு பணியாகக் கருதவும். எச்சரிக்கையை ஒடுக்குவதற்குப் பதிலாக, சேவையகத்திலிருந்து client-க்கு அனுப்பப்படும் கோரிக்கைகளை
பல சுற்றுப் பயணக் கோரிக்கைகளுக்கு மாற்றவும். பழைய peers-க்காக
அழைப்பைத் தொடர்ந்து வைத்திருக்க வேண்டுமெனில், அந்த அழைப்பைச் சுற்றி மட்டும் `MCP9005` என்பதைப் பயன்படுத்தவும். கவனிக்க வேண்டிய பிற
deprecated API-கள்: `MCP9004` (legacy SSE), `MCP9006` (அமர்வு மட்டும் சார்ந்த
HTTP விருப்பங்கள்), மற்றும் `MCP9007` (`AuthorizationRedirectDelegate`; பயன்படுத்தவும்
`AuthorizationCallbackHandler`). பார்க்கவும்
[diagnostics பட்டியல்](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
இந்த repository-யிலுள்ள C# மாதிரிகள் எச்சரிக்கைகள் எதுவுமின்றி உருவாக்கப்படுகின்றன; எனவே அவற்றில் எதுவும்
இந்த API-களை அழைப்பதில்லை.

## Tasks தனித் தொகுப்பில் உள்ளது

Tasks extension இவ்வாறு வெளியிடப்படுகிறது
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
இதன் தொகுப்பு சார்ந்திருப்பது துல்லியமாக `ModelContextProtocol [2.4.1]`மட்டுமே; எனவே இரண்டையும்
ஒன்றாக மேம்படுத்தவும். இது experimental எனக் குறிக்கப்படவில்லை.

- சேவையகம்: `WithTasks(store)` அறிவிக்கிறது `io.modelcontextprotocol/tasks` மற்றும்
  சேவை வழங்குகிறது `tasks/get`, `tasks/update`, மேலும் `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, மற்றும்
  `CallToolWithPollingAsync`.

நீங்களே சரிசெய்ய வேண்டிய இரண்டு குறைபாடுகள்:

- `InMemoryMcpTaskStore` ஒரு task-ஐ அதை அழைத்தவருடன் இணைப்பதில்லை.
- கோரிக்கையை `tasks/cancel` store நிராகரித்தாலும், handler அதை ஏற்றுக்கொண்டதாக உறுதிப்படுத்துகிறது
  . cancel-ஐ மறுக்க, store பிழையை எழுப்ப வேண்டும்.

இந்த [C# Tasks மாதிரி](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
விருப்பமாக இயக்குதல், polling, cancel, மற்றும் ஒவ்வொரு task-ஐயும் அதை அழைத்தவருடன் இணைக்கும் store ஆகியவற்றைக் காட்டுகிறது.

## இதை இயக்கவும்

.NET SDK 10.0.404 மற்றும் Python 3.13.17-ஐப் பயன்படுத்தவும். Python சோதனைகள்
standard library-ஐ மட்டுமே பயன்படுத்துகின்றன. ஒவ்வொரு கட்டளைக் குழுவும் repository-யின் root-இலிருந்து தொடங்குகிறது.

Stateless அடிப்படை
([பாடம் 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

பல சுற்றுப் பயணம்
([பாடம் 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 smoke சோதனைகள் மற்றும் SDK ஒப்பந்தச் சரிபார்ப்புகள்: பட்டியலிடப்பட்டுள்ள ஏழு திட்டங்களையும்
உள்ள [.NET சோதனை வழிகாட்டியின்படி](../../tests/dotnet/README.md)உருவாக்கி, பின்னர் இயக்கவும்:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1-இல் இந்த முடிவுகளை எதிர்பார்க்கவும்:

- **உருவாக்குகிறது:** `0 Warning(s)` மற்றும் `0 Error(s)` ஒவ்வொரு திட்டத்திற்கும்.
- **பாடம் 17 protocol சோதனை:** `Ran 5 tests` மற்றும் `OK`.
- **பாடம் 17 transcript சோதனை:** `Ran 1 test` மற்றும் `OK`. இந்தச் சோதனை, பகிரப்பட்ட wire transcript-இன் அனைத்தையும் மீண்டும் இயக்குகிறது:
  ஒன்பது படிகள், தொடங்கி
  `first-request-without-discovery` வரை `missing-envelope`.
- **பாடம் 18 protocol சோதனை:** `Ran 5 tests` மற்றும் `OK`.
- **Smoke சோதனைகள்:** மூன்று `PASS contract` வரிகள் (protocol pin, nullable
  structured output, மற்றும் குறிப்புகளுடன் கூடிய உள்ளடக்கம்), பின்னர்
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ஐந்து `PASS` சரிபார்ப்புகள், பின்னர்
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

இந்தச் சரிபார்ப்புகள் discovery, ஒவ்வொரு கோரிக்கைக்கான envelope மற்றும் பதிப்பு பிழைகள்,
cache குறிப்புகள், அழைப்பவருடன் இணைக்கப்பட்ட handles, பல சுற்றுப் பயணக் கோரிக்கைகள், மற்றும் Tasks
extension ஆகியவற்றை உள்ளடக்குகின்றன. இவை `subscriptions/listen` அல்லது authorization-ஐ உள்ளடக்குவதில்லை.

## பழைய peer சோதனையை இயக்கவும்

இந்த [C# இடம்பெயர்வு சுயசோதனை](../solution/csharp/README.md) உறையவைக்கப்பட்ட
Python peers-ஐ [`solution/python`](../solution/python/README.md) இல் SDK
2.4.1-ஐப் பயன்படுத்தி இயக்குகிறது. இது wire தரவைப் பதிவுசெய்து, எந்தத் திருத்தம் இயங்கியது என்பதை நிரூபிக்கிறது. உங்கள்
கணினியில் Python 3.10 அல்லது அதற்குப் பிந்தைய பதிப்பு தேவை. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ஏழு `PASS` சரிபார்ப்புகள் எதிர்பார்க்கப்படுகின்றன; பின்னர்
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

மேலே விவரிக்கப்பட்ட client நடத்தையை இந்த இயக்கம் உறுதிப்படுத்துகிறது; மேலும் இந்த
வழிகாட்டியில் வேறு இடங்களில் விவரிக்கப்படாத அம்சங்களையும் காட்டுகிறது:

- **சோதனையில் ஏற்படும் ஒவ்வொரு JSON-RPC பிழையும் மாற்று வழிக்குத் திரும்பச் செய்கிறது,** இதையும் உள்ளடக்கி `-32601`,
  `-32602`, `-32000`, மேலும் அனுமதி பிழையும் `-32010`. stdio வழியாக,
  pinned செய்யப்படாத client அனுப்புவது `initialize` ஒரு `-32010`க்குப் பிறகு. ஆய்வகத்தின்
  `ConnectAsync` wrapper அதைத் தடுக்கிறது `initialize` wire-ஐ அடைவதற்கு முன்பே.
- **HTTP 401 மற்றும் 403 மாற்று வழிக்குத் திரும்பாது.** அவை
  `HttpRequestException`ஆக வெளிப்படும்; மேலும் `server/discover` மட்டுமே அனுப்பப்படும். காலியான
  HTTP 400 மாற்று வழிக்குத் திரும்பும்.
- **சோதனை நேரம் முடிந்தால், `notifications/cancelled`,** பின்னர் `initialize`.
- **pinned client இன்னும் சோதனை செய்யும்,** பின்னர் `McpException` என்பதற்கு முன்பே பிழை எழுப்பும்
  `initialize`. ஒரு `-32010`க்குப் பிறகு, சேவையகம் "தேவைப்படுவதாகத் தோன்றுகிறது
  initialize handshake" என்று செய்தி இன்னும் கூறும்; எனவே உண்மையான காரணத்தைக் கண்டறிய trace-ஐப் பார்க்கவும்.
- **காலியான `{}` discover முடிவு `JsonException`** திரும்பிச் செல்வதற்குப் பதிலாகப் பிழை எழுப்பும்
  முந்தைய பதிப்புக்கு.
- **client சரிபார்ப்பதில்லை `structuredContent` எதிராக `outputSchema`.**
  நீங்களே சரிபார்க்கவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->