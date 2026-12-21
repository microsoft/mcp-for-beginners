# C உடன் நவம்பர் peer-ஐ இடம்பெயர்த்தல்# SDK

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

பழைய மற்றும் புதிய MCP peer-களை அதே உறைந்த நிலையில் இயக்கி,
[Python தீர்வில்](../python/README.md) உள்ள அதிகாரப்பூர்வ C# SDK,
`ModelContextProtocol` 2.4.1 ஆகியவற்றைப் பயன்படுத்தி, எந்தப் பதிப்பு இயங்கியது என்பதை wire-இலிருந்து நிரூபிக்கிறது. படிக்கவும்
முதலில் [பாடத்தின் மேலோட்டம்](../../README.md) மற்றும் [C# அட்டையை](../../cards/csharp.md)
படிக்கவும்.

C-க்கான சுயச் சோதனை,# Python சோதனைகள் பதிலளிக்கும் அதே கேள்விகளுக்குப் பதிலளிக்கிறது
Python-க்காக:

- கிளையண்ட் 2026-07-28-ஐ `initialize` handshake இன்றியே அடைகிறதா?
- நீங்கள் அனுமதித்தால் மட்டுமே அது 2025-11-25-க்கு மீள்கிறதா?
- அமைதியான downgrade தெளிவாகத் தோல்வியடைகிறதா?
- "ஆதரிக்கப்படாதது" மற்றும் "தோல்வியடைந்தது" தனித்தனியாகக் கையாளப்படுகிறதா?

## முன்தேவைகள்

- **.NET SDK 10.0.404.** திட்டத்தின் இலக்கு `net10.0`.
- **Python 3.10 அல்லது அதற்குப் பிந்தைய பதிப்பு** உங்கள் `PATH` இயக்கச் சூழலில் `python`. CI 3.13.17-ஐப் பயன்படுத்துகிறது. இந்த
  peer-கள் Python-இன் நிலையான நூலகத்தை மட்டுமே பயன்படுத்துகின்றன; எனவே எதையும் நிறுவ வேண்டியதில்லை
  வேறொரு interpreter-ஐப் பயன்படுத்த, அமைக்கவும் `PYTHON` சூழல் மாறியை,
  எடுத்துக்காட்டாக `$env:PYTHON = "py"`.

ஒரே NuGet தொகுப்பு `ModelContextProtocol` 2.4.1. அதன் பிறகு `dotnet restore`,
சுயச் சோதனைக்கு இணைய இணைப்பு தேவையில்லை: ஒவ்வொரு peer-உம் உங்கள் கணினியிலேயே இயங்கும்; HTTP
peer கேட்கும் முகவரி `127.0.0.1`.

## இந்தக் கோப்புறையில் என்ன உள்ளது

| கோப்பு | பங்கு |
| --- | --- |
| `MigrationLab.csproj` | கன்சோல் செயலி. எச்சரிக்கைகளைப் பிழைகளாகக் கருதுகிறது. |
| `Program.cs` | நுழைவுப் புள்ளி. சுயச் சோதனையை இயக்குகிறது. `--trace-dir <folder>` ஒவ்வொரு சூழலுக்கும் ஒரு JSON Lines தடத்தையும் எழுதுகிறது. |
| `SelfTest.cs` | ஏழு சோதனைகள். ஒவ்வொன்றுக்கும் `PASS` அல்லது `FAIL` என அச்சிட்டு, ஏதேனும் சோதனை தோல்வியடைந்தால் குறியீடு 1-உடன் வெளியேறுகிறது. |
| `LabPolicy.cs` | SDK-க்கு மேலாக ஆய்வகத்தின் விதிகள்: `ProveRevision`, தடக் காவல், `RequireModern` மற்றும் ஒரு சிறிய `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, மேலும் ஒரு சிறிய `outputSchema` சரிபார்ப்பி. |
| `Wire.cs` | பதிவாளர்களும் peer தொடக்கிகளும். |

peer-கள் நகலெடுக்கப்படுவதில்லை. சுயச் சோதனை உறையவைக்கப்பட்ட peer-களை இதில் தொடங்குகிறது
[`../python`](../python/README.md) உடன் `python`, எனவே ஒவ்வொரு மொழியும்
அதே bytes-ஐப் பயன்படுத்துகிறது:

| Peer | பயன்பாடு |
| --- | --- |
| `auth_error_peer.py` | நவீன peer: கடுமையான 2026-07-28 சேவையகம். இதனுடன் `WEATHER_TOKEN=let-me-in`, `get_forecast` வேலை செய்கிறது. இது இல்லாமல், அழைப்பு தோல்வியடைகிறது; `-32010`. `--guard-discover` சோதனைக்கான probe-ஐயும் நிராகரிக்கிறது. |
| `legacy_peer.py` | உறையவைக்கப்பட்ட 2025-11-25 சேவையகம். `--discover-error` அது எவ்வாறு பதிலளிக்கிறது என்பதைத் தீர்மானிக்கிறது `server/discover`. |
| `broken_peer.py` | ஒருபோதும் பதிலளிக்காத செயலிழந்த peer (`--mode silent`) அல்லது JSON அல்லாததை எழுதுகிறது (`--mode garbage`). |
| `http_peer.py` | 400, 401, அல்லது 403 உடன் பதிலளிக்கும் உறையவைக்கப்பட்ட 2025-11-25 Streamable HTTP சேவையகம். `server/discover` உடன் |

## இயக்குதல்

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

எதிர்பார்க்கப்படும் வெளியீடு. முதல் வரி உங்கள் கணினியில் உள்ள முழுப் பாதையைக் காட்டும்;
நேரங்கள் மாறுபடும்:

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

இயக்கம் சுமார் 10 விநாடிகள் எடுக்கும்; பெரும்பாலும் Python செயல்முறைகளைத் தொடங்குவதால். ஒவ்வொரு காத்திருப்புக்கும்
வரம்பு உண்டு: அமைதியான peer-களுக்கு 0.5-விநாடி probe காலக்கெடு உண்டு; செயலிழந்த peer-கள்
6 விநாடிகளுக்குள் தோல்வியடையும்; ஒவ்வொரு சூழலுக்கும் 30-விநாடி காலக்கெடு உண்டு.

wire தடங்களைப் பாதுகாக்க, ஒரு கோப்புறையைக் கொடுக்கவும்:

```powershell
dotnet run --no-build -- --trace-dir traces
```

ஒவ்வொரு கோப்பிலும் ஒரு செய்திக்கான ஒரு JSON பொருள் இருக்கும்; இதில் `seq`, `dir`
(`client->server` அல்லது `server->client`), HTTP சூழல்களுக்கான HTTP நிலைக் குறியீடு,
மற்றும் JSON-RPC `message`. C# தடங்கள் commit செய்யப்படுவதில்லை; ஏனெனில் ஒவ்வொரு இயக்கமும்
அதே உண்மைகளைச் சரிபார்க்கிறது. முடித்ததும் கோப்புறையை நீக்கவும்.

## wire எவ்வாறு பதிவு செய்யப்படுகிறது

SDK wire-ஐத் தானாகப் பதிவு செய்யாது; எனவே ஆய்வகம் கிளையண்டுக்குக் கீழே இதைப் பதிவு செய்கிறது:

- **stdio.** `RecordingClientTransport` என்பதைச் சுற்றி wrapper அமைக்கிறது `StdioClientTransport`. அது
  ஒவ்வொரு `JsonRpcMessage` கிளையண்ட் அனுப்பும் செய்தியையும், SDK
  திரும்பப் படிக்கும் ஒவ்வொரு செய்தியையும் பதிவு செய்கிறது.
- **HTTP.** `RecordingHandler`, ஒரு `DelegatingHandler` மீது `HttpClient` பயன்படுத்தும்
  `HttpClientTransport` ஒவ்வொரு கோரிக்கை body-யையும் பதிலின்
  நிலையும் body-யையும் பதிவு செய்கிறது.

`ProveRevision` பிறகு, அந்தச் செய்திகளை மட்டும் கொண்டு எந்தக் காலகட்டம் என்பதைத் தீர்மானிக்கிறது. வெற்றிகரமான
`initialize` மரபுவழிப் பயன்பாட்டை நிரூபிக்கிறது. வெற்றிகரமான `server/discover`, அதைத் தொடர்ந்து
கொண்ட கோரிக்கைகள் மட்டுமே `io.modelcontextprotocol/protocolVersion` உள்ளே `_meta`,
நவீனப் பயன்பாட்டை நிரூபிக்கின்றன. மற்ற எதுவும் நிரூபிக்கப்படாததாகும்.

நவீன தடத்தின் சுருக்கம். எதுவும் `initialize` அனுப்பப்படவில்லை; ஒவ்வொரு கோரிக்கையும்
பதிப்பைச் சுமக்கிறது:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

இதற்கு எதிரான மீள்நிலைத் தடம் `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ஒவ்வொரு சோதனையும் எதை நிரூபிக்கிறது

உள்ள விதிகள் **தடித்த எழுத்தில் உள்ளவை** குறிப்பீட்டை மேற்கோள் காட்டுகின்றன. எனக் குறிக்கப்பட்ட வரிகள் *நடைமுறை* இந்த
ஆய்வகத்தின் பொறியியல் தேர்வுகள்; குறிப்பீட்டின் தேவைகள் அல்ல.

| சோதனை | அது நிரூபிப்பது | விதி |
| --- | --- | --- |
| 1. நவீன peer; `initialize` | இல்லை `ProtocolVersion` நீக்கப்பட்ட நிலையில் `null`, கிளையண்ட் 2026-07-28-ஐ இதனுடன் பேச்சுவார்த்தை செய்து ஒப்புக்கொள்கிறது `auth_error_peer.py`. wire துல்லியமாக `server/discover`, `tools/list`, `tools/call`ஆகும். ஒவ்வொரு கோரிக்கையிலும் பதிப்பு `_meta`. `structuredContent` பொருந்துகிறது `outputSchema`, மேலும் `RequireModern` தேர்ச்சி பெறுகிறது. | இரு காலகட்டங்களையும் ஆதரிக்கும் கிளையண்ட் **வேண்டும்** இதனுடன் probe செய்ய `server/discover` வேறு எந்தக் கோரிக்கைக்கும் முன்பாக ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. பழைய peer-க்கு மீள்கிறது | `-32601`, `-32602`, மற்றும் `-32000` probe-இல் ஏற்படும் இரண்டும் `initialize`. `NegotiatedProtocolVersion` எனக் குறிக்கப்படுகின்றன `2025-11-25`, `get_forecast` இன்னும் செயல்படுகிறது, `ProveRevision` மரபுவழிப் பயன்பாடு எனக் கூறுகிறது; மேலும் `RequireModern` எறிகிறது `SilentDowngradeException`. வெற்று `{}` கண்டறிதல் முடிவு `JsonException` எறிந்து, எந்த `initialize`. | யையும் அனுப்பாது **மீள்நிலை** ஒரு குறிப்பிட்ட பிழைக் குறியீட்டுடன் மட்டும் இணைக்கப்படக் கூடாது ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. பதிப்பை நிர்ணயித்த கிளையண்ட் downgrade-ஐ மறுக்கிறது | உடன் `ProtocolVersion = "2026-07-28"`, கிளையண்ட் எறிகிறது `McpException` ("கோரிய நெறிமுறைப் பதிப்பு '2026-07-28'-ஐ ஆதரிக்கவில்லை") probe-க்குப் பிறகும், `initialize`க்கு முன்பும். wire-இல் இருப்பவை `server/discover`மட்டுமே; ஆதாரம் நிரூபிக்கப்படாதது. | நவீனப் பதிப்பை மட்டுமே பயன்படுத்தும் கிளையண்ட் **வேண்டும்** முதலில் probe செய்து, தீர்மானமான முறையில் தோல்வியடைந்து, "பயனருக்கு நடவடிக்கை எடுக்க உதவும் பிழையை வெளிப்படுத்த" ([பதிப்பாக்கம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. அமைதியான மற்றும் செயலிழந்த peer-களுக்குக் காலவரம்பு உண்டு | probe-ஐப் புறக்கணிக்கும் peer, `notifications/cancelled` 0.5-விநாடி `DiscoverProbeTimeout`க்குப் பிறகு `initialize`எனப் பதிலளித்து, 2025-11-25-இல் முடிகிறது. பதிப்பை நிர்ணயித்தால், அதே peer `McpException`உடன் தோல்வியடைகிறது. அமைதியாக இருக்கும் அல்லது தவறான தரவை எழுதும் செயலிழந்த peer, `TimeoutException` 6 விநாடிகளுக்குள் தோல்வியடைகிறது; அதன் தடம் நிரூபிக்கப்படாததாகவே இருக்கும். | மரபுவழிச் சேவையகங்கள் பதிலளிப்பது "செயலாக்கம் வரையறுக்கும் பிழைகளுடன்; (பொதுவாக `-32601` அல்லது `-32602`) அல்லது பதிலளிக்காமலேயே" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-விநாடி வரம்பு *நடைமுறை*. |
| 5. அங்கீகாரம் ஒரு காலகட்டத்தையும் தேர்ந்தெடுக்காது | HTTP வழியாக, probe-இல் 401 மற்றும் 403 வந்தால் `HttpRequestException`எறியப்படும்; `server/discover` மட்டுமே அனுப்பப்படும். வெற்று 400 வந்தால் 2025-11-25-க்கு மீள்கிறது; பதிப்பை நிர்ணயித்த கிளையண்ட் அதை மறுக்கிறது. stdio வழியாக, SDK ஒரு `-32010` probe-க்கு பதிலாக அனுப்புகிறது `initialize`. `LabPolicy.ConnectAsync` wire-ஐ அடைவதற்கு முன்பே தடுக்கும்; ஆனாலும் ஒரு `initialize` peer-ஐ மீள அனுமதிக்கிறது `-32601` . | இரு காலகட்டங்களையும் ஆதரிக்கும் கிளையண்ட் **லாம்** முதலில் நவீனக் கோரிக்கையை முயற்சி செய்து, அதன் போது `400 Bad Request` அதை **வேண்டும்** body-ஐ ஆய்வு செய்ய ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 மற்றும் 403 வருவது [அங்கீகாரத்திலிருந்து](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization); பதிப்பாக்கத்திலிருந்து அல்ல. இதற்குப் பிறகு மீள மறுப்பது `-32010` ஆகும் *நடைமுறை*: குறிப்பீட்டின் சொற்சொறான விதியிலிருந்து ஆய்வகம் திட்டமிட்டே விலகுவது. |
| 6. ஆதரிக்கப்படாதது என்பது தோல்வியடைந்தது அல்ல | பழைய peer-க்கு எதிராக, `resources` ஆதரிக்கப்படாதது; ஏனெனில் `ServerCapabilities.Resources` ஆகும் `null`; மேலும் எந்த `resources/list` யும் அனுப்பப்படுவதில்லை. `get_alerts` ஆதரிக்கப்படாதது; ஏனெனில் `tools/list` அதில் அது இல்லை; மேலும் எந்த `tools/call` யும் அனுப்பப்படுவதில்லை. இந்த `get_forecast` token இல்லாத அழைப்பு தோல்வியடைகிறது; `-32010`உடன்; மேலும் கிளையண்ட் 2026-07-28-இலேயே இருந்து, எந்த `initialize`. | *யும் இல்லை.* நடைமுறை. ஆதரிக்கப்படாதது என்றால் வேறு வழியைத் தேர்ந்தெடு. தோல்வியடைந்தது என்றால் விசாரி. |
| 7. வெளியீட்டுத் திட்டவடிவத்தின் எதிர்மறைச் சோதனை | உடன் `--bad-output`, இரு peer-களும் திருப்புவது `"temperature_c": "warm"` மற்றும் எந்த `conditions`. `CallToolAsync` யும் இல்லை. இரு காலகட்டங்களிலும் அந்த முடிவை எந்தப் பிழையும் இன்றி திருப்புகிறது. `TryToolAsync` அதை இதனுடன் சரிபார்க்கிறது `outputSchema` எனத் தெரிவிக்கிறது `failed`. | சேவையகங்கள் **கட்டாயம்** வெளியீட்டுத் திட்டவடிவத்துக்கு இணங்கும் கட்டமைக்கப்பட்ட முடிவுகளைத் திருப்ப வேண்டும்; மேலும் கிளையண்டுகள் **வேண்டும்** அவற்றைச் சரிபார்க்க ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

ஒவ்வொரு சோதனையும் சரியான காரணத்திற்காகத் தோல்வியடைகிறது. இதில் அனுமதிச் சோதனையும்
`RefusePermissionDowngrade` திட்டவடிவச் சோதனையும் முடக்கப்பட்டபோது, 5 மற்றும் 7 ஆகிய சோதனைகள்
தோல்வியடைந்து, இயக்கம் குறியீடு 1-உடன் வெளியேறியது:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 என்ன செய்கிறது

இந்த நடத்தைகள் மேலுள்ள இயக்கங்களிலிருந்தும்,
[`McpClientImpl.cs` v2.4.1-இல் உள்ள](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
இருந்தும் வருகின்றன. சுயச் சோதனை ஒவ்வொன்றையும் உறுதிப்படுத்துகிறது; ஆகவே அவற்றை மாற்றும் SDK மாற்றம்
இயக்கத்தைத் தோல்வியடையச் செய்யும்.

- **probe-இல் வரும் எந்த JSON-RPC பிழையும் மீளச் செய்கிறது,** இவற்றைத் தவிர `-32020`, `-32021`,
  மற்றும் `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  அதில் `-32010`உள்ளடங்கும். SDK அனுமதிப் பிழையைத் தனித்துவமாகக் கையாளாது;
  அதனால்தான் ஆய்வகம் wrapper செய்கிறது `ConnectAsync`.
- **HTTP 400 மற்றும் 404 மீளச் செய்கின்றன. மற்ற நிலைகள் அவ்வாறு செய்வதில்லை**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 அல்லது 403, `HttpRequestException`என வெளிப்படுகிறது; எனவே HTTP வழியாக SDK
  அனுமதிப் பிழையை காலகட்டமாகக் கருதுவதை ஏற்கெனவே மறுக்கிறது.
- **probe காலாவதியானால் மீளச் செய்கிறது**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  கிளையண்ட் இதையும் அனுப்புகிறது `notifications/cancelled` probe-க்காக.
- **பதிப்பை நிர்ணயித்த கிளையண்ட் ஆனாலும் probe செய்கிறது,** பிறகு எறிகிறது `McpException` க்கு முன்
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  செய்தியில் சேவையகம் "initialize handshake-ஐக் கோருவதாகத் தெரிகிறது" என்று கூறுகிறது;
  probe மறுக்கப்பட்டிருந்தாலும் `-32010`. உண்மையான காரணத்தைக் கண்டறிய
  தடத்தைப் படிக்கவும்.
- **வெற்று discover முடிவு மீள்நிலைச் சைகை அல்ல.** `{}` எறிகிறது
  `JsonException` தேவையான `DiscoverResult` உறுப்புகள் விடுபட்டுள்ளதால். பாடத்தின்
  stdio அட்டவணை, "இல்லாத முடிவு `DiscoverResult`" என்பதை
  மரபுவழிப் பயன்பாடாகக் கருதுகிறது; Python ஆய்வகம் மீள்கிறது. C# கிளையண்டோ தெளிவாகத் தோல்வியடைகிறது.
- **கிளையன்ட் சரிபார்ப்பதில்லை `structuredContent`.** `CallToolAsync`
  ஐ மீறும் உள்ளடக்கத்தைத் திருப்பி அளிக்கிறது `outputSchema` பிழையின்றி.
  நீங்களே சரிபார்க்கவும்; `TryToolAsync` செய்கிறது.
- **JSON அல்லாத வரிகளை stdio வாசிப்பான் நீக்கிவிடுகிறது**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  தவறான தரவை எழுதும் ஒரு peer, அமைதியாக இருக்கும் peer போலவே தோன்றும்; மேலும் பதிவுக் கருவி
  அந்த வரிகளைப் பார்க்க முடியாது, ஏனெனில் அது parser-க்கு மேலே அமைந்துள்ளது.

`SchemaCheck` இல் `LabPolicy.cs` ஆய்வகத்தின் ஸ்கீமாக்கள் பயன்படுத்தும் முக்கியச்சொற்களை மட்டுமே உள்ளடக்குகிறது:
`type`, `enum`, `required`, `properties`, `items`, மற்றும் `false` ஸ்கீமா.
உற்பத்திச் சூழலில், முழுமையான JSON Schema 2020-12 சரிபார்ப்பியைப் பயன்படுத்தவும்.

## சரிபார்க்கப்படாதவை

இந்த நிலைகள் சோதிக்கப்படவில்லை; எனவே, இந்த README அவற்றைப் பற்றி எந்தக் கூற்றையும் முன்வைக்கவில்லை. அது கூறுவது
SDK மூலக் குறியீடு சொல்வதை மட்டுமே:

- **`-32022` பரஸ்பரம் பொருந்தும் பதிப்புடன் அல்லது அத்தகைய பதிப்பு எதுவுமின்றி.** நிலையான
  peer-கள் ஒரே ஒரு நவீன பதிப்பை மட்டுமே ஆதரிப்பதால், SDK-இன்
  மீண்டும் முயற்சிக்கும் பாதையைத் தூண்ட முடியாது
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` மற்றும் `-32021` சோதனையில்.** நிலையான peer எதுவும் அவற்றை அனுப்புவதில்லை. மூலக் குறியீடு
  மாற்று வழியின்றி இரண்டையும் மீண்டும் எழுப்புகிறது
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, திருப்பிவிடல்கள் மற்றும் HTTP நேரமுடிவுகள்.** `http_peer.py` மட்டுமே
  400, 401, 403 ஆகியவற்றுக்குப் பதிலளிக்கிறது.
- **Linux மற்றும் macOS.** சுய-சோதனை Windows-இல் மட்டுமே வெற்றியடைந்தது. CI அதை
  `ubuntu-24.04`இல் இயக்குகிறது; இந்தத் திட்டத்தில் அது இதுவரை கவனிக்கப்படவில்லை.
- **குளிர் தொடக்கங்கள்.** பதிலளிக்கும் peer-களுக்கு 10 வினாடி
  `DiscoverProbeTimeout`என்று, [C# அட்டை](../../cards/csharp.md) குறிப்பிடுகிறது.
  சுமையுள்ள உருவாக்க முகவரில் சுய-சோதனை அளவிடப்படவில்லை.
- **OAuth மற்றும் `subscriptions/listen`.** ஆய்வகம் இவற்றில் எதையும் உள்ளடக்கவில்லை.

திரும்பிச் செல்லவும் [பாடத்தின் மேலோட்டப் பார்வைக்கு](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->