# नवंबर के पीयर पर माइग्रेट करें और साबित करें कि कौन-सा प्रोटोकॉल चला

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK अपग्रेड करने से यह पता नहीं चलता कि आपका कनेक्शन कौन-सा प्रोटोकॉल इस्तेमाल करता है। कोई
2026-07-28 के लिए बनाया गया क्लाइंट भी पुराने
सर्वर से 2025-11-25 पर बात कर सकता है, और कुछ भी विफल नहीं होता। इस लैब में, आप पुराने और नए पीयर की जाँच करते हैं, केवल तभी नवंबर वाले संशोधन पर वापस जाते हैं जब आपने इसकी अनुमति दी हो, और
एक वायर ट्रेस रिकॉर्ड करते हैं
जो साबित करता है कि कौन-सा संशोधन चला।

इसे एक फ़ोन कॉल की तरह समझें, जिसकी शुरुआत आप यह पूछकर करते हैं, "क्या आप नई
बोली बोलते हैं?" अगर वे उसी में जवाब देते हैं, तो आप बातचीत जारी रखते हैं। अगर वे कहते हैं, "हाँ, लेकिन केवल
इन संस्करणों में," तो आप उनमें से एक चुनते हैं और नई बोली में ही बात करते हैं। अगर वे
भ्रमित हों या जवाब न दें, तो आप पुरानी बोली पर चले जाते हैं, लेकिन केवल तभी जब इसकी
आपको अनुमति हो। और अगर वे कहते हैं, "आपको इस नंबर पर कॉल करने की अनुमति नहीं है," तो आप
बोली नहीं बदलते। आप जाकर अनुमति लेते हैं।

## सीखने के उद्देश्य

- वायर पर 2025-11-25 और 2026-07-28 के कनेक्शन की तुलना करें।
- जाँच करें `server/discover` और विनिर्देश में परिभाषित हर नतीजे को संभालें।
- ऐसा क्लाइंट बनाएँ जिसे 2026-07-28 आवश्यक हो और जो संस्करण घटाने के बजाय स्पष्ट रूप से विफल हो।
- अनुमति संबंधी त्रुटियों को अपने फ़ॉलबैक लॉजिक से बाहर रखें।
- असमर्थित सुविधा की रिपोर्ट, विफल सुविधा से अलग तरीके से करें।
- Python, TypeScript, C#, Java और Rust के लिए माइग्रेशन में हुए बदलाव खोजें, और
  हर बदलाव को एक साझा वायर ट्रांसक्रिप्ट से मिलाकर जाँचें।

## आवश्यक पूर्वज्ञान

पहले पूरा करें [स्टेटलेस अनुरोध और स्पष्ट हैंडल](../17-stateless-core/README.md)
यह पहले `server/discover`, प्रति-अनुरोध `_meta`और साझा
वायर ट्रांसक्रिप्ट प्रस्तुत करता है, जिसका यह लैब फिर इस्तेमाल करता है।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# समाधान](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust समाधान](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java समाधान](solution/java/README.md) |

यह लैब ऑफ़लाइन है। हर पीयर एक स्थानीय प्रक्रिया है, और किसी क्लाउड संसाधन या
क्रेडेंशियल की आवश्यकता नहीं है। मुख्य ट्रैक Python है, और स्थिर Python पीयर
में [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) हर भाषा को सेवा देते हैं। TypeScript,
C#, Rust और Java समाधान अपने SDK के साथ उन्हीं पीयर का उपयोग करते हैं और
अपना ट्रेस रिकॉर्ड करते हैं। Java SDK 2.2.0 में स्वचालित फ़ॉलबैक नहीं है, इसलिए Java
समाधान संस्करण घटाने को एक स्पष्ट विकल्प बनाता है। हर भाषा के लिए एक
[माइग्रेशन कार्ड भी है](#language-deltas)। Go केवल संदर्भ नोट के रूप में है।

## संशोधनों के बीच क्या बदला

यह [2026-07-28 का बदलाव-विवरण](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
हटाता है `initialize` हैंडशेक और सेशन (SEP-2575, SEP-2567)। ये
वे बदलाव हैं जिन्हें आप वायर पर देख सकते हैं:

| | 2025-11-25 (पहले) | 2026-07-28 (बाद में) |
| --- | --- | --- |
| शुरुआत | `initialize`, फिर `notifications/initialized` | वैकल्पिक `server/discover` जाँच |
| संस्करण कहाँ रहता है | हैंडशेक में, प्रति कनेक्शन एक बार | में `_meta` हर अनुरोध पर |
| सर्वर की पहचान | `serverInfo` में `initialize` परिणाम | `io.modelcontextprotocol/serverInfo` परिणाम में `_meta` |
| स्थिति | प्रति कनेक्शन एक सेशन (`Mcp-Session-Id` HTTP पर) | कोई नहीं; हर अनुरोध स्वतंत्र है ([जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| नतीजे | साधारण परिणाम ऑब्जेक्ट | इसमें शामिल हैं `resultType`, जैसे `"complete"` (SEP-2322); सूची वाले नतीजों में भी शामिल है `ttlMs` और `cacheScope` (SEP-2549) |
| संस्करण बेमेल | सर्वर अपने जवाब में संस्करण चुनता है | `-32022` `UnsupportedProtocolVersionError` के साथ `data.supported` ([संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python में, सर्वर का बदलाव छोटा है। `MCPServer` को प्रतिस्थापित करता है `FastMCP`, और
वही प्रक्रिया अब भी पुराने क्लाइंट के हैंडशेक को स्वीकार करती है। इसीलिए एक ही सर्वर ने
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), पहले और बाद के दोनों ट्रेस बनाए
जिन्हें नीचे दिखाया गया है:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

क्लाइंट में होने वाला बदलाव ही वह जगह है जहाँ संस्करण घटाना छिपा होता है। हाथ से बनाए गए लेयर अब भी
SDK 2.3.0 पर 2025-11-25 बोलते हैं। `Client` डिफ़ॉल्ट रूप से जाँच करता है:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

इस [Python कार्ड](cards/python.md) में पहले और बाद का पूरा विवरण, साथ में
मोड तालिका और रिकॉर्ड किए गए ट्रेस हैं।

## वायर पढ़ें: पहले, बाद में और फ़ॉलबैक

यह लैब का टिप्पणियों सहित ट्रांसक्रिप्ट है। इसे तीन कमिट किए गए ट्रेस से बनाया गया है
में [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)। हर `→` या `←`
पंक्ति एक JSON-RPC संदेश है, जिसे संक्षिप्त किया गया है; इसमें `…` उन फ़ील्ड के लिए है जिन्हें हटाया गया था।
`→` क्लाइंट से सर्वर की ओर है और `←` सर्वर से क्लाइंट की ओर है।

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

ट्रेस फ़ाइलों में ये भी हैं `event` जैसे रिकॉर्ड `probe` और `negotiated`.
ये क्लाइंट के नोट हैं, वायर संदेश नहीं। `prove_revision()` उन्हें अनदेखा करता है
और केवल संदेशों के आधार पर तय करता है कि कौन-सा युग है।

> [!TIP]
> यह ट्रांसक्रिप्ट पढ़ने के लिए है। मशीन-जाँचा गया ट्रांसक्रिप्ट
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) में है
> स्टेटलेस कोर पाठ। [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> यह किसी भी भाषा के सर्वर के विरुद्ध इसे फिर चलाता है, जैसा कि इसमें दिखाया गया है
> [हर भाषा को एक ट्रांसक्रिप्ट से जाँचें](#check-every-language-against-one-transcript).

## तय करें कि फ़ॉलबैक कब करना है

यह [stdio की पिछली-संगतता के नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
कहते हैं कि दोनों युगों का समर्थन करने वाला क्लाइंट **चाहिए** किसी अन्य अनुरोध से पहले `server/discover`
से जाँच करे। नतीजा तय करता है कि कौन-सा युग इस्तेमाल होगा:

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

फ़ॉलबैक **नहीं होना चाहिए** किसी एक विशिष्ट त्रुटि कोड पर आधारित, क्योंकि पुराने
सर्वर, अज्ञात पूर्व-`initialize` अनुरोध का जवाब "कार्यान्वयन-परिभाषित
त्रुटियों (देते हैं, आम तौर पर `-32601` या `-32602`) या बिल्कुल जवाब नहीं देते"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio के नतीजे

| जाँच का नतीजा | विनिर्देश का निर्णय | इस लैब का `negotiate()` | SDK 2.3.0 `mode="auto"` | परीक्षण |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | आधुनिक। से कोई संस्करण चुनें `supportedVersions`. | आधुनिक | आधुनिक | `test_discover_success_runs_modern` |
| (b) `-32022` आपस में समर्थित संस्करण के साथ | आधुनिक। सूचीबद्ध संस्करण इस्तेमाल करें; फ़ॉलबैक न करें। | उस संस्करण पर एक बार फिर प्रयास करता है | एक बार फिर प्रयास करता है | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, कोई साझा संस्करण नहीं | आधुनिक। फ़ॉलबैक न करें। | `NoMutualVersionError` | यदि `supported` केवल आधुनिक संस्करण सूचीबद्ध करता है तो त्रुटि देता है; अन्यथा फ़ॉलबैक करता है | `test_no_mutual_version_never_falls_back` |
| `-32020` या `-32021` | पहचानी गई आधुनिक त्रुटियाँ आधुनिक सर्वर की पहचान करती हैं | `ModernPeerError` | फ़ॉलबैक करता है | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, कोई अन्य त्रुटि, या ऐसा परिणाम जो `DiscoverResult` | पुराना। फ़ॉलबैक करें। | केवल अनुमति होने पर फ़ॉलबैक करता है | फ़ॉलबैक करता है | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) समय-सीमा के भीतर कोई जवाब नहीं | पुराना। फ़ॉलबैक करें। | केवल अनुमति होने पर फ़ॉलबैक करता है; समय-सीमा को इंजेक्ट किया जा सकता है | 10 सेकंड बाद फ़ॉलबैक करता है | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| अनुमति त्रुटि (`-32010`, इस लैब में इस्तेमाल किया गया कार्यान्वयन-परिभाषित कोड) | शाब्दिक अर्थ में, "कोई अन्य त्रुटि", इसलिए पुराना | `PermissionDeniedError`; कभी फ़ॉलबैक नहीं करता | फ़ॉलबैक करता है | `test_permission_error_on_the_probe_never_falls_back` |

SDK वाला स्तंभ यहाँ से लिया गया है `negotiate_auto` में
`mcp/client/_probe.py` (L52-114)। SDK, साझा `-32022` (L72-77)
पर फिर प्रयास करता है और `initialize` अन्य हर JSON-RPC त्रुटि के लिए भेजता है (L80-81)। इसकी जाँच का
समय-सीमा है `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

अनुमति वाली पंक्ति विनिर्देश के शाब्दिक अर्थ से लैब का एक जानबूझकर किया गया विचलन है।
का
[संस्करण निर्धारण वाला पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
कहता है कि पहचानी गई आधुनिक त्रुटि के अलावा बाकी सब "पुराने
सर्वर की पहचान करता है।" लैब अनुमति त्रुटि को किसी भी ओर का सबूत नहीं मानता और
रुक जाता है। क्लाइंट के लिए यह विकल्प हमेशा खुला है: केवल आधुनिक संस्करण वाला क्लाइंट यहाँ
वैसे भी विफल होता है, और अनुमति के बिना भेजा गया `initialize` अनुमति की
समस्या को ठीक नहीं करता।

### स्ट्रीम करने योग्य HTTP के नतीजे

HTTP पर, दोनों युगों का क्लाइंट **सकता है** पहले आधुनिक अनुरोध आज़मा सकता है।
`400 Bad Request`पर **चाहिए** बॉडी की जाँच करनी चाहिए: पहचानी गई आधुनिक त्रुटि का मतलब है कि अनुरोध दोबारा आज़माएँ या ठीक करें, और खाली या अपरिचित बॉडी का मतलब है
कि अनुरोध दोबारा आज़माएँ या ठीक करें, और खाली या अपरिचित बॉडी का मतलब है
फ़ॉलबैक करना
([स्ट्रीम करने योग्य HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| जवाब | यह लैब | परीक्षण |
| --- | --- | --- |
| खाली बॉडी के साथ 400 | पुराने सर्वर की संभावना। केवल अनुमति होने पर फ़ॉलबैक करता है। | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 या 403 | `PermissionDeniedError`, तब भी जब पुराने संस्करण पर जाने की अनुमति हो | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx या समय-सीमा समाप्त | `PeerUnavailableError`। सेवा बाधित होना युग का प्रमाण नहीं है। | नीति कोड में शामिल; कोई स्थिर पीयर नहीं |

HTTP नियम `400` बॉडी के बारे में है। एक `401` या `403` से आता है
[प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
संस्करण निर्धारण से नहीं, इसलिए लैब इसे कभी युग का संकेत नहीं मानता। TypeScript SDK की
जाँच नीति भी यही निर्णय लेती है। SDK 2.3.0 का `mode="auto"` ऐसा नहीं करता: HTTP पर,
सादा 401 JSON-RPC त्रुटि बन जाता है और क्लाइंट संस्करण घटा देता है।
`test_sdk_auto_mode_downgrades_on_a_bare_401` इस व्यवहार को रिकॉर्ड करता है, ताकि आप
देख सकें कि लैब इसके चारों ओर रैपर क्यों लगाता है।

> [!IMPORTANT]
> गुम टोकन के कारण किया गया संस्करण-डाउनग्रेड असली समस्या छिपा देता है। क्लाइंट
> 2025-11-25 पर कनेक्ट होता है, फिर बाद में विफल होता है या कम सुविधाओं के साथ काम करता है, और
> कोई भी क्रेडेंशियल की जाँच नहीं करता। युग पर विचार करने से पहले
> अनुमति त्रुटियाँ उठाएँ।

## बिना बताए होने वाले संस्करण-डाउनग्रेड को विफल बनाएँ

विनिर्देश की संगतता मैट्रिक्स कहती है कि पुराने सर्वर के सामने केवल आधुनिक संस्करण वाला क्लाइंट
विफल होता है, और क्लाइंट **चाहिए** पहले जाँच करे, ताकि वह
निश्चित रूप से विफल हो और "उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाए"
([संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
लैब इसे दो बार लागू करता है:

1. **कनेक्ट करते समय.** `negotiate(allow_legacy=False)` त्रुटि उठाता है
   `DowngradeRefusedError` जब जाँच बताती है कि सर्वर पुराना है।
2. **ट्रेस से.** `require_modern(records)` त्रुटि उठाता है `SilentDowngradeError`
   जब तक वायर पर सफल `server/discover` और बाद के हर
   अनुरोध में `2026-07-28` न दिखे `_meta`। इसे CI गार्ड के रूप में इस्तेमाल करें।

`test_client_requiring_modern_fails_loudly_on_old_peer` दोनों स्थितियों को कवर करता है।
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` दिखाता है
कि दूसरा गार्ड क्यों महत्वपूर्ण है: `Client(mode="2026-07-28")` कोई जाँच नहीं भेजता, इसलिए
पुराना पीयर चलने देता है `tools/call` और फिर SDK जवाब को अस्वीकार कर देता है। ट्रेस
दिखाता है कि कॉल चला था, और `require_modern` इसे चिह्नित करता है।

## असमर्थित होना विफल होना नहीं है

जब किसी पीयर द्वारा कोई क्षमता घोषित नहीं की जाती, या कोई टूल सूचीबद्ध नहीं होता, तो लैब
रिपोर्ट करता है `unsupported` और कुछ नहीं भेजता। एक `failed` परिणाम का अर्थ है कि अनुरोध
भेजा गया और कुछ गड़बड़ हुई: JSON-RPC त्रुटि, `isError`, या ऐसा परिणाम जो
टूल के `outputSchema`को तोड़ता है। दोनों के लिए अलग-अलग सुधार चाहिए। असमर्थित
का अर्थ है कि आप कोई दूसरा रास्ता चुनते हैं। विफल का अर्थ है कि आप जाँच-पड़ताल करते हैं।

tools [टूल्स स्पेसिफ़िकेशन](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
कहता है कि सर्वर **अवश्य** ऐसे संरचित परिणाम लौटाएँ जो आउटपुट
स्कीमा के अनुरूप हों, और क्लाइंट को **चाहिए** उनकी जाँच करनी चाहिए। SDK 2.3.0 जाँच करता है
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) और "टूल द्वारा अमान्य संरचित सामग्री लौटाई गई" त्रुटि देता है (L1154).
लैब इसे `failed`के रूप में रिपोर्ट करता है, दोनों युगों में।

| मामला | परिणाम | जाँच |
| --- | --- | --- |
| `structuredContent` मेल खाता है `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` टूटता है `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| संसाधन क्षमता के बिना पुराना पीयर | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## भाषाओं के अंतर

हर SDK कहीं-न-कहीं 2025-11-25 को डिफ़ॉल्ट बनाए रखता है, इसलिए केवल अपग्रेड करने से आप
पुराने संशोधन पर बने रह सकते हैं। यह तालिका बताती है कि क्या बदलना है। हर कार्ड में
विवरण और स्रोत पंक्तियाँ हैं।

| भाषा | पहले (2025-11-25 शैली) | बाद में (2026-07-28) | डाउनग्रेड का जोखिम | स्रोत | कार्ड |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` के साथ `mode="auto"` या `mode="2026-07-28"` | HTTP पर, `mode="auto"` साधारण 401 मिलने पर डाउनग्रेड करता है; पिन करने पर कोई प्रोब नहीं भेजा जाता | [v2 में माइग्रेट करना](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | क्लाइंट, सर्वर और कोर 2.4.0 के साथ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` या `createMcpHandler()` के साथ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | एक डिफ़ॉल्ट `connect()` अब भी 2025 हैंडशेक का उपयोग करता है | [2026-07-28 का समर्थन](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | स्टेटफुल HTTP; `ProtocolVersion` पहले के संशोधन पर छोड़ दिया गया | `ProtocolVersion = "2026-07-28"` सर्वर और क्लाइंट विकल्पों पर; `WithHttpTransport(o => o.Stateless = true)` | बिना पिन किया गया क्लाइंट 5 सेकंड के बाद फ़ॉलबैक करता है `DiscoverProbeTimeout`, जिसे कोल्ड स्टार्ट में चूक जाना संभव है | [v2.0.0 रिलीज़](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` और `.client`, जिसमें पुराना स्टेटलेस सर्वर भी शामिल है | `io.modelcontextprotocol.modern.server.McpServer` और `.modern.client.McpClient`; Spring AI `protocol=MODERN` | पुराना स्टेटलेस संस्करण 2026-07-28 नहीं है; सेटिंग के बिना Spring AI पुराना ही रहता है | [v2.2.0 रिलीज़](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` के साथ `ClientLifecycleMode::Discover` या `Auto`; `with_legacy_session_mode(false)` | `serve()` अब भी चलता है `initialize` | [rmcp-v3.0.0 रिलीज़](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go और Ruby इस पाठ्यक्रम के ट्रैक नहीं हैं।
[Go और Ruby के संदर्भ नोट्स](cards/reference-go-ruby.md) Go 1.9.0 के
`StreamableHTTPOptions.Stateless` और Ruby 1.13.0 के सब्सक्रिप्शन बस को कवर करते हैं।

> [!NOTE]
> अंतर वाली पंक्तियाँ हर SDK के टैग किए गए रिलीज़ नोट्स और स्रोत से ली गई हैं।
> नीचे दिया गया साझा ट्रांसक्रिप्ट 2026-12-04 को हर भाषा में चलाया गया था। हर कार्ड
> बताता है कि उसके लेखक ने उसके दूसरे किन स्निपेट को चलाया।

### एक ही ट्रांसक्रिप्ट के विरुद्ध हर भाषा की जाँच करें

हर भाषा का स्टेटलेस कोर सर्वर उन्हीं नौ चरणों को फिर से चलाता है
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) के साथ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). हर एक को यहाँ से चलाएँ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| भाषा | फ़ोल्डर | बिल्ड | ट्रांसक्रिप्ट जाँच | यहाँ चलाएँ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | हाँ: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` फिर `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | हाँ, stdio वर्कअराउंड के साथ (नीचे देखें) |
| C# | `dotnet` | `dotnet restore` फिर `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | हाँ: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | हाँ: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | हाँ: `Ran 1 test`, `OK` |

कमांड में Windows पथ इस्तेमाल किए गए हैं। macOS या Linux पर फ़ॉरवर्ड स्लैश इस्तेमाल करें।
नमूना CI सभी पाँच भाषाओं के लिए वही ट्रांसक्रिप्ट चलाता है।

ट्रांसक्रिप्ट में SDK का एक विचलन मिला। TypeScript SDK 2.4.0 का `serveStdio`
पहली आधुनिक रिक्वेस्ट के बाद प्रोटोकॉल संस्करण की जाँच करना बंद कर देता है, इसलिए एक
असमर्थित संस्करण सर्वर तक पहुँच गया, बजाय इसके कि `-32022`लौटाया जाता।
TypeScript समाधान प्रति-रिक्वेस्ट लेबल वाली जाँच जोड़ता है।
[TypeScript कार्ड](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
इसकी व्याख्या करता है।

द [क्षमता मैट्रिक्स](capability-matrix.md) हर सुविधा और
भाषा के लिए, उस जाँच को सूचीबद्ध करता है जो उसे प्रमाणित करती है, उन मामलों को जिनके असमर्थित होने की अपेक्षा है, और उस कारण को जिसके चलते कोई सेल UNVERIFIED है।
साथ ही उस कारण को भी बताता है जिसके चलते कोई सेल UNVERIFIED है।

वैकल्पिक [दिनांकित रिमोट अवलोकन](remote-observations/README.md) दिखाता है
कि यह अंतर क्यों मायने रखता है: 5 दिसंबर को Microsoft Learn ने आधुनिक
डिस्कवरी से इनकार कर दिया, जबकि अलग से चुने गए पुराने कनेक्शन ने 2025-06-18 पर बातचीत की।
इन कैप्चर से पाठ्यक्रम का जुलाई लक्ष्य नहीं बदलता। सामान्य लैब ऑफ़लाइन ही रहता है।

## स्तर और टूल अलग-अलग सवालों के जवाब देते हैं

- **SDK स्तर.** पर [SDK सूची](https://modelcontextprotocol.io/docs/sdk),
  Rust और Ruby Tier 1 में हैं और Java Tier 2 में। कोई स्तर
  एक्सटेंशन समर्थन की गारंटी नहीं देता: [SDK स्तर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers)
  कहता है कि Tasks जैसे एक्सटेंशन "किसी भी स्तर के लिए आवश्यक नहीं हैं।"
- **तीन जाँचें, तीन सवाल.** पैकेज रिस्टोर इस सवाल का जवाब देता है: "क्या पिन किए गए
  संस्करण हल होते हैं?" [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  की सफलता इस सवाल का जवाब देती है: "क्या इस सर्वर ने इस एक क्लाइंट को जवाब दिया?" पास हुआ
  [अपस्ट्रीम अनुरूपता](https://github.com/modelcontextprotocol/conformance)
  परिदृश्य इस सवाल का जवाब देता है: "क्या सर्वर वैसा व्यवहार करता है जैसी उस परिदृश्य से अपेक्षा है?"
  अनुरूपता v0.1.16, 2026-07-28 के संशोधन से पहले, 2026-03-27 को प्रकाशित हुआ था,
  इसलिए जाँच लें कि कोई परिदृश्य आपके लक्षित संशोधन को कवर करता है। इन तीनों में से कोई भी
  यह नहीं बताता कि किसी विशेष कनेक्शन ने कौन-सा संशोधन चलाया। ट्रेस
  यह बताता है।

## लैब चलाएँ

यहाँ से [`solution/python`](solution/python/README.md)पिन किया गया SDK इंस्टॉल करें
और पहले आधुनिक पीयर, फिर पुराने पीयर को आज़माएँ:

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

दूसरी कमांड जान-बूझकर कोड 1 के साथ समाप्त होती है।
[Python समाधान](solution/python/README.md) अन्य पीयर सूचीबद्ध करता है: एक जो चुप रहता है,
एक जो ग़लत डेटा देता है, और एक जो अनुमति त्रुटि के साथ अनुरोध अस्वीकार करता है।

## सत्यापन करें

यहाँ से `solution/python`चलाएँ:

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा करें `Ran 25 tests` और `OK`. सुइट को नेटवर्क की ज़रूरत नहीं है, और परीक्षण
जो चुप पीयर की प्रतीक्षा करते हैं, वे सोने के बजाय 0.5-सेकंड टाइमआउट के बाद पास होते हैं। यह
यह भी जाँचता है कि:

- कमिट किए गए पहले, बाद के और फ़ॉलबैक ट्रेस 2025-11-25,
  2026-07-28 और जान-बूझकर किए गए फ़ॉलबैक को प्रमाणित करते हैं, और नया कैप्चर उनसे मेल खाता है
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 एक `x-mcp-header` एनोटेशन को `float` पैरामीटर पर तब अस्वीकार करता है, जब
  आप टूल को पंजीकृत करते हैं (`test_x_mcp_header_is_validated_at_registration`).
  द [टूल्स स्पेसिफ़िकेशन](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  एनोटेशन की अनुमति केवल पूर्णांक, स्ट्रिंग और बूलियन पैरामीटर पर देता है।

द [Python समाधान की README](solution/python/README.md#verify) सभी 25
परीक्षणों को उनके प्रमाणित किए जाने वाले तथ्य से जोड़ती है।

## स्रोत का उद्गम

- विशिष्टता 2026-07-28:
  [stdio की पिछली संस्करणों के साथ संगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP की पिछली संस्करणों के साथ संगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [टूल्स](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  और [बदलावों का लेखा](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, और
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  पंजीकरण के समय होने वाले `x-mcp-header` सत्यापन का वर्णन करते हैं (#3620).
- TypeScript, C#, Java, Rust, Go और Ruby के स्रोत हर
  [कार्ड](#language-deltas).
- में सूचीबद्ध हैं। `solution/python` के फ़्रीज़ किए गए पीयर अपने वायर बाइट्स के लिए केवल मानक लाइब्रेरी का उपयोग करते हैं,
  इसलिए SDK अपग्रेड उनके भेजे जाने वाले डेटा को नहीं बदल सकता।

यहाँ लौटें: [मॉड्यूल का सीखने का पथ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->