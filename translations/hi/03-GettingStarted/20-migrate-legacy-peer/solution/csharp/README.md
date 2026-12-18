# C के साथ नवंबर वाले peer को माइग्रेट करें# SDK

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

उसी फ़्रीज़ किए गए पुराने और नए MCP peers को चलाएँ, जैसे
[Python समाधान](../python/README.md) आधिकारिक C# SDK के साथ,
`ModelContextProtocol` और वायर से साबित करें कि कौन-सा revision चला। पहले पढ़ें
इस [पाठ के अवलोकन](../../README.md) और [C# कार्ड](../../cards/csharp.md)
को।

C के लिए स्व-परीक्षण उन्हीं सवालों के जवाब देता है# जिनका जवाब Python परीक्षण देते हैं
Python के लिए:

- क्या क्लाइंट 2026-07-28 तक पहुँचता है, बिना `initialize` handshake के?
- क्या यह केवल आपकी अनुमति होने पर ही 2025-11-25 पर वापस जाता है?
- क्या चुपचाप होने वाला downgrade स्पष्ट रूप से विफल होता है?
- क्या "unsupported" और "failed" को अलग-अलग रखा जाता है?

## पूर्वापेक्षाएँ

- **.NET SDK 10.0.404.** प्रोजेक्ट का लक्ष्य है `net10.0`.
- **Python 3.10 या बाद का संस्करण** आपके `PATH` पर `python`के रूप में। CI में 3.13.17 इस्तेमाल होता है।
  peers केवल Python की standard library का इस्तेमाल करते हैं, इसलिए कुछ भी इंस्टॉल करने की ज़रूरत नहीं है
  pip से। कोई दूसरा interpreter इस्तेमाल करने के लिए, यह सेट करें `PYTHON` environment variable,
  उदाहरण के लिए `$env:PYTHON = "py"`.

एकमात्र NuGet package है `ModelContextProtocol` 2.4.1। इसके बाद `dotnet restore`,
स्व-परीक्षण के लिए नेटवर्क की ज़रूरत नहीं है: हर peer आपकी मशीन पर चलता है, और HTTP
peer सुनता है `127.0.0.1`.

## इस फ़ोल्डर में क्या है

| फ़ाइल | भूमिका |
| --- | --- |
| `MigrationLab.csproj` | Console app। चेतावनियों को त्रुटियाँ मानता है। |
| `Program.cs` | प्रवेश-बिंदु। स्व-परीक्षण चलाता है। `--trace-dir <folder>` हर scenario के लिए एक JSON Lines trace भी लिखता है। |
| `SelfTest.cs` | सात जाँचें। हर जाँच के लिए `PASS` या `FAIL` प्रिंट करता है और किसी भी जाँच के विफल होने पर कोड 1 के साथ बाहर निकलता है। |
| `LabPolicy.cs` | SDK के ऊपर प्रयोगशाला के नियम: `ProveRevision`, `RequireModern` trace guard, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, और एक छोटा-सा `outputSchema` checker। |
| `Wire.cs` | रिकॉर्डर और peer launchers। |

peers की प्रतिलिपि नहीं बनाई जाती। स्व-परीक्षण फ़्रीज़ किए गए peers को यहाँ शुरू करता है
[`../python`](../python/README.md) में `python`के साथ, ताकि हर भाषा बात करे
उन्हीं bytes से:

| Peer | इस रूप में इस्तेमाल |
| --- | --- |
| `auth_error_peer.py` | आधुनिक peer: एक सख़्त 2026-07-28 server। इसके साथ `WEATHER_TOKEN=let-me-in`, `get_forecast` काम करता है। इसके बिना, call विफल होता है और `-32010`. `--guard-discover` probe को भी अस्वीकार करता है। |
| `legacy_peer.py` | एक फ़्रीज़ किया गया 2025-11-25 server। `--discover-error` यह तय करता है कि जवाब कैसे दिया जाए `server/discover`. |
| `broken_peer.py` | एक निष्क्रिय peer जो कभी जवाब नहीं देता (`--mode silent`) या गैर-JSON लिखता है (`--mode garbage`). |
| `http_peer.py` | एक फ़्रीज़ किया गया 2025-11-25 Streamable HTTP server, जो जवाब देता है `server/discover` 400, 401 या 403 के साथ। |

## चलाएँ

repository के root से:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

अपेक्षित आउटपुट। पहली पंक्ति आपकी मशीन का पूरा path दिखाती है, और
समय अलग-अलग हो सकता है:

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

चलने में लगभग 10 सेकंड लगते हैं, जिनमें अधिकतर समय Python processes शुरू करने में जाता है। हर प्रतीक्षा
की सीमा तय है: चुप peers को probe के लिए 0.5 सेकंड का timeout मिलता है, निष्क्रिय peers
6 सेकंड के भीतर विफल होते हैं, और हर scenario की समय-सीमा 30 सेकंड है।

wire traces सुरक्षित रखने के लिए, एक फ़ोल्डर पास करें:

```powershell
dotnet run --no-build -- --trace-dir traces
```

हर फ़ाइल में प्रति message एक JSON object होता है, जिसमें `seq`, `dir`
(`client->server` या `server->client`)होता है, HTTP scenarios के लिए HTTP status,
और JSON-RPC `message`होता है। C# traces commit नहीं किए जाते, क्योंकि हर run
उन्हीं तथ्यों की जाँच करता है। काम पूरा होने पर फ़ोल्डर मिटा दें।

## wire कैसे रिकॉर्ड किया जाता है

SDK आपके लिए wire को log नहीं करता, इसलिए प्रयोगशाला क्लाइंट के नीचे इसे रिकॉर्ड करती है:

- **stdio.** `RecordingClientTransport` को wrap करता है `StdioClientTransport`। यह
  हर `JsonRpcMessage` को रिकॉर्ड करता है जिसे क्लाइंट भेजता है, और हर उस message को जिसे SDK
  वापस पढ़ता है।
- **HTTP.** `RecordingHandler`, एक `DelegatingHandler` को `HttpClient` जो इस्तेमाल करता है, हर request body और response
  `HttpClientTransport` status तथा body को रिकॉर्ड करता है।
  फिर केवल उन messages के आधार पर तय करता है कि कौन-सा युग है। एक सफल

`ProveRevision` पुराने संस्करण को साबित करता है। एक सफल
`initialize` , जिसके बाद केवल `server/discover`requests आती हैं जिनमें
मौजूद होता है `io.modelcontextprotocol/protocolVersion` में `_meta`,
आधुनिक संस्करण को साबित करता है। बाकी किसी भी स्थिति में प्रमाण नहीं मिलता।

आधुनिक trace का संक्षिप्त रूप। कोई `initialize` भेजा नहीं जाता, और हर request
version लेकर जाती है:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

इसके विरुद्ध fallback trace `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## हर जाँच क्या साबित करती है

में दिए गए नियम **बोल्ड** में specification से उद्धृत हैं। जिन पंक्तियों पर *अभ्यास* लिखा है, वे इस
प्रयोगशाला के इंजीनियरिंग विकल्प हैं, specification की आवश्यकताएँ नहीं।

| जाँच | यह क्या साबित करती है | नियम |
| --- | --- | --- |
| 1. आधुनिक peer, बिना `initialize` | के `ProtocolVersion` हटाए जाने पर `null`, क्लाइंट `auth_error_peer.py`के साथ 2026-07-28 पर बातचीत करता है। वायर में ठीक `server/discover`, `tools/list`, `tools/call`होता है। हर request version को `_meta`. `structuredContent` में रखती है, और `outputSchema`से मेल खाती है, तथा `RequireModern` सफल होता है। | ऐसा क्लाइंट जो दोनों युगों का समर्थन करता है **SHOULD** के साथ probe करना चाहिए `server/discover` किसी भी अन्य request से पहले ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. पुराना peer fallback करता है | `-32601`, `-32602`, और probe पर `-32000` के परिणामस्वरूप `initialize`. `NegotiatedProtocolVersion` होता है `2025-11-25`, `get_forecast` फिर भी काम करता है, `ProveRevision` पुराने संस्करण का संकेत देता है, और `RequireModern` throw करता है `SilentDowngradeException`खाली `{}` discover परिणाम `JsonException` throw करता है और कोई `initialize`. | भेजता नहीं है **fallback** MUST NOT ([किसी एक विशिष्ट error code पर निर्भर नहीं होना चाहिए](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. पिन किया गया क्लाइंट downgrade अस्वीकार करता है | के साथ `ProtocolVersion = "2026-07-28"`, क्लाइंट `McpException` ("does not support the requested protocol version '2026-07-28'") probe के बाद और `initialize`से पहले throw करता है। वायर में केवल `server/discover`होता है, और यह प्रमाणित नहीं होता। | केवल आधुनिक संस्करण वाला क्लाइंट **SHOULD** पहले probe करना चाहिए, ताकि वह पूर्वानुमेय ढंग से विफल हो और "उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाए" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. चुप और निष्क्रिय peers की प्रतीक्षा सीमित होती है | probe को अनदेखा करने वाले peer को `notifications/cancelled` 0.5 सेकंड के `DiscoverProbeTimeout`के बाद `initialize`मिलता है, फिर `McpException`और 2025-11-25 पर समाप्त होता है। पिन किए जाने पर, वही peer `TimeoutException` के साथ विफल होता है। निष्क्रिय peer, चाहे चुप रहे या बेकार डेटा लिखे, 6 सेकंड के भीतर विफल होता है और उसका trace अप्रमाणित रहता है। | पुराने servers जवाब देते हैं: "implementation-defined errors (आम तौर पर `-32601` या `-32602`) या बिल्कुल जवाब नहीं देते" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। 6 सेकंड की सीमा *अभ्यास*. |
| 5. Authentication किसी युग का चयन नहीं करता | HTTP पर, probe के लिए 401 और 403 `HttpRequestException`throw करते हैं, और केवल `server/discover` भेजा जाता है। खाली 400 के कारण 2025-11-25 पर fallback होता है, और पिन किया गया क्लाइंट इसे अस्वीकार करता है। stdio पर, SDK एक `-32010` probe का जवाब `initialize`. `LabPolicy.ConnectAsync` भेजकर देता है, जो वायर तक पहुँचने से पहले `initialize` को रोकता है, और फिर भी एक `-32601` peer को fallback करने देता है। | दोनों युगों का समर्थन करने वाला क्लाइंट **MAY** पहले आधुनिक request आज़मा सकता है, और `400 Bad Request` पर **SHOULD** body की जाँच करनी चाहिए ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))। 401 और 403 [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)से आते हैं, versioning से नहीं। इसके बाद fallback से इनकार करना कि `-32010` यह *अभ्यास*: है—यह प्रयोगशाला की ओर से specification के शाब्दिक नियम से जानबूझकर किया गया विचलन है। |
| 6. Unsupported का अर्थ failed नहीं है | पुराने peer के विरुद्ध, `resources` unsupported है, क्योंकि `ServerCapabilities.Resources` है `null`, और कोई `resources/list` भेजा नहीं जाता। `get_alerts` unsupported है, क्योंकि `tools/list` में यह शामिल नहीं है, और कोई `tools/call` भेजा नहीं जाता। एक `get_forecast` token के बिना call `-32010`के साथ विफल होता है, और क्लाइंट 2026-07-28 पर बना रहता है तथा कोई `initialize`. | *नहीं होता.* अभ्यास |
| 7. आउटपुट schema का नकारात्मक मामला | के साथ `--bad-output`, दोनों peers `"temperature_c": "warm"` लौटाते हैं और कोई `conditions`. `CallToolAsync` दोनों युगों में बिना त्रुटि के वह परिणाम लौटाता है। `TryToolAsync` इसे `outputSchema` के विरुद्ध जाँचता है और रिपोर्ट करता है `failed`. | Servers **MUST** ऐसे संरचित परिणाम लौटाएँ जो आउटपुट schema के अनुरूप हों, और क्लाइंट्स **SHOULD** उनकी पुष्टि करें ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

हर जाँच सही कारण से विफल होती है। जब
`RefusePermissionDowngrade` में permission check और schema check अक्षम किए गए, तो जाँच 5 और 7
विफल हुईं और run कोड 1 के साथ समाप्त हुआ:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 क्या करता है

ये व्यवहार ऊपर दिए गए runs और
[`McpClientImpl.cs` v2.4.1 पर](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
से सामने आते हैं। स्व-परीक्षण हर व्यवहार की पुष्टि करता है, इसलिए SDK में ऐसा बदलाव जो इन्हें बदलता है,
run को विफल कर देगा।

- **probe पर कोई भी JSON-RPC error fallback कराता है,** को छोड़कर `-32020`, `-32021`,
  और `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  इसमें `-32010`भी शामिल हैं। SDK permission error को विशेष नहीं मानता,
  इसीलिए प्रयोगशाला wrap करती है `ConnectAsync`.
- **HTTP 400 और 404 fallback कराते हैं। अन्य status ऐसा नहीं करते**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 या 403 `HttpRequestException`के रूप में सामने आते हैं, इसलिए HTTP पर SDK
  पहले से ही permission error को किसी युग का संकेत मानने से इनकार करता है।
- **probe timeout fallback कराता है**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  क्लाइंट यह भी भेजता है `notifications/cancelled` probe के लिए।
- **पिन किया गया क्लाइंट फिर भी probe करता है,** फिर throw करता है `McpException` से पहले
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  message कहता है कि server "शायद initialize handshake की अपेक्षा करता है",
  भले ही probe को `-32010`के साथ अस्वीकार किया गया हो। यह जानने के लिए trace पढ़ें कि
  वास्तविक कारण क्या था।
- **खाली discover परिणाम fallback का संकेत नहीं है.** `{}` throw करता है
  `JsonException` क्योंकि आवश्यक `DiscoverResult` members मौजूद नहीं हैं।
  पाठ की stdio तालिका में "ऐसा परिणाम जो `DiscoverResult`नहीं है" को
  पुराना संस्करण माना गया है, और Python प्रयोगशाला fallback करती है। C# क्लाइंट इसके बजाय स्पष्ट रूप से विफल होता है।
- **क्लाइंट पुष्टि नहीं करता `structuredContent`.** `CallToolAsync`
  ऐसी सामग्री लौटाता है जो `outputSchema` बिना किसी त्रुटि के। इसे मान्य करें
  स्वयं, जैसा कि `TryToolAsync` करता है।
- **stdio रीडर उन पंक्तियों को छोड़ देता है जो JSON नहीं हैं**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  ग़लत डेटा लिखने वाला पीयर भी चुप रहने वाले पीयर जैसा ही दिखता है, और रिकॉर्डर
  पार्सर के ऊपर होने के कारण उन पंक्तियों को देख नहीं सकता।

`SchemaCheck` में `LabPolicy.cs` केवल उन कीवर्ड को शामिल करता है जिनका उपयोग लैब के स्कीमा करते हैं:
`type`, `enum`, `required`, `properties`, `items`, और `false` स्कीमा।
प्रोडक्शन में, पूर्ण JSON Schema 2020-12 वैलिडेटर का उपयोग करें।

## असत्यापित

इन मामलों का परीक्षण नहीं किया गया है, इसलिए यह README इनके बारे में इससे आगे कोई दावा नहीं करता
कि SDK का स्रोत क्या कहता है:

- **`-32022` परस्पर समर्थित संस्करण होने पर, या कोई परस्पर समर्थित संस्करण न होने पर.** स्थिर
  पीयर केवल एक आधुनिक संस्करण का समर्थन करते हैं, इसलिए वे SDK का
  पुनः प्रयास वाला पथ सक्रिय नहीं कर सकते
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` और `-32021` प्रोब पर.** कोई भी स्थिर पीयर इन्हें नहीं भेजता। स्रोत
  दोनों को फ़ॉलबैक के बिना फिर से फेंकता है
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, रीडायरेक्ट और HTTP टाइमआउट.** `http_peer.py` केवल
  400, 401 और 403 का जवाब देता है।
- **Linux और macOS.** स्व-परीक्षण केवल Windows पर सफल हुआ। CI इसे इस पर चलाता है
  `ubuntu-24.04`, जिसे इस परियोजना के लिए अभी तक देखा नहीं गया है।
- **कोल्ड स्टार्ट.** जवाब देने वाले पीयर को 10 सेकंड का
  `DiscoverProbeTimeout`जैसा कि [C# कार्ड](../../cards/csharp.md) सुझाता है।
  व्यस्त बिल्ड एजेंट पर स्व-परीक्षण का मापन नहीं किया गया है।
- **OAuth और `subscriptions/listen`.** लैब इनमें से किसी को भी कवर नहीं करती।

वापस जाएँ: [पाठ का अवलोकन](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->