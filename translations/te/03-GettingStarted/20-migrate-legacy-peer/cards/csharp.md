# C# మైగ్రేషన్ కార్డు

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ కార్డును ఉపయోగించి C# MCP పీర్‌ను 2025-11-25 సవరణ నుంచి
అధికారిక C# SDK 2.4.1తో 2026-07-28కు తీసుకెళ్లడం. ఇందులో 2.4.0 నుంచి 2.4.1కు జరిగిన
ప్యాచ్, స్టేట్‌లెస్ HTTP, ముందుగా డిస్కవరీ చేసే క్లయింట్లు, డిప్రికేటెడ్ APIలు, అలాగే
Tasks ఎక్స్‌టెన్షన్ ఎక్కడ ఉందో ఉంటాయి.

## లైబ్రరీని ఎంచుకోండి

- **అధికారిక SDK.** Cను ఉపయోగించండి# .NET SDK 10.0.404పై SDK 2.4.1 (రన్‌టైమ్ 10.0.15),
  ను లక్ష్యంగా చేసుకుంటూ `net10.0`. C# దీనిలో Tier 1గా ఉంది
  [SDK జాబితాలో](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: హోస్టింగ్, డిపెండెన్సీ ఇంజెక్షన్, stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP సర్వర్లు
    (`WithHttpTransport` మరియు `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ఈ రెండు ప్యాకేజీల ద్వారానూ అందుబాటులోకి వస్తుంది.
- **ఒక ప్యాకేజీ, రెండు సవరణలూ.** Javaకు భిన్నంగా, ప్రత్యేకమైన “ఆధునిక”
  ప్యాకేజీ లేదు. సర్వర్‌పై `ProtocolVersion` మరియు
  క్లయింట్ ఎంపికలతో సవరణను ఎంచుకుంటారు.

## 2.4.0 నుంచి 2.4.1కు

[సంస్కరణ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04న విడుదలైంది. ఇది సీరియలైజేషన్ ప్యాచ్ మాత్రమే, ప్రోటోకాల్ మార్పు కాదు. ఈ
[పోలిక వీక్షణ](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
క్లయింట్ డిస్కవరీ లేదా చర్చల కోడ్‌ను మార్చదు. మూడు మార్పులు ఇవి:

- **వ్యాఖ్యలతో కూడిన కంటెంట్
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0లో, కంటెంట్‌లో `annotations` మరియు రిసోర్స్ లింక్‌లలో `icons`
  ఉంటే సీరియలైజ్ చేయడంలో విఫలమయ్యేది. క్లయింట్‌కు `-32603` “లోపం సంభవించింది.” అని వచ్చేది. 2.4.1
  దీన్ని సరిచేస్తుంది.
- **Null ప్రాపర్టీలు
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  డిఫాల్ట్ సీరియలైజర్ ఎంపికలు ఇప్పుడు వ్రాస్తాయి `null` వినియోగదారు నిర్వచించిన ప్రాపర్టీలను,
  లో `structuredContent` మరియు క్లయింట్లు పంపే టూల్ ఆర్గ్యుమెంట్‌లలో. ప్రోటోకాల్
  రకాలు ఇప్పటికీ null సభ్యులను వదిలేస్తాయి. Tasks సర్వర్ ఇప్పుడు ఎల్లప్పుడూ వ్రాస్తుంది `ttlMs`
  (`null` అంటే అపరిమితం), అలాగే 2.4.0 Tasks క్లయింట్ చదవలేని
  `"ttlMs": null`ను. ముందుగా Tasks క్లయింట్లను అప్‌గ్రేడ్ చేయండి లేదా స్టోర్‌కు పరిమిత
  `DefaultTimeToLive`.
- **Sampling మీడియా
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Samplingలోని చిత్రం మరియు ఆడియో డేటా ఇకపై base64గా రెండుసార్లు ఎన్‌కోడ్ చేయబడదు.

ఈ మార్పుల్లో ఏదీ పాఠంలోని నమూనాలు చేసే కాల్స్‌ను ప్రభావితం చేయదు. ప్రతి C# నమూనా
దీనితో నిర్మించి `0 Warning(s)` మరియు `0 Error(s)` రెండు
సంస్కరణల్లోనూ దాని పరీక్షా సమూహాన్ని విజయవంతంగా పూర్తి చేసింది. లోని కాంట్రాక్ట్ తనిఖీలు
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ఆ రెండు
పరిష్కారాలను నిరూపిస్తాయి. 2.4.0లో అవి సరైన కారణంతో విఫలమవుతాయి:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## సర్వర్: స్టేట్‌లెస్ HTTP డిఫాల్ట్‌గా ఉంటుంది

`HttpServerTransportOptions.SessionMode` డిఫాల్ట్‌గా ఉంటుంది
`HttpServerSessionMode.Stateless` 2026-07-28 నాటికి (SEP-2567). `Stateless` అనేది
పై సౌలభ్య ప్రాపర్టీ `SessionMode`: `Stateless = true` ఎంచుకుంటుంది
`HttpServerSessionMode.Stateless`. ఉద్దేశం స్పష్టంగా కనిపించేందుకు పాఠంలోని నమూనాలు దీన్ని స్పష్టంగా సెట్ చేస్తాయి:
ఇలా:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 అభ్యర్థనలు | `initialize` క్లయింట్లు |
| --- | --- | --- |
| `Stateless` (డిఫాల్ట్) | ప్రతి అభ్యర్థనకు అందించబడుతుంది. సెషన్ `Mcp-Session-Id`లేదు; GET, DELETE, మరియు `/sse` నిష్క్రియంగా ఉంటాయి. | సెషన్ లేదు; ప్రతి అభ్యర్థన స్వతంత్రంగా ఉంటుంది. |
| `Stateful` | నిరాకరించబడుతుంది `-32022`కాబట్టి రెండు మార్గాలున్న క్లయింట్ దిగువ సంస్కరణకు మారుతుంది. | సెషన్ పొందండి. |
| `StatefulForInitializeClients` | అదే ఎండ్‌పాయింట్‌లో ప్రతి అభ్యర్థనకు అందించబడుతుంది. | సెషన్ పొందండి. క్లయింట్లను క్రమంగా మార్చడానికి దీన్ని ఉపయోగించండి. |

స్టేట్‌లెస్ మోడ్ సర్వర్ నుంచి క్లయింట్‌కు అభ్యర్థనలు పంపలేదు. బహుళ రౌండ్-ట్రిప్
అభ్యర్థనలను (`input_required`) బదులుగా ఉపయోగించండి; చూడండి
[పాఠం 18](../../18-multi-round-trip/README.md). సెషన్‌లతో మాత్రమే
సంబంధం ఉన్న ఎంపికలు, ఉదాహరణకు `IdleTimeout`, `MaxIdleSessionCount`, మరియు
`EventStreamStore`, కింద పాతబడిపోయాయి `MCP9006`.

`McpServerOptions.ProtocolVersion` సర్వర్ ఏది అంగీకరిస్తుందో నిర్ణయిస్తుంది:

- `null`: మొత్తం ఐదు సవరణలు. `initialize` క్లయింట్లు తాము కోరిన సంస్కరణను పొందుతాయి
  లేదా `2025-11-25`. డిస్కవరీ క్లయింట్లు పొందేది `2026-07-28`.
- `"2026-07-28"`: సర్వర్ తిరస్కరిస్తుంది `initialize`.
- మునుపటి సంస్కరణ: ప్రతి అభ్యర్థన మెటాడేటాలోని 2026-07-28ను సర్వర్ తిరస్కరిస్తుంది.

## క్లయింట్: ముందుగా డిస్కవరీ, ఆపై ప్రత్యామ్నాయ మార్గం

`McpClientOptions.ProtocolVersion` చర్చలను నియంత్రిస్తుంది:

- **`null` (డిఫాల్ట్).** క్లయింట్ 2026-07-28కు ప్రాధాన్యత ఇచ్చి, దీనితో పరీక్షిస్తుంది
  `server/discover`. పరీక్షలో లోపం వచ్చినా లేదా సమయం ముగిసినా, అది దీనికి తిరిగి వెళ్తుంది
  `initialize` హ్యాండ్‌షేక్‌కి, ఆపై సర్వర్ అందించే సంస్కరణకు దిగుతుంది.
- **`"2026-07-28"`.** ఇది అభ్యర్థించిన సంస్కరణతో పాటు కనిష్ఠ సంస్కరణ కూడా.
  క్లయింట్ ఎప్పుడూ ప్రత్యామ్నాయ సంస్కరణకు మారదు; బదులుగా `McpException` లోపాన్ని విసురుతుంది. ప్రతి
  అభ్యర్థనలో `io.modelcontextprotocol/protocolVersion` ఉంటుంది `_meta`.
- **మునుపటి సంస్కరణ, ఉదాహరణకు `"2025-11-25"`.** క్లయింట్ పరీక్షను దాటవేసి
  ను ఉపయోగిస్తుంది `initialize`.

పరీక్ష గరిష్ఠంగా వేచిచూసేది `DiscoverProbeTimeout`; డిఫాల్ట్‌గా 5 సెకన్లు. చల్లని ప్రారంభంలో
stdio చైల్డ్, ఉదాహరణకు `dotnet` బిజీ బిల్డ్ ఏజెంట్‌లో DLLను లోడ్ చేయడం, ఈ సమయాన్ని దాటవేయవచ్చు
అది. అప్పుడు స్థిరంగా పిన్ చేసిన క్లయింట్ “సర్వర్ అభ్యర్థించిన
ప్రోటోకాల్ సంస్కరణ ‘2026-07-28’కు మద్దతు ఇవ్వదు” అని విసురుతుంది; పిన్ చేయని క్లయింట్ నిశ్శబ్దంగా దీనికి మారుతుంది
`initialize`. చల్లని ప్రారంభ పీర్ల కోసం గడువును పెంచండి:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1ని ధృవీకరించే సమయంలో ఇది జరిగింది. అనేక పరీక్షా సమూహాలు ఒకేసారి నడుస్తుండగా,
పాఠాలు 17 మరియు 18లోని stdio SDK క్లయింట్ పరీక్షలు ఈ లోపంతో విఫలమయ్యాయి. విడిగా నడిపినప్పుడు,
రెండు పరీక్షా సమూహాలూ రెండుసార్లు విజయవంతమయ్యాయి.

## డిప్రికేటెడ్ APIలు కంపైల్ సమయంలో హెచ్చరికలు ఇస్తాయి

Roots, sampling, logging ఒకే డయాగ్నస్టిక్ `MCP9005`ను పంచుకుంటాయి. ప్రతి సందేశం ఇలా ఉంటుంది
“ఈ *ఫీచర్* 2026-07-28 స్పెసిఫికేషన్ సంస్కరణ నాటికి డిప్రికేట్ చేయబడింది
మరియు భవిష్యత్తులో తొలగించబడవచ్చు. మరింత సమాచారం కోసం SEP-2577 చూడండి.”
ప్రభావితమయ్యే సభ్యులు:

- Roots: `McpClientHandlers.RootsHandler` మరియు `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, రెండూ `McpServer.SampleAsync`
  ఓవర్‌లోడ్‌లు, `McpServer.AsSamplingChatClient`, మరియు
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ప్రతి హెచ్చరికనూ మైగ్రేషన్ పనిగా పరిగణించండి. హెచ్చరికను అణచివేయడానికి బదులుగా
సర్వర్-నుంచి-క్లయింట్ అభ్యర్థనలను బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలుగా మార్చండి. మీరు తప్పనిసరిగా
పాత పీర్‌ల కోసం కాల్‌ను ఉంచాల్సి వస్తే, `MCP9005` ను ఆ కాల్ చుట్టూ మాత్రమే అణచివేయండి. ఇంకా ఇతర
పాతబడిన APIల కోసం చూడండి: `MCP9004` (పాత SSE), `MCP9006` (సెషన్-మాత్రమే
HTTP ఎంపికలు), మరియు `MCP9007` (`AuthorizationRedirectDelegate`; ఉపయోగించండి
`AuthorizationCallbackHandler`). చూడండి
[డయాగ్నస్టిక్‌ల జాబితా](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ఈ రిపాజిటరీలోని C# నమూనాలు హెచ్చరికలు లేకుండా నిర్మితమవుతాయి; అందువల్ల వాటిలో ఏవీ
ఈ APIలను కాల్ చేయవు.

## Tasks ఒక ప్రత్యేక ప్యాకేజీ

Tasks ఎక్స్‌టెన్షన్ అందించబడేది
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
దాని ప్యాకేజీకి ఖచ్చితంగా ఆధారపడేది `ModelContextProtocol [2.4.1]`, కాబట్టి రెండింటినీ
కలిపి అప్‌గ్రేడ్ చేయండి. దీనికి ప్రయోగాత్మక గుర్తు లేదు.

- సర్వర్: `WithTasks(store)` ను ప్రకటించి `io.modelcontextprotocol/tasks` మరియు
  ను అందిస్తుంది `tasks/get`, `tasks/update`, అలాగే `tasks/cancel`.
- క్లయింట్: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, మరియు
  `CallToolWithPollingAsync`.

మీరు స్వయంగా పరిష్కరించాల్సిన రెండు లోపాలు:

- `InMemoryMcpTaskStore` టాస్క్‌ను దాన్ని పిలిచిన వ్యక్తితో అనుసంధానించదు.
- ది `tasks/cancel` స్టోర్
  నిరాకరించినప్పటికీ హ్యాండ్లర్ అభ్యర్థనను అంగీకరిస్తుంది. రద్దును నిరాకరించాలంటే, స్టోర్ తప్పనిసరిగా ఎరర్‌ను విసరాలి.

ఈ [C# Tasks నమూనా](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ఆప్ట్-ఇన్, పోలింగ్, రద్దు, అలాగే ప్రతి టాస్క్‌ను దాన్ని పిలిచిన వ్యక్తితో అనుసంధానించే స్టోర్‌ను చూపిస్తుంది.

## దీన్ని అమలు చేయండి

.NET SDK 10.0.404 మరియు Python 3.13.17 ఉపయోగించండి. Python పరీక్షలు
ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి. ప్రతి బ్లాక్ రిపాజిటరీ రూట్‌ నుంచి ప్రారంభమవుతుంది.

స్టేట్‌లెస్ కోర్
([పాఠం 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

బహుళ రౌండ్-ట్రిప్
([పాఠం 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

మాడ్యూల్ 03 స్మోక్ పరీక్షలు మరియు SDK కాంట్రాక్ట్ తనిఖీలు: లో పేర్కొన్న ఏడు ప్రాజెక్ట్‌లను బిల్డ్ చేయండి
లోని [.NET పరీక్షల మార్గదర్శి](../../tests/dotnet/README.md), ఆపై అమలు చేయండి:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1లో ఈ ఫలితాలను ఆశించండి:

- **బిల్డ్‌లు:** `0 Warning(s)` మరియు `0 Error(s)` ప్రతి ప్రాజెక్ట్‌కు.
- **పాఠం 17 ప్రోటోకాల్ పరీక్ష:** `Ran 5 tests` మరియు `OK`.
- **పాఠం 17 ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** `Ran 1 test` మరియు `OK`. ఈ పరీక్ష భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్‌లోని
  తొమ్మిది దశలనూ,
  `first-request-without-discovery` నుంచి `missing-envelope`.
- **పునరావృతం చేస్తుంది:** `Ran 5 tests` పాఠం 18 ప్రోటోకాల్ పరీక్ష `OK`.
- **మరియు:** స్మోక్ పరీక్షల్లో `PASS contract` మూడు (లైన్లు
  ప్రోటోకాల్ పిన్, nullable)స్ట్రక్చర్డ్ అవుట్‌పుట్, మరియు వ్యాఖ్యలతో కూడిన కంటెంట్
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **తర్వాత:** Tasks `PASS` ఐదు
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

తనిఖీలు, ఆపై
ఈ తనిఖీలు డిస్కవరీ, ప్రతి అభ్యర్థన ఎన్వలప్ మరియు సంస్కరణ లోపాలు,
క్యాష్ సూచనలు, కాలర్-బౌండ్ హ్యాండిల్స్, బహుళ రౌండ్-ట్రిప్ అభ్యర్థనలు, మరియు Tasks `subscriptions/listen` ఎక్స్‌టెన్షన్‌ను కవర్ చేస్తాయి. ఇవి కవర్ చేయనివి

## లేదా అధీకరణ.

పాత పీర్‌ల పరీక్షను అమలు చేయండి [ఈ# C](../solution/csharp/README.md) మైగ్రేషన్ స్వీయ-పరీక్ష
లోని స్థిరీకరించిన [`solution/python`](../solution/python/README.md) Python పీర్‌లను నడిపి, SDK
2.4.1తో వైర్ సమాచారాన్ని నమోదు చేసి, ఏ సవరణ నడిచిందో నిరూపిస్తుంది. మీకు Python
3.10 లేదా ఆ తర్వాతి సంస్కరణ మీ `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

లో అవసరం. ఏడు `PASS` తనిఖీలను ఆశించండి, ఆపై
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ఈ పరీక్ష క్లయింట్ ప్రవర్తనను నిర్ధారించడంతో పాటు, ఈ
కార్డులో ఇతరత్రా వివరించని అంశాలను చూపిస్తుంది:

- **ప్రోబ్‌లో వచ్చే ప్రతి JSON-RPC లోపానికి ప్రత్యామ్నాయ మార్గం తీసుకుంటుంది,** వీటితో సహా `-32601`,
  `-32602`, `-32000`, అలాగే అనుమతి లోపం `-32010`. stdioలో,
  పిన్ చేయని క్లయింట్ పంపేది `initialize` దీని తర్వాత `-32010`ల్యాబ్‌ యొక్క
  `ConnectAsync` ర్యాపర్ వైర్‌కి చేరకముందే ఆ `initialize` ను ఆపుతుంది.
- **HTTP 401 మరియు 403లకు ప్రత్యామ్నాయ మార్గం ఉండదు.** అవి ఇలా బయటపడతాయి
  `HttpRequestException`, మరియు బయటకు వెళ్లేది `server/discover` మాత్రమే. ఖాళీ
  HTTP 400 వచ్చినప్పుడు ప్రత్యామ్నాయ మార్గం తీసుకుంటుంది.
- **ప్రోబ్ గడువు ముగిసినప్పుడు పంపేది `notifications/cancelled`,** ఆపై `initialize`.
- **పిన్ చేసిన క్లయింట్ అయినా ప్రోబ్ చేస్తుంది,** ఆపై విసురుతుంది `McpException` ముందే
  `initialize`. ఒక `-32010`తర్వాత
  , సందేశంలో ఇప్పటికీ సర్వర్ “initialize హ్యాండ్‌షేక్ అవసరమని కనిపిస్తోంది” అని ఉంటుంది; కాబట్టి అసలు కారణం తెలుసుకోవడానికి ట్రేస్‌ను చూడండి.
- **ఖాళీ `{}` డిస్కవర్ ఫలితం విసురుతుంది `JsonException`** దానికి తిరిగి
  వెళ్లడానికి బదులుగా.
- **క్లయింట్ ధృవీకరించదు `structuredContent` కు వ్యతిరేకంగా `outputSchema`.**
  దీన్ని మీరే ధృవీకరించండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->