# क्षमता मैट्रिक्स: प्रत्येक भाषा क्या साबित करती है

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह पृष्ठ दिखाता है कि कौन-से MCP `2026-07-28` व्यवहार इस पाठ में प्रत्येक
भाषा के लिए साबित होते हैं, और कैसे। हर सेल इनमें से एक है:

- **परीक्षित**: नमूना CI में एक परीक्षण इस व्यवहार को जाँचता है और
  सही कारण से विफल होता है। सेल में परीक्षण का नाम है।
- **अपेक्षित रूप से असमर्थित**: पिन किए गए SDK में यह सुविधा उपलब्ध नहीं है। यह एक
  ज्ञात सीमा है, विफलता नहीं।
- **निर्मित नहीं**: इस जोड़ी के लिए पाठ में कोई नमूना नहीं है। सेल में
  कारण दिया गया है।
- **असत्यापित**: एक नमूना या स्निपेट है, लेकिन इस रिपॉज़िटरी में कोई परीक्षण
  इस व्यवहार को निष्पादित नहीं करता। सेल में कारण दिया गया है।

Go केवल संदर्भ कॉलम है। पाठ में Go ट्रैक नहीं है, इसलिए Go के किसी सेल का
आकलन नहीं किया गया है। देखें [Go और Ruby संदर्भ टिप्पणियाँ](cards/reference-go-ruby.md).

आखिरी बार 2026-12-05 को इसमें पिन किए गए संस्करणों के आधार पर जाँचा गया [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2 वाला TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, और Rust `rmcp` 3.12.1। सभी "परीक्षित" सेल 2026-12-04
और 2026-12-05 को स्थानीय नमूना CI रन में सफल हुए।

> [!IMPORTANT]
> यह मैट्रिक्स हर सेल की गारंटी नहीं देता। Java 2.2.0 के आधुनिक API में Tasks
> का समर्थन नहीं है, होस्ट किए गए दो Foundry एंडपॉइंट वायर संशोधन की पुष्टि नहीं करते, और
> पाठ में कोई Go मॉड्यूल नहीं है। इस पृष्ठ को केवल टैग किए गए स्थिर
> MCP संशोधन के आधार पर फिर से निर्धारित करें।

## मुख्य प्रोटोकॉल

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| नौ चरणों वाला साझा वायर ट्रांसक्रिप्ट: खोज, `_meta`, `-32022`, `tools/list` पहले आधुनिक अनुरोध के रूप में, पहचान वैकल्पिक | परीक्षित: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) के विरुद्ध `solution/python` | परीक्षित: `npm test` चलता है `test_transcript.py` के विरुद्ध `solution/typescript` | परीक्षित: `test_transcript.py` के विरुद्ध `solution/dotnet` | परीक्षित: `test_transcript.py` के विरुद्ध `solution/java` | परीक्षित: `test_transcript.py` के विरुद्ध `solution/rust` | केवल संदर्भ |
| प्रतिकृतियों के बीच कॉलर से बँधे स्टेटलेस हैंडल (M1) | परीक्षित: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | परीक्षित: वही स्क्रिप्ट इसके माध्यम से `npm test` | परीक्षित: वही स्क्रिप्ट इसके विरुद्ध `solution/dotnet` | परीक्षित: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | परीक्षित: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | केवल संदर्भ |
| stdio पर प्रति-अनुरोध संस्करण जाँच (M2) | परीक्षित: `17 test_protocol.py` | परीक्षित, नामित वैकल्पिक उपाय के साथ: SDK 2.4.0 `serveStdio` केवल पहले अनुरोध की जाँच करता है। देखें [TypeScript कार्ड](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | परीक्षित: `17 test_protocol.py` | परीक्षित: `17 test_protocol.py` | परीक्षित: `17 test_protocol.py` | केवल संदर्भ |
| SDK क्लाइंट संशोधन को पिन करता है (`ProtocolVersion`, अशक्त संरचित आउटपुट, टिप्पणी सहित सामग्री) | परीक्षित: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | परीक्षित: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | परीक्षित: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | असत्यापित: Java कार्ड आधुनिक क्लाइंट दिखाता है, लेकिन केवल सर्वर और URL क्लाइंट के परीक्षण हैं | परीक्षित: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | केवल संदर्भ |
| पुराने पीयर पर फ़ॉलबैक, मौन डाउनग्रेड से सुरक्षा, असमर्थित बनाम विफल (पाठ 3.20) | परीक्षित: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), तारीख वाले दूरस्थ-साक्ष्य जाँच सहित 25 परीक्षण | परीक्षित: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` स्थितियाँ, जिनमें अनुमति त्रुटि भी शामिल है जो कभी डाउनग्रेड नहीं करती और एक खराब `structuredContent` | परीक्षित: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 जाँचें; SDK stdio `-32010` प्रोब त्रुटि पर फ़ॉलबैक करता है, इसलिए लैब रैपर इसे अस्वीकार करता है | परीक्षित: [`solution/java`](solution/java/README.md), SDK 2.2.0 के आधुनिक API पर 19 JUnit परीक्षण; कोई स्वचालित फ़ॉलबैक नहीं, इसलिए डाउनग्रेड स्पष्ट ऑप्ट-इन है और सख्त क्लाइंट स्पष्ट रूप से विफल होता है | परीक्षित: [`solution/rust`](solution/rust/README.md), 13 `cargo test` स्थितियाँ; `Discover` अस्वीकार करता है `-32010`, `Auto` फ़ॉलबैक करता है | केवल संदर्भ |
| अपस्ट्रीम अनुरूपता, `0.2.0-alpha.12` पर `c37eec8` | परीक्षित: दोनों भूमिकाओं के लिए SDK क्लाइंट के 32 आवश्यक परिदृश्य और नकारात्मक नियंत्रण [`conformance.yml`](../../../../.github/workflows/conformance.yml)। संदर्भ फ़िक्स्चर 37/बिना बेसलाइन के आवश्यक सर्वर परिदृश्य पास करता है; इससे कैनोनिकल बास्केट सर्वर प्रमाणित नहीं होता, जिसमें 29 जाँचें अभी भी इस लेबल के साथ हैं `not implemented in lesson scope`. [एक क्लाइंट हार्नेस मॉक को स्पष्ट रूप से पुराना संस्करण बताया गया है](../../.github/conformance/README.md#sdk-client-and-negative-client) | निर्मित नहीं: डिज़ाइन के अनुसार एक कैनोनिकल भाषा | निर्मित नहीं: डिज़ाइन के अनुसार एक कैनोनिकल भाषा | निर्मित नहीं: डिज़ाइन के अनुसार एक कैनोनिकल भाषा | निर्मित नहीं: डिज़ाइन के अनुसार एक कैनोनिकल भाषा | केवल संदर्भ |

## इंटरैक्शन पैटर्न

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, नया अनुरोध ID, अपारदर्शी बँधी हुई स्थिति (M7) | परीक्षित: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | परीक्षित: `npm test` चलता है `18 test_protocol.py` | परीक्षित: `18 test_protocol.py` के विरुद्ध `solution/dotnet` | निर्मित नहीं: Java 3.18 नमूना केवल URL-मोड क्लाइंट है | निर्मित नहीं: Rust 3.18 का कोई नमूना नहीं; [Rust कार्ड](cards/rust.md) MRTR-जागरूक प्रतिक्रिया प्रकारों का उल्लेख करता है | केवल संदर्भ |
| अज्ञात `resultType` अस्वीकृत; अनुपस्थित होने का अर्थ केवल पुराने पीयर के लिए पूर्ण है (M8) | परीक्षित: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | निर्मित नहीं | निर्मित नहीं | परीक्षित: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) एक को फिर से लिखता है `resultType` | निर्मित नहीं | केवल संदर्भ |
| URL-मोड एलिसिटेशन: सटीक गंतव्य, सहमति, पहले से फ़ेच नहीं करना, परिणाम के लिए पुनः प्रयास (m11) | परीक्षित: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | निर्मित नहीं | निर्मित नहीं | परीक्षित (क्लाइंट समरूपता): `UrlClientTest` और `parity_check.py` | निर्मित नहीं | केवल संदर्भ |
| `subscriptions/listen`: स्वीकृति, फ़िल्टर, फिर से सुनना, रीप्ले नहीं; कॉल स्ट्रीम पर प्रगति (M4, M9) | परीक्षित: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | निर्मित नहीं: संक्षिप्त विवरण TS या Python माँगता है | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| प्राधिकरण संदर्भों के बीच निजी कैश; `listChanged` एक बार अमान्य करता है (m5) | परीक्षित: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | परीक्षित: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |

## एक्सटेंशन

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (स्थिर) टेक्स्ट फ़ॉलबैक के साथ | निर्मित नहीं | परीक्षित: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| Tasks (बीटा): ऑप्ट-इन, पोल, `tasks/update`, रद्द करना, कॉलर बाइंडिंग, पुनः आरंभ (M6) | परीक्षित: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | निर्मित नहीं | परीक्षित: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) के साथ `ModelContextProtocol.Extensions.Tasks` | अपेक्षित रूप से असमर्थित: Java SDK 2.2.0 के आधुनिक API में Tasks का समर्थन नहीं है | निर्मित नहीं | केवल संदर्भ |
| एक्सटेंशन के साथ और उसके बिना एक्सटेंशन नेगोशिएशन (m1) | परीक्षित: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | निर्मित नहीं | परीक्षित: `SelfTest.cs` | अपेक्षित रूप से असमर्थित: कोई Java एक्सटेंशन अभ्यास नहीं करता | निर्मित नहीं | केवल संदर्भ |
| इवेंट (बीटा) वैकल्पिक | परीक्षित: `test_events.py` | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| एंटरप्राइज़-प्रबंधित प्राधिकरण और क्लाइंट क्रेडेंशियल (स्थिर) | परीक्षित: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षित: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), केवल मूल अनुबंध | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |

## ट्रांसपोर्ट, गेटवे और प्राधिकरण

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` बॉडी से मेल खाएँ; `400` सहित `-32020` (m4) | परीक्षित: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | परीक्षित: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| प्रक्षेपित हेडर कभी प्राधिकरण नहीं देते; स्कोप अस्वीकृति और स्टेप-अप | परीक्षित: `test_gateway.py` | परीक्षित: `gateway.test.ts` | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| हॉप के माध्यम से W3C ट्रेस कॉन्टेक्स्ट (m2) | परीक्षित: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | परीक्षित: `gateway.test.ts` | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| RFC 9207 `iss` टोकन अनुरोध से पहले जाँच (m7) | परीक्षित: `test_gateway.py` स्टेप-अप परीक्षण; `test_enterprise_auth.py` | परीक्षित: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |
| पहले CIMD, और संगतता फ़ॉलबैक के रूप में DCR (D4, m8) | परीक्षित: `test_enterprise_auth.py` पंजीकरण परीक्षण | परीक्षित: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | निर्मित नहीं | निर्मित नहीं | निर्मित नहीं | केवल संदर्भ |

## दूरस्थ अवलोकन

तारीख़ **2026-12-05 को 01:47 UTC**, Python ने `mcp==2.3.0` सार्वजनिक Microsoft
Learn एंडपॉइंट का अवलोकन किया। [दिनांकित कैप्चर और पुनरुत्पादन](remote-observations/README.md)
विफल आधुनिक प्रोब को स्पष्ट रूप से चुने गए पुराने कनेक्शन से अलग करते हैं।

| दूरस्थ व्यवहार | साक्ष्य और स्थिति |
| --- | --- |
| जुलाई `server/discover` | अवलोकित असमर्थित: HTTP 200 में `-32601`था। सख्त क्लाइंट ने डाउनग्रेड अस्वीकार कर दिया; जुलाई में समर्थन स्थापित नहीं हुआ। |
| पुराने संस्करण का इनिशियलाइज़ेशन और कैटलॉग सूचीकरण | अवलोकित: एक अलग कनेक्शन ने बातचीत करके **2025-06-18** प्राप्त किया और तीन सार्वजनिक टूल सूचीबद्ध किए। कोई टूल नहीं चलाया गया। |
| प्राधिकरण, सब्सक्रिप्शन, एक्सटेंशन और टूल निष्पादन | असत्यापित: केवल मेटाडेटा; विज्ञापित क्षमताओं को परखा नहीं गया। |
| Foundry Toolbox होस्ट किए गए एंडपॉइंट | असत्यापित: किसी प्रोजेक्ट एंडपॉइंट या क्रेडेंशियल का उपयोग नहीं हुआ। [3.16](../16-foundry-toolbox/README.md) और [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) में सावधानियाँ बनी हुई हैं; उनके क्लाइंट CI में स्थानीय फ़िक्स्चर इस्तेमाल करते हैं। |
| Inspector, VS Code और अन्य इंटरैक्टिव होस्ट | इस अवलोकन से असत्यापित: इसमें Python SDK क्लाइंट इस्तेमाल होता है, उन होस्ट का नहीं। |

स्थानीय `RemoteObservationTests` इन कैप्चर की जाँच करता है, उनसे संपर्क किए बिना
Microsoft Learn, जिसमें एक नकारात्मक दावा भी शामिल है; इनमें से कोई भी जुलाई
समर्थन को साबित नहीं करता। होस्ट किया गया एंडपॉइंट अपने SDK या इन
स्नैपशॉट से स्वतंत्र रूप से बदल सकता है; किसी अवलोकन को प्रोटोकॉल की गारंटी न मानें।

## इस पृष्ठ को कैसे अपडेट करें

1. सेल केवल उस परीक्षण के साथ जोड़ें या बदलें जिसे नमूना CI चलाता है, या बताए गए
   UNVERIFIED कारण के साथ।
2. जाँची गई तारीख और SDK पिन दर्ज करें।
3. यदि किसी SDK में ऐसी सुविधा जुड़ती है जो **असमर्थित होने की अपेक्षा थी**, तो सेल बदलें
   केवल परीक्षण सफल होने के बाद।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->