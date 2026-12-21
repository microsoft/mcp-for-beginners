# नोभेम्बरको peer माइग्रेट गर्नुहोस् र कुन प्रोटोकल चल्यो भनेर प्रमाणित गर्नुहोस्

> यो पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK अपग्रेड गर्दा तपाईंको जडानले कुन प्रोटोकल प्रयोग गर्छ भन्ने थाहा हुँदैन।
2026-07-28 का लागि बनाइएको client ले अझै पनि पुरानो
server सँग 2025-11-25 मा कुरा गर्न सक्छ, र कुनै त्रुटि हुँदैन। यस प्रयोगशालामा, तपाईं पुराना र नयाँ peer जाँच्नुहुन्छ, अनुमति दिएको अवस्थामा मात्र
नोभेम्बरको संशोधनमा फर्कनुहुन्छ, र कुन संशोधन चल्यो भनेर प्रमाणित गर्ने
वायर ट्रेस रेकर्ड गर्नुहुन्छ।

यसलाई फोनकलजस्तै सोच्नुहोस्, जहाँ तपाईंले सुरुमा सोध्नुहुन्छ, "के तपाईं नयाँ
बोली बोल्नुहुन्छ?" उनीहरूले त्यसैमा जवाफ दिए भने, तपाईं कुरा अघि बढाउनुहुन्छ। उनीहरूले, "हो, तर यी
संस्करणहरू मात्र," भनेमा, तीमध्ये एउटा छान्नुहुन्छ र नयाँ बोलीमै रहनुहुन्छ। उनीहरू
अलमलमा परे वा जवाफ दिएनन् भने, तपाईं पुरानो बोलीमा जानुहुन्छ, तर त्यसो गर्न
अनुमति छ भने मात्र। अनि उनीहरूले, "तपाईंलाई यो नम्बरमा फोन गर्ने अनुमति छैन," भनेमा, तपाईं
बोली बदल्नुहुन्न। अनुमति लिन जानुहुन्छ।

## सिकाइका उद्देश्यहरू

- वायरमा 2025-11-25 र 2026-07-28 जडानहरू तुलना गर्नुहोस्।
- यसद्वारा जाँच गर्नुहोस् `server/discover` र स्पेसिफिकेसनले परिभाषित गरेका हरेक परिणामलाई सम्हाल्नुहोस्।
- 2026-07-28 अनिवार्य गर्ने client बनाउनुहोस्, जसले डाउनग्रेड नगरी स्पष्ट त्रुटि देखाओस्।
- अनुमति त्रुटिहरूलाई fallback तर्कबाहिर राख्नुहोस्।
- असमर्थित सुविधा र असफल सुविधा फरक तरिकाले रिपोर्ट गर्नुहोस्।
- Python, TypeScript, C#, Java र Rust का लागि माइग्रेसनमा भएका परिवर्तनहरू पत्ता लगाउनुहोस्, र
  प्रत्येकलाई एउटै साझा वायर ट्रान्सक्रिप्टसँग जाँच्नुहोस्।

## पूर्वापेक्षाहरू

पहिले [स्टेटलेस अनुरोधहरू र स्पष्ट ह्यान्डलहरू](../17-stateless-core/README.md)
पूरा गर्नुहोस्। यसले `server/discover`, प्रति-अनुरोध `_meta`, र यस प्रयोगशालाले पुनः प्रयोग गर्ने साझा
वायर ट्रान्सक्रिप्टको परिचय दिन्छ।

| भाषा | रनटाइम | निश्चित SDK | निर्देशनहरू |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# समाधान](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust समाधान](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java समाधान](solution/java/README.md) |

यो प्रयोगशाला अफलाइन छ। प्रत्येक peer स्थानीय प्रक्रिया हो, र क्लाउड स्रोत वा
प्रमाणपत्र आवश्यक पर्दैन। मुख्य अभ्यास Python मा छ, र स्थिर गरिएका Python peer हरू
स्थित [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) सबै भाषालाई सेवा दिन्छन्। TypeScript,
C#, Rust र Java समाधानहरूले आफ्नै SDK प्रयोग गरेर ती peer हरू चलाउँछन् र
आफ्नै ट्रेस रेकर्ड गर्छन्। Java SDK 2.2.0 मा स्वचालित fallback छैन, त्यसैले Java
समाधानले डाउनग्रेडलाई स्पष्ट छनोट बनाउँछ। प्रत्येक भाषाका लागि एउटा
[माइग्रेसन कार्ड](#language-deltas)पनि छ। Go केवल सन्दर्भ टिप्पणी हो।

## संशोधनहरूबीच के परिवर्तन भयो

सन् [2026-07-28 को परिवर्तन-सूचीले](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
हटाउँछ `initialize` ह्यान्डशेक र सत्रहरू (SEP-2575, SEP-2567)। यी
पङ्क्तिहरू वायरमा देखिने परिवर्तनहरू हुन्:

| | 2025-11-25 (अघि) | 2026-07-28 (पछि) |
| --- | --- | --- |
| सुरुवात | `initialize`, त्यसपछि `notifications/initialized` | वैकल्पिक `server/discover` जाँच |
| संस्करण कहाँ हुन्छ | ह्यान्डशेकमा, प्रत्येक जडानमा एकपटक | प्रत्येक अनुरोधमा `_meta` भित्र |
| सर्भरको पहिचान | `serverInfo` नतिजामा `initialize` भित्र | `io.modelcontextprotocol/serverInfo` नतिजामा `_meta` |
| अवस्था | प्रत्येक जडानमा एउटा सत्र (`Mcp-Session-Id` HTTP मा) | कुनै पनि छैन; प्रत्येक अनुरोध स्वतन्त्र हुन्छ ([जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| नतिजाहरू | साधारण नतिजा वस्तुहरू | यसलाई बोक्नुहोस् `resultType`, उदाहरणका लागि `"complete"` (SEP-2322); सूचीका नतिजाहरूले पनि यो बोक्छन् `ttlMs` र `cacheScope` (SEP-2549) |
| संस्करण बेमेल | सर्भरले आफ्नो जवाफमा संस्करण छान्छ | `-32022` `UnsupportedProtocolVersionError` सहित `data.supported` ([संस्करण व्यवस्थापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python मा सर्भर परिवर्तन सानो छ। `MCPServer` ले प्रतिस्थापन गर्छ `FastMCP`, र
त्यही प्रक्रियाले अझै पनि पुरानो client को ह्यान्डशेक स्वीकार गर्छ। त्यसैले एउटै सर्भरले
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)अघि र पछिका दुवै ट्रेस उत्पादन गर्‍यो
जुन तल छन्:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

downgrade लुकेको ठाउँ client परिवर्तन हो। आफैँ बनाइएका तहहरूले अझै
SDK 2.3.0 मा 2025-11-25 प्रयोग गर्छन्। `Client` पूर्वनिर्धारित रूपमा जाँच गर्छ:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

पूरा [Python कार्ड](cards/python.md) मा पहिले र पछिका दुवै विवरण, साथै
मोड तालिका र रेकर्ड गरिएका ट्रेसहरू छन्।

## वायर पढ्नुहोस्: अघि, पछि र fallback

यो प्रयोगशालाको टिप्पणीसहितको ट्रान्सक्रिप्ट हो। यो कमिट गरिएका तीन
ट्रेसहरूबाट बनाइएको हो [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)मा। प्रत्येक `→` वा `←`
पङ्क्ति एउटा JSON-RPC सन्देश हो, जसलाई संक्षिप्त गरिएको छ; `…` राखिएका छन् जहाँ फिल्डहरू काटिएका थिए।
`→` client बाट server तर्फको हो र `←` server बाट client तर्फको हो।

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

ट्रेस फाइलहरूमा `event` जस्ता रेकर्डहरू पनि छन् `probe` र `negotiated`.
ती wire सन्देश होइनन्, client का टिप्पणीहरू हुन्। `prove_revision()` तिनलाई बेवास्ता गर्छ
र सन्देशहरूबाट मात्र अवधि निर्धारण गर्छ।

> [!TIP]
> यो ट्रान्सक्रिप्ट पढ्नका लागि हो। मेसिनले जाँच गरेको ट्रान्सक्रिप्ट
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) मा छ
> स्टेटलेस कोर पाठमा। [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> यसले कुनै पनि भाषाको server विरुद्ध पुनः चलाउँछ, जसरी
> [एउटै ट्रान्सक्रिप्टसँग प्रत्येक भाषा जाँच्नुहोस्](#check-every-language-against-one-transcript).

## कहिले fallback गर्ने निर्णय गर्नुहोस्

stdio का [पछाडि-संगतता नियमहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
अनुसार दुवै अवधिलाई समर्थन गर्ने client ले **गर्नुपर्छ** यसद्वारा जाँच `server/discover`
अन्य अनुरोधभन्दा अघि। परिणामले अवधि निर्धारण गर्छ:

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

fallback **गर्नु हुँदैन** एउटै खास त्रुटि कोडमा आधारित, किनकि पुराना
server ले अपरिचित pre-`initialize` अनुरोधको जवाफमा "कार्यान्वयनमा निर्भर
त्रुटिहरू (प्रायः `-32601` वा `-32602`) कुनै जवाफ नै नदिई" प्रतिक्रिया दिन्छन्
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### परिणामहरू

| जाँचको परिणाम | स्पेसिफिकेसनको निर्णय | यस प्रयोगशालाको `negotiate()` | SDK 2.3.0 `mode="auto"` | परीक्षण |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | आधुनिक। संस्करण छान्नुहोस् `supportedVersions`. | आधुनिक | आधुनिक | `test_discover_success_runs_modern` |
| (b) `-32022` साझा संस्करणसहित | आधुनिक। सूचीमा भएको संस्करण प्रयोग गर्नुहोस्; fallback नगर्नुहोस्। | त्यो संस्करणमा एकपटक पुनः प्रयास गर्छ | एकपटक पुनः प्रयास गर्छ | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, साझा संस्करण छैन | आधुनिक। fallback नगर्नुहोस्। | `NoMutualVersionError` | त्रुटि देखाउँछ यदि `supported` आधुनिक संस्करणहरू मात्र सूचीबद्ध छन्; अन्यथा fallback गर्छ | `test_no_mutual_version_never_falls_back` |
| `-32020` वा `-32021` | चिनिएका आधुनिक त्रुटिहरूले आधुनिक server भएको जनाउँछन् | `ModernPeerError` | Fallback गर्छ | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, अर्को त्रुटि, वा नतिजा `DiscoverResult` | पुरानो। fallback गर्नुहोस्। | अनुमति भएमा मात्र fallback गर्छ | Fallback गर्छ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) समयसीमाभित्र कुनै जवाफ आएन | पुरानो। fallback गर्नुहोस्। | अनुमति भएमा मात्र fallback गर्छ; समयसीमा आफूले तोक्न सकिन्छ | १० सेकेन्डपछि fallback गर्छ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| अनुमति त्रुटि (`-32010`, यस प्रयोगशालाले प्रयोग गर्ने कार्यान्वयनमा निर्भर कोड) | शाब्दिक अर्थमा, "अरू कुनै त्रुटि", त्यसैले पुरानो | `PermissionDeniedError`; कहिल्यै fallback गर्दैन | Fallback गर्छ | `test_permission_error_on_the_probe_never_falls_back` |

SDK स्तम्भको जानकारी `negotiate_auto` मा
`mcp/client/_probe.py` (L52-114)बाट लिइएको हो। SDK ले साझा `-32022` (L72-77)
मा पुनः प्रयास गर्छ र पठाउँछ `initialize` अन्य हरेक JSON-RPC त्रुटिका लागि (L80-81)। यसको जाँच
समयसीमा `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

अनुमति पङ्क्ति स्पेसिफिकेसनको शाब्दिक अर्थबाट यस प्रयोगशालाले जानाजानी गरेको एउटा विचलन हो।
को
[संस्करण व्यवस्थापन पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ले चिनिएको आधुनिक त्रुटिबाहेक अरू कुनै पनि कुरा "पुरानो server भएको जनाउँछ"
भन्छ। प्रयोगशालाले अनुमति त्रुटिलाई कुनै पनि दिशाको प्रमाण मान्दैन र
रोक्छ। client ले सधैँ यस्तो गर्न सक्छ: आधुनिक-मात्र client यहाँ
जे भए पनि असफल हुन्छ, र अनुमति बिना पठाइएको `initialize` ले
अनुमतिको समस्या समाधान गर्दैन।

### Streamable HTTP का परिणामहरू

HTTP मा, दुवै अवधि समर्थन गर्ने client ले **गर्न सक्छ** पहिले आधुनिक अनुरोध प्रयास गर्न।
`400 Bad Request`मा **गर्नुपर्छ** बडी जाँच्न: चिनिएको आधुनिक त्रुटि आएमा पुनः प्रयास वा अनुरोध सच्याउनुपर्छ, र खाली वा अपरिचित बडी आएमा
fallback गर्नुपर्छ
।
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| जवाफ | यो प्रयोगशाला | परीक्षण |
| --- | --- | --- |
| खाली बडीसहित 400 | पुरानो हुन सक्ने अवस्था। अनुमति भएमा मात्र fallback गर्छ। | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 वा 403 | `PermissionDeniedError`, पुरानो अवधि अनुमति भए पनि | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx वा समयसीमा सकियो | `PeerUnavailableError`। सेवा अवरुद्ध हुनु अवधि भएको प्रमाण होइन। | नीति कोडले समेटेको; स्थिर peer छैन |

HTTP नियम `400` बडीहरूको बारेमा हो। `401` वा `403` आउँछ
[प्रमाणीकरणबाट](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
संस्करण व्यवस्थापनबाट होइन, त्यसैले प्रयोगशालाले यसलाई कहिल्यै अवधिको सङ्केतका रूपमा लिँदैन। TypeScript SDK को
जाँच नीतिले पनि यही निर्णय गर्छ। SDK 2.3.0 को `mode="auto"` त्यसो गर्दैन: HTTP मा,
साधारण 401 JSON-RPC त्रुटि बन्छ र client डाउनग्रेड हुन्छ।
`test_sdk_auto_mode_downgrades_on_a_bare_401` त्यो व्यवहार रेकर्ड गर्छ, ताकि तपाईं
प्रयोगशालाले यसलाई किन बेर्छ भन्ने देख्न सक्नुहोस्।

> [!IMPORTANT]
> हराएको टोकनका कारण भएको downgrade ले वास्तविक समस्या लुकाउँछ। client
> 2025-11-25 मा जडान हुन्छ, त्यसपछि पछि असफल हुन्छ वा कम सुविधासहित चल्छ, र
> कसैले पनि प्रमाणपत्र जाँच्दैन। अवधि विचार गर्नुअघि
> अनुमति त्रुटिहरू देखाउनुहोस्।

## चुपचाप हुने downgrade लाई असफल बनाउनुहोस्

स्पेसिफिकेसनको अनुकूलता म्याट्रिक्सले आधुनिक-मात्र client ले पुरानो
server सँग काम गर्दा असफल हुने बताउँछ, र client ले **गर्नुपर्छ** पहिले जाँच्नु, ताकि यो
निश्चित रूपमा असफल होस् र "प्रयोगकर्तालाई काम लाग्ने त्रुटि देखाओस्"
([संस्करण व्यवस्थापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
प्रयोगशालाले यसलाई दुई तरिकाले लागू गर्छ:

1. **जडान गर्दा.** `negotiate(allow_legacy=False)` ले त्रुटि देखाउँछ
   `DowngradeRefusedError` जाँचले पुरानो अवधि देखाउँदा।
2. **ट्रेसबाट.** `require_modern(records)` ले त्रुटि देखाउँछ `SilentDowngradeError`
   wire मा सफल `server/discover` र त्यसपछिका प्रत्येक
   अनुरोधले `2026-07-28` देखाएन भने `_meta`। यसलाई CI जाँचका रूपमा प्रयोग गर्नुहोस्।

`test_client_requiring_modern_fails_loudly_on_old_peer` दुवैलाई समेट्छ।
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ले देखाउँछ
दोस्रो जाँच किन महत्त्वपूर्ण छ: `Client(mode="2026-07-28")` जाँच पठाउँदैन, त्यसैले
पुरानो peer ले `tools/call` SDK ले जवाफ अस्वीकार गर्नुअघि चलाउँछ। ट्रेसले
कल चलेको देखाउँछ, र `require_modern` यसलाई चिन्ह लगाउँछ।

## असमर्थित हुनु असफल हुनु होइन

जब peer ले कुनै क्षमता घोषणा गर्दैन, वा कुनै उपकरण सूचीबद्ध गर्दैन, प्रयोगशालाको
रिपोर्ट गर्छ `unsupported` र केही पनि पठाउँदैन। एउटा `failed` परिणामको अर्थ अनुरोध
पठाइयो र केही बिग्रियो: JSON-RPC त्रुटि, `isError`, वा यस्तो नतिजा जसले
उपकरणको `outputSchema`लाई भङ्ग गर्छ। यी दुईका लागि फरक समाधान चाहिन्छ। असमर्थित
भनेको अर्को बाटो रोज्नु हो। असफल भएको भनेको जाँचबुझ गर्नु हो।

द [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
अनुसार सर्भरहरूले **अनिवार्य रूपमा** आउटपुट
स्किमासँग मेल खाने संरचित नतिजा फर्काउनुपर्छ, र क्लाइन्टहरूले **गर्नु उपयुक्त हुन्छ** तीलाई प्रमाणीकरण गर्नुपर्छ। SDK 2.3.0 ले
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) मा प्रमाणीकरण गर्छ र “उपकरणले फर्काएको संरचित सामग्री अमान्य छ” भन्ने त्रुटि उठाउँछ (L1154)।
ल्याबले यसलाई `failed`का रूपमा रिपोर्ट गर्छ, दुवै अवधिमा।

| अवस्था | नतिजा | परीक्षण |
| --- | --- | --- |
| `structuredContent` मेल खान्छ `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` मेल खाँदैन `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources क्षमता नभएको पुरानो पियर | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## भाषासम्बन्धी भिन्नताहरू

हरेक SDK ले कतै न कतै 2025-11-25 लाई पूर्वनिर्धारित राख्छ, त्यसैले अपग्रेड मात्र गर्दा तपाईं
पुरानो संशोधनमै रहन सक्नुहुन्छ। यो तालिकाले के परिवर्तन गर्ने भनेर देखाउँछ। प्रत्येक कार्डमा
विवरण र स्रोतका पङ्क्तिहरू छन्।

| भाषा | पहिले (2025-11-25 शैली) | पछि (2026-07-28) | पुरानैमा फर्किने जोखिम | स्रोत | कार्ड |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` सहित `mode="auto"` वा `mode="2026-07-28"` | HTTP मार्फत, `mode="auto"` सादा 401 आएमा पुरानो संस्करणमा फर्किन्छ; पिन गर्दा कुनै जाँच अनुरोध पठाइँदैन | [v2 मा स्थानान्तरण](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | क्लाइन्ट, सर्भर र कोर 2.4.0 सहित `@modelcontextprotocol/node` 2.1.2; `serveStdio()` वा `createMcpHandler()` सहित `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | पूर्वनिर्धारित `connect()` अझै पनि 2025 ह्यान्डशेक नै हो | [2026-07-28 समर्थन](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | स्टेटफुल HTTP; `ProtocolVersion` अघिल्लो संशोधनमै छोडिएको | `ProtocolVersion = "2026-07-28"` सर्भर र क्लाइन्टका विकल्पहरूमा; `WithHttpTransport(o => o.Stateless = true)` | पिन नगरिएको क्लाइन्ट ५ सेकेन्डको `DiscoverProbeTimeout`पछि पुरानोमा फर्किन्छ, जुन चिसो सुरुवातमा छुट्न सक्छ | [v2.0.0 विमोचन](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` र `.client`पुरानो स्टेटलेस सर्भरसहित | `io.modelcontextprotocol.modern.server.McpServer` र `.modern.client.McpClient`; Spring AI `protocol=MODERN` | पुरानो स्टेटलेस संस्करण 2026-07-28 होइन; सेटिङ नराखेसम्म Spring AI पुरानै रहन्छ | [v2.2.0 विमोचन](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` सहित `ClientLifecycleMode::Discover` वा `Auto`; `with_legacy_session_mode(false)` | `serve()` अझै चल्छ `initialize` | [rmcp-v3.0.0 विमोचन](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go र Ruby यो पाठ्यक्रमका ट्र्याक होइनन्।
[Go र Ruby का सन्दर्भ टिप्पणीहरू](cards/reference-go-ruby.md) Go 1.9.0 को
`StreamableHTTPOptions.Stateless` र Ruby 1.13.0 को सदस्यता बसबारे जानकारी दिन्छन्।

> [!NOTE]
> भिन्नतासम्बन्धी पङ्क्तिहरू प्रत्येक SDK का ट्याग गरिएका विमोचन टिप्पणी र स्रोतबाट लिइएका हुन्।
> तलको साझा ट्रान्सक्रिप्ट 2026-12-04 मा सबै भाषामा चलाइएको थियो। प्रत्येक कार्डमा
> त्यसका लेखकले अरू कुन स्निपेट चलाए भन्ने उल्लेख छ।

### एउटै ट्रान्सक्रिप्टबाट हरेक भाषा जाँच्नुहोस्

हरेक भाषाको स्टेटलेस कोर सर्भरले उही नौ चरणको
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) सहित
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)पुनः चलाउँछ। प्रत्येकलाई यहाँबाट चलाउनुहोस्
`03-GettingStarted/17-stateless-core/solution/<language>`:

| भाषा | फोल्डर | बिल्ड | ट्रान्सक्रिप्ट परीक्षण | यहाँ चलाउनुहोस् |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | हो: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` त्यसपछि `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | हो, stdio उपायसहित (तल हेर्नुहोस्) |
| C# | `dotnet` | `dotnet restore` त्यसपछि `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | हो: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | हो: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | हो: `Ran 1 test`, `OK` |

कमाण्डहरूले Windows का पाथ प्रयोग गर्छन्। macOS वा Linux मा फर्वार्ड स्ल्यास प्रयोग गर्नुहोस्।
नमूना CI ले पाँचै भाषाका लागि उही ट्रान्सक्रिप्ट चलाउँछ।

ट्रान्सक्रिप्टले SDK मा एउटा भिन्नता पत्ता लगायो। TypeScript SDK 2.4.0 को `serveStdio`
ले पहिलो आधुनिक अनुरोधपछि प्रोटोकल संस्करण जाँच्न छोड्छ, त्यसैले एउटा
असमर्थित संस्करण फर्काउनुको सट्टा सर्भरसम्म पुग्यो `-32022`।
TypeScript समाधानले प्रत्येक अनुरोधमा लेबलसहितको जाँच थप्छ।
[TypeScript कार्डले](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
यसको व्याख्या गर्छ।

द [क्षमता म्याट्रिक्सले](capability-matrix.md) प्रत्येक सुविधा र
भाषाका लागि त्यसलाई प्रमाणित गर्ने परीक्षण, असमर्थित हुने अपेक्षा गरिएका अवस्थाहरू, र कुनै कोष्ठ UNVERIFIED हुनुको कारण
सूचीबद्ध गर्छ।

वैकल्पिक [मिति तोकिएको दूरस्थ अवलोकनले](remote-observations/README.md) देखाउँछ
यो भिन्नता किन महत्त्वपूर्ण छ: डिसेम्बर ५ मा Microsoft Learn ले आधुनिक खोज अस्वीकार गर्‍यो, जबकि छुट्टै चयन गरिएको पुरानो जडानले 2025-06-18 मा सम्झौता गर्‍यो।
यी क्याप्चरहरूले पाठ्यक्रमको जुलाई लक्ष्य परिवर्तन गर्दैनन्। सामान्य ल्याब अफलाइन नै रहन्छ।
यी क्याप्चरहरूले पाठ्यक्रमको जुलाई लक्ष्य परिवर्तन गर्दैनन्। सामान्य ल्याब अफलाइन नै रहन्छ।

## स्तर र उपकरणले फरक प्रश्नहरूको जवाफ दिन्छन्

- **SDK स्तरहरू.** यो [SDK सूची](https://modelcontextprotocol.io/docs/sdk),
  अनुसार Rust र Ruby Tier 1 हुन् र Java Tier 2 हो। स्तरले
  एक्सटेन्सन समर्थनको प्रत्याभूति दिँदैन: [SDK स्तरहरूको पृष्ठमा](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks जस्ता एक्सटेन्सनहरू “कुनै पनि स्तरका लागि आवश्यक छैनन्” भनिएको छ।
- **तीन जाँच, तीन प्रश्न.** प्याकेज रिस्टोरले “पिन गरिएका
  संस्करणहरू समाधान हुन्छन्?” भन्ने प्रश्नको जवाफ दिन्छ। एउटा [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  को सफलताले “यो सर्भरले यो एउटा क्लाइन्टलाई जवाफ दियो?” भन्ने प्रश्नको जवाफ दिन्छ। सफल
  [अपस्ट्रिम अनुरूपता](https://github.com/modelcontextprotocol/conformance)
  परिदृश्यले “सर्भरले त्यस परिदृश्यको अपेक्षाअनुसार व्यवहार गर्छ?” भन्ने प्रश्नको जवाफ दिन्छ।
  Conformance v0.1.16 2026-03-27 मा, 2026-07-28
  संशोधन आउनुअघि प्रकाशित भएको थियो, त्यसैले तपाईंले लक्षित गरेको संशोधनलाई कुनै परिदृश्यले समेट्छ कि जाँच्नुहोस्। यी तीनमध्ये कुनैले पनि
  कुनै खास जडानले कुन संशोधन चलायो भन्ने बताउँदैन। ट्रेसले बताउँछ।
  ट्रेसले बताउँछ।

## ल्याब चलाउनुहोस्

बाट [`solution/python`](solution/python/README.md)पिन गरिएको SDK स्थापना गर्नुहोस्
र पहिले आधुनिक पियर, त्यसपछि पुरानो पियर प्रयोग गरेर हेर्नुहोस्:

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

दोस्रो कमाण्डले जानाजानी कोड 1 सहित बाहिरिन्छ।
[Python समाधानले](solution/python/README.md) अरू पियरहरू सूचीबद्ध गर्छ: एउटा मौन,
एउटा फोहोर डाटा पठाउने, र अनुमति त्रुटिसहित अस्वीकार गर्ने अर्को।

## प्रमाणित गर्नुहोस्

बाट `solution/python`चलाउनुहोस्:

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा गर्नुहोस् `Ran 25 tests` र `OK`। यस सुइटलाई नेटवर्क चाहिँदैन, र परीक्षणहरूले
मौन पियरको प्रतीक्षालाई निदाउनुको सट्टा ०.५ सेकेन्डको समयसीमा प्रयोग गरेर पार गर्छन्। यसले
यो पनि जाँच्छ:

- कमिट गरिएका पहिलेका, पछिका र फलब्याक ट्रेसहरूले 2025-11-25,
  2026-07-28 र जानाजानी गरिएको फलब्याक प्रमाणित गर्छन्, र नयाँ क्याप्चर तिनीसँग मेल खान्छ
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ले `x-mcp-header` एउटा `float` प्यारामिटरमा एनोटेसन
  उपकरण दर्ता गर्दा (`test_x_mcp_header_is_validated_at_registration`).
  गर्दा अस्वीकार गर्छ। [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ले एनोटेसनलाई इन्टिजर, स्ट्रिङ र बूलियन प्यारामिटरमा मात्र अनुमति दिन्छ।

द [Python समाधानको README ले](solution/python/README.md#verify) सबै 25
परीक्षणले के प्रमाणित गर्छन् भन्ने देखाउँछ।

## स्रोतको उत्पत्ति

- निर्दिष्टीकरण 2026-07-28:
  [stdio पछाडितर्फको अनुकूलता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP पछाडितर्फको अनुकूलता](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [संस्करण निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [उपकरणहरू](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  र [परिवर्तन-सूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, र
  `src/mcp/server/mcpserver/tools/base.py`।
  [v2.3.0 का विमोचन टिप्पणीहरूले](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  दर्ता-समयको `x-mcp-header` प्रमाणीकरण (#3620).
- को वर्णन गर्छन्। TypeScript, C#, Java, Rust, Go र Ruby का स्रोतहरू प्रत्येक
  [कार्डमा](#language-deltas).
- सूचीकृत छन्। `solution/python` मा रहेका स्थिर पियरहरूले
  आफ्नो वायर बाइटका लागि मानक लाइब्रेरी मात्र प्रयोग गर्छन्, त्यसैले SDK अपग्रेडले तिनले पठाउने कुरा परिवर्तन गर्न सक्दैन।

मा फर्कनुहोस् [मोड्युलको सिकाइ मार्ग](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->