# C# SDKతో నవంబర్ పీర్‌ను మైగ్రేట్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఒకే స్థిరీకరించిన పాత మరియు కొత్త MCP పీర్‌లను నడపండి; వాటిని
[Python పరిష్కారం](../python/README.md) తో పాటు అధికారిక C# SDK,
`ModelContextProtocol` 2.4.1 ఉపయోగించి, ఏ రివిజన్ నడిచిందో వైర్ ట్రేస్ ద్వారా నిరూపించండి. ముందుగా చదవండి
ను [పాఠం అవలోకనం](../../README.md) మరియు [C# కార్డ్](../../cards/csharp.md)
ముందుగా.

స్వీయ-పరీక్ష C కోసం కూడా ఇదే ప్రశ్నలకు సమాధానమిస్తుంది# Python పరీక్షలు సమాధానమిచ్చే వాటికి
Python కోసం:

- క్లయింట్ హ్యాండ్‌షేక్ లేకుండానే 2026-07-28కి చేరుకుంటుందా `initialize` ?
- అనుమతించినప్పుడే అది 2025-11-25కి వెనక్కి తగ్గుతుందా?
- నిశ్శబ్ద డౌన్‌గ్రేడ్ స్పష్టమైన వైఫల్యానికి దారితీస్తుందా?
- "మద్దతు లేదు" మరియు "విఫలమైంది" అనే స్థితులను వేరుగా ఉంచుతుందా?

## ముందస్తు అవసరాలు

- **.NET SDK 10.0.404.** ప్రాజెక్ట్ లక్ష్యంగా పెట్టుకున్నది `net10.0`.
- **Python 3.10 లేదా తదుపరిది** మీ `PATH` లో `python`. CIలో 3.13.17 ఉపయోగిస్తారు. పీర్‌లు Python స్టాండర్డ్ లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి, కాబట్టి ఇన్‌స్టాల్ చేయడానికి ఏమీ లేదు
  pipతో. వేరే ఇంటర్‌ప్రెటర్ ఉపయోగించాలంటే, ఈ
  ఎన్విరాన్‌మెంట్ వేరియబుల్‌ను సెట్ చేయండి, `PYTHON` ఉదాహరణకు
  వంటివి `$env:PYTHON = "py"`.

NuGet ప్యాకేజీ ఒక్కటే `ModelContextProtocol` 2.4.1. దాని తర్వాత `dotnet restore`,
స్వీయ-పరీక్షకు నెట్‌వర్క్ అవసరం లేదు: ప్రతి పీర్ మీ కంప్యూటర్‌లోనే నడుస్తుంది, HTTP
పీర్ వినే పోర్ట్ `127.0.0.1`.

## ఈ ఫోల్డర్‌లో ఏముంది

| ఫైల్ | పాత్ర |
| --- | --- |
| `MigrationLab.csproj` | కన్సోల్ యాప్. హెచ్చరికలను లోపాలుగా పరిగణిస్తుంది. |
| `Program.cs` | ఎంట్రీ పాయింట్. స్వీయ-పరీక్షను నడుపుతుంది. `--trace-dir <folder>` ప్రతి సందర్భానికి ఒక JSON Lines ట్రేస్‌ను కూడా రాస్తుంది. |
| `SelfTest.cs` | ఏడు తనిఖీలు. ప్రతి దానికి `PASS` లేదా `FAIL` ముద్రించి, ఏదైనా తనిఖీ విఫలమైతే ఎగ్జిట్ కోడ్ 1 ఇస్తుంది. |
| `LabPolicy.cs` | SDKపై ఈ ల్యాబ్ విధించే నియమాలు: `ProveRevision`, ట్రేస్ గార్డ్, `RequireModern` మరియు చిన్న `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`తో పాటు, `outputSchema` చెకర్. |
| `Wire.cs` | రికార్డర్లు మరియు పీర్‌లను ప్రారంభించే లాంచర్లు. |

పీర్‌లను కాపీ చేయరు. స్వీయ-పరీక్ష స్థిరీకరించిన పీర్‌లను
[`../python`](../python/README.md) లో `python`తో ప్రారంభిస్తుంది; అందువల్ల ప్రతి భాష ఒకే
బైట్‌లతో సంభాషిస్తుంది:

| పీర్ | ఇలా ఉపయోగించబడుతుంది |
| --- | --- |
| `auth_error_peer.py` | ఆధునిక పీర్: కఠినమైన 2026-07-28 సర్వర్. ఇది ఉంటే `WEATHER_TOKEN=let-me-in`, `get_forecast` పని చేస్తుంది. ఇది లేకపోతే, కాల్ విఫలమవుతుంది; `-32010`. `--guard-discover` అది కూడా ప్రోబ్‌ను తిరస్కరిస్తుంది. |
| `legacy_peer.py` | స్థిరీకరించిన 2025-11-25 సర్వర్. `--discover-error` అది ఎలా సమాధానమివ్వాలో నిర్ణయిస్తుంది `server/discover`. |
| `broken_peer.py` | ఎప్పుడూ సమాధానమివ్వని నిలిచిపోయిన పీర్ (`--mode silent`) లేదా JSON కాని డేటాను రాసేది (`--mode garbage`). |
| `http_peer.py` | 400, 401 లేదా 403తో సమాధానమిచ్చే స్థిరీకరించిన 2025-11-25 Streamable HTTP సర్వర్. `server/discover` తో సమాధానమిస్తుంది |

## నడపండి

రిపోజిటరీ రూట్ నుండి:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ఆశించిన అవుట్‌పుట్. మొదటి లైన్ మీ కంప్యూటర్‌లోని పూర్తి పాత్‌ను చూపిస్తుంది;
సమయాలు మారవచ్చు:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

రన్‌కు సుమారు 10 సెకన్లు పడుతుంది; ఇందులో ఎక్కువ సమయం Python ప్రాసెస్‌లను ప్రారంభించడానికే పడుతుంది. ప్రతి నిరీక్షణకు
గడువు ఉంది: నిశ్శబ్ద పీర్‌ల ప్రోబ్ టైమ్‌అవుట్ 0.5 సెకన్లు, నిలిచిపోయిన పీర్‌లు
6 సెకన్లలో విఫలమవుతాయి; ప్రతి సందర్భానికి 30 సెకన్ల గడువు ఉంటుంది.

వైర్ ట్రేస్‌లను ఉంచడానికి, ఒక ఫోల్డర్‌ను ఆర్గ్యుమెంట్‌గా ఇవ్వండి:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ప్రతి ఫైల్‌లో ప్రతి సందేశానికి ఒక JSON ఆబ్జెక్ట్ ఉంటుంది; ఇందులో `seq`, `dir`
(`client->server` లేదా `server->client`)ఉంటుంది; HTTP సందర్భాల్లో ఇది HTTP స్థితి
మరియు JSON-RPC `message`ను. C# ట్రేస్‌లు కమిట్ చేయబడవు, ఎందుకంటే ప్రతి రన్
అదే వాస్తవాలను తనిఖీ చేస్తుంది. పూర్తయ్యాక ఫోల్డర్‌ను తొలగించండి.

## వైర్ ట్రేస్ ఎలా నమోదు అవుతుంది

SDK మీ కోసం వైర్ లాగ్ చేయదు, కాబట్టి క్లయింట్‌కు దిగువన ఉన్న పొరలో ల్యాబ్ దాన్ని నమోదు చేస్తుంది:

- **stdio.** `RecordingClientTransport` ను చుట్టేస్తుంది `StdioClientTransport`. ఇది
  ప్రతి `JsonRpcMessage` క్లయింట్ పంపే సందేశాన్ని, SDK
  తిరిగి చదివే ప్రతి సందేశాన్ని నమోదు చేస్తుంది.
- **HTTP.** `RecordingHandler`లో, ఒక `DelegatingHandler` లోని `HttpClient` ఉపయోగించే
  `HttpClientTransport` ప్రతి అభ్యర్థన బాడీని, ప్రతిస్పందన
  స్థితి మరియు బాడీని నమోదు చేస్తుంది.

`ProveRevision` ఆ సందేశాల నుంచే కాలం ఏదో నిర్ణయిస్తుంది. విజయవంతమైన
`initialize` పాత ప్రోటోకాల్‌ను నిరూపిస్తుంది. విజయవంతమైన `server/discover`, ఆ తర్వాత కేవలం
ఉన్న అభ్యర్థనలు మాత్రమే `io.modelcontextprotocol/protocolVersion` లో `_meta`,
ఉంటే ఆధునిక ప్రోటోకాల్ నిరూపితమవుతుంది. మిగతావన్నీ నిరూపితం కానివే.

ఆధునిక ట్రేస్ సంక్షిప్తంగా. ఏ `initialize` బయటకు వెళ్లదు, ప్రతి అభ్యర్థనలో
వర్షన్ ఉంటుంది:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

వ్యతిరేకంగా ఉన్న ఫాల్‌బ్యాక్ ట్రేస్ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ప్రతి తనిఖీ ఏమి నిరూపిస్తుంది

లోని నియమాలు **బోల్డ్‌లోని** స్పెసిఫికేషన్‌ను ఉటంకిస్తాయి. ఇలా గుర్తించిన వరుసలు *ఆచరణ* ఈ
ల్యాబ్ ఎంచుకున్న ఇంజినీరింగ్ పద్ధతులు; ఇవి స్పెసిఫికేషన్ అవసరాలు కావు.

| తనిఖీ | అది నిరూపించేది | నియమం |
| --- | --- | --- |
| 1. ఆధునిక పీర్, `initialize` | లేకుండా `ProtocolVersion` ఉండగా `null`, క్లయింట్ 2026-07-28తో చర్చించి ఒప్పందం కుదుర్చుకుంటుంది `auth_error_peer.py`. వైర్‌లో సరిగ్గా `server/discover`, `tools/list`, `tools/call`ఉంటుంది. ప్రతి అభ్యర్థనలో వెర్షన్ ఉంటుంది `_meta`. `structuredContent` తో సరిపోతుంది `outputSchema`, మరియు `RequireModern` విజయవంతమవుతుంది. | రెండు కాలాలకూ మద్దతిచ్చే క్లయింట్ **చేయాలి** తో ప్రోబ్ చేయడం `server/discover` ఇతర అభ్యర్థన ఏదీ పంపకముందు ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. పాత పీర్‌కు ఫాల్‌బ్యాక్ | `-32601`, `-32602`, మరియు ప్రోబ్‌పై `-32000` లు ఒక్కొక్కటి `initialize`. `NegotiatedProtocolVersion` కు దారితీస్తాయి; ఇది `2025-11-25`, `get_forecast` ఇప్పటికీ పనిచేస్తుంది, `ProveRevision` ఇది పాత ప్రోటోకాల్ అని తెలియజేస్తుంది, మరియు `RequireModern` ను విసురుతుంది `SilentDowngradeException`. ఖాళీ `{}` డిస్కవర్ ఫలితం `JsonException` ను పంపకుండానే విసురుతుంది `initialize`. | ఫాల్‌బ్యాక్ **కూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పై ఆధారపడకూడదు ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. నిర్దిష్ట వెర్షన్‌కు పరిమితమైన క్లయింట్ డౌన్‌గ్రేడ్‌ను తిరస్కరిస్తుంది | ఉండగా `ProtocolVersion = "2026-07-28"`, క్లయింట్ `McpException` ("అభ్యర్థించిన ప్రోటోకాల్ వెర్షన్ '2026-07-28'కి మద్దతు లేదు") ను ప్రోబ్ తర్వాత, కానీ `initialize`కు ముందు విసురుతుంది. వైర్‌లో కేవలం `server/discover`మాత్రమే ఉంటుంది; నిరూపణ మాత్రం జరగదు. | ఆధునిక వెర్షన్‌కే పరిమితమైన క్లయింట్ **చేయాలి** ముందుగా ప్రోబ్ చేసి, నిర్ణయాత్మకంగా విఫలమవ్వాలి; అలాగే "వినియోగదారునికి చర్య తీసుకోదగిన లోపాన్ని చూపించాలి" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. నిశ్శబ్ద, నిలిచిపోయిన పీర్‌లకు గడువు ఉంటుంది | ప్రోబ్‌ను పట్టించుకోని పీర్‌కు `notifications/cancelled` 0.5 సెకన్ల `DiscoverProbeTimeout`తర్వాత వస్తుంది; ఆపై `initialize`వస్తుంది; చివరికి 2025-11-25పై ముగుస్తుంది. నిర్దిష్ట వెర్షన్‌కు పరిమితం చేస్తే, అదే పీర్ `McpException`తో విఫలమవుతుంది. నిలిచిపోయిన పీర్ నిశ్శబ్దంగా ఉన్నా, చెత్త డేటా రాసినా, `TimeoutException` 6 సెకన్లలో విఫలమవుతుంది; దాని ట్రేస్ నిరూపితం కానిదిగానే ఉంటుంది. | పాత సర్వర్‌లు "అమలు-నిర్వచిత లోపాలతో సమాధానమిస్తాయి; (సాధారణంగా `-32601` లేదా `-32602`) లేదా అసలు సమాధానమివ్వవు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 సెకన్ల గడువు *ఆచరణ*. |
| 5. ప్రామాణీకరణ ఎప్పుడూ కాలాన్ని ఎంచుకోదు | HTTPలో, ప్రోబ్‌పై 401, 403 వస్తే `HttpRequestException`విసురుతుంది; బయటకు వెళ్లేది కేవలం `server/discover` మాత్రమే. ఖాళీ 400 వస్తే 2025-11-25కి ఫాల్‌బ్యాక్ అవుతుంది; నిర్దిష్ట వెర్షన్‌కు పరిమితమైన క్లయింట్ దాన్ని తిరస్కరిస్తుంది. stdioలో, SDK ఒక `-32010` ప్రోబ్‌కు సమాధానంగా `initialize`. `LabPolicy.ConnectAsync` ను పంపుతుంది; ఇది `initialize` వైర్‌కు చేరకముందే అడ్డుకుంటుంది, అయినప్పటికీ `-32601` పీర్‌కు ఫాల్‌బ్యాక్ అయ్యేలా చేస్తుంది. | రెండు కాలాలకూ మద్దతిచ్చే క్లయింట్ **చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించి, `400 Bad Request` దాని **పరిశీలించాలి** బాడీని ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401, 403లు వీటి వల్ల వస్తాయి: [అనుమతి](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), వెర్షనింగ్ వల్ల కాదు. తర్వాత ఫాల్‌బ్యాక్ చేయడానికి నిరాకరించడం `-32010` అనేది *ఆచరణ*: స్పెసిఫికేషన్ అక్షరార్థం నుంచి ల్యాబ్ ఉద్దేశపూర్వకంగా వైదొలగడం. |
| 6. మద్దతు లేనిది, విఫలమైనది ఒకటి కాదు | పాత పీర్‌తో, `resources` మద్దతు లేనిదిగా పరిగణించబడుతుంది, ఎందుకంటే `ServerCapabilities.Resources` అది `null`, మరియు ఏ `resources/list` బయటకు వెళ్లదు. `get_alerts` మద్దతు లేనిదిగా పరిగణించబడుతుంది, ఎందుకంటే `tools/list` దానిలో అది లేదు; ఏ `tools/call` బయటకు వెళ్లదు. టోకెన్ లేని `get_forecast` కాల్ `-32010`తో విఫలమవుతుంది; క్లయింట్ 2026-07-28పైనే ఉండి, ఎలాంటి `initialize`. | *ఆచరణ.* మద్దతు లేదంటే మరో మార్గాన్ని ఎంచుకోండి. విఫలమైతే కారణాన్ని పరిశోధించండి. |
| 7. అవుట్‌పుట్ స్కీమా ప్రతికూల సందర్భం | ఉండగా `--bad-output`, రెండు పీర్‌లూ `"temperature_c": "warm"` ను తిరిగి ఇస్తాయి; ఏ `conditions`. `CallToolAsync` లోపం లేకుండా, రెండు కాలాల్లోనూ ఆ ఫలితాన్ని తిరిగి ఇస్తుంది. `TryToolAsync` దాన్ని `outputSchema` తో పోల్చి తనిఖీ చేసి, `failed`. | సర్వర్‌లు **తప్పనిసరిగా** అవుట్‌పుట్ స్కీమాకు అనుగుణంగా ఉండే నిర్మిత ఫలితాలను ఇవ్వాలి; క్లయింట్లు **చేయాలి** వాటిని ధృవీకరించడం ([టూల్స్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ప్రతి తనిఖీ సరైన కారణంతో విఫలమవుతుంది. లో
`RefusePermissionDowngrade` అనుమతి తనిఖీని, స్కీమా తనిఖీని నిలిపివేసినప్పుడు, 5, 7 తనిఖీలు
విఫలమయ్యాయి; రన్ ఎగ్జిట్ కోడ్ 1తో ముగిసింది:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ఏమి చేస్తుంది

මෙම ప్రవర్తనలు పైన చూపిన రన్‌ల నుంచీ,
[`McpClientImpl.cs` v2.4.1లోని](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
నుంచీ వస్తాయి. స్వీయ-పరీక్ష వీటిలో ప్రతి దానిని నిర్ధారిస్తుంది; కాబట్టి వాటిని మార్చే SDK మార్పు
రన్‌ను విఫలం చేస్తుంది.

- **ప్రోబ్‌పై వచ్చే ఏ JSON-RPC లోపమైనా ఫాల్‌బ్యాక్‌కు దారితీస్తుంది,** వీటిని మినహాయించి: `-32020`, `-32021`,
  మరియు `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ఇందులో ఇవి కూడా ఉన్నాయి `-32010`. SDK అనుమతి లోపాన్ని ప్రత్యేకంగా పరిగణించదు;
  అందుకే ల్యాబ్ చుట్టూ ఒక పొరను జతచేస్తుంది `ConnectAsync`.
- **HTTP 400, 404 ఫాల్‌బ్యాక్‌కు வழிவகுக்கும். ఇతర స్థితి కోడ్‌లు అలా చేయవు**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 లేదా 403 వస్తే `HttpRequestException`గా చూపిస్తుంది; కాబట్టి HTTPలో SDK
  అనుమతి లోపాన్ని ఒక కాలంగా తప్పుగా చదవడాన్ని ఇప్పటికే నిరాకరిస్తుంది.
- **ప్రోబ్ టైమ్‌అవుట్ ఫాల్‌బ్యాక్‌కు దారితీస్తుంది**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  క్లయింట్ ప్రోబ్ కోసం `notifications/cancelled` ను కూడా పంపుతుంది.
- **నిర్దిష్ట వెర్షన్‌కు పరిమితమైన క్లయింట్ అయినా ప్రోబ్ చేస్తుంది,** ఆపై విసురుతుంది `McpException` కు ముందు
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  ప్రోబ్‌ను
  తో తిరస్కరించినప్పటికీ, సందేశం సర్వర్ "initialize హ్యాండ్‌షేక్ అవసరమైనట్లు కనిపిస్తోంది" అని చెబుతుంది `-32010`. కారణం తెలుసుకోవడానికి
  నిజమైన
- **ఖాళీ డిస్కవర్ ఫలితం ఫాల్‌బ్యాక్ సంకేతం కాదు.** `{}` విసురుతుంది
  `JsonException` అవసరమైన `DiscoverResult` సభ్యాలు లేనందున. ఈ
  పాఠంలోని stdio పట్టిక, "ఒక `DiscoverResult`కాని ఫలితం"ను
  పాత ప్రోటోకాల్‌గా పరిగణిస్తుంది; Python ల్యాబ్ ఫాల్‌బ్యాక్ అవుతుంది. C# క్లయింట్ మాత్రం స్పష్టంగా విఫలమవుతుంది.
- **క్లయింట్ ధృవీకరించదు `structuredContent`.** `CallToolAsync`
  ను ఉల్లంఘించే కంటెంట్‌ను తిరిగి ఇస్తుంది `outputSchema` ఎలాంటి లోపం లేకుండానే. దాన్ని ధృవీకరించండి
  మీరే, `TryToolAsync` చేసినట్లుగా.
- **JSON కాని పంక్తులను stdio రీడర్ విస్మరిస్తుంది**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  అర్థంలేని డేటా రాసే పీర్‌, స్పందించకుండా ఉండే పీర్‌లాగే కనిపిస్తుంది; రికార్డర్
  పార్సర్‌కు ఎగువన ఉండటం వల్ల ఆ పంక్తులను చూడలేదు.

`SchemaCheck` లో `LabPolicy.cs` ల్యాబ్ స్కీమాలు ఉపయోగించే కీలకపదాలను మాత్రమే కవర్ చేస్తుంది:
`type`, `enum`, `required`, `properties`, `items`, మరియు `false` స్కీమా. ఉత్పత్తిలో
పూర్తిస్థాయి JSON Schema 2020-12 వాలిడేటర్‌ను ఉపయోగించండి.

## ధృవీకరించబడనివి

ఈ సందర్భాలను పరీక్షించలేదు; అందువల్ల ఈ README వాటి గురించి ఎలాంటి హామీ ఇవ్వదు, దీనికి మించి
SDK సోర్స్ ఏమి చెబుతుందో:

- **`-32022` పరస్పరంగా మద్దతున్న వెర్షన్‌తో లేదా అలాంటి వెర్షన్ ఏదీ లేకుండా.** స్థిరంగా ఉంచిన
  పీర్‌లు ఒక ఆధునిక వెర్షన్‌కు మాత్రమే మద్దతు ఇస్తాయి, కాబట్టి అవి SDK యొక్క
  మళ్లీ ప్రయత్నించే మార్గాన్ని
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` మరియు `-32021` ప్రోబ్‌లో.** స్థిరంగా ఉంచిన ఏ పీర్‌ కూడా వాటిని పంపదు. ఆ
  సోర్స్ ప్రత్యామ్నాయం లేకుండా రెండింటినీ మళ్లీ విసురుతుంది
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, దారి మళ్లింపులు, HTTP సమయ పరిమితులు.** `http_peer.py` మాత్రమే
  400, 401, 403లకు సమాధానం ఇస్తుంది.
- **Linux మరియు macOS.** స్వీయ-పరీక్ష Windowsలో మాత్రమే విజయవంతమైంది. CI దీన్ని
  `ubuntu-24.04`లో నడుపుతుంది; ఈ ప్రాజెక్ట్‌లో అది ఇంకా గమనించబడలేదు.
- **కోల్డ్ స్టార్ట్‌లు.** సమాధానం ఇచ్చే పీర్‌లకు 10-సెకన్ల
  `DiscoverProbeTimeout`సమయ పరిమితి ఉంటుంది, అని [C# కార్డ్](../../cards/csharp.md) సూచించినట్లుగా.
  లోడ్ ఉన్న బిల్డ్ ఏజెంట్‌లో స్వీయ-పరీక్షను ఇంకా కొలవలేదు.
- **OAuth మరియు `subscriptions/listen`.** ల్యాబ్ ఈ రెండింటినీ కవర్ చేయదు.

తిరిగి వెళ్లండి: [పాఠం అవలోకనం](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->