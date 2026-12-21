# नोव्हेंबरमधील पीअरचे स्थलांतर करा आणि कोणता प्रोटोकॉल वापरला हे सिद्ध करा

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK अपग्रेड केल्याने तुमचे कनेक्शन कोणता प्रोटोकॉल वापरते हे कळत नाही. एखादा
2026-07-28 साठी तयार केलेला क्लायंट तरीही जुन्या
सर्व्हरशी 2025-11-25 वापरून संवाद साधू शकतो आणि काहीही बिघडत नाही. या प्रयोगशाळेत, तुम्ही जुन्या आणि नव्या पीअरची चौकशी करता, परवानगी दिली असेल तेव्हाच
नोव्हेंबरच्या आवृत्तीकडे परत जाता आणि कोणती आवृत्ती वापरली गेली हे सिद्ध करणारा वायर ट्रेस
नोंदवता.

याची कल्पना फोन कॉलसारखी करा: सुरुवातीला तुम्ही विचारता, “तुम्ही नवी
बोली बोलता का?” त्यांनी हो म्हटले, तर संभाषण पुढे चालू ठेवा. त्यांनी “हो, पण फक्त
या आवृत्त्या” म्हटले, तर त्यांपैकी एक निवडा आणि नवी बोलीच वापरत राहा. त्यांना
गोंधळल्यासारखे वाटले किंवा त्यांनी उत्तर दिले नाही, तर जुन्या बोलीकडे वळा; पण फक्त तुम्हाला
तशी परवानगी असेल तरच. आणि त्यांनी “तुम्हाला या क्रमांकावर कॉल करण्याची परवानगी
नाही” म्हटले, तर बोली बदलू नका. जाऊन परवानगी मिळवा.

## अभ्यासाची उद्दिष्टे

- वायरवर 2025-11-25 कनेक्शनची 2026-07-28 कनेक्शनशी तुलना करा.
- चौकशी करण्यासाठी `server/discover` वापरा आणि विनिर्देशात परिभाषित केलेले प्रत्येक परिणाम हाताळा.
- 2026-07-28 आवश्यक असलेला क्लायंट तयार करा; तो आवृत्ती खालच्या स्तरावर नेण्याऐवजी स्पष्टपणे अपयशी ठरला पाहिजे.
- परवानगीसंबंधी त्रुटी फॉलबॅक लॉजिकपासून वेगळ्या ठेवा.
- समर्थित नसलेल्या वैशिष्ट्याचा अहवाल अयशस्वी वैशिष्ट्यापेक्षा वेगळ्या प्रकारे द्या.
- Python, TypeScript, C#, Java आणि Rust साठी स्थलांतरातील बदल शोधा आणि
  प्रत्येकाची एका समान वायर ट्रान्सक्रिप्टशी पडताळणी करा.

## पूर्वअट

आधी पूर्ण करा [स्टेटलेस विनंत्या आणि स्पष्ट हँडल्स](../17-stateless-core/README.md)
. यात `server/discover`, प्रत्येक-विनंतीसाठीचे `_meta`, आणि या प्रयोगशाळेत पुन्हा वापरली जाणारी सामायिक
वायर ट्रान्सक्रिप्ट यांचा परिचय होतो.

