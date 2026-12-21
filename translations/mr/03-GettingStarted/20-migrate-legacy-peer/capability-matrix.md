# क्षमता मॅट्रिक्स: प्रत्येक भाषा काय सिद्ध करते

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हे पृष्ठ दाखवते की कोणते MCP `2026-07-28` वर्तन हा अभ्यासक्रम प्रत्येक
भाषेत सिद्ध करतो आणि कसे. प्रत्येक कक्ष यापैकी एक आहे:

- **परीक्षित**: नमुना CI मधील चाचणी या वर्तनाची तपासणी करते आणि योग्य कारणासाठी अयशस्वी होते. कक्षात चाचणीचे नाव दिले आहे.
  चाचणीचे नाव दिले आहे.
- **अपेक्षेप्रमाणे असमर्थित**: निश्चित केलेल्या SDK मध्ये हे वैशिष्ट्य उपलब्ध नाही. ही
  ज्ञात मर्यादा आहे, अपयश नाही.
- **बांधलेले नाही**: या जोडीसाठी अभ्यासक्रमात नमुना नाही. कक्षात त्याचे
  कारण दिले आहे.
- **अप्रमाणित**: नमुना किंवा स्निपेट आहे, पण या रिपॉझिटरीतील कोणतीही चाचणी
  या वर्तनाची अंमलबजावणी करत नाही. कक्षात त्याचे कारण दिले आहे.

Go हा केवळ संदर्भासाठीचा स्तंभ आहे. अभ्यासक्रमात Go ट्रॅक नसल्यामुळे, Go मधील कोणत्याही कक्षाचे
मूल्यांकन केलेले नाही. पहा [Go आणि Ruby संदर्भ टिपा](cards/reference-go-ruby.md).

