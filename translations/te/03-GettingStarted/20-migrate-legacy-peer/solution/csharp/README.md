# Cతో నవంబర్ పీర్‌ను మైగ్రేట్ చేయండి# SDK

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

అదే ఫ్రీజ్ చేసిన పాత, కొత్త MCP పీర్లను నడపండి;
[Python పరిష్కారం](../python/README.md) ను అధికారిక C# SDKతో
`ModelContextProtocol` 2.4.1తో ఉపయోగించి, ఏ రివిజన్ నడిచిందో వైర్ ఆధారంగా నిరూపించండి. ముందుగా చదవండి
దీనిని [పాఠం అవలోకనం](../../README.md) మరియు [C# కార్డ్](../../cards/csharp.md)
ను.

C కోసం స్వీయ-పరీక్ష, Python పరీక్షలు# ఏ ప్రశ్నలకు సమాధానం ఇస్తాయో అవే ప్రశ్నలకు సమాధానమిస్తుంది
Python కోసం:

- క్లయింట్ హ్యాండ్‌షేక్ లేకుండానే 2026-07-28కు చేరుకుంటుందా `initialize` ?
- అనుమతించినప్పుడే అది 2025-11-25కు తిరిగి వెళ్తుందా?
- నిశ్శబ్ద డౌన్‌గ్రేడ్ స్పష్టమైన వైఫల్యాన్ని కలిగిస్తుందా?
- "మద్దతు లేదు" మరియు "విఫలమైంది" వేర్వేరుగా ఉంచబడతాయా?

## ముందస్తు అవసరాలు

- **.NET SDK 10.0.404.** ప్రాజెక్ట్ లక్ష్యంగా పెట్టుకునేది `net10.0`.
- **Python 3.10 లేదా తదుపరి సంస్కరణ** మీ `PATH` పై `python`. CIలో 3.13.17 ఉపయోగిస్తారు. పీర్లు Python ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి, కాబట్టి ఇన్‌స్టాల్ చేయాల్సినదేమీ లేదు
  pipతో. వేరే ఇంటర్‌ప్రెటర్‌ను ఉపయోగించాలంటే, ఈ
  ఎన్విరాన్‌మెంట్ వేరియబుల్‌ను సెట్ చేయండి, `PYTHON` ఉదాహరణకు
  ఈ విధంగా `$env:PYTHON = "py"`.

ఏకైక NuGet ప్యాకేజీ `ModelContextProtocol` 2.4.1. తర్వాత `dotnet restore`,
స్వీయ-పరీక్షకు నెట్‌వర్క్ అవసరం లేదు: ప్రతి పీర్ మీ మెషీన్‌లోనే నడుస్తుంది, HTTP
పీర్ ఇక్కడ వినిపిస్తుంది `127.0.0.1`.

## ఈ ఫోల్డర్‌లో ఏముంది

| ఫైల్ | పాత్ర |
| --- | --- |
| `MigrationLab.csproj` | కన్సోల్ యాప్. హెచ్చరికలను లోపాలుగా పరిగణిస్తుంది. |
| `Program.cs` | ప్రవేశ బిందువు. స్వీయ-పరీక్షను నడుపుతుంది. `--trace-dir <folder>` ప్రతి సందర్భానికి ఒక JSON Lines ట్రేస్‌ను కూడా రాస్తుంది. |
| `SelfTest.cs` | ఏడు తనిఖీలు. ప్రతి దానికి `PASS` లేదా `FAIL` అని ముద్రించి, ఏదైనా తనిఖీ విఫలమైతే కోడ్ 1తో నిష్క్రమిస్తుంది. |
| `LabPolicy.cs` | SDKపై ఈ ల్యాబ్ విధించిన నియమాలు: `ProveRevision`, `RequireModern` ట్రేస్ గార్డ్, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`మరియు చిన్న `outputSchema` చెకర్. |
| `Wire.cs` | రికార్డర్లు, పీర్ లాంచర్లు. |

పీర్లను కాపీ చేయరు. స్వీయ-పరీక్ష ఫ్రీజ్ చేసిన పీర్లను
[`../python`](../python/README.md) లో `python`తో ప్రారంభిస్తుంది, కాబట్టి ప్రతి భాషా అమలూ
అదే బైట్‌లతో మాట్లాడుతుంది:

| పీర్ | ఎలా ఉపయోగిస్తారు |
| --- | --- |
| `auth_error_peer.py` | ఆధునిక పీర్: కఠినమైన 2026-07-28 సర్వర్. దీనితో `WEATHER_TOKEN=let-me-in`, `get_forecast` పనిచేస్తుంది. ఇది లేకపోతే, కాల్ విఫలమవుతుంది; `-32010`. `--guard-discover` ప్రోబ్‌ను కూడా తిరస్కరిస్తుంది. |
| `legacy_peer.py` | ఫ్రీజ్ చేసిన 2025-11-25 సర్వర్. `--discover-error` అది ఎలా సమాధానం ఇస్తుందో నిర్ణయిస్తుంది `server/discover`. |
| `broken_peer.py` | ఎప్పుడూ సమాధానం ఇవ్వని డెడ్ పీర్ (`--mode silent`) లేదా JSON కాని దాన్ని రాస్తుంది (`--mode garbage`). |
| `http_peer.py` | 2025-11-25 ఫ్రీజ్ చేసిన Streamable HTTP సర్వర్; ఇది `server/discover` కు 400, 401 లేదా 403తో సమాధానమిస్తుంది. |

## నడపండి

రిపాజిటరీ రూట్ నుంచి:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ఆశించిన అవుట్‌పుట్. మొదటి లైన్ మీ మెషీన్‌లోని పూర్తి పాత్‌ను చూపిస్తుంది;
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

రన్‌కు సుమారు 10 సెకన్లు పడుతుంది; అందులో ఎక్కువ సమయం Python ప్రాసెస్‌లను ప్రారంభించడానికి వెచ్చించబడుతుంది. ప్రతి నిరీక్షణకు పరిమితి ఉంటుంది
: నిశ్శబ్ద పీర్ల ప్రోబ్ టైమ్‌అవుట్ 0.5 సెకన్లు, డెడ్ పీర్లు
6 సెకన్లలో విఫలమవుతాయి; ప్రతి సందర్భానికి 30 సెకన్ల గడువు ఉంటుంది.

వైర్ ట్రేస్‌లను ఉంచుకోవడానికి, ఒక ఫోల్డర్‌ను పంపండి:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ప్రతి ఫైల్‌లో ప్రతి సందేశానికి ఒక JSON ఆబ్జెక్ట్ ఉంటుంది; అందులో `seq`, `dir`
(`client->server` లేదా `server->client`)ఉంటుంది; HTTP సందర్భాల్లో HTTP స్థితి కూడా ఉంటుంది,
మరియు JSON-RPC `message`. C# ట్రేస్‌లను కమిట్ చేయరు, ఎందుకంటే ప్రతి రన్
అదే వాస్తవాలను తనిఖీ చేస్తుంది. పూర్తయ్యాక ఫోల్డర్‌ను తొలగించండి.

## వైర్‌ను ఎలా రికార్డ్ చేస్తారు

SDK మీ కోసం వైర్‌ను లాగ్ చేయదు, కాబట్టి క్లయింట్ దిగువన ల్యాబ్ దాన్ని రికార్డ్ చేస్తుంది:

- **stdio.** `RecordingClientTransport` ను ర్యాప్ చేస్తుంది `StdioClientTransport`. ఇది
  ప్రతి `JsonRpcMessage` క్లయింట్ పంపే సందేశాన్ని, SDK
  తిరిగి చదివే ప్రతి సందేశాన్ని రికార్డ్ చేస్తుంది.
- **HTTP.** `RecordingHandler`, ఒక `DelegatingHandler` పై `HttpClient` ను
  `HttpClientTransport` ఉపయోగించి, ప్రతి అభ్యర్థన బాడీని, ప్రతిస్పందన
  స్థితి, బాడీని రికార్డ్ చేస్తుంది.

`ProveRevision` ఆపై ఆ సందేశాల ఆధారంగానే యుగాన్ని నిర్ణయిస్తుంది. విజయవంతమైన
`initialize` పాత విధానాన్ని నిరూపిస్తుంది. విజయవంతమైన `server/discover`, దాని తర్వాత కేవలం
ను మోసుకెళ్లే అభ్యర్థనలు మాత్రమే `io.modelcontextprotocol/protocolVersion` ను `_meta`,
ఆధునిక విధానాన్ని నిరూపిస్తాయి. మిగతావన్నీ నిరూపితం కానివే.

ఆధునిక ట్రేస్, సంక్షిప్తంగా. ఎలాంటి `initialize` బయటకు వెళ్లదు; ప్రతి అభ్యర్థనలో
సంస్కరణ ఉంటుంది:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

దీనికి వ్యతిరేకంగా ఉన్న ఫాల్‌బ్యాక్ ట్రేస్ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ప్రతి తనిఖీ ఏమి నిరూపిస్తుంది

లోని నియమాలు **బోల్డ్‌లోని** స్పెసిఫికేషన్ నుంచి యథాతథంగా ఉటంకించబడ్డాయి. ఇలా గుర్తించిన వరుసలు *ఆచరణాత్మకమైనవి* ఈ
ల్యాబ్‌కు చెందిన ఇంజినీరింగ్ ఎంపికలు; స్పెసిఫికేషన్ అవసరాలు కావు.

| తనిఖీ | అది నిరూపించేది | నియమం |
| --- | --- | --- |
| 1. ఆధునిక పీర్, `initialize` | లేకుండా `ProtocolVersion` ఉంచినప్పుడు `null`, క్లయింట్ 2026-07-28ను దీనితో చర్చించి అంగీకరిస్తుంది `auth_error_peer.py`. వైర్‌లో ఖచ్చితంగా `server/discover`, `tools/list`, `tools/call`ఉంటుంది. ప్రతి అభ్యర్థనలో సంస్కరణ `_meta`. `structuredContent` సరిపోతుంది `outputSchema`, మరియు `RequireModern` విజయవంతమవుతుంది. | రెండు యుగాలకూ మద్దతిచ్చే క్లయింట్ **చేయాలి** దీనితో ప్రోబ్ చేయడం `server/discover` ఇతర అభ్యర్థనలకంటే ముందు ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. పాత పీర్‌కు ఫాల్‌బ్యాక్ | `-32601`, `-32602`, మరియు `-32000` ప్రోబ్‌పై వచ్చినప్పుడు, రెండూ `initialize`. `NegotiatedProtocolVersion` అని `2025-11-25`, `get_forecast` ఇంకా పనిచేస్తుంది, `ProveRevision` పాత విధానం అని చెబుతుంది, మరియు `RequireModern` విసురుతుంది `SilentDowngradeException`ఖాళీ `{}` డిస్కవర్ ఫలితం `JsonException` ను విసురుతుంది; `initialize`. | ను పంపదు **ఫాల్‌బ్యాక్** కేవలం ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పై మాత్రమే ఆధారపడకూడదు ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. పిన్ చేసిన క్లయింట్ డౌన్‌గ్రేడ్‌ను తిరస్కరిస్తుంది | తో `ProtocolVersion = "2026-07-28"`, క్లయింట్ `McpException` ("అభ్యర్థించిన ప్రోటోకాల్ వెర్షన్ '2026-07-28'కు మద్దతు లేదు") ప్రోబ్ తర్వాత, `initialize`కు ముందు విసురుతుంది. వైర్‌లో కేవలం `server/discover`మాత్రమే ఉంటుంది; నిరూపణ జరగదు. | ఆధునిక విధానానికే పరిమితమైన క్లయింట్ **చేయాలి** ముందుగా ప్రోబ్ చేయడం; అప్పుడు అది నిర్ణీతంగా విఫలమై, "వినియోగదారుకు చర్య తీసుకోదగిన లోపాన్ని చూపిస్తుంది" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. నిశ్శబ్ద, డెడ్ పీర్లకు కాల పరిమితి ఉంటుంది | ప్రోబ్‌ను పట్టించుకోని పీర్‌కు `notifications/cancelled` 0.5 సెకన్ల `DiscoverProbeTimeout`తర్వాత `initialize`వస్తుంది; ఆపై `McpException`వస్తుంది; చివరికి 2025-11-25పై ముగుస్తుంది. పిన్ చేసినప్పుడు, అదే పీర్ `TimeoutException` తో విఫలమవుతుంది. నిశ్శబ్దంగా ఉండే లేదా చెత్త డేటా రాసే డెడ్ పీర్ 6 సెకన్లలోపు విఫలమవుతుంది; దాని ట్రేస్ నిరూపితం కానిదిగానే ఉంటుంది. | పాత సర్వర్లు "అమలు-నిర్వచిత లోపాలను" ఇస్తాయి (సాధారణంగా `-32601` లేదా `-32602`) అస్సలు ఇవ్వకపోవచ్చు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-సెకన్ల పరిమితి *ఆచరణాత్మకమైనది*. |
| 5. ప్రమాణీకరణ ఎప్పుడూ యుగాన్ని ఎంచుకోదు | HTTPలో, ప్రోబ్‌పై 401, 403 వస్తే `HttpRequestException`ను విసురుతుంది; కేవలం `server/discover` మాత్రమే బయటకు వెళ్తుంది. ఖాళీ 400 వస్తే 2025-11-25కు ఫాల్‌బ్యాక్ అవుతుంది; పిన్ చేసిన క్లయింట్ దాన్ని తిరస్కరిస్తుంది. stdioలో, SDK ఒక `-32010` ప్రోబ్‌కు `initialize`. `LabPolicy.ConnectAsync` ను పంపడం ద్వారా స్పందిస్తుంది; అది `initialize` వైర్‌కు చేరకముందే అడ్డుకుంటుంది, అయినా `-32601` పీర్‌కు ఫాల్‌బ్యాక్ అయ్యేలా చేస్తుంది. | రెండు యుగాలకు మద్దతిచ్చే క్లయింట్ **చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించి, దానిపై `400 Bad Request` జరిగితే **చేయాలి** బాడీని పరిశీలించడం ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401, 403లు [అనుమతి](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)నుంచి వస్తాయి; వెర్షనింగ్ వల్ల కాదు. దీని తర్వాత ఫాల్‌బ్యాక్‌ను తిరస్కరించడం `-32010` అనేది *ఆచరణాత్మకమైనది*: స్పెసిఫికేషన్ అక్షరార్థం నుంచి ల్యాబ్ ఉద్దేశపూర్వకంగా వైదొలగడం. |
| 6. మద్దతు లేదు అంటే విఫలమైంది కాదు | పాత పీర్‌కు వ్యతిరేకంగా, `resources` మద్దతు లేనిదిగా పరిగణించబడుతుంది, ఎందుకంటే `ServerCapabilities.Resources` అనేది `null`, మరియు `resources/list` బయటకు వెళ్లదు. `get_alerts` మద్దతు లేనిదిగా పరిగణించబడుతుంది, ఎందుకంటే `tools/list` దానిని చేర్చదు; `tools/call` బయటకు వెళ్లదు. టోకెన్ లేని `get_forecast` కాల్ `-32010`తో విఫలమవుతుంది; క్లయింట్ 2026-07-28పైనే ఉండి, ఎలాంటి `initialize`. | *ఆచరణాత్మక నియమం.* మద్దతు లేదు అంటే మరో మార్గాన్ని ఎంచుకోండి. విఫలమైంది అంటే కారణాన్ని పరిశీలించండి. |
| 7. అవుట్‌పుట్ స్కీమా ప్రతికూల సందర్భం | తో `--bad-output`, రెండు పీర్లూ `"temperature_c": "warm"` ను, ఎలాంటి `conditions`. `CallToolAsync` ను తిరిగి ఇస్తాయి; రెండు యుగాల్లోనూ ఆ ఫలితాన్ని ఎలాంటి లోపం లేకుండా తిరిగి ఇస్తుంది. `TryToolAsync` దాన్ని `outputSchema` తో పోల్చి తనిఖీ చేసి, `failed`. | సర్వర్లు **తప్పనిసరిగా** అవుట్‌పుట్ స్కీమాకు అనుగుణమైన నిర్మిత ఫలితాలను తిరిగి ఇవ్వాలి; క్లయింట్లు **చేయాలి** వాటిని ధృవీకరించడం ([టూల్స్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ప్రతి తనిఖీ సరైన కారణంతో విఫలమవుతుంది. ఇందులోని అనుమతి తనిఖీని
`RefusePermissionDowngrade` మరియు స్కీమా తనిఖీని నిలిపివేసినప్పుడు, తనిఖీలు 5, 7
విఫలమయ్యాయి; రన్ కోడ్ 1తో నిష్క్రమించింది:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ఎలా ప్రవర్తిస్తుంది

ఈ ప్రవర్తనలు పై రన్‌ల నుంచి, అలాగే
[`McpClientImpl.cs` v2.4.1లోని](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
వస్తాయి. స్వీయ-పరీక్ష వీటిలో ప్రతిదాన్నీ నిర్ధారిస్తుంది; కాబట్టి SDKలో మార్పు వీటిని మార్చితే
రన్ విఫలమవుతుంది.

- **ప్రోబ్‌పై వచ్చిన ఏ JSON-RPC ఎర్రర్‌కైనా ఫాల్‌బ్యాక్ అవుతుంది,** మినహా `-32020`, `-32021`,
  మరియు `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  అందులో ఇది కూడా ఉంది `-32010`. SDK అనుమతి లోపాన్ని ప్రత్యేకంగా పరిగణించదు;
  అందుకే ల్యాబ్ `ConnectAsync`.
- **HTTP 400, 404లకు ఫాల్‌బ్యాక్ అవుతుంది. ఇతర స్థితి కోడ్‌లకు అలా కాదు**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 లేదా 403 వచ్చినప్పుడు `HttpRequestException`ను చూపిస్తుంది; కాబట్టి HTTPలో SDK
  అనుమతి లోపాన్ని యుగంగా తప్పుగా చదవడాన్ని ఇప్పటికే తిరస్కరిస్తుంది.
- **ప్రోబ్ టైమ్‌అవుట్ అయితే ఫాల్‌బ్యాక్ అవుతుంది**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  క్లయింట్ కూడా పంపుతుంది `notifications/cancelled` ప్రోబ్ కోసం.
- **పిన్ చేసిన క్లయింట్ అయినా ప్రోబ్ చేస్తుంది,** ఆపై విసురుతుంది `McpException` దీనికి ముందు
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  సందేశంలో సర్వర్ "initialize హ్యాండ్‌షేక్ అవసరమయ్యేలా కనిపిస్తోంది" అని చెబుతుంది,
  ప్రోబ్‌ను దీనితో తిరస్కరించినప్పటికీ `-32010`.
  అసలు కారణాన్ని తెలుసుకోవడానికి ట్రేస్‌ను చదవండి.
- **ఖాళీ డిస్కవర్ ఫలితం ఫాల్‌బ్యాక్ సంకేతం కాదు.** `{}` విసురుతుంది
  `JsonException` ఎందుకంటే అవసరమైన `DiscoverResult` సభ్యాలు లేరు. ఈ
  పాఠంలోని stdio పట్టిక, "ఫలితం ఇది కానప్పుడు `DiscoverResult`"
  దాన్ని పాత విధానంగా పరిగణిస్తుంది; Python ల్యాబ్ ఫాల్‌బ్యాక్ అవుతుంది. C# క్లయింట్ మాత్రం స్పష్టంగా విఫలమవుతుంది.
- **క్లయింట్ ధృవీకరించదు `structuredContent`.** `CallToolAsync`
  లోపం లేకుండానే సమస్యలను కలిగించే కంటెంట్‌ను అందిస్తుంది `outputSchema` లోపం లేకుండా. దాన్ని ధృవీకరించండి
  మీరే, ఎందుకంటే `TryToolAsync` అలా చేస్తుంది.
- **JSON కాని పంక్తులను stdio రీడర్ విస్మరిస్తుంది**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  అర్థంలేని డేటాను రాసే పీర్, మౌనంగా ఉండే పీర్‌లాగే కనిపిస్తుంది; రికార్డర్
  పార్సర్‌కు ఎగువన ఉండటం వల్ల ఆ పంక్తులను చూడలేదు.

`SchemaCheck` లో `LabPolicy.cs` ల్యాబ్ స్కీమాలు ఉపయోగించే కీలకపదాలను మాత్రమే కవర్ చేస్తుంది:
`type`, `enum`, `required`, `properties`, `items`, మరియు `false` స్కీమా.
ప్రొడక్షన్‌లో, పూర్తి JSON Schema 2020-12 వాలిడేటర్‌ను ఉపయోగించండి.

## ధృవీకరించబడనివి

ఈ సందర్భాలు పరీక్షించబడలేదు. కాబట్టి, ఈ README వాటి గురించి ఎలాంటి హామీ ఇవ్వదు; దాని వాదనలు
SDK సోర్స్‌లో ఉన్నదానికే పరిమితం:

- **`-32022` పరస్పరం అనుకూలమైన వెర్షన్ ఉన్నప్పుడు లేదా అలాంటి వెర్షన్ ఏదీ లేనప్పుడు.** స్థిరంగా ఉంచిన
  పీర్‌లు ఒక ఆధునిక వెర్షన్‌కు మాత్రమే మద్దతు ఇస్తాయి కాబట్టి, అవి SDK యొక్క
  మళ్లీ ప్రయత్నించే మార్గాన్ని ప్రారంభించలేవు
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` మరియు `-32021` ప్రోబ్‌లో.** వాటిని ఏ స్థిర పీర్ కూడా పంపదు.
  సోర్స్ రెండింటినీ ఫాల్‌బ్యాక్ లేకుండా మళ్లీ త్రో చేస్తుంది
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, రీడైరెక్ట్‌లు, HTTP టైమ్‌అవుట్‌లు.** `http_peer.py` మాత్రమే
  400, 401, 403లకు సమాధానమిస్తుంది.
- **Linux మరియు macOS.** స్వీయ-పరీక్ష Windowsలో మాత్రమే ఉత్తీర్ణమైంది. CI దీన్ని
  `ubuntu-24.04`లో నడుపుతుంది; ఈ ప్రాజెక్ట్‌లో అది ఇంకా గమనించబడలేదు.
- **కోల్డ్ స్టార్ట్‌లు.** సమాధానం ఇచ్చే పీర్‌లకు 10-సెకన్ల
  `DiscoverProbeTimeout`ఇస్తారు; [C# కార్డ్](../../cards/csharp.md) సూచించినట్లుగా.
  లోడ్‌లో ఉన్న బిల్డ్ ఏజెంట్‌పై స్వీయ-పరీక్షను ఇంకా కొలవలేదు.
- **OAuth మరియు `subscriptions/listen`.** ల్యాబ్ ఈ రెండింటినీ కవర్ చేయదు.

తిరిగి వెళ్ళండి [పాఠం యొక్క అవలోకనానికి](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->