# क्षमता म्याट्रिक्स: प्रत्येक भाषाले के प्रमाणित गर्छ

यो पाठ्यक्रमले [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो पृष्ठले कुन MCP `2026-07-28` व्यवहारहरू यो पाठ्यक्रमले प्रत्येक
भाषामा प्रमाणित गर्छ र कसरी भन्ने देखाउँछ। प्रत्येक कोष्ठक यीमध्ये एक हो:

- **परीक्षण गरिएको**: नमुना CI मा गरिएको परीक्षणले व्यवहार जाँच्छ र
  उचित कारणले असफल हुन्छ। कोष्ठकमा परीक्षणको नाम छ।
- **असमर्थित हुने अपेक्षा गरिएको**: निर्धारित SDK मा यो सुविधा उपलब्ध छैन। यो
  ज्ञात सीमा हो, असफलता होइन।
- **निर्माण नगरिएको**: यो जोडीका लागि पाठ्यक्रममा कुनै नमुना छैन। कोष्ठकमा
  कारण दिइएको छ।
- **अपुष्टि गरिएको**: नमुना वा स्निपेट छ, तर यस भण्डारमा कुनै परीक्षणले
  यो व्यवहार चलाउँदैन। कोष्ठकमा कारण दिइएको छ।

Go केवल सन्दर्भ स्तम्भ हो। पाठ्यक्रममा Go ट्र्याक छैन, त्यसैले Go को कुनै कोष्ठक
मूल्याङ्कन गरिएको छैन। हेर्नुहोस् [Go र Ruby का सन्दर्भ टिप्पणीहरू](cards/reference-go-ruby.md).

अन्तिम पटक 2026-12-05 मा यसमा तोकिएका संस्करणहरूसँग जाँचिएको [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2 सहित TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, र Rust `rmcp` 3.12.1। सबै “परीक्षण गरिएको” कोष्ठकहरू स्थानीय नमुना CI
चालनमा 2026-12-04 र 2026-12-05 मा सफल भए।

> [!IMPORTANT]
> यो म्याट्रिक्सले प्रत्येक कोष्ठकको प्रत्याभूति गर्दैन। Java 2.2.0 को आधुनिक API मा Tasks
> समर्थन छैन, दुई होस्ट गरिएका Foundry endpoint ले wire revision प्रमाणित गर्दैनन्, र
> पाठ्यक्रममा Go मोड्युल छैन। यो पृष्ठलाई ट्याग गरिएको स्थिर
> MCP revision का आधारमा मात्र पुनःआधार निर्धारण गर्नुहोस्।

## मुख्य प्रोटोकल

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (सन्दर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| साझा नौ-चरणीय wire transcript: खोज, `_meta`, `-32022`, `tools/list` पहिलो आधुनिक अनुरोधका रूपमा, पहिचान ऐच्छिक | परीक्षण गरिएको: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) सँग `solution/python` | परीक्षण गरिएको: `npm test` चल्छ `test_transcript.py` सँग `solution/typescript` | परीक्षण गरिएको: `test_transcript.py` सँग `solution/dotnet` | परीक्षण गरिएको: `test_transcript.py` सँग `solution/java` | परीक्षण गरिएको: `test_transcript.py` सँग `solution/rust` | सन्दर्भका लागि मात्र |
| प्रतिकृतिहरूमा अनुरोधकर्तासँग बाँधिएका अवस्थारहित ह्यान्डलहरू (M1) | परीक्षण गरिएको: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | परीक्षण गरिएको: उही स्क्रिप्टमार्फत `npm test` | परीक्षण गरिएको: उही स्क्रिप्टसँग `solution/dotnet` | परीक्षण गरिएको: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | परीक्षण गरिएको: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | सन्दर्भका लागि मात्र |
| stdio मा प्रत्येक अनुरोधको संस्करण जाँच (M2) | परीक्षण गरिएको: `17 test_protocol.py` | परीक्षण गरिएको, चिनो लगाइएको वैकल्पिक उपायसहित: SDK 2.4.0 ले `serveStdio` पहिलो अनुरोध मात्र जाँच्छ। हेर्नुहोस् [TypeScript कार्ड](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | परीक्षण गरिएको: `17 test_protocol.py` | परीक्षण गरिएको: `17 test_protocol.py` | परीक्षण गरिएको: `17 test_protocol.py` | सन्दर्भका लागि मात्र |
| SDK क्लाइन्टले revision निश्चित गर्छ (`ProtocolVersion`, null हुन सक्ने संरचित आउटपुट, टिप्पणीसहितको सामग्री) | परीक्षण गरिएको: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | परीक्षण गरिएको: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | परीक्षण गरिएको: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | अपुष्टि गरिएको: Java कार्डमा आधुनिक क्लाइन्ट देखाइएको छ, तर सर्भर र URL क्लाइन्टमा मात्र परीक्षण छन् | परीक्षण गरिएको: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | सन्दर्भका लागि मात्र |
| पुरानो peer का लागि वैकल्पिक व्यवस्था, मौन downgrade रोकथाम, असमर्थित र असफल अवस्थाबीचको भिन्नता (पाठ 3.20) | परीक्षण गरिएको: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), मिति भएका remote-evidence जाँचसहित 25 परीक्षण | परीक्षण गरिएको: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` अवस्थाहरू, downgrade कहिल्यै नगर्ने अनुमति त्रुटि र खराब `structuredContent` | परीक्षण गरिएको: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 जाँच; SDK ले stdio मा fallback गर्छ `-32010` probe त्रुटि आएमा, त्यसैले प्रयोगशाला wrapper ले यसलाई अस्वीकार गर्छ | परीक्षण गरिएको: [`solution/java`](solution/java/README.md), SDK 2.2.0 को आधुनिक API मा 19 JUnit परीक्षण; स्वचालित fallback छैन, त्यसैले downgrade स्पष्ट opt-in हो र strict क्लाइन्टले स्पष्ट रूपमा त्रुटि दिन्छ | परीक्षण गरिएको: [`solution/rust`](solution/rust/README.md), 13 `cargo test` अवस्थाहरू; `Discover` अस्वीकार गर्छ `-32010`, `Auto` fallback गर्छ | सन्दर्भका लागि मात्र |
| माथिल्लो तहको अनुरूपता, `0.2.0-alpha.12` मा `c37eec8` | परीक्षण गरिएको: दुवै भूमिकाका लागि आवश्यक 32 SDK क्लाइन्ट परिदृश्य र नकारात्मक नियन्त्रणहरू [`conformance.yml`](../../../../.github/workflows/conformance.yml)। सन्दर्भ fixture ले 37/आवश्यक सर्भर परिदृश्यहरू आधाररेखाबिना पास गर्छ; यसले canonical basket server प्रमाणित गर्दैन, जसमा “चिनो लगाइएका” 29 जाँच कायम छन् `not implemented in lesson scope`. [एउटा क्लाइन्ट harness mock स्पष्ट रूपमा पुरानो प्रणालीको हो](../../.github/conformance/README.md#sdk-client-and-negative-client) | निर्माण नगरिएको: योजनाअनुसार एउटा canonical भाषा | निर्माण नगरिएको: योजनाअनुसार एउटा canonical भाषा | निर्माण नगरिएको: योजनाअनुसार एउटा canonical भाषा | निर्माण नगरिएको: योजनाअनुसार एउटा canonical भाषा | सन्दर्भका लागि मात्र |

## अन्तरक्रिया ढाँचाहरू

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (सन्दर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, नयाँ अनुरोध ID, अस्पष्ट रूपमा बाँधिएको अवस्था (M7) | परीक्षण गरिएको: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | परीक्षण गरिएको: `npm test` चल्छ `18 test_protocol.py` | परीक्षण गरिएको: `18 test_protocol.py` सँग `solution/dotnet` | निर्माण नगरिएको: Java 3.18 को नमुना URL-mode क्लाइन्ट मात्र हो | निर्माण नगरिएको: Rust 3.18 को नमुना छैन; [Rust कार्ड](cards/rust.md) ले MRTR-सचेत response प्रकारहरू उल्लेख गर्छ | सन्दर्भका लागि मात्र |
| अज्ञात `resultType` अस्वीकृत; अनुपस्थित हुनु भनेको अघिल्ला peer हरूका लागि मात्र पूर्ण हो (M8) | परीक्षण गरिएको: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | निर्माण नगरिएको | निर्माण नगरिएको | परीक्षण गरिएको: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) एउटालाई पुनर्लेखन गर्छ `resultType` | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| URL-mode अनुरोध: ठ्याक्कैको गन्तव्य, सहमति, पूर्व-प्राप्ति नगर्ने, नतिजाका लागि पुनःप्रयास (m11) | परीक्षण गरिएको: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | निर्माण नगरिएको | निर्माण नगरिएको | परीक्षण गरिएको (क्लाइन्ट समानता): `UrlClientTest` र `parity_check.py` | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| `subscriptions/listen`: ack, filter, पुनःसुन्ने, पुनःप्रसारण नगर्ने; कल स्ट्रिममा प्रगति (M4, M9) | परीक्षण गरिएको: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | निर्माण नगरिएको: संक्षिप्त विवरणले TS वा Python माग्छ | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| प्राधिकरण सन्दर्भहरूमा निजी क्यास; `listChanged` एकपटक अमान्य हुन्छ (m5) | परीक्षण गरिएको: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | परीक्षण गरिएको: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |

## विस्तारहरू

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (सन्दर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (स्थिर) पाठमा आधारित fallback सहित | निर्माण नगरिएको | परीक्षण गरिएको: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| Tasks (बीटा): opt-in, poll, `tasks/update`, रद्द, अनुरोधकर्ता बाइन्डिङ, पुनःसुरु (M6) | परीक्षण गरिएको: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | निर्माण नगरिएको | परीक्षण गरिएको: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) सहित `ModelContextProtocol.Extensions.Tasks` | असमर्थित हुने अपेक्षा गरिएको: Java SDK 2.2.0 को आधुनिक API मा Tasks समर्थन छैन | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| विस्तारसहित र विस्तारबिना विस्तार वार्ता (m1) | परीक्षण गरिएको: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | निर्माण नगरिएको | परीक्षण गरिएको: `SelfTest.cs` | असमर्थित हुने अपेक्षा गरिएको: कुनै Java extension ले परीक्षण गर्दैन | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| घटनाहरू (बीटा) ऐच्छिक | परीक्षण गरिएको: `test_events.py` | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| उद्यम-व्यवस्थापित प्राधिकरण र क्लाइन्ट प्रमाणपत्रहरू (स्थिर) | परीक्षण गरिएको: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षण गरिएको: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), मुख्य सम्झौता मात्र | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |

## ट्रान्सपोर्ट, गेटवे र प्राधिकरण

| व्यवहार | Python | TypeScript | C# | Java | Rust | Go (सन्दर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` मुख्य भागसँग मेल खान्छ; `400` सहित `-32020` (m4) | परीक्षण गरिएको: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | परीक्षण गरिएको: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| प्रक्षेपित हेडरहरूले कहिल्यै प्राधिकरण दिँदैनन्; scope अस्वीकृति र step-up | परीक्षण गरिएको: `test_gateway.py` | परीक्षण गरिएको: `gateway.test.ts` | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| hop हुँदै W3C trace context (m2) | परीक्षण गरिएको: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | परीक्षण गरिएको: `gateway.test.ts` | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| RFC 9207 `iss` token अनुरोध गर्नुअघि जाँच (m7) | परीक्षण गरिएको: `test_gateway.py` step-up परीक्षणहरू; `test_enterprise_auth.py` | परीक्षण गरिएको: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |
| पहिले CIMD, अनुकूलता fallback का रूपमा DCR (D4, m8) | परीक्षण गरिएको: `test_enterprise_auth.py` दर्ता परीक्षणहरू | परीक्षण गरिएको: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | निर्माण नगरिएको | निर्माण नगरिएको | निर्माण नगरिएको | सन्दर्भका लागि मात्र |

## दूरस्थ अवलोकनहरू

मा **2026-12-05 मा 01:47 UTC**, Python ले `mcp==2.3.0` सार्वजनिक Microsoft
Learn endpoint अवलोकन गर्‍यो। [मिति अंकित captures र पुनरुत्पादनले](remote-observations/README.md)
असफल आधुनिक probe र स्पष्ट रूपमा चयन गरिएको legacy connection छुट्याउँछन्।

| दूरस्थ व्यवहार | प्रमाण र स्थिति |
| --- | --- |
| जुलाई `server/discover` | असमर्थित भएको अवलोकन: HTTP 200 मा `-32601`थियो। strict क्लाइन्टले downgrade अस्वीकार गर्‍यो; जुलाईको समर्थन स्थापित भएन। |
| पुरानो initialization र catalog listing | अवलोकन: छुट्टै connection ले वार्ता गरी **2025-06-18** तीनवटा सार्वजनिक उपकरण सूचीबद्ध गर्‍यो। कुनै उपकरण चलाइएन। |
| प्राधिकरण, subscriptions, extensions र उपकरण सञ्चालन | अपुष्टि गरिएको: metadata मात्र; विज्ञापित क्षमताहरू प्रयोग गरेर जाँचिएनन्। |
| Foundry Toolbox का होस्ट गरिएका endpoint हरू | अपुष्टि गरिएको: कुनै project endpoint वा प्रमाणपत्र प्रयोग गरिएन। [3.16](../16-foundry-toolbox/README.md) र [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) आफ्ना सावधानीसहित कायम छन्; तिनका क्लाइन्टहरूले CI मा स्थानीय fixture प्रयोग गर्छन्। |
| Inspector, VS Code र अन्य अन्तरक्रियात्मक होस्टहरू | यस अवलोकनबाट अपुष्टि गरिएको: यसले ती होस्टहरू होइन, Python SDK क्लाइन्ट प्रयोग गर्छ। |

स्थानीय `RemoteObservationTests` ले यी captures लाई सम्पर्क नगरी जाँच्छ
Microsoft Learn, जुलाईको
समर्थनलाई प्रमाणित नगर्ने नकारात्मक दाबीसमेत। होस्ट गरिएको endpoint यसको SDK वा यी
स्न्यापसटहरूबाट स्वतन्त्र रूपमा परिवर्तन हुन सक्छ; कुनै अवलोकनलाई प्रोटोकलको प्रत्याभूतिमा परिणत नगर्नुहोस्।

## यो पृष्ठ कसरी अद्यावधिक गर्ने

1. परीक्षणले नमुना CI मा चलाएको अवस्थामा, वा स्पष्ट रूपमा उल्लेख गरिएको
   अप्रमाणित कारणसहित मात्र कुनै सेल थप्नुहोस् वा परिवर्तन गर्नुहोस्।
2. तपाईंले जाँच गरेका मिति र SDK pins अभिलेख गर्नुहोस्।
3. यदि कुनै SDK ले यस्तो सुविधा थप्छ जुन **अपेक्षित रूपमा असमर्थित**, सेल परिवर्तन गर्नुहोस्
   परीक्षण सफल भएपछि मात्र।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->