| भाषा | रनटाइम | निश्चित केलेला SDK | सूचना |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python उपाय](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript उपाय](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# उपाय](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust उपाय](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java उपाय](solution/java/README.md) |

ही प्रयोगशाळा ऑफलाइन आहे. प्रत्येक पीअर ही स्थानिक प्रक्रिया आहे; क्लाउड संसाधने किंवा
प्रमाणपत्रांची गरज नाही. मुख्य मार्ग Python आहे आणि गोठवलेले Python पीअर
मध्ये [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) सर्व भाषांना सेवा देतात. TypeScript,
C#, Rust आणि Java उपाय त्यांच्या स्वतःच्या SDK वापरून त्याच पीअरशी संवाद साधतात आणि स्वतःचे ट्रेस
नोंदवतात. Java SDK 2.2.0 मध्ये स्वयंचलित फॉलबॅक नाही, म्हणून Java
उपाय आवृत्ती खालच्या स्तरावर नेण्याचा पर्याय स्पष्टपणे निवडतो. प्रत्येक भाषेसाठी एक
[स्थलांतर कार्ड](#language-deltas)देखील आहे. Go ही केवळ संदर्भ नोंद आहे.

## आवृत्त्यांमधील बदल

या [2026-07-28 बदलनोंदीतून](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
काढून टाकले आहेत `initialize` हँडशेक आणि सत्रे (SEP-2575, SEP-2567). या
वायरवर दिसणारे बदल आहेत:

| | 2025-11-25 (आधी) | 2026-07-28 (नंतर) |
| --- | --- | --- |
| सुरुवात | `initialize`, त्यानंतर `notifications/initialized` | पर्यायी `server/discover` चौकशी |
| आवृत्ती कुठे असते | हँडशेकमध्ये, प्रत्येक कनेक्शनसाठी एकदा | मध्ये `_meta` प्रत्येक विनंतीवर |
| सर्व्हरची ओळख | `serverInfo` मधील `initialize` परिणाम | `io.modelcontextprotocol/serverInfo` परिणामात `_meta` |
| स्थिती | प्रत्येक कनेक्शनसाठी एक सत्र (`Mcp-Session-Id` HTTP वर) | काहीही नाही; प्रत्येक विनंती स्वतंत्र असते ([जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| परिणाम | साध्या परिणाम वस्तू | यामध्ये असते `resultType`, उदाहरणार्थ `"complete"` (SEP-2322); यादीच्या परिणामांतही असते `ttlMs` आणि `cacheScope` (SEP-2549) |
| आवृत्ती जुळत नाही | सर्व्हर आपल्या उत्तरात आवृत्ती निवडतो | `-32022` `UnsupportedProtocolVersionError` यासह `data.supported` ([आवृत्तीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python मध्ये सर्व्हरमधील बदल लहान आहे. `MCPServer` ची जागा घेते `FastMCP`, आणि
तीच प्रक्रिया जुन्या क्लायंटचा हँडशेकही स्वीकारते. म्हणूनच एका सर्व्हरने
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)मधून आधीचे आणि नंतरचे ट्रेस तयार केले:
खालील

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

क्लायंटमधील बदलात आवृत्ती खालच्या स्तरावर नेण्याची शक्यता लपलेली असते. स्वतः तयार केलेले स्तर अजूनही
SDK 2.3.0 वर 2025-11-25 वापरतात. `Client` डीफॉल्टने चौकशी करते:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

या [Python कार्डमध्ये](cards/python.md) आधीचे आणि नंतरचे संपूर्ण तपशील, तसेच
मोड तक्ता आणि टिपलेले ट्रेस आहेत.

## वायर वाचा: आधीचे, नंतरचे आणि फॉलबॅक

ही प्रयोगशाळेची टिप्पण्यांसह ट्रान्सक्रिप्ट आहे. ती कमिट केलेल्या तीन
ट्रेसमधून [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)तयार केली आहे. प्रत्येक `→` किंवा `←`
ओळ हा एक JSON-RPC संदेश आहे; तो संक्षिप्त केला असून, `…` काही फील्ड वगळलेली आहेत.
`→` हे क्लायंटकडून सर्व्हरकडे जाणारे आणि `←` हे सर्व्हरकडून क्लायंटकडे जाणारे आहे.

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

ट्रेस फाइल्समध्ये `event` सारख्या नोंदीही असतात `probe` आणि `negotiated`.
या क्लायंटच्या नोंदी आहेत, वायर संदेश नाहीत. `prove_revision()` त्याकडे दुर्लक्ष करते
आणि केवळ संदेशांवरून कालखंड ठरवते.

> [!TIP]
> ही ट्रान्सक्रिप्ट वाचण्यासाठी आहे. मशीनद्वारे तपासली जाणारी आवृत्ती
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) मध्ये आहे
> स्टेटलेस कोर धड्यात. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> कोणत्याही भाषेच्या सर्व्हरवर तिची पुनर्चाचणी करते; हे येथे दाखवले आहे
> [प्रत्येक भाषेची एका ट्रान्सक्रिप्टशी पडताळणी करा](#check-every-language-against-one-transcript).

## फॉलबॅक कधी करायचा ते ठरवा

या [stdio मागील-सुसंगततेच्या नियमांनुसार](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
दोन्ही कालखंडांना समर्थन देणारा क्लायंट **करायला हवा** इतर कोणत्याही विनंतीपूर्वी `server/discover`
वापरून चौकशी करा. परिणामावरून कालखंड ठरतो:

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

फॉलबॅक **अजिबात** एका विशिष्ट त्रुटी कोडवर अवलंबून नसावा, कारण जुन्या
सर्व्हरना अपरिचित पूर्व-`initialize` विनंतीसाठी “अंमलबजावणीनुसार ठरवलेल्या
त्रुटी (सामान्यतः `-32601` किंवा `-32602`) अजिबात उत्तर न देणे” असे प्रतिसाद देता येतात
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### परिणाम

| चौकशीचा परिणाम | विनिर्देशाचा निर्णय | या प्रयोगशाळेतील `negotiate()` | SDK 2.3.0 `mode="auto"` | चाचणी |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | आधुनिक. आवृत्ती निवडा `supportedVersions`. | आधुनिक | आधुनिक | `test_discover_success_runs_modern` |
| (b) `-32022` परस्पर समर्थित आवृत्तीसह | आधुनिक. सूचीतील आवृत्ती वापरा; फॉलबॅक करू नका. | त्या आवृत्तीवर पुन्हा एकदा प्रयत्न करते | पुन्हा एकदा प्रयत्न करते | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, परस्पर समर्थित आवृत्ती नाही | आधुनिक. फॉलबॅक करू नका. | `NoMutualVersionError` | अपयशी ठरते, जर `supported` फक्त आधुनिक आवृत्त्यांची यादी देत असेल; अन्यथा फॉलबॅक करते | `test_no_mutual_version_never_falls_back` |
| `-32020` किंवा `-32021` | ओळखलेल्या आधुनिक त्रुटींवरून आधुनिक सर्व्हर असल्याचे कळते | `ModernPeerError` | फॉलबॅक करते | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, दुसरी त्रुटी किंवा `DiscoverResult` | जुना. फॉलबॅक करा. | परवानगी असल्यासच फॉलबॅक करते | फॉलबॅक करते | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) टाइमआउटपर्यंत उत्तर नाही | जुना. फॉलबॅक करा. | परवानगी असल्यासच फॉलबॅक करते; टाइमआउट बदलता येतो | 10 सेकंदांनंतर फॉलबॅक करते | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| परवानगीची त्रुटी (`-32010`, या प्रयोगशाळेत वापरला जाणारा अंमलबजावणीनुसार ठरवलेला कोड) | शब्दशः अर्थाने, “इतर कोणतीही त्रुटी”; त्यामुळे जुना | `PermissionDeniedError`; कधीही फॉलबॅक करत नाही | फॉलबॅक करते | `test_permission_error_on_the_probe_never_falls_back` |

SDK स्तंभातील माहिती येथे आहे `negotiate_auto` मध्ये
`mcp/client/_probe.py` (L52-114). SDK परस्पर समर्थित `-32022` (L72-77)
असल्यास पुन्हा प्रयत्न करते आणि `initialize` इतर प्रत्येक JSON-RPC त्रुटीसाठी पाठवते (L80-81). त्याची चौकशीची
कालमर्यादा आहे `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

परवानगीची ओळ ही विनिर्देशाच्या शब्दशः मजकुरापासून प्रयोगशाळेने केलेली एक जाणीवपूर्वक वेगळी बाब आहे.
या
[आवृत्तीकरण पानावर](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
म्हटले आहे की, ओळखलेल्या आधुनिक त्रुटीखेरीज कोणतीही गोष्ट “जुना
सर्व्हर असल्याचे दर्शवते.” प्रयोगशाळा परवानगीच्या त्रुटीला कोणत्याही बाजूचा पुरावा मानत नाही आणि
थांबते. क्लायंट नेहमी असे करू शकतो: आधुनिक-आवृत्तीपुरता क्लायंट तरीही येथे
अपयशी ठरतो, आणि परवानगीशिवाय पाठवलेला `initialize` परवानगीची समस्या
सोडवत नाही.

### Streamable HTTP चे परिणाम

HTTP वर, दोन्ही कालखंडांना समर्थन देणारा क्लायंट **करू शकतो** आधी आधुनिक विनंतीचा प्रयत्न. येथे
`400 Bad Request`, तो **करायला हवा** मुख्य भाग तपासायला: ओळखलेली आधुनिक त्रुटी
म्हणजे पुन्हा प्रयत्न करा किंवा विनंती दुरुस्त करा; रिकामा किंवा न ओळखलेला मुख्य भाग म्हणजे
फॉलबॅक करा
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| प्रतिसाद | ही प्रयोगशाळा | चाचणी |
| --- | --- | --- |
| रिकाम्या मुख्य भागासह 400 | जुना असण्याची शक्यता. परवानगी असल्यासच फॉलबॅक करते. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 किंवा 403 | `PermissionDeniedError`, जुन्या आवृत्तीला परवानगी असली तरी | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx किंवा टाइमआउट | `PeerUnavailableError`. सेवा बंद असणे हा कालखंडाचा पुरावा नाही. | धोरण कोडने हाताळले आहे; गोठवलेला पीअर नाही |

HTTP नियम `400` मुख्य भागांबद्दल आहे. एखादा `401` किंवा `403` येतो
[प्राधिकरणाकडून](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
आवृत्तीकरणातून नाही; त्यामुळे प्रयोगशाळा त्याला कालखंडाचा पुरावा मानत नाही. TypeScript SDK चे
चौकशी धोरणही तोच निर्णय घेते. SDK 2.3.0 चे `mode="auto"` तसे करत नाही: HTTP वर,
साधा 401 JSON-RPC त्रुटी बनतो आणि क्लायंट आवृत्ती खालच्या स्तरावर नेतो.
`test_sdk_auto_mode_downgrades_on_a_bare_401` हे वर्तन नोंदवते, जेणेकरून तुम्हाला
प्रयोगशाळा त्याभोवती आवरण का घालते ते समजेल.

> [!IMPORTANT]
> टोकन नसल्यामुळे आवृत्ती खालच्या स्तरावर गेल्यास खरी समस्या लपते. क्लायंट
> 2025-11-25 वर कनेक्ट होतो, नंतर अपयशी ठरतो किंवा कमी वैशिष्ट्यांसह काम करतो; पण
> प्रमाणपत्रांकडे कोणी लक्ष देत नाही. कालखंडाचा विचार करण्यापूर्वी परवानगीच्या त्रुटी दाखवा.
> प्रथम.

## गुपचूप आवृत्ती खालच्या स्तरावर जाणे अपयशी ठरवा

विनिर्देशाच्या सुसंगतता मॅट्रिक्सनुसार आधुनिक-आवृत्तीपुरता क्लायंट जुन्या
सर्व्हरशी जोडल्यास अपयशी ठरतो; आणि क्लायंटने **करायला हवे** आधी चौकशी, जेणेकरून तो
निश्चितपणे अपयशी ठरेल आणि “वापरकर्त्याला कृतीयोग्य त्रुटी दाखवेल”
([आवृत्तीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
प्रयोगशाळा याची दोनदा खात्री करते:

1. **कनेक्ट करताना.** `negotiate(allow_legacy=False)` अपयशी ठरते
   `DowngradeRefusedError` चौकशीत जुनी आवृत्ती असल्याचे कळल्यास.
2. **ट्रेसवरून.** `require_modern(records)` अपयशी ठरते `SilentDowngradeError`
   वायरवर यशस्वी `server/discover` आणि त्यानंतरच्या प्रत्येक
   विनंतीमध्ये `2026-07-28` असल्याचे दिसल्याशिवाय `_meta`. CI तपासणीसाठी याचा वापर करा.

`test_client_requiring_modern_fails_loudly_on_old_peer` दोन्हींचा समावेश करते.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` दाखवते
दुसरी तपासणी का महत्त्वाची आहे: `Client(mode="2026-07-28")` चौकशी पाठवत नाही, त्यामुळे
जुना पीअर विनंती चालवतो; त्यानंतरच SDK प्रतिसाद नाकारतो. ट्रेस `tools/call` दाखवते की कॉल चालला आणि
ते नोंदवते. `require_modern` ते दर्शवते.

## समर्थित नसणे म्हणजे अपयश नव्हे

पीअर एखादी क्षमता जाहीर करत नसेल किंवा एखादे साधन सूचीबद्ध करत नसेल, तर प्रयोगशाळा
अहवाल देतो `unsupported` आणि काहीही पाठवत नाही. एखादा `failed` परिणाम म्हणजे विनंती
पाठवली गेली आणि काहीतरी बिघडले: JSON-RPC त्रुटी, `isError`किंवा असा निकाल जो
टूलचा `outputSchema`भंग करतो. या दोन्हींसाठी वेगवेगळे उपाय आवश्यक आहेत. Unsupported
म्हणजे दुसरा मार्ग निवडणे. Failed म्हणजे तपास करणे.

या [टूल्सच्या तपशीलामध्ये](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
म्हटले आहे की सर्व्हरनी **MUST** आउटपुट स्कीमाशी जुळणारे संरचित परिणाम परत करणे आवश्यक आहे, आणि क्लायंटनी
आणि क्लायंटनी **SHOULD** त्यांची पडताळणी करावी. SDK 2.3.0 मध्ये
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) येथे पडताळणी होते आणि "Invalid structured content returned by tool" हा संदेश देऊन त्रुटी निर्माण होते (L1154). दोन्ही कालखंडांत प्रयोगशाळेतील अहवालात याची नोंद
अशी होते `failed`;

| प्रकरण | परिणाम | चाचणी |
| --- | --- | --- |
| `structuredContent` जुळते `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` जुळत नाही `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources क्षमता नसलेला जुना peer | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## भाषांमधील बदल

प्रत्येक SDK मध्ये कुठेतरी 2025-11-25 हीच डीफॉल्ट आवृत्ती ठेवलेली आहे, त्यामुळे केवळ अपग्रेड केल्याने तुम्ही
जुन्या आवृत्तीवरच राहू शकता. काय बदलायचे ते या तक्त्यात दाखवले आहे. प्रत्येक कार्डमध्ये
तपशील आणि स्रोताच्या ओळी दिल्या आहेत.

| भाषा | आधी (2025-11-25 शैली) | नंतर (2026-07-28) | डाउनग्रेडचा धोका | स्रोत | कार्ड |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` सह `mode="auto"` किंवा `mode="2026-07-28"` | HTTP वर, `mode="auto"` साध्या 401 प्रतिसादावर डाउनग्रेड होते; आवृत्ती निश्चित केल्यास कोणतीही चाचणी होत नाही | [v2 मध्ये स्थलांतर](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, आणि core 2.4.0 तसेच `@modelcontextprotocol/node` 2.1.2; `serveStdio()` किंवा `createMcpHandler()` सह `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | डीफॉल्ट `connect()` अजूनही 2025 हँडशेक आहे | [2026-07-28 चे समर्थन](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | स्टेटफुल HTTP; `ProtocolVersion` आधीच्या आवृत्तीवर ठेवलेले | `ProtocolVersion = "2026-07-28"` सर्व्हर आणि क्लायंटच्या पर्यायांमध्ये; `WithHttpTransport(o => o.Stateless = true)` | आवृत्ती निश्चित न केलेला क्लायंट 5 सेकंदांच्या `DiscoverProbeTimeout`नंतर फॉलबॅक करतो, जो कोल्ड स्टार्टमध्ये चुकू शकतो | [v2.0.0 आवृत्ती](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` आणि `.client`, ज्यामध्ये जुना स्टेटलेस सर्व्हरही समाविष्ट आहे | `io.modelcontextprotocol.modern.server.McpServer` आणि `.modern.client.McpClient`; Spring AI `protocol=MODERN` | जुना स्टेटलेस प्रकार 2026-07-28 नाही; सेटिंग नसल्यास Spring AI जुनीच आवृत्ती वापरते | [v2.2.0 आवृत्ती](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` सह `ClientLifecycleMode::Discover` किंवा `Auto`; `with_legacy_session_mode(false)` | `serve()` अजूनही चालते `initialize` | [rmcp-v3.0.0 आवृत्ती](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

या अभ्यासक्रमात Go आणि Ruby हे ट्रॅक नाहीत. येथे दिलेल्या
[Go आणि Ruby संदर्भ टिपा](cards/reference-go-ruby.md) Go 1.9.0 च्या
`StreamableHTTPOptions.Stateless` आणि Ruby 1.13.0 च्या सबस्क्रिप्शन बसबद्दल आहेत.

> [!NOTE]
> बदलांच्या नोंदी प्रत्येक SDK च्या टॅग केलेल्या रिलीझ नोट्स आणि स्रोतांवरून घेतल्या आहेत. खालील
> सामायिक ट्रान्स्क्रिप्ट 2026-12-04 रोजी प्रत्येक भाषेत चालवली. प्रत्येक कार्डमध्ये
> लेखकाने त्यातील इतर कोणते स्निपेट चालवले हे सांगितले आहे.

### एका ट्रान्स्क्रिप्टच्या आधारे प्रत्येक भाषा तपासा

प्रत्येक भाषेचा स्टेटलेस कोअर सर्व्हर त्याच नऊ टप्प्यांच्या
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) सह
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)पुन्हा चालवतो. प्रत्येक चाचणी
`03-GettingStarted/17-stateless-core/solution/<language>`:

| भाषा | फोल्डर | बिल्ड | ट्रान्स्क्रिप्ट चाचणी | येथे चालवा |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | होय: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` नंतर `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | होय, stdio वरील उपायासह (खाली पहा) |
| C# | `dotnet` | `dotnet restore` नंतर `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | होय: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | होय: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | होय: `Ran 1 test`, `OK` |

या कमांडमध्ये Windows पथ वापरले आहेत. macOS किंवा Linux वर फॉरवर्ड स्लॅश वापरा.
नमुना CI मध्ये पाचही भाषांसाठी तीच ट्रान्स्क्रिप्ट चालते.

ट्रान्स्क्रिप्टमध्ये SDK मधील एक फरक आढळला. TypeScript SDK 2.4.0 चे `serveStdio`
पहिल्या आधुनिक विनंतीनंतर प्रोटोकॉल आवृत्ती तपासणे थांबते, त्यामुळे
असमर्थित आवृत्तीचा सर्व्हरपर्यंत पोहोचण्याऐवजी `-32022`परत येणे अपेक्षित होते. TypeScript मधील
उपायात प्रत्येक विनंतीसाठी लेबलयुक्त तपासणी जोडली आहे. याबद्दल
[TypeScript कार्डमध्ये](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
स्पष्टीकरण दिले आहे.

ही [क्षमता मॅट्रिक्स](capability-matrix.md) प्रत्येक वैशिष्ट्य आणि
भाषेसाठी, ते सिद्ध करणारी चाचणी, असमर्थित असणे अपेक्षित असलेली प्रकरणे,
आणि एखादा सेल UNVERIFIED का आहे याचे कारण दाखवते.

पर्यायी [दिनांकित रिमोट निरीक्षणात](remote-observations/README.md) दाखवले आहे
की हा फरक महत्त्वाचा का आहे: 5 डिसेंबर रोजी Microsoft Learn ने आधुनिक
शोध नाकारला, तर स्वतंत्रपणे निवडलेल्या जुन्या कनेक्शनने 2025-06-18 आवृत्तीशी हँडशेक केला.
या कॅप्चरमुळे अभ्यासक्रमाचे जुलैचे लक्ष्य बदलत नाही. नेहमीची प्रयोगशाळा ऑफलाइनच राहते.

## टियर्स आणि टूल्स वेगवेगळ्या प्रश्नांची उत्तरे देतात

- **SDK टियर्स.** येथील [SDK यादीत](https://modelcontextprotocol.io/docs/sdk),
  Rust आणि Ruby Tier 1 मध्ये, तर Java Tier 2 मध्ये आहेत. टियर म्हणजे
  एक्स्टेंशन समर्थनाची हमी नव्हे: [SDK टियर्स पृष्ठावर](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks सारखी एक्स्टेंशन्स "कोणत्याही टियरसाठी आवश्यक नाहीत" असे म्हटले आहे.
- **तीन तपासण्या, तीन प्रश्न.** पॅकेज रिस्टोर याचे उत्तर देते: "पिन केलेल्या
  आवृत्त्या जुळतात का?" [Inspector 2.18.0 मधील](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  यशस्वी प्रतिसाद याचे उत्तर देतो: "या सर्व्हरने या एका क्लायंटला प्रतिसाद दिला का?" यशस्वी
  [अपस्ट्रीम अनुरूपता](https://github.com/modelcontextprotocol/conformance)
  परिस्थिती याचे उत्तर देते: "सर्व्हर त्या परिस्थितीच्या अपेक्षेप्रमाणे वागतो का?"
  Conformance v0.1.16 हे 2026-03-27 रोजी, 2026-07-28 आवृत्तीच्या
  आधी प्रकाशित झाले; म्हणून तुमच्या लक्ष्य आवृत्तीला अनुरूप परिस्थिती आहे याची खात्री करा. या तिन्हींपैकी
  एकही गोष्ट विशिष्ट कनेक्शनने कोणती आवृत्ती वापरली हे सांगत नाही. ते ट्रेस
  सांगते.

## प्रयोगशाळा चालवा

येथून [`solution/python`](solution/python/README.md)पिन केलेला SDK स्थापित करा
आणि आधी आधुनिक peer, मग जुना peer वापरून पाहा:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

अपेक्षित आउटपुट:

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

दुसरी कमांड मुद्दाम एक्झिट कोड 1 देते. येथे
[Python उपायात](solution/python/README.md) इतर peers दिले आहेत: प्रतिसाद न देणारा
peer, निरर्थक डेटा देणारा peer आणि परवानगी त्रुटी देऊन नकार देणारा peer.

## पडताळणी

येथून `solution/python`चालवा:

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा `Ran 25 tests` आणि `OK`आहे. या सूटला नेटवर्कची गरज नाही, आणि चाचण्यांमध्ये
निःशब्द peer ची वाट पाहणाऱ्या चाचण्या झोपून राहण्याऐवजी 0.5 सेकंदांची टाइमआउट वापरतात. ती
हेही तपासते:

- कमिट केलेले आधीचे, नंतरचे आणि फॉलबॅक ट्रेस 2025-11-25,
  2026-07-28 आणि हेतुपुरस्सर केलेला फॉलबॅक सिद्ध करतात; तसेच नवीन कॅप्चर त्यांच्याशी जुळते
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 मध्ये `x-mcp-header` अॅनोटेशन `float` पॅरामीटरवर असल्यास
  टूलची नोंदणी करताना (`test_x_mcp_header_is_validated_at_registration`).
  ही [टूल्सची तपशीलपत्रिका](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  अॅनोटेशन फक्त integer, string आणि boolean पॅरामीटर्सवरच परवानगी देते.

या [Python उपायाच्या README मध्ये](solution/python/README.md#verify) सर्व 25
चाचण्या काय सिद्ध करतात ते दिले आहे.

## स्रोतांचा उगम

- विशिष्टता 2026-07-28:
  [stdio ची मागील आवृत्त्यांशी सुसंगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP ची मागील आवृत्त्यांशी सुसंगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [आवृत्तीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [टूल्स](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  आणि [बदलांची नोंद](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, आणि
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 च्या रिलीझ नोट्समध्ये](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  नोंदणीच्या वेळी होणाऱ्या `x-mcp-header` पडताळणीचे (#3620).
- वर्णन आहे. TypeScript, C#, Java, Rust, Go आणि Ruby चे स्रोत प्रत्येक
  [कार्डमध्ये](#language-deltas).
- दिले आहेत. मधील गोठवलेले peers `solution/python` त्यांच्या वायर बाइट्ससाठी
  फक्त मानक लायब्ररी वापरतात, त्यामुळे SDK अपग्रेडमुळे ते काय पाठवतात हे बदलू शकत नाही.

परत जा: [मॉड्यूलच्या शिक्षण मार्गावर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->