2026-12-05 रोजी [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2 सह TypeScript 2.4.0, C# 2.4.1, Java
2.2.0 आणि Rust `rmcp` 3.12.1 या आवृत्त्यांनुसार. स्थानिक नमुना CI
धावेत 2026-12-04 आणि 2026-12-05 रोजी सर्व “परीक्षित” कक्ष उत्तीर्ण झाले.

> [!IMPORTANT]
> या मॅट्रिक्समध्ये प्रत्येक कक्षाची हमी नाही. Java 2.2.0 च्या आधुनिक API मध्ये Tasks
> साठी समर्थन नाही, दोन होस्ट केलेले Foundry एंडपॉइंट वायर आवृत्तीची पुष्टी करत नाहीत, आणि
> अभ्यासक्रमात Go मॉड्यूल नाही. हे पृष्ठ पुन्हा आधाररेषित करा, तेही केवळ टॅग केलेल्या स्थिर
> MCP पुनरावृत्तीच्या आधारे.

## मुख्य प्रोटोकॉल

| वर्तन | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| नऊ टप्प्यांचा सामायिक वायर ट्रान्सक्रिप्ट: शोध, `_meta`, `-32022`, `tools/list` पहिली आधुनिक विनंती म्हणून, ओळख ऐच्छिक | परीक्षित: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) याच्या विरुद्ध `solution/python` | परीक्षित: `npm test` याच्या विरुद्ध चालते `test_transcript.py` याच्या विरुद्ध `solution/typescript` | परीक्षित: `test_transcript.py` याच्या विरुद्ध `solution/dotnet` | परीक्षित: `test_transcript.py` याच्या विरुद्ध `solution/java` | परीक्षित: `test_transcript.py` याच्या विरुद्ध `solution/rust` | केवळ संदर्भासाठी |
| प्रतिकृतींमध्ये कॉलरशी बांधलेले स्थितिरहित हँडल्स (M1) | परीक्षित: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | परीक्षित: तीच स्क्रिप्ट याद्वारे `npm test` | परीक्षित: तीच स्क्रिप्ट याच्या विरुद्ध `solution/dotnet` | परीक्षित: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | परीक्षित: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | केवळ संदर्भासाठी |
| stdio वरील प्रत्येक-विनंती आवृत्ती तपासणी (M2) | परीक्षित: `17 test_protocol.py` | परीक्षित, लेबल केलेल्या पर्यायी उपायासह: SDK 2.4.0 `serveStdio` फक्त पहिली विनंती तपासते. पहा [TypeScript कार्ड](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | परीक्षित: `17 test_protocol.py` | परीक्षित: `17 test_protocol.py` | परीक्षित: `17 test_protocol.py` | केवळ संदर्भासाठी |
| SDK क्लायंट आवृत्ती निश्चित करतो (`ProtocolVersion`, शून्य-मूल्य असलेले संरचित आउटपुट, टिप्पणीसह सामग्री) | परीक्षित: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | परीक्षित: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | परीक्षित: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | अप्रमाणित: Java कार्ड आधुनिक क्लायंट दाखवते, पण केवळ सर्व्हर आणि URL क्लायंटसाठी चाचण्या आहेत | परीक्षित: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | केवळ संदर्भासाठी |
| जुन्या पीअरकडे फॉलबॅक, शांतपणे अवनत होण्यापासून प्रतिबंध, असमर्थित विरुद्ध अयशस्वी (धडा 3.20) | परीक्षित: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), दिनांकित रिमोट-पुरावा तपासण्यांसह 25 चाचण्या | परीक्षित: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` प्रकरणे, ज्यात कधीही अवनत न होणारी परवानगी त्रुटी आणि चुकीचा `structuredContent` | परीक्षित: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 तपासण्या; SDK stdio `-32010` प्रोब त्रुटीवर फॉलबॅक करतो, म्हणून लॅब रॅपर तो नाकारतो | परीक्षित: [`solution/java`](solution/java/README.md), SDK 2.2.0 च्या आधुनिक API वरील 19 JUnit चाचण्या; स्वयंचलित फॉलबॅक नाही, त्यामुळे अवनत होण्याची स्पष्ट संमती आवश्यक असून कठोर क्लायंट स्पष्टपणे त्रुटी दाखवतो | परीक्षित: [`solution/rust`](solution/rust/README.md), 13 `cargo test` प्रकरणे; `Discover` नाकारतो `-32010`, `Auto` फॉलबॅक करतो | केवळ संदर्भासाठी |
| अपस्ट्रीम अनुरूपता, `0.2.0-alpha.12` येथे `c37eec8` | परीक्षित: दोन्ही भूमिकांसाठी SDK क्लायंटच्या 32 आवश्यक परिस्थिती आणि नकारात्मक नियंत्रण [`conformance.yml`](../../../../.github/workflows/conformance.yml). संदर्भ फिक्स्चर 37 उत्तीर्ण करतो/आधाररेषेशिवाय आवश्यक सर्व्हर परिस्थिती. यामुळे अधिकृत बास्केट सर्व्हर प्रमाणित होत नाही; त्यावर 29 तपासण्या अजूनही `not implemented in lesson scope`. [एका क्लायंट हार्नेस मॉकला स्पष्टपणे जुने म्हणून चिन्हांकित केले आहे](../../.github/conformance/README.md#sdk-client-and-negative-client) | बांधलेले नाही: रचनेनुसार एकच अधिकृत भाषा | बांधलेले नाही: रचनेनुसार एकच अधिकृत भाषा | बांधलेले नाही: रचनेनुसार एकच अधिकृत भाषा | बांधलेले नाही: रचनेनुसार एकच अधिकृत भाषा | केवळ संदर्भासाठी |

## परस्परसंवाद नमुने

| वर्तन | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, नवीन विनंती ID, अपारदर्शक बांधलेली स्थिती (M7) | परीक्षित: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | परीक्षित: `npm test` चालते `18 test_protocol.py` | परीक्षित: `18 test_protocol.py` याच्या विरुद्ध `solution/dotnet` | बांधलेले नाही: Java 3.18 नमुना केवळ URL-मोड क्लायंट आहे | बांधलेले नाही: Rust 3.18 नमुना नाही; [Rust कार्ड](cards/rust.md) MRTR-जाणकार प्रतिसाद प्रकारांची नावे देते | केवळ संदर्भासाठी |
| अज्ञात `resultType` नाकारले; अनुपस्थित असल्यास केवळ आधीच्या पीअरसाठी पूर्ण मानले जाते (M8) | परीक्षित: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | बांधलेले नाही | बांधलेले नाही | परीक्षित: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) एक पुन्हा लिहिते `resultType` | बांधलेले नाही | केवळ संदर्भासाठी |
| URL-मोड elicitation: अचूक गंतव्य, संमती, पूर्व-आणणे नाही, परिणामासाठी पुनःप्रयत्न (m11) | परीक्षित: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | बांधलेले नाही | बांधलेले नाही | परीक्षित (क्लायंट समतुल्यता): `UrlClientTest` आणि `parity_check.py` | बांधलेले नाही | केवळ संदर्भासाठी |
| `subscriptions/listen`: ack, फिल्टर, पुन्हा ऐकणे, पुनर्प्रसारण नाही; कॉल स्ट्रीमवरील प्रगती (M4, M9) | परीक्षित: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | बांधलेले नाही: संक्षिप्त विनंतीनुसार TS किंवा Python आवश्यक | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| प्राधिकरण संदर्भांमधील खाजगी कॅशे; `listChanged` एकदाच अवैध ठरवते (m5) | परीक्षित: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | परीक्षित: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |

## विस्तार

| वर्तन | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (स्थिर) मजकूर फॉलबॅकसह | बांधलेले नाही | परीक्षित: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| Tasks (बीटा): ऐच्छिक, पोल, `tasks/update`, रद्द, कॉलरशी बांधणी, पुनःप्रारंभ (M6) | परीक्षित: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | बांधलेले नाही | परीक्षित: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) सह `ModelContextProtocol.Extensions.Tasks` | अपेक्षेप्रमाणे असमर्थित: Java SDK 2.2.0 च्या आधुनिक API मध्ये Tasks नाहीत | बांधलेले नाही | केवळ संदर्भासाठी |
| एक्स्टेंशनसह आणि त्याशिवाय एक्स्टेंशनची वाटाघाटी (m1) | परीक्षित: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | बांधलेले नाही | परीक्षित: `SelfTest.cs` | अपेक्षेप्रमाणे असमर्थित: कोणतेही Java एक्स्टेंशन याची चाचणी करत नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| इव्हेंट्स (बीटा) ऐच्छिक | परीक्षित: `test_events.py` | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| एंटरप्राइझ-व्यवस्थापित प्राधिकरण आणि क्लायंट क्रेडेन्शियल्स (स्थिर) | परीक्षित: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षित: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), केवळ मुख्य करार | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |

## वाहतूक, गेटवे आणि प्राधिकरण

| वर्तन | Python | TypeScript | C# | Java | Rust | Go (संदर्भ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` मजकुराशी जुळवा; `400` सह `-32020` (m4) | परीक्षित: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | परीक्षित: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| प्रोजेक्ट केलेले हेडर्स कधीही प्राधिकृत करत नाहीत; स्कोप नकार आणि उच्च-स्तरीय प्रमाणीकरण | परीक्षित: `test_gateway.py` | परीक्षित: `gateway.test.ts` | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| हॉपमधून W3C trace context (m2) | परीक्षित: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | परीक्षित: `gateway.test.ts` | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| RFC 9207 `iss` टोकन विनंतीपूर्वी तपासणी (m7) | परीक्षित: `test_gateway.py` उच्च-स्तरीय प्रमाणीकरण चाचण्या; `test_enterprise_auth.py` | परीक्षित: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |
| प्रथम CIMD, सुसंगततेसाठी DCR फॉलबॅक (D4, m8) | परीक्षित: `test_enterprise_auth.py` नोंदणी चाचण्या | परीक्षित: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | बांधलेले नाही | बांधलेले नाही | बांधलेले नाही | केवळ संदर्भासाठी |

## दूरस्थ निरीक्षणे

रोजी **2026-12-05 रोजी 01:47 UTC वाजता**, Python ने `mcp==2.3.0` सार्वजनिक Microsoft
Learn एंडपॉइंटचे निरीक्षण केले. येथे दिलेली [दिनांकित नोंदी आणि पुनरुत्पादन](remote-observations/README.md)
आधुनिक प्रोबचे अपयश आणि स्पष्टपणे निवडलेले जुने कनेक्शन यांत फरक दाखवतात.

| दूरस्थ वर्तन | पुरावा आणि स्थिती |
| --- | --- |
| जुलैमध्ये `server/discover` | असमर्थित असल्याचे निरीक्षण: HTTP 200 मध्ये `-32601`होते. कठोर क्लायंटने अवनत होणे नाकारले; जुलैमधील समर्थन सिद्ध झाले नाही. |
| जुने प्रारंभिकीकरण आणि कॅटलॉग यादी | निरीक्षण: स्वतंत्र कनेक्शनने **2025-06-18** वाटाघाटी करून तीन सार्वजनिक साधने सूचीबद्ध केली. कोणतेही साधन वापरले नाही. |
| प्राधिकरण, सदस्यता, विस्तार आणि साधनांची अंमलबजावणी | अप्रमाणित: केवळ मेटाडेटा; जाहिर केलेल्या क्षमतांची चाचणी केली नाही. |
| Foundry Toolbox होस्ट केलेले एंडपॉइंट्स | अप्रमाणित: कोणताही प्रोजेक्ट एंडपॉइंट किंवा क्रेडेन्शियल वापरले नाही. [3.16](../16-foundry-toolbox/README.md) आणि [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) यांच्या मर्यादा कायम आहेत; CI मध्ये त्यांचे क्लायंट स्थानिक फिक्स्चर वापरतात. |
| Inspector, VS Code आणि इतर परस्परसंवादी होस्ट्स | या निरीक्षणाने अप्रमाणित: यात त्या होस्ट्सऐवजी Python SDK क्लायंट वापरला आहे. |

स्थानिक `RemoteObservationTests` ही नोंदी संपर्क न साधता तपासते
Microsoft Learn, तसेच जुलैबाबत काहीही सिद्ध न करणारे नकारात्मक विधान
समर्थन. होस्ट केलेला एंडपॉइंट त्याच्या SDK किंवा या स्नॅपशॉट्सपासून स्वतंत्रपणे बदलू शकतो; एखाद्या निरीक्षणाला प्रोटोकॉलची हमी समजू नका.
Microsoft Learn, तसेच जुलैबाबत काहीही सिद्ध न करणारे नकारात्मक विधान

## हे पृष्ठ कसे अद्ययावत करावे

1. चाचणी नमुना CI मध्ये चालवली जात असेल, किंवा स्पष्टपणे नमूद केलेले
   UNVERIFIED कारण असेल, तरच सेल जोडा किंवा बदला.
2. तारीख आणि तुम्ही तपासलेल्या SDK पिन नोंदवा.
3. एखाद्या SDK मध्ये असे वैशिष्ट्य जोडले गेले जे **अपेक्षितपणे असमर्थित**, तर सेल बदला
   फक्त चाचणी उत्तीर्ण झाल्यानंतर.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->