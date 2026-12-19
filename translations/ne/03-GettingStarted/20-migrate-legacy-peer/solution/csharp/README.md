# C प्रयोग गरेर नोभेम्बरको peer माइग्रेट गर्नुहोस्# SDK

> यो पाठले लक्ष्य राखेको छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

उही स्थिर पुरानो र नयाँ MCP peer चलाउनुहोस्, जसरी
[Python समाधान](../python/README.md) आधिकारिक C# SDK सँग,
`ModelContextProtocol` 2.4.1, र कुन revision चलेको थियो भनेर wire बाट प्रमाणित गर्नुहोस्। पढ्नुहोस्
पहिले [पाठको सारांश](../../README.md) र [C# कार्ड](../../cards/csharp.md)
।

C का लागि self-test ले उही प्रश्नहरूको जवाफ दिन्छ# जसको जवाफ Python परीक्षणहरूले दिन्छन्
Python का लागि:

- के client ले कुनै `initialize` handshake बिना 2026-07-28 सम्म पुग्छ?
- के तपाईंले अनुमति दिएमा मात्र यसले 2025-11-25 मा फर्कन्छ?
- के चुपचाप गरिएको downgrade स्पष्ट रूपमा असफल हुन्छ?
- के "unsupported" र "failed" लाई छुट्टाछुट्टै राखिन्छ?

## पूर्वापेक्षाहरू

- **.NET SDK 10.0.404.** यो project ले लक्ष्य राख्छ `net10.0`.
- **Python 3.10 वा त्यसपछिको संस्करण** तपाईंको `PATH` मा `python`। CI ले 3.13.17 प्रयोग गर्छ।
  peer हरूले Python को standard library मात्र प्रयोग गर्छन्, त्यसैले केही स्थापना गर्नुपर्दैन
  pip प्रयोग गरेर। अर्को interpreter प्रयोग गर्न, सेट गर्नुहोस् `PYTHON` environment variable,
  उदाहरणका लागि `$env:PYTHON = "py"`.

एक मात्र NuGet package हो `ModelContextProtocol` 2.4.1। `dotnet restore`,
self-test लाई नेटवर्क आवश्यक पर्दैन: हरेक peer तपाईंको मेसिनमै चल्छ र HTTP
peer ले सुन्छ `127.0.0.1`.

## यो फोल्डरमा के छ

| फाइल | भूमिका |
| --- | --- |
| `MigrationLab.csproj` | Console app। चेतावनीलाई त्रुटि मान्छ। |
| `Program.cs` | प्रवेश बिन्दु। Self-test चलाउँछ। `--trace-dir <folder>` प्रत्येक परिदृश्यका लागि एउटा JSON Lines trace पनि लेख्छ। |
| `SelfTest.cs` | सातवटा जाँच। प्रत्येकका लागि `PASS` वा `FAIL` छाप्छ र कुनै जाँच असफल भए code 1 सहित बाहिरिन्छ। |
| `LabPolicy.cs` | SDK माथि लागू गरिएका प्रयोगशालाका नियमहरू: `ProveRevision`, trace `RequireModern` गार्ड, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`र एउटा सानो `outputSchema` checker। |
| `Wire.cs` | रेकर्डरहरू र peer सुरु गर्ने launchers। |

peer हरू प्रतिलिपि गरिँदैनन्। Self-test ले स्थिर peer हरू सुरु गर्छ
[`../python`](../python/README.md) भित्र `python`सँग, त्यसैले हरेक भाषाले
उही bytes सँग कुरा गर्छ:

| Peer | प्रयोग |
| --- | --- |
| `auth_error_peer.py` | आधुनिक peer: कडा नियम भएको 2026-07-28 server। `WEATHER_TOKEN=let-me-in`, `get_forecast` काम गर्छ। यो नभएमा call `-32010`. `--guard-discover` जाँच पनि अस्वीकार गर्छ। |
| `legacy_peer.py` | स्थिर 2025-11-25 server। `--discover-error` यसले कसरी जवाफ दिने भनेर `server/discover`. |
| `broken_peer.py` | कहिल्यै जवाफ नदिने बन्द peer (`--mode silent`) वा गैर-JSON लेख्ने (`--mode garbage`). |
| `http_peer.py` | स्थिर 2025-11-25 Streamable HTTP server, जसले जवाफ दिन्छ `server/discover` 400, 401, वा 403 सहित। |

## चलाउनुहोस्

repository को मूल फोल्डरबाट:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

अपेक्षित output। पहिलो पङ्क्तिले तपाईंको मेसिनको पूरा path देखाउँछ, र
समय फरक हुन सक्छ:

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

चल्न करिब १० सेकेन्ड लाग्छ, जसको धेरैजसो समय Python process सुरु गर्न लाग्छ। प्रत्येक पर्खाइ
को समयसीमा तोकिएको छ: मौन peer हरूको probe timeout 0.5 सेकेन्ड हुन्छ, बन्द peer हरू
६ सेकेन्डभित्र असफल हुन्छन्, र प्रत्येक परिदृश्यको समयसीमा ३० सेकेन्ड हुन्छ।

wire trace राख्न, एउटा फोल्डर दिनुहोस्:

```powershell
dotnet run --no-build -- --trace-dir traces
```

प्रत्येक फाइलमा प्रति सन्देश एउटा JSON object हुन्छ, जसमा `seq`, `dir`
(`client->server` वा `server->client`)हुन्छ, HTTP परिदृश्यहरूमा HTTP status,
र JSON-RPC `message`हुन्छ। C# trace हरू commit गरिँदैनन्, किनभने प्रत्येक run ले
उही तथ्यहरू जाँच्छ। काम सकिएपछि फोल्डर मेटाउनुहोस्।

## wire कसरी रेकर्ड गरिन्छ

SDK ले wire log गर्दैन, त्यसैले प्रयोगशालाले client मुनि यसलाई रेकर्ड गर्छ:

- **stdio.** `RecordingClientTransport` लाई wrapper ले घेर्छ `StdioClientTransport`। यसले
  प्रत्येक `JsonRpcMessage` client ले पठाएको र SDK ले
  फिर्ता पढेको सन्देश रेकर्ड गर्छ।
- **HTTP.** `RecordingHandler`लाई, एउटा `DelegatingHandler` सँग `HttpClient` प्रयोग हुने
  `HttpClientTransport` ले हरेक request body र response
  status तथा body रेकर्ड गर्छ।

`ProveRevision` त्यसपछि ती सन्देशहरूबाट मात्र कुन युग हो भनी निर्णय गर्छ। सफल
`initialize` ले legacy प्रमाणित गर्छ। सफल `server/discover`पछि, र त्यसपछि मात्र
बोक्ने request हरू `io.modelcontextprotocol/protocolVersion` भित्र `_meta`,
ले आधुनिक प्रमाणित गर्छ। अरू कुनै नतिजा प्रमाणित हुँदैन।

आधुनिक trace, छोट्याइएको। कुनै `initialize` बाहिर जाँदैन, र हरेक request
ले version बोक्छ:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

विरुद्धको fallback trace `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## हरेक जाँचले के प्रमाणित गर्छ

का नियमहरू **बाक्लो अक्षरमा** specification बाट उद्धृत गरिएका छन्। चिन्ह लगाइएका पङ्क्तिहरू *अभ्यास* यस
प्रयोगशालाका इन्जिनियरिङ छनोट हुन्, specification का आवश्यकता होइनन्।

| जाँच | यसले के प्रमाणित गर्छ | नियम |
| --- | --- | --- |
| 1. आधुनिक peer, कुनै `initialize` | सँग `ProtocolVersion` छोड्दा `null`, client ले `auth_error_peer.py`सँग 2026-07-28 मा negotiation गर्छ। Wire ठ्याक्कै `server/discover`, `tools/list`, `tools/call`हुन्छ। प्रत्येक request ले version `_meta`. `structuredContent` भित्र बोक्छ, जुन `outputSchema`सँग मेल खान्छ, र `RequireModern` सफल हुन्छ। | दुवै युगलाई समर्थन गर्ने client ले **गर्नुपर्छ** प्रयोग गरेर जाँच `server/discover` अन्य कुनै request अघि ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. पुरानो peer मा fallback | `-32601`, `-32602`, र probe मा `-32000` ले प्रत्येक पटक `initialize`. `NegotiatedProtocolVersion` लाई `2025-11-25`, `get_forecast` अझै काम गर्छ, `ProveRevision` ले legacy भन्छ, र `RequireModern` फ्याँक्छ। खाली `SilentDowngradeException`खोज नतिजाले `{}` फ्याँक्छ `JsonException` र कुनै `initialize`. | Fallback **हुनु हुँदैन** कुनै एउटा खास error code मा निर्भर ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Pin गरिएको client ले downgrade अस्वीकार गर्छ | सँग `ProtocolVersion = "2026-07-28"`, client ले `McpException` ("अनुरोध गरिएको protocol version '2026-07-28' लाई समर्थन गर्दैन") probe पछि र `initialize`अघि फ्याँक्छ। Wire मा केवल `server/discover`हुन्छ, र प्रमाणित हुँदैन। | आधुनिक-मात्र client ले **गर्नुपर्छ** पहिले जाँच, ताकि निश्चित रूपमा असफल होस् र "प्रयोगकर्तालाई काम लाग्ने त्रुटि देखाओस्" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. मौन र बन्द peer को समयसीमा तोकिएको हुन्छ | probe बेवास्ता गर्ने peer ले `notifications/cancelled` 0.5 सेकेन्डको `DiscoverProbeTimeout`पछि पाउँछ, त्यसपछि `initialize`र 2025-11-25 मा पुग्छ। Pin गरिएको अवस्थामा उही peer `McpException`सहित असफल हुन्छ। बन्द peer, चाहे मौन होस् वा बेकारको सामग्री लेखोस्, `TimeoutException` ६ सेकेन्डभित्र असफल हुन्छ, र यसको trace अप्रमाणित नै रहन्छ। | Legacy server हरूले जवाफमा "implementation-defined त्रुटिहरू दिन्छन् (सामान्यतया `-32601` वा `-32602`) कुनै जवाफै दिँदैनन्" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। ६ सेकेन्डको सीमा *अभ्यास*. |
| 5. Auth ले युग चयन गर्दैन | HTTP मा, probe मा 401 र 403 ले `HttpRequestException`फ्याँक्छन्, र बाहिर `server/discover` मात्र जान्छ। खाली 400 ले 2025-11-25 मा fallback गर्छ, र pin गरिएको client ले यसलाई अस्वीकार गर्छ। stdio मा, SDK ले एउटा `-32010` probe को जवाफ `initialize`. `LabPolicy.ConnectAsync` भित्र पठाएर दिन्छ, जसले `initialize` wire सम्म पुग्नुअघि रोक्छ, र अझै पनि `-32601` peer लाई fallback गर्न दिन्छ। | दुवै युग चलाउने client ले **सक्छ** पहिले आधुनिक request प्रयास गर्न, र `400 Bad Request` आएमा **गर्नुपर्छ** body जाँच ([Streamable HTTP मा। 401 र 403](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))बाट आउँछन् [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)बाट होइन, versioning बाट। fallback गर्न अस्वीकार गर्नु `-32010` पछि *अभ्यास*: specification को शाब्दिक अर्थबाट प्रयोगशालाले जानाजानी गरेको विचलन हो। |
| 6. Unsupported भनेको failed होइन | पुरानो peer विरुद्ध, `resources` unsupported हो किनभने `ServerCapabilities.Resources` हो, र कुनै `null`बाहिर जाँदैन। `resources/list` बाहिर जाँदैन। `get_alerts` unsupported हो किनभने `tools/list` यसमा समावेश छैन, र कुनै `tools/call` बाहिर जाँदैन। `get_forecast` token बिनाको call `-32010`सहित असफल हुन्छ, र client कुनै `initialize`. | *बिना 2026-07-28 मै रहन्छ। अभ्यास.* Unsupported भनेको अर्को उपाय रोज्नु हो। Failed भनेको अनुसन्धान गर्नु हो। |
| 7. Output schema को नकारात्मक परीक्षण | सँग `--bad-output`, दुवै peer ले `"temperature_c": "warm"` र कुनै `conditions`. `CallToolAsync` फर्काउँछन्, र दुवै युगमा त्यो नतिजा त्रुटिबिना फर्काउँछन्। `TryToolAsync` यसलाई `outputSchema` विरुद्ध जाँच्छ र `failed`. | रिपोर्ट गर्छ। Server हरू **गर्नैपर्छ** output schema अनुरूपका structured result फर्काउन, र client हरू **गर्नुपर्छ** ती validate ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

प्रत्येक जाँच सही कारणले असफल हुन्छ। जब
`RefusePermissionDowngrade` को permission जाँच र schema जाँच बन्द गरिएका थिए, जाँच 5 र 7
असफल भए र run code 1 सहित बाहिरियो:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 ले के गर्छ

यी व्यवहारहरू माथिका run हरूबाट र
[`McpClientImpl.cs` v2.4.1 मा](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
आउँछन्। Self-test ले प्रत्येकलाई assert गर्छ, त्यसैले तिनलाई बदल्ने SDK परिवर्तनले
run असफल बनाउँछ।

- **probe मा कुनै पनि JSON-RPC error आए fallback हुन्छ,** बाहेक `-32020`, `-32021`,
  र `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  यसमा समावेश छ `-32010`। SDK ले permission error लाई विशेष रूपमा लिँदैन,
  त्यसैले प्रयोगशालाले wrapper ले घेर्छ `ConnectAsync`.
- **HTTP 400 र 404 मा fallback हुन्छ। अन्य status मा हुँदैन**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 वा 403 ले `HttpRequestException`देखाउँछ, त्यसैले HTTP मा SDK ले
  permission error लाई युगको सङ्केत भनेर बुझ्न पहिल्यै अस्वीकार गर्छ।
- **probe timeout हुँदा fallback हुन्छ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Client ले probe का लागि `notifications/cancelled` पनि पठाउँछ।
- **Pin गरिएको client ले अझै probe गर्छ,** त्यसपछि `McpException` अघि फ्याँक्छ
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  सन्देशमा server ले "initialize handshake आवश्यक पारेको देखिन्छ" भनिएको हुन्छ,
  probe लाई `-32010`सहित अस्वीकार गरिएको भए पनि। वास्तविक
  कारण पत्ता लगाउन trace पढ्नुहोस्।
- **खाली discover नतिजा fallback को सङ्केत होइन.** `{}` फ्याँक्छ
  `JsonException` किनभने आवश्यक `DiscoverResult` सदस्यहरू छैनन्।
  पाठको stdio तालिकाले "यस्तो नतिजा जसमा `DiscoverResult`नभएको" लाई
  legacy मान्छ, र Python प्रयोगशालाले fallback गर्छ। C# client भने स्पष्ट रूपमा असफल हुन्छ।
- **क्लाइन्टले प्रमाणीकरण गर्दैन `structuredContent`.** `CallToolAsync`
  त्यस्तो सामग्री फर्काउँछ जसले `outputSchema` त्रुटिबिना। यसलाई आफैं जाँच गर्नुहोस्, जसरी
  तपाईं आफैंले, जसरी `TryToolAsync` गर्छ।
- **stdio रिडरले JSON नभएका लाइनहरू हटाउँछ**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  बकवास लेख्ने पियर र मौन रहने पियर उस्तै देखिन्छन्, र रेकर्डरले
  पार्सरभन्दा माथि बसेकाले ती लाइनहरू देख्न सक्दैन।

`SchemaCheck` मा `LabPolicy.cs` प्रयोगशालाका स्किमाहरूले प्रयोग गर्ने कीवर्डहरू मात्र समेट्छ:
`type`, `enum`, `required`, `properties`, `items`, र `false` स्किमा।
उत्पादनमा, पूर्ण JSON Schema 2020-12 प्रमाणीकरणकर्ता प्रयोग गर्नुहोस्।

## अप्रमाणित

यी अवस्थाहरूको परीक्षण गरिएको छैन, त्यसैले यो README ले तिनबारे कुनै दाबी गर्दैन, सिवाय
SDK स्रोतले बताएको कुराको:

- **`-32022` साझा संस्करण भएको अवस्थामा, वा कुनै साझा संस्करण नभएको अवस्थामा.** स्थिर गरिएका
  पियरहरूले एउटा मात्र आधुनिक संस्करणलाई समर्थन गर्छन्, त्यसैले तिनीहरूले SDK को पुनःप्रयास मार्ग सक्रिय गर्न सक्दैनन्
  पुनःप्रयास मार्ग
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` र `-32021` प्रोबमा.** कुनै स्थिर गरिएको पियरले ती पठाउँदैन। स्रोतले
  दुवैलाई कुनै वैकल्पिक उपायबिना पुनःफ्याँक्छ
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, रिडाइरेक्ट र HTTP टाइमआउटहरू.** `http_peer.py` मात्र
  400, 401 र 403 जवाफ दिन्छ।
- **Linux र macOS.** स्व-परीक्षण Windows मा मात्र सफल भयो। CI ले यसलाई चलाउँछ
  `ubuntu-24.04`, जुन यो परियोजनाका लागि अहिलेसम्म अवलोकन गरिएको छैन।
- **चिसो सुरुआतहरू.** जवाफ दिने पियरहरूलाई १०-सेकेन्डको
  `DiscoverProbeTimeout`, जसरी [C# कार्डले](../../cards/csharp.md) सुझाउँछ।
  स्व-परीक्षणलाई भारयुक्त बिल्ड एजेन्टमा मापन गरिएको छैन।
- **OAuth र `subscriptions/listen`.** प्रयोगशालाले यीमध्ये कुनैलाई पनि समेट्दैन।

फर्कनुहोस् [पाठको अवलोकनमा](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->