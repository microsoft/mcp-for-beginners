# C के साथ नवंबर के peer को माइग्रेट करें# SDK

> यह पाठ [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

एक ही स्थिर पुराने और नए MCP peer को चलाएँ, जैसा
[Python समाधान](../python/README.md) में, आधिकारिक C# SDK,
`ModelContextProtocol` 2.4.1 के साथ, और वायर से साबित करें कि कौन-सा संशोधन चला। पढ़ें
पहले [पाठ का अवलोकन](../../README.md) और [C# कार्ड](../../cards/csharp.md)
.

स्व-परीक्षण C के लिए उन्हीं प्रश्नों के उत्तर देता है# जिनका उत्तर Python परीक्षण देते हैं
Python के लिए:

- क्या क्लाइंट बिना `initialize` हैंडशेक के 2026-07-28 तक पहुँचता है?
- क्या यह केवल आपकी अनुमति होने पर 2025-11-25 पर वापस जाता है?
- क्या बिना बताए किया गया डाउनग्रेड स्पष्ट रूप से विफल होता है?
- क्या “असमर्थित” और “विफल” को अलग रखा जाता है?

## पूर्वापेक्षाएँ

- **..NET SDK 10.0.404.** प्रोजेक्ट का लक्ष्य है `net10.0`.
- **Python 3.10 या बाद का संस्करण** आपके `PATH` के रूप में `python`. CI में 3.13.17 का उपयोग होता है।
  peers केवल Python की मानक लाइब्रेरी का उपयोग करते हैं, इसलिए कुछ भी इंस्टॉल करने की आवश्यकता नहीं है
  pip से। कोई दूसरा interpreter इस्तेमाल करने के लिए, यह सेट करें `PYTHON` पर्यावरण चर,
  उदाहरण के लिए `$env:PYTHON = "py"`.

एकमात्र NuGet पैकेज है `ModelContextProtocol` 2.4.1। इसके बाद `dotnet restore`,
स्व-परीक्षण के लिए नेटवर्क की आवश्यकता नहीं है: हर peer आपकी मशीन पर चलता है, और HTTP
peer इस पोर्ट पर सुनता है `127.0.0.1`.

## इस फ़ोल्डर में क्या है

| फ़ाइल | भूमिका |
| --- | --- |
| `MigrationLab.csproj` | कंसोल ऐप। चेतावनियों को त्रुटियों की तरह मानता है। |
| `Program.cs` | प्रवेश बिंदु। स्व-परीक्षण चलाता है। `--trace-dir <folder>` हर परिदृश्य के लिए एक JSON Lines ट्रेस भी लिखता है। |
| `SelfTest.cs` | सात जाँचें। हर जाँच के लिए `PASS` या `FAIL` प्रिंट करता है और किसी भी जाँच के विफल होने पर कोड 1 के साथ बाहर निकलता है। |
| `LabPolicy.cs` | SDK पर लागू लैब के नियम: `ProveRevision`, ट्रेस गार्ड, `RequireModern` , और एक छोटा `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, और एक छोटा `outputSchema` चेकर। |
| `Wire.cs` | रिकॉर्डर और peer लॉन्चर। |

peers की नकल करके शामिल नहीं किया गया है। स्व-परीक्षण, स्थिर peers को
[`../python`](../python/README.md) में `python`के साथ शुरू करता है, ताकि हर भाषा
समान बाइट्स से बात करे:

| Peer | इस्तेमाल |
| --- | --- |
| `auth_error_peer.py` | आधुनिक peer: एक सख़्त 2026-07-28 सर्वर। इसके साथ `WEATHER_TOKEN=let-me-in`, `get_forecast` काम करता है। इसके बिना, कॉल इस त्रुटि के साथ विफल होता है `-32010`. `--guard-discover` जाँच को भी अस्वीकार करता है। |
| `legacy_peer.py` | एक स्थिर 2025-11-25 सर्वर। `--discover-error` तय करता है कि यह कैसे जवाब देता है `server/discover`. |
| `broken_peer.py` | एक निष्क्रिय peer, जो कभी जवाब नहीं देता (`--mode silent`) या गैर-JSON लिखता है (`--mode garbage`). |
| `http_peer.py` | एक स्थिर 2025-11-25 Streamable HTTP सर्वर, जो जवाब देता है `server/discover` 400, 401, या 403 के साथ। |

## चलाएँ

रिपॉज़िटरी की मूल डायरेक्टरी से:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

अपेक्षित आउटपुट। पहली पंक्ति आपकी मशीन पर पूरा पथ दिखाती है, और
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

चलने में लगभग 10 सेकंड लगते हैं, जिनमें अधिकतर समय Python प्रक्रियाएँ शुरू करने में लगता है। हर प्रतीक्षा
सीमित है: निष्क्रिय peers को 0.5-सेकंड का probe timeout मिलता है, मृत peers
6 सेकंड के भीतर विफल होते हैं, और हर परिदृश्य की समय-सीमा 30 सेकंड है।

वायर ट्रेस सुरक्षित रखने के लिए, एक फ़ोल्डर दें:

```powershell
dotnet run --no-build -- --trace-dir traces
```

हर फ़ाइल में प्रति संदेश एक JSON ऑब्जेक्ट होता है, जिसमें `seq`, `dir`
(`client->server` या `server->client`)होता है; HTTP परिदृश्यों में HTTP स्थिति कोड,
और JSON-RPC `message`होते हैं। C# ट्रेस कमिट नहीं किए जाते, क्योंकि हर रन
उन्हीं तथ्यों की जाँच करता है। काम पूरा होने पर फ़ोल्डर मिटा दें।

## वायर कैसे रिकॉर्ड होता है

SDK आपके लिए वायर लॉग नहीं करता, इसलिए लैब क्लाइंट के नीचे इसे रिकॉर्ड करता है:

- **stdio.** `RecordingClientTransport` को रैप करता है `StdioClientTransport`. यह
  हर उस `JsonRpcMessage` को रिकॉर्ड करता है जिसे क्लाइंट भेजता है, और SDK द्वारा
  पढ़े गए हर संदेश को भी।
- **HTTP.** `RecordingHandler`, एक `DelegatingHandler` को `HttpClient` पर
  `HttpClientTransport` उपयोग करता है, हर अनुरोध का बॉडी और प्रतिक्रिया
  की स्थिति और बॉडी रिकॉर्ड करता है।

`ProveRevision` इसके बाद केवल उन संदेशों के आधार पर तय करता है कि कौन-सा युग है। सफल
`initialize` पुराने प्रोटोकॉल को साबित करता है। सफल `server/discover`, जिसके बाद केवल
वाले अनुरोध `io.modelcontextprotocol/protocolVersion` में `_meta`,
आधुनिक प्रोटोकॉल को साबित करते हैं। बाकी सभी मामलों में इसकी पुष्टि नहीं होती।

आधुनिक ट्रेस, संक्षिप्त रूप में। कोई `initialize` बाहर नहीं जाता, और हर अनुरोध
में संस्करण होता है:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

इसके विरुद्ध फ़ॉलबैक ट्रेस `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## हर जाँच क्या साबित करती है

में दिए गए नियम **बोल्ड** में हैं, जो विनिर्देश से उद्धृत हैं। जिन पंक्तियों पर *अभ्यास* लिखा है, वे इस
लैब के इंजीनियरिंग विकल्प हैं, विनिर्देश की आवश्यकताएँ नहीं।

| जाँच | यह क्या साबित करती है | नियम |
| --- | --- | --- |
| 1. आधुनिक peer, बिना `initialize` | के `ProtocolVersion` रहने पर `null`, क्लाइंट `auth_error_peer.py`के साथ 2026-07-28 पर बातचीत करता है। वायर बिल्कुल `server/discover`, `tools/list`, `tools/call`है। हर अनुरोध में संस्करण `_meta`. `structuredContent` से मेल खाता है, और `outputSchema`को `RequireModern` पास करता है। | ऐसा क्लाइंट जो दोनों युगों का समर्थन करता है **चाहिए** के साथ जाँच करे `server/discover` किसी अन्य अनुरोध से पहले ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. पुराना peer फ़ॉलबैक करता है | `-32601`, `-32602`और `-32000` जाँच पर, दोनों की वजह से `initialize`. `NegotiatedProtocolVersion` काम करता रहता है, `2025-11-25`, `get_forecast` फिर भी काम करता है, `ProveRevision` पुराना प्रोटोकॉल बताता है, और `RequireModern` त्रुटि देता है `SilentDowngradeException`खोज का खाली परिणाम त्रुटि देता है `{}` और कोई `JsonException` नहीं भेजता `initialize`. | फ़ॉलबैक **नहीं** किसी एक खास त्रुटि कोड पर निर्भर होना चाहिए ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. निर्धारित क्लाइंट डाउनग्रेड को अस्वीकार करता है | के साथ `ProtocolVersion = "2026-07-28"`, क्लाइंट यह त्रुटि देता है `McpException` (“अनुरोधित प्रोटोकॉल संस्करण '2026-07-28' समर्थित नहीं है”) जाँच के बाद और `initialize`से पहले। वायर में केवल `server/discover`होता है, और इसकी पुष्टि नहीं होती। | केवल आधुनिक प्रोटोकॉल वाला क्लाइंट **चाहिए** पहले जाँच करे, ताकि यह निश्चित रूप से विफल हो और “उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाए” ([संस्करण प्रबंधन](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. निष्क्रिय और मृत peers की प्रतीक्षा सीमित है | जाँच को अनदेखा करने वाले peer को `notifications/cancelled` 0.5-सेकंड के बाद मिलता है `DiscoverProbeTimeout`, फिर `initialize`, और अंततः 2025-11-25 पर पहुँचता है। निर्धारित होने पर, वही peer इस त्रुटि के साथ विफल होता है `McpException`. मृत peer—चाहे निष्क्रिय हो या ग़लत डेटा लिख रहा हो—इस त्रुटि के साथ विफल होता है `TimeoutException` 6 सेकंड के भीतर, और उसका ट्रेस अप्रमाणित रहता है। | पुराने सर्वर “कार्यान्वयन-परिभाषित त्रुटियों के साथ जवाब देते हैं (आमतौर पर `-32601` या `-32602`) या बिल्कुल जवाब नहीं देते” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-सेकंड की सीमा *अभ्यास*. |
| 5. प्रमाणीकरण कभी युग नहीं चुनता | HTTP पर, जाँच के दौरान 401 और 403 से `HttpRequestException`त्रुटि आती है, और केवल `server/discover` बाहर जाता है। 400 का खाली जवाब 2025-11-25 पर फ़ॉलबैक करता है, और निर्धारित क्लाइंट उसे अस्वीकार करता है। stdio पर, SDK एक `-32010` जाँच का जवाब `initialize`. `LabPolicy.ConnectAsync` भेजकर रोकता है, जो `initialize` वायर तक पहुँचने से पहले ही, और फिर भी एक `-32601` peer को फ़ॉलबैक करने देता है। | दोनों युगों का समर्थन करने वाला क्लाइंट **सकता है** पहले आधुनिक अनुरोध आज़माए, और इस पर `400 Bad Request` उसे **चाहिए** बॉडी की जाँच करे ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 और 403 [प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)की वजह से आते हैं, संस्करण प्रबंधन की वजह से नहीं। इसके बाद फ़ॉलबैक से इनकार करना कि `-32010` है *अभ्यास*: और यह विनिर्देश के शाब्दिक आशय से लैब का जानबूझकर किया गया विचलन है। |
| 6. असमर्थित का अर्थ विफल नहीं है | पुराने peer के विरुद्ध, `resources` असमर्थित है, क्योंकि `ServerCapabilities.Resources` है `null`, और कोई `resources/list` बाहर नहीं जाता। `get_alerts` असमर्थित है, क्योंकि `tools/list` इसमें शामिल नहीं है, और कोई `tools/call` बाहर नहीं जाता। `get_forecast` टोकन के बिना कॉल इस त्रुटि के साथ विफल होता है `-32010`, और क्लाइंट बिना किसी `initialize`. | *के 2026-07-28 पर रहता है.* अभ्यास |
| 7. आउटपुट स्कीमा का नकारात्मक मामला | के साथ `--bad-output`, दोनों peers `"temperature_c": "warm"` लौटाते हैं और कोई `conditions`. `CallToolAsync` त्रुटि के बिना, दोनों युगों में वही परिणाम लौटाता है। `TryToolAsync` उसकी जाँच `outputSchema` के विरुद्ध करता है और रिपोर्ट करता है `failed`. | सर्वरों को **चाहिए कि वे** आउटपुट स्कीमा के अनुरूप संरचित परिणाम लौटाएँ, और क्लाइंट को **चाहिए कि वे** उनकी पुष्टि करें ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

हर जाँच सही कारण से विफल होती है। जब
`RefusePermissionDowngrade` में अनुमति जाँच और स्कीमा जाँच बंद की गईं, तो जाँच 5 और 7
विफल हुईं और रन कोड 1 के साथ समाप्त हुआ:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 क्या करता है

ये व्यवहार ऊपर दिए गए रन और
[`McpClientImpl.cs` से v2.4.1 पर](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
आते हैं। स्व-परीक्षण हर एक की पुष्टि करता है, इसलिए SDK में बदलाव से इनमें परिवर्तन होने पर
रन विफल हो जाता है।

- **जाँच पर कोई भी JSON-RPC त्रुटि फ़ॉलबैक करती है,** सिवाय `-32020`, `-32021`,
  और `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  इसमें `-32010`भी शामिल है। SDK अनुमति-संबंधी त्रुटि को विशेष नहीं मानता,
  इसीलिए लैब `ConnectAsync`.
- **HTTP 400 और 404 पर फ़ॉलबैक करता है। अन्य स्थितियों पर नहीं**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 या 403 को `HttpRequestException`के रूप में दिखाया जाता है, इसलिए HTTP पर SDK
  पहले से ही अनुमति-संबंधी त्रुटि को युग समझने से इनकार करता है।
- **जाँच का timeout फ़ॉलबैक करता है**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  क्लाइंट जाँच के लिए `notifications/cancelled` भी भेजता है।
- **निर्धारित क्लाइंट फिर भी जाँच करता है,** फिर `McpException` से पहले त्रुटि देता है
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  संदेश कहता है कि सर्वर को “initialize हैंडशेक की आवश्यकता होती दिखती है”,
  भले ही जाँच को `-32010`से अस्वीकार किया गया हो। यह पता लगाने के लिए कि
  असल कारण क्या है, ट्रेस पढ़ें।
- **खोज का खाली परिणाम फ़ॉलबैक संकेत नहीं है.** `{}` त्रुटि देता है
  `JsonException` क्योंकि आवश्यक `DiscoverResult` सदस्य मौजूद नहीं हैं।
  पाठ की stdio तालिका “ऐसा परिणाम जो `DiscoverResult`नहीं है” को
  पुराना प्रोटोकॉल मानती है, और Python लैब फ़ॉलबैक करता है। C# क्लाइंट इसके बजाय स्पष्ट रूप से विफल होता है।
- **क्लाइंट सत्यापन नहीं करता `structuredContent`.** `CallToolAsync`
  ऐसी सामग्री लौटाता है जो `outputSchema` को बिना कोई त्रुटि दिए तोड़ती है। इसे सत्यापित करें
  स्वयं, जैसा कि `TryToolAsync` करता है।
- **stdio रीडर उन पंक्तियों को छोड़ देता है जो JSON नहीं हैं**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  कचरा डेटा लिखने वाला समकक्ष, चुप रहने वाले समकक्ष जैसा ही दिखता है, और रिकॉर्डर
  पार्सर के ऊपर स्थित होने के कारण उन पंक्तियों को देख नहीं सकता।

`SchemaCheck` में `LabPolicy.cs` में केवल वे कीवर्ड शामिल हैं जिनका उपयोग लैब के स्कीमा करते हैं:
`type`, `enum`, `required`, `properties`, `items`, और `false` स्कीमा।
प्रोडक्शन में, पूर्ण JSON Schema 2020-12 वैलिडेटर का उपयोग करें।

## असत्यापित

इन मामलों का परीक्षण नहीं किया गया है, इसलिए यह README इनके बारे में कोई दावा नहीं करता, सिवाय इसके
कि SDK का स्रोत क्या कहता है:

- **`-32022` आपसी संस्करण होने पर, या कोई आपसी संस्करण न होने पर.** फ़्रीज़ किए गए
  समकक्ष केवल एक आधुनिक संस्करण का समर्थन करते हैं, इसलिए वे SDK के
  पुनः प्रयास वाले पथ को सक्रिय नहीं कर सकते
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` और `-32021` प्रोब पर.** कोई भी फ़्रीज़ किया गया समकक्ष उन्हें नहीं भेजता।
  स्रोत बिना किसी फ़ॉलबैक के, दोनों को फिर से थ्रो करता है
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, रीडायरेक्ट और HTTP टाइमआउट.** `http_peer.py` केवल
  400, 401 और 403 का उत्तर देता है।
- **Linux और macOS.** स्व-परीक्षण केवल Windows पर पास हुआ। CI इसे चलाता है
  `ubuntu-24.04`जो इस परियोजना के लिए अब तक देखा नहीं गया है।
- **कोल्ड स्टार्ट.** उत्तर देने वाले समकक्षों को 10 सेकंड का
  `DiscoverProbeTimeout`, जैसा कि [C# कार्ड](../../cards/csharp.md) सुझाता है।
  किसी लोडेड बिल्ड एजेंट पर स्व-परीक्षण का समय नहीं मापा गया है।
- **OAuth और `subscriptions/listen`.** लैब इनमें से किसी को भी कवर नहीं करती।

पर लौटें [पाठ के अवलोकन](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->