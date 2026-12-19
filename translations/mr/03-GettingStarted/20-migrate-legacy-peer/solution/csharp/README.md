# C वापरून नोव्हेंबरमधील peer स्थलांतरित करा# SDK

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

जुने आणि नवे गोठवलेले MCP peers चालवा, जसे
[Python उपाय](../python/README.md) अधिकृत C# SDK सह,
`ModelContextProtocol` 2.4.1, आणि कोणती आवृत्ती चालली हे wire वरून सिद्ध करा. वाचा
धड्याचा [आढावा](../../README.md) आणि [C# कार्ड](../../cards/csharp.md)
आधी.

C साठीची स्वयं-चाचणी त्याच प्रश्नांची उत्तरे देते# ज्यांची Python चाचण्या उत्तरे देतात
Python साठी:

- क्लायंट 2026-07-28 पर्यंत पोहोचतो का, कोणताही `initialize` handshake न करता?
- परवानगी दिल्यावरच तो 2025-11-25 वर परत जातो का?
- शांत downgrade मोठ्याने अपयशी ठरतो का?
- "unsupported" आणि "failed" यांत फरक राखला जातो का?

## पूर्वतयारी

- **.NET SDK 10.0.404.** प्रकल्पाचे लक्ष्य आहे `net10.0`.
- **Python 3.10 किंवा त्यानंतरची आवृत्ती** तुमच्या `PATH` मध्ये `python`. CI मध्ये 3.13.17 वापरले आहे. या
  peers मध्ये फक्त Python ची standard library वापरली आहे, त्यामुळे काहीही install करण्याची गरज नाही
  दुसरा interpreter वापरण्यासाठी, हे सेट करा `PYTHON` environment variable,
  उदाहरणार्थ `$env:PYTHON = "py"`.

एकमेव NuGet package आहे `ModelContextProtocol` 2.4.1. त्यानंतर `dotnet restore`,
स्वयं-चाचणीला नेटवर्कची गरज नसते: प्रत्येक peer तुमच्या मशीनवर चालतो आणि HTTP
peer ऐकतो `127.0.0.1`.

## या फोल्डरमध्ये काय आहे

| फाइल | भूमिका |
| --- | --- |
| `MigrationLab.csproj` | Console app. चेतावण्यांना त्रुटी मानते. |
| `Program.cs` | प्रवेशबिंदू. स्वयं-चाचणी चालवतो. `--trace-dir <folder>` प्रत्येक परिस्थितीसाठी एक JSON Lines trace देखील लिहितो. |
| `SelfTest.cs` | सात तपासण्या. प्रत्येकासाठी `PASS` किंवा `FAIL` छापतो आणि कोणतीही तपासणी अयशस्वी झाल्यास code 1 ने बाहेर पडतो. |
| `LabPolicy.cs` | SDK वर आधारित या लॅबचे नियम: `ProveRevision`, `RequireModern` trace guard, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, आणि एक छोटा `outputSchema` checker. |
| `Wire.cs` | रेकॉर्डर आणि peer लाँचर्स. |

Peers ची प्रत बनवलेली नाही. स्वयं-चाचणी गोठवलेले peers सुरू करते
[`../python`](../python/README.md) मध्ये `python`सह, त्यामुळे प्रत्येक भाषा बोलते
त्याच bytes शी:

| Peer | वापर |
| --- | --- |
| `auth_error_peer.py` | आधुनिक peer: कठोर 2026-07-28 server. हे असल्यास `WEATHER_TOKEN=let-me-in`, `get_forecast` कार्य करते. हे नसल्यास, call अयशस्वी होतो आणि `-32010`. `--guard-discover` ही probe नाकारतो. |
| `legacy_peer.py` | गोठवलेला 2025-11-25 server. `--discover-error` तो कसा उत्तर देतो हे ठरवतो `server/discover`. |
| `broken_peer.py` | कधीही उत्तर न देणारा मृत peer (`--mode silent`) किंवा non-JSON लिहितो (`--mode garbage`). |
| `http_peer.py` | गोठवलेला 2025-11-25 Streamable HTTP server, जो उत्तर देतो `server/discover` 400, 401 किंवा 403 सह. |

## चालवा

repository च्या root मधून:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

अपेक्षित output. पहिल्या ओळीत तुमच्या मशीनवरील पूर्ण path दिसतो आणि
वेळा बदलतात:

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

चालण्यास सुमारे 10 सेकंद लागतात; त्यातील बहुतांश वेळ Python processes सुरू करण्यात जातो. प्रत्येक प्रतीक्षा
मर्यादित आहे: शांत peers साठी probe timeout 0.5 सेकंद आहे, मृत peers
6 सेकंदांत अयशस्वी होतात आणि प्रत्येक परिस्थितीची अंतिम मुदत 30 सेकंद आहे.

wire traces जतन करण्यासाठी, एखादा फोल्डर द्या:

```powershell
dotnet run --no-build -- --trace-dir traces
```

प्रत्येक फाइलमध्ये प्रत्येक message साठी एक JSON object असतो, ज्यात `seq`, `dir`
(`client->server` किंवा `server->client`), HTTP परिस्थितींसाठी HTTP status,
आणि JSON-RPC `message`असतो. C चे# traces commit केलेले नाहीत, कारण प्रत्येक run
त्याच तथ्यांची तपासणी करतो. काम झाल्यावर फोल्डर हटवा.

## wire ची नोंद कशी ठेवली जाते

SDK स्वतःहून wire log करत नाही, त्यामुळे लॅब खाली क्लायंट स्तरावर त्याची नोंद ठेवते:

- **stdio.** `RecordingClientTransport` भोवती wrapper घालतो `StdioClientTransport`. तो
  प्रत्येक `JsonRpcMessage` क्लायंटकडून पाठवलेला message आणि SDK कडून
  परत वाचलेला message नोंदवतो.
- **HTTP.** `RecordingHandler`, एक `DelegatingHandler` वरच्या `HttpClient` जे वापरते, ते प्रत्येक request body आणि response
  `HttpClientTransport` नोंदवते
  status आणि body.

`ProveRevision` मग केवळ त्या messages वरून युग ठरवते. यशस्वी
`initialize` legacy सिद्ध करते. यशस्वी `server/discover`, आणि त्यानंतर फक्त
असलेल्या requests `io.modelcontextprotocol/protocolVersion` मध्ये `_meta`,
आधुनिक सिद्ध करते. याशिवाय इतर काहीही सिद्ध झालेले नाही.

आधुनिक trace, संक्षिप्त केलेला. कोणताही `initialize` पाठवला जात नाही आणि प्रत्येक request
version घेऊन जातो:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

याच्या विरुद्ध fallback trace `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## प्रत्येक तपासणी काय सिद्ध करते

मधील नियम **ठळक** अक्षरांत उद्धृत केलेले आहेत. ज्या ओळींवर *प्रचलित पद्धत* असे चिन्ह आहे, त्या या
लॅबमधील अभियांत्रिकी निवडी आहेत; specification ची बंधने नाहीत.

| तपासणी | ती काय सिद्ध करते | नियम |
| --- | --- | --- |
| 1. आधुनिक peer, `initialize` | विना `ProtocolVersion` ठेवले असता `null`, क्लायंट `auth_error_peer.py`सह 2026-07-28 negotiate करतो. Wire अगदी `server/discover`, `tools/list`, `tools/call`असतो. प्रत्येक request version घेऊन जातो `_meta`. `structuredContent` याच्याशी जुळतो `outputSchema`, आणि `RequireModern` यशस्वी होतो. | दोन्ही युगांना समर्थन देणारा क्लायंट **SHOULD** वापरून probe करावा `server/discover` इतर कोणत्याही request आधी ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. जुना peer fallback करतो | `-32601`, `-32602`, आणि `-32000` probe वर मिळणारे हे दोन्ही प्रतिसाद `initialize`. `NegotiatedProtocolVersion` आहे `2025-11-25`, `get_forecast` तरीही कार्य करते, `ProveRevision` legacy असल्याचे सांगते आणि `RequireModern` फेकते `SilentDowngradeException`. रिकामा `{}` discover निकाल `JsonException` फेकतो आणि कोणताही `initialize`. | Fallback **MUST NOT** एका विशिष्ट error code वर अवलंबून असावा ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. निश्चित केलेला क्लायंट downgrade नाकारतो | सह `ProtocolVersion = "2026-07-28"`, क्लायंट `McpException` ("does not support the requested protocol version '2026-07-28'") probe नंतर आणि `initialize`पूर्वी फेकतो. Wire मध्ये फक्त `server/discover`असतो आणि पुरावा अप्रमाणित राहतो. | फक्त आधुनिक आवृत्तीला समर्थन देणारा क्लायंट **SHOULD** आधी probe करावा, जेणेकरून तो निश्चितपणे अयशस्वी होईल आणि "वापरकर्त्याला कृतीयोग्य त्रुटी दाखवेल" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. शांत आणि मृत peers ची वेळमर्यादा निश्चित असते | probe कडे दुर्लक्ष करणारा peer मिळवतो `notifications/cancelled` 0.5 सेकंदांच्या `DiscoverProbeTimeout`नंतर `initialize`, मग, आणि 2025-11-25 वर संपतो. Pinned असताना तोच peer `McpException`सह अयशस्वी होतो. मृत peer—शांत असो किंवा निरर्थक मजकूर लिहित असो— `TimeoutException` 6 सेकंदांत अयशस्वी होतो आणि त्याचा trace अप्रमाणित राहतो. | Legacy servers "implementation-defined errors (सामान्यतः `-32601` किंवा `-32602`) किंवा अजिबात उत्तर देत नाहीत" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 सेकंदांची मर्यादा ही *प्रचलित पद्धत*. |
| 5. Authentication कधीही युग निवडत नाही | HTTP वर, probe ला 401 आणि 403 मिळाल्यास `HttpRequestException`फेकले जाते आणि फक्त `server/discover` पाठवले जाते. रिकाम्या 400 मुळे 2025-11-25 वर fallback होतो आणि pinned क्लायंट तो नाकारतो. stdio वर, SDK ला `-32010` probe मिळाल्यावर तो पाठवतो `initialize`. `LabPolicy.ConnectAsync` जे wire वर पोहोचण्यापूर्वी `initialize` रोखते, आणि तरीही `-32601` peer ला fallback करू देते. | दोन्ही युगांना समर्थन देणारा क्लायंट **MAY** आधी आधुनिक request वापरून पाहू शकतो, आणि `400 Bad Request` आल्यास **SHOULD** body तपासावा ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 आणि 403 हे येतात [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)पासून, versioning मुळे नाही. नंतर fallback नाकारणे `-32010` ही *प्रचलित पद्धत*: specification च्या शब्दशः मजकुरापासून लॅबने जाणीवपूर्वक घेतलेली वेगळी भूमिका आहे. |
| 6. Unsupported म्हणजे failed नव्हे | जुन्या peer विरुद्ध, `resources` unsupported आहे कारण `ServerCapabilities.Resources` आहे `null`, आणि कोणताही `resources/list` पाठवला जात नाही. `get_alerts` unsupported आहे कारण `tools/list` त्यात ते समाविष्ट नाही, आणि कोणताही `tools/call` पाठवला जात नाही. एक `get_forecast` token शिवायचा call `-32010`मुळे अयशस्वी होतो आणि क्लायंट कोणताही `initialize`. | *नसताना 2026-07-28 वरच राहतो.* प्रचलित पद्धत. Unsupported म्हणजे दुसरा मार्ग निवडा. Failed म्हणजे तपास करा. |
| 7. Output schema मधील नकारात्मक चाचणी | सह `--bad-output`, दोन्ही peers परत करतात `"temperature_c": "warm"` आणि कोणताही `conditions`. `CallToolAsync` दोन्ही युगांत error न देता तो निकाल परत करतो. `TryToolAsync` त्याची पडताळणी करते `outputSchema` आणि नोंदवते `failed`. | Servers **MUST** output schema शी जुळणारे structured results परत करणे आवश्यक आहे, आणि clients **SHOULD** त्यांची पडताळणी करावी ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

प्रत्येक तपासणी योग्य कारणामुळे अयशस्वी होते. जेव्हा
`RefusePermissionDowngrade` मधील permission तपासणी आणि schema तपासणी बंद केली, तेव्हा तपासण्या 5 आणि 7
अयशस्वी झाल्या आणि run code 1 ने संपला:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 काय करतो

हे वर्तन वरील runs मधून आणि
[`McpClientImpl.cs` v2.4.1 वरील](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
मधून दिसते. स्वयं-चाचणी प्रत्येक वर्तनाची खात्री करते, त्यामुळे त्यात बदल करणारा SDK बदल
run अयशस्वी करतो.

- **probe वरील कोणतीही JSON-RPC error fallback घडवते,** अपवाद `-32020`, `-32021`,
  आणि `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  यात समाविष्ट आहे `-32010`. SDK permission error ला विशेष मानत नाही,
  म्हणूनच लॅब wrapper वापरते `ConnectAsync`.
- **HTTP 400 आणि 404 मुळे fallback होतो. इतर statuses मुळे नाही**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 किंवा 403 मुळे `HttpRequestException`दिसते, त्यामुळे HTTP वर SDK
  आधीपासूनच permission error ला युग म्हणून वाचण्यास नकार देतो.
- **probe timeout मुळे fallback होतो**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  क्लायंट हेही पाठवतो `notifications/cancelled` probe साठी.
- **Pinned क्लायंट तरीही probe करतो,** मग फेकतो `McpException` पूर्वी
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  संदेशात server "appears to require the initialize handshake" असे म्हटले आहे,
  probe नाकारला असला तरी `-32010`. शोधण्यासाठी trace वाचा
  खरे कारण.
- **रिकामा discover निकाल fallback चा संकेत नसतो.** `{}` फेकतो
  `JsonException` कारण आवश्यक `DiscoverResult` members नसतात. धड्यातील
  stdio तक्ता "असा निकाल जो `DiscoverResult`नसतो" याला
  legacy मानतो आणि Python लॅब fallback करते. C# क्लायंट मात्र मोठ्याने अयशस्वी होतो.
- **क्लायंट पडताळणी करत नाही `structuredContent`.** `CallToolAsync`
  असा मजकूर परत करतो जो `outputSchema` त्रुटी न दाखवता. त्याची पडताळणी करा
  स्वतः, जसे `TryToolAsync` करते.
- **stdio वाचक JSON नसलेल्या ओळी टाकून देतो**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  निरर्थक मजकूर लिहिणारा पीअर आणि काहीच न करणारा पीअर सारखेच दिसतात, आणि रेकॉर्डरला
  या ओळी दिसत नाहीत, कारण तो पार्सरच्या वरच्या स्तरावर आहे.

`SchemaCheck` मध्ये `LabPolicy.cs` लॅबच्या स्कीमा वापरतात तेवढेच कीवर्ड समाविष्ट आहेत:
`type`, `enum`, `required`, `properties`, `items`, आणि `false` स्कीमा. उत्पादनात,
पूर्ण JSON Schema 2020-12 व्हॅलिडेटर वापरा.

## पडताळणी न केलेले

या प्रकरणांची चाचणी घेतलेली नाही, त्यामुळे या README मध्ये त्यांच्याबद्दल यापलीकडे कोणताही दावा केलेला नाही
SDK च्या स्रोतामध्ये जे सांगितले आहे ते:

- **`-32022` परस्पर मान्य आवृत्ती असताना किंवा अशी कोणतीही आवृत्ती मान्य नसताना.** स्थिर केलेले
  पीअर्स फक्त एक आधुनिक आवृत्ती समर्थित करतात, त्यामुळे ते SDK चा रिट्राय मार्ग सुरू करू शकत नाहीत
  रिट्राय मार्ग
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` आणि `-32021` प्रोबवर.** कोणताही स्थिर केलेला पीअर त्यांना पाठवत नाही. स्रोत
  फॉलबॅक न देता दोन्ही पुन्हा थ्रो करतो
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, रीडायरेक्ट आणि HTTP टाइमआउट.** `http_peer.py` फक्त
  400, 401 आणि 403 ला प्रतिसाद देते.
- **Linux आणि macOS.** स्वयं-चाचणी फक्त Windows वर यशस्वी झाली. CI ती यावर चालवते
  `ubuntu-24.04`, जे या प्रकल्पासाठी अद्याप पाहण्यात आलेले नाही.
- **कोल्ड स्टार्ट्स.** प्रतिसाद देणाऱ्या पीअर्सना 10 सेकंदांचा
  `DiscoverProbeTimeout`, जसे [C# कार्ड](../../cards/csharp.md) सूचित करते.
  लोड असलेल्या बिल्ड एजंटवर स्वयं-चाचणीचे मोजमाप अद्याप केलेले नाही.
- **OAuth आणि `subscriptions/listen`.** लॅबमध्ये या दोन्हींचा समावेश नाही.

परत जा [धड्याच्या आढाव्याकडे](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->