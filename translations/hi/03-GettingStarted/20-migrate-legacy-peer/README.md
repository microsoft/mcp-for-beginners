# नवंबर के पीयर को माइग्रेट करें और साबित करें कि कौन-सा प्रोटोकॉल चला

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK अपग्रेड करने से यह पता नहीं चलता कि आपका कनेक्शन कौन-सा प्रोटोकॉल इस्तेमाल करता है।
2026-07-28 के लिए बनाया गया क्लाइंट अब भी किसी पुराने
सर्वर से 2025-11-25 पर बात कर सकता है, और कुछ भी विफल नहीं होता। इस लैब में, आप पुराने और नए पीयर की जाँच करते हैं, तभी नवंबर
संशोधन पर वापस जाते हैं जब आपने इसकी अनुमति दी हो, और एक वायर ट्रेस दर्ज करते हैं
जो साबित करता है कि कौन-सा संशोधन चला।

इसे ऐसे समझें जैसे फ़ोन कॉल की शुरुआत में आप पूछते हैं, “क्या आप नई
बोली बोलते हैं?” अगर वे उसी में जवाब दें, तो आप जारी रखते हैं। अगर वे कहें, “हाँ, लेकिन केवल
इन संस्करणों में,” तो आप उनमें से एक चुनते हैं और नई बोली जारी रखते हैं। अगर वे
भ्रमित हों या जवाब न दें, तो आप पुरानी बोली पर स्विच करते हैं, लेकिन केवल तभी जब आपको इसकी
अनुमति हो। और अगर वे कहें, “आपको इस नंबर पर कॉल करने की अनुमति नहीं है,” तो आप
बोलियाँ नहीं बदलते। आप जाकर अनुमति लेते हैं।

## सीखने के उद्देश्य

- वायर पर 2025-11-25 कनेक्शन की तुलना 2026-07-28 कनेक्शन से करें।
- जाँच करें `server/discover` और विनिर्देश में बताए गए हर परिणाम को संभालें।
- ऐसा क्लाइंट बनाएँ जिसके लिए 2026-07-28 आवश्यक हो, और जो डाउनग्रेड होने के बजाय स्पष्ट रूप से विफल हो।
- अनुमति संबंधी त्रुटियों को अपने फ़ॉलबैक लॉजिक से बाहर रखें।
- असमर्थित सुविधा की रिपोर्ट, विफल सुविधा से अलग तरीके से करें।
- Python, TypeScript, C#, Java और Rust के लिए माइग्रेशन में हुए बदलाव ढूँढ़ें, और
  हर बदलाव की जाँच एक ही साझा वायर ट्रांसक्रिप्ट से करें।

## पूर्वापेक्षाएँ

पहले पूरा करें [स्टेटलेस अनुरोध और स्पष्ट हैंडल](../17-stateless-core/README.md)
। इसमें `server/discover`, प्रति-अनुरोध `_meta`और वह साझा
वायर ट्रांसक्रिप्ट शामिल है जिसका इस लैब में दोबारा उपयोग किया गया है।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# समाधान](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust समाधान](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java समाधान](solution/java/README.md) |

यह लैब ऑफ़लाइन है। हर पीयर एक स्थानीय प्रक्रिया है, और किसी क्लाउड संसाधन या
क्रेडेंशियल की ज़रूरत नहीं है। मुख्य ट्रैक Python का है, और फ़्रीज़ किए गए Python पीयर
में [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) हर भाषा को सेवा देते हैं। TypeScript,
C#, Rust और Java समाधान उन्हीं पीयर को अपने SDK के साथ चलाते हैं और
अपना ट्रेस दर्ज करते हैं। Java SDK 2.2.0 में स्वचालित फ़ॉलबैक नहीं है, इसलिए Java
समाधान डाउनग्रेड को स्पष्ट विकल्प बनाता है। हर भाषा के लिए एक
[माइग्रेशन कार्ड](#language-deltas)भी है। Go केवल संदर्भ नोट है।

## संशोधनों के बीच क्या बदला

2026-07-28 का [चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
हटाता है `initialize` हैंडशेक और सेशन (SEP-2575, SEP-2567)। ये
वे बदलाव हैं जिन्हें आप वायर पर देख सकते हैं:

| | 2025-11-25 (पहले) | 2026-07-28 (बाद में) |
| --- | --- | --- |
| आरंभ | `initialize`, फिर `notifications/initialized` | वैकल्पिक `server/discover` जाँच |
| संस्करण कहाँ दर्ज होता है | हैंडशेक में, हर कनेक्शन पर एक बार | में `_meta` हर अनुरोध पर |
| सर्वर की पहचान | `serverInfo` में `initialize` परिणाम | `io.modelcontextprotocol/serverInfo` परिणाम में `_meta` |
| स्थिति | हर कनेक्शन के लिए एक सेशन (`Mcp-Session-Id` HTTP पर) | कोई नहीं; हर अनुरोध स्वतंत्र है ([जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| परिणाम | साधारण परिणाम ऑब्जेक्ट | इसमें शामिल है `resultType`, जैसे `"complete"` (SEP-2322); सूची वाले परिणामों में यह भी शामिल है `ttlMs` और `cacheScope` (SEP-2549) |
| संस्करण में बेमेल | सर्वर अपने जवाब में एक संस्करण चुनता है | `-32022` `UnsupportedProtocolVersionError` के साथ `data.supported` ([संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python में, सर्वर का बदलाव छोटा है। `MCPServer` की जगह लेता है `FastMCP`, और
वही प्रक्रिया अब भी पुराने क्लाइंट का हैंडशेक स्वीकार करती है। इसीलिए एक ही सर्वर ने
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)से पहले और बाद के दोनों ट्रेस तैयार किए
हैं:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

क्लाइंट में बदलाव के दौरान डाउनग्रेड छिप सकते हैं। हाथ से बनाए गए लेयर अब भी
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

इस [Python कार्ड](cards/python.md) में पहले और बाद की पूरी जानकारी,
मोड तालिका और कैप्चर किए गए ट्रेस हैं।

## वायर पढ़ें: पहले, बाद में और फ़ॉलबैक

यह लैब का टिप्पणियों सहित ट्रांसक्रिप्ट है। इसे तीन कमिट किए गए
ट्रेस से बनाया गया है [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)। हर `→` या `←`
पंक्ति एक JSON-RPC संदेश है, जिसे संक्षिप्त किया गया है; इसमें `…` वे फ़ील्ड शामिल हैं जिन्हें हटाया गया था।
`→` क्लाइंट से सर्वर की ओर जाता है और `←` सर्वर से क्लाइंट की ओर जाता है।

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

ट्रेस फ़ाइलों में `event` जैसे रिकॉर्ड भी होते हैं `probe` और `negotiated`.
ये क्लाइंट के नोट हैं, वायर संदेश नहीं। `prove_revision()` इन्हें अनदेखा करता है
और केवल संदेशों के आधार पर युग का निर्णय करता है।

> [!TIP]
> यह ट्रांसक्रिप्ट पढ़ने के लिए है। मशीन द्वारा जाँचा गया ट्रांसक्रिप्ट यहाँ है
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) में
> स्टेटलेस कोर पाठ। [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> इसे किसी भी भाषा के सर्वर के साथ दोबारा चलाता है, जैसा कि यहाँ दिखाया गया है
> [हर भाषा को एक ही ट्रांसक्रिप्ट से जाँचें](#check-every-language-against-one-transcript).

## तय करें कि फ़ॉलबैक कब करना है

stdio के [पिछली-संगतता नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
कहते हैं कि दोनों युगों का समर्थन करने वाले क्लाइंट को **चाहिए** इससे जाँच करनी चाहिए `server/discover`
किसी अन्य अनुरोध से पहले। परिणाम से युग तय होता है:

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

फ़ॉलबैक **नहीं होना चाहिए** किसी एक विशिष्ट त्रुटि कोड पर निर्भर, क्योंकि पुराने
सर्वर किसी अज्ञात प्री-`initialize` अनुरोध का जवाब “कार्यान्वयन-निर्धारित
त्रुटियों (जो आम तौर पर `-32601` या `-32602`) बिल्कुल भी नहीं” के साथ देते हैं
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio के परिणाम

| जाँच का परिणाम | विनिर्देश का निर्णय | इस लैब का `negotiate()` | SDK 2.3.0 `mode="auto"` | परीक्षण |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | आधुनिक। से कोई संस्करण चुनें `supportedVersions`. | आधुनिक | आधुनिक | `test_discover_success_runs_modern` |
| (b) `-32022` आपसी संस्करण के साथ | आधुनिक। सूची में दिया गया संस्करण इस्तेमाल करें; फ़ॉलबैक न करें। | उस संस्करण पर एक बार फिर कोशिश करता है | एक बार फिर कोशिश करता है | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, कोई आपसी संस्करण नहीं | आधुनिक। फ़ॉलबैक न करें। | `NoMutualVersionError` | यदि `supported` में केवल आधुनिक संस्करण सूचीबद्ध हैं तो त्रुटि देता है; अन्यथा फ़ॉलबैक करता है | `test_no_mutual_version_never_falls_back` |
| `-32020` या `-32021` | पहचानी गई आधुनिक त्रुटियाँ आधुनिक सर्वर की पहचान करती हैं | `ModernPeerError` | फ़ॉलबैक करता है | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, कोई दूसरी त्रुटि, या ऐसा परिणाम जो `DiscoverResult` | पुराना। फ़ॉलबैक करें। | केवल अनुमति होने पर फ़ॉलबैक करता है | फ़ॉलबैक करता है | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) टाइमआउट तक कोई जवाब नहीं | पुराना। फ़ॉलबैक करें। | केवल अनुमति होने पर फ़ॉलबैक करता है; टाइमआउट इंजेक्ट किया जा सकता है | 10 सेकंड बाद फ़ॉलबैक करता है | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| अनुमति त्रुटि (`-32010`, इस लैब में इस्तेमाल किया गया कार्यान्वयन-निर्धारित कोड) | शब्दशः देखें तो, “कोई दूसरी त्रुटि”, इसलिए पुराना | `PermissionDeniedError`; कभी फ़ॉलबैक नहीं करता | फ़ॉलबैक करता है | `test_permission_error_on_the_probe_never_falls_back` |

SDK वाला कॉलम यहाँ से लिया गया है `negotiate_auto` में
`mcp/client/_probe.py` (L52-114)। SDK आपसी `-32022` (L72-77)
पर फिर कोशिश करता है और भेजता है `initialize` हर दूसरी JSON-RPC त्रुटि के लिए (L80-81)। इसकी जाँच का
टाइमआउट है `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

अनुमति वाली पंक्ति, विनिर्देश के शब्दशः पालन से लैब का जानबूझकर किया गया एकमात्र विचलन है।
संस्करण निर्धारण
[पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
कहता है कि पहचानी गई आधुनिक त्रुटि के अलावा कोई भी चीज़ “पुराने
सर्वर की पहचान करती है।” लैब अनुमति त्रुटि को किसी भी ओर का प्रमाण नहीं मानती और
रुक जाती है। क्लाइंट ऐसा हमेशा कर सकता है: आधुनिक-केवल क्लाइंट वैसे भी यहाँ विफल होता है
और बिना अनुमति के भेजा गया `initialize` अनुमति की समस्या को ठीक नहीं करता।
अनुमति संबंधी समस्या।

### Streamable HTTP के परिणाम

HTTP पर, दोनों युगों का क्लाइंट **कर सकता है** पहले आधुनिक अनुरोध आज़मा सकता है।
`400 Bad Request`पर **चाहिए** बॉडी की जाँच करनी चाहिए: पहचानी गई आधुनिक त्रुटि का अर्थ है कि अनुरोध फिर से आज़माएँ या उसे सुधारें, और खाली या अपरिचित बॉडी का अर्थ है कि
फ़ॉलबैक करें
।
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| जवाब | यह लैब | परीक्षण |
| --- | --- | --- |
| खाली बॉडी के साथ 400 | पुराने सर्वर की संभावना। केवल अनुमति होने पर फ़ॉलबैक करता है। | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 या 403 | `PermissionDeniedError`, पुराने प्रोटोकॉल की अनुमति होने पर भी | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx या टाइमआउट | `PeerUnavailableError`। सेवा-बाधित होना युग का प्रमाण नहीं है। | नीति कोड द्वारा कवर किया गया; कोई फ़्रीज़ किया हुआ पीयर नहीं |

HTTP नियम `400` बॉडी के बारे में है। एक `401` या `403` आता है
[प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
संस्करण निर्धारण से नहीं, इसलिए लैब इसे कभी किसी युग का संकेत नहीं मानती। TypeScript SDK की
जाँच नीति भी यही निर्णय लेती है। SDK 2.3.0 का `mode="auto"` ऐसा नहीं करता: HTTP पर,
साधारण 401 JSON-RPC त्रुटि बन जाता है और क्लाइंट डाउनग्रेड कर देता है।
`test_sdk_auto_mode_downgrades_on_a_bare_401` उस व्यवहार को दर्ज करता है ताकि आप
देख सकें कि लैब उसे क्यों लपेटती है।

> [!IMPORTANT]
> गायब टोकन के कारण हुआ डाउनग्रेड असली समस्या को छिपा देता है। क्लाइंट
> 2025-11-25 से जुड़ता है, फिर बाद में विफल होता है, या कम सुविधाओं के साथ काम करता है, और
> कोई क्रेडेंशियल की जाँच नहीं करता। युग पर विचार करने से पहले अनुमति त्रुटियाँ उठाएँ।
> युग।

## चुपचाप होने वाले डाउनग्रेड को विफल बनाएँ

विनिर्देश की संगतता मैट्रिक्स कहती है कि पुराने सर्वर के साथ आधुनिक-केवल क्लाइंट
विफल होता है, और क्लाइंट को **चाहिए** पहले जाँच करनी चाहिए ताकि वह
निश्चित रूप से विफल हो और “उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाए”
([संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
लैब इसे दो बार लागू करती है:

1. **कनेक्ट करते समय.** `negotiate(allow_legacy=False)` त्रुटि देता है
   `DowngradeRefusedError` जब जाँच पुराने सर्वर का संकेत देती है।
2. **ट्रेस के आधार पर.** `require_modern(records)` त्रुटि देता है `SilentDowngradeError`
   जब तक वायर सफल `server/discover` और उसके बाद के हर
   अनुरोध में `2026-07-28` न दिखें `_meta`। इसे CI गार्ड की तरह इस्तेमाल करें।

`test_client_requiring_modern_fails_loudly_on_old_peer` दोनों को कवर करता है।
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` दिखाता है
कि दूसरा गार्ड क्यों अहम है: `Client(mode="2026-07-28")` कोई जाँच नहीं भेजता, इसलिए
पुराना पीयर उस `tools/call` को चलाता है, इससे पहले कि SDK जवाब अस्वीकार करे। ट्रेस
दिखाता है कि कॉल चल चुका था, और `require_modern` इसे चिह्नित करता है।

## असमर्थित का अर्थ विफल नहीं है

जब कोई पीयर किसी क्षमता का विज्ञापन नहीं करता, या किसी टूल को सूचीबद्ध नहीं करता, तो लैब
रिपोर्ट करता है `unsupported` और कुछ नहीं भेजता। एक `failed` परिणाम का अर्थ है कि अनुरोध
भेजा गया और कुछ गड़बड़ हुई: JSON-RPC त्रुटि, `isError`, या ऐसा परिणाम जो
टूल की `outputSchema`स्कीमा को तोड़ता है। दोनों के लिए अलग-अलग सुधार चाहिए। असमर्थित
का अर्थ है कि आपको कोई दूसरा रास्ता चुनना होगा। विफल का अर्थ है कि आपको जाँच करनी होगी।

द [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
में कहा गया है कि सर्वर **अनिवार्य रूप से** आउटपुट स्कीमा के अनुरूप संरचित परिणाम लौटाएँ, और क्लाइंट
को **चाहिए कि वे** उनकी पुष्टि करें। SDK 2.3.0 में
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) पर पुष्टि होती है और यह "टूल द्वारा लौटाई गई अमान्य संरचित सामग्री" त्रुटि देता है (L1154)।
लैब इसे `failed`के रूप में रिपोर्ट करता है, दोनों संस्करणों में।

| मामला | परिणाम | परीक्षण |
| --- | --- | --- |
| `structuredContent` से मेल खाता है `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` को तोड़ता है `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources क्षमता के बिना पुराना peer | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## भाषाओं में अंतर

हर SDK में कहीं न कहीं 2025-11-25 डिफ़ॉल्ट के रूप में बना हुआ है, इसलिए केवल अपग्रेड करने से आप पुराने संशोधन पर
रह सकते हैं। इस तालिका में दिखाया गया है कि क्या बदलना है। हर कार्ड में
विवरण और स्रोत पंक्तियाँ हैं।

| भाषा | पहले (2025-11-25 शैली) | बाद में (2026-07-28) | डाउनग्रेड का जोखिम | स्रोत | कार्ड |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` के साथ `mode="auto"` या `mode="2026-07-28"` | HTTP पर, `mode="auto"` साधारण 401 पर डाउनग्रेड करता है; संस्करण पिन करने पर कोई जाँच अनुरोध नहीं भेजा जाता | [v2 में माइग्रेट करना](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | क्लाइंट, सर्वर और core 2.4.0 के साथ-साथ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` या `createMcpHandler()` के साथ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | एक डिफ़ॉल्ट `connect()` अब भी 2025 हैंडशेक है | [2026-07-28 के लिए समर्थन](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | स्टेटफुल HTTP; `ProtocolVersion` पहले के संशोधन पर छोड़ दिया गया | `ProtocolVersion = "2026-07-28"` सर्वर और क्लाइंट विकल्पों में; `WithHttpTransport(o => o.Stateless = true)` | बिना पिन किया गया क्लाइंट 5 सेकंड बाद फ़ॉलबैक करता है `DiscoverProbeTimeout`, जिसे ठंडा स्टार्ट चूक सकता है | [v2.0.0 रिलीज़](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` और `.client`, जिसमें पुराना स्टेटलेस सर्वर भी शामिल है | `io.modelcontextprotocol.modern.server.McpServer` और `.modern.client.McpClient`; Spring AI `protocol=MODERN` | पुराना स्टेटलेस संस्करण 2026-07-28 वाला नहीं है; सेटिंग के बिना Spring AI पुराना ही रहता है | [v2.2.0 रिलीज़](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` के साथ `ClientLifecycleMode::Discover` या `Auto`; `with_legacy_session_mode(false)` | `serve()` अब भी चलता है `initialize` | [rmcp-v3.0.0 रिलीज़](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go और Ruby इस पाठ्यक्रम के ट्रैक में शामिल नहीं हैं।
[Go और Ruby के संदर्भ नोट्स](cards/reference-go-ruby.md) में Go 1.9.0 का
`StreamableHTTPOptions.Stateless` और Ruby 1.13.0 का सब्सक्रिप्शन बस शामिल है।

> [!NOTE]
> अंतर वाली पंक्तियाँ हर SDK के टैग किए गए रिलीज़ नोट्स और स्रोत से ली गई हैं।
> नीचे दिया गया साझा ट्रांसक्रिप्ट 2026-12-04 को हर भाषा में चलाया गया था। हर कार्ड
> बताता है कि उसके लेखक ने उसके अन्य कौन-से स्निपेट चलाए।

### हर भाषा को एक ही ट्रांसक्रिप्ट के साथ जाँचें

हर भाषा का स्टेटलेस कोर सर्वर उसी नौ-चरणीय ट्रांसक्रिप्ट को दोहराता है
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) के साथ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)। हर एक को यहाँ से चलाएँ:
`03-GettingStarted/17-stateless-core/solution/<language>`:

| भाषा | फ़ोल्डर | बिल्ड | ट्रांसक्रिप्ट परीक्षण | यहाँ चलाएँ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | हाँ: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` फिर `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | हाँ, stdio के वैकल्पिक तरीके के साथ (नीचे देखें) |
| C# | `dotnet` | `dotnet restore` फिर `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | हाँ: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | हाँ: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | हाँ: `Ran 1 test`, `OK` |

कमांड में Windows पथों का उपयोग किया गया है। macOS या Linux पर फ़ॉरवर्ड स्लैश इस्तेमाल करें।
नमूना CI सभी पाँच भाषाओं के लिए एक ही ट्रांसक्रिप्ट चलाता है।

ट्रांसक्रिप्ट में SDK का एक विचलन मिला। TypeScript SDK 2.4.0 का `serveStdio`
पहले आधुनिक अनुरोध के बाद प्रोटोकॉल संस्करण की जाँच करना बंद कर देता है, इसलिए
असमर्थित संस्करण सर्वर तक पहुँचा, बजाय इसके कि वह `-32022`लौटाता।
TypeScript समाधान में प्रति-अनुरोध लेबल वाली जाँच जोड़ी गई है।
[TypeScript कार्ड](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
इसकी व्याख्या करता है।

द [क्षमता मैट्रिक्स](capability-matrix.md) में हर सुविधा और
भाषा के लिए यह सूचीबद्ध है कि कौन-सा परीक्षण इसे प्रमाणित करता है, कौन-से मामले अपेक्षित रूप से
असमर्थित हैं, और किसी सेल को UNVERIFIED क्यों चिह्नित किया गया है।

वैकल्पिक [तारीख़ वाला दूरस्थ अवलोकन](remote-observations/README.md) दिखाता है
कि यह अंतर क्यों मायने रखता है: 5 दिसंबर को Microsoft Learn ने आधुनिक
डिस्कवरी से इनकार कर दिया, जबकि अलग से चुने गए पुराने कनेक्शन ने 2025-06-18 पर बातचीत की।
इन कैप्चर से पाठ्यक्रम का जुलाई लक्ष्य नहीं बदलता। सामान्य लैब ऑफ़लाइन ही रहता है।

## टियर और टूल अलग-अलग सवालों के जवाब देते हैं

- **SDK टियर.** पर [SDK सूची](https://modelcontextprotocol.io/docs/sdk),
  Rust और Ruby Tier 1 में हैं और Java Tier 2 में। किसी टियर से
  एक्सटेंशन समर्थन की गारंटी नहीं मिलती: [SDK tiers पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers)
  कहता है कि Tasks जैसे एक्सटेंशन "किसी भी टियर के लिए आवश्यक नहीं हैं।"
- **तीन जाँचें, तीन सवाल.** पैकेज रीस्टोर इस सवाल का जवाब देता है: "क्या पिन किए गए
  संस्करण हल हो जाते हैं?" [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  की सफलता इस सवाल का जवाब देती है: "क्या इस सर्वर ने इस एक क्लाइंट को जवाब दिया?" सफल
  [अपस्ट्रीम अनुरूपता](https://github.com/modelcontextprotocol/conformance)
  परिदृश्य इस सवाल का जवाब देता है: "क्या सर्वर वैसा व्यवहार करता है जैसा उस परिदृश्य में अपेक्षित है?"
  Conformance v0.1.16, 2026-07-28 संशोधन से पहले, 2026-03-27 को प्रकाशित हुआ था,
  इसलिए जाँचें कि कोई परिदृश्य आपके लक्षित संशोधन को कवर करता है या नहीं। इन तीनों में से कोई भी
  यह नहीं बताता कि किसी खास कनेक्शन में कौन-सा संशोधन चला। ट्रेस
  यह बताता है।

## लैब चलाएँ

से [`solution/python`](solution/python/README.md)पिन किया हुआ SDK इंस्टॉल करें
और पहले एक आधुनिक peer, फिर एक पुराना peer आज़माएँ:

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

दूसरी कमांड जानबूझकर कोड 1 के साथ समाप्त होती है।
[Python समाधान](solution/python/README.md) अन्य peers की सूची देता है: एक जो चुप रहता है,
एक बेकार डेटा भेजता है, और एक जो अनुमति त्रुटि के साथ मना करता है।

## सत्यापन

से `solution/python`चलाएँ:

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा करें `Ran 25 tests` और `OK`। सूट को नेटवर्क की ज़रूरत नहीं है, और परीक्षण
जो चुप peer का इंतज़ार करते हैं, वे सोने के बजाय 0.5-सेकंड के टाइमआउट के बाद सफल होते हैं। यह
यह भी जाँचता है कि:

- कमिट किए गए पहले, बाद के और फ़ॉलबैक ट्रेस 2025-11-25,
  2026-07-28 और जानबूझकर किए गए फ़ॉलबैक को प्रमाणित करते हैं; नया कैप्चर उनसे मेल खाता है
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 एक `x-mcp-header` एनोटेशन को `float` पैरामीटर पर
  टूल पंजीकृत करते समय अस्वीकार करता है (`test_x_mcp_header_is_validated_at_registration`).
  द [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  इस एनोटेशन की अनुमति केवल integer, string और boolean पैरामीटर पर देता है।

द [Python solution README](solution/python/README.md#verify) सभी 25
परीक्षणों को उन चीज़ों से जोड़ता है जिन्हें वे प्रमाणित करते हैं।

## स्रोत का उद्गम

- विनिर्देश 2026-07-28:
  [stdio की पिछली संस्करणों के साथ संगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP की पिछली संस्करणों के साथ संगतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [टूल](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  और [परिवर्तन लॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, और
  `src/mcp/server/mcpserver/tools/base.py`।
  [v2.3.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  पंजीकरण के समय होने वाले `x-mcp-header` सत्यापन का वर्णन करते हैं (#3620).
- TypeScript, C#, Java, Rust, Go और Ruby के स्रोत हर
  [कार्ड](#language-deltas).
- में सूचीबद्ध हैं। `solution/python` के फ़्रीज़ किए गए peers अपने
  वायर बाइट्स के लिए केवल मानक लाइब्रेरी का उपयोग करते हैं, इसलिए SDK अपग्रेड से उनके भेजे जाने वाले डेटा में बदलाव नहीं हो सकता।

पर लौटें [मॉड्यूल की सीखने की राह](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->