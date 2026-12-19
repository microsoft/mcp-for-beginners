# उत्पादन-अन्तराल संक्षेप: कार्यान्वयन प्रतिवेदन

यो पाठ्यक्रमले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**प्रतिवेदन मिति:** 2026-12-05.
**संक्षेप:** “MCP for Beginners: where the current course stops short of production”,
लेखापरीक्षण गरिएको `063e064` स्थिर संशोधन 2026-07-28 सँग तुलना गरेर।
**शाखाको आधार:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**दायरा:** मोड्युल 00–12 का अंग्रेजी स्रोतहरू, मूल कागजातहरू र CI। तलको कुनै फाइल
`translations/` वा `translated_images/` सम्पादन गरिएको छैन।

> [!NOTE]
> यो प्रतिवेदनले यहाँका खुला-अन्तरालसम्बन्धी कथनहरूलाई प्रतिस्थापन गर्छ
> [2026-07-28 को माइग्रेसन सूची](mcp-2026-07-28-migration.md) जहाँ ती दुई
> असहमत छन्। त्यो सूचीलाई मितिसहितको लेखापरीक्षण इतिहासका रूपमा अपरिवर्तित राखिएको छ।

## नतिजा कसरी पढ्ने

**हराइरहेको क्लाइन्ट/सर्भर गेट अहिले कार्यान्वयन गरिएको छ.** योजना मिलान
डिसेम्बर 5 मा गरिएको जाँचले मूल गेटले सर्भर मात्र परीक्षण गरेको पत्ता लगायो। त्यसपछिको
कामले आवश्यक पर्ने सबै 32 अपस्ट्रिम क्लाइन्ट परिदृश्य र एउटा नकारात्मक क्लाइन्ट थप्यो, साथै
प्रमाण पनि कायम राख्यो। 36 वटा म्याट्रिक्स पङ्क्ति शिक्षण/फिक्स्चर
मापदण्डअनुसार OK छन्, उत्पादन-तयारीको प्रमाणीकरण होइन। पाँचवटा मानक
सर्भर विफलता सुधारिए; **29 वटा अझै स्पष्ट रूपमा
पाठ्यक्रमको दायरामा कार्यान्वयन नगरिएका**.

- **परीक्षण गरिएको** भन्नाले तलको वातावरणमा जाँच गरिएको परीक्षणले व्यवहार चलाएर सफल भएको
  भन्ने बुझिन्छ।
- **सिकाइएको** भन्नाले पाठमा नियम व्याख्या गरिएको छ, तर पाठ्यक्रमको कुनै नमुनामा त्यसका लागि
  चलाउन मिल्ने सतह छैन भन्ने बुझिन्छ। कारण उल्लेख गरिएको छ।
- **UNVERIFIED** भन्नाले नचलाइएको जाँच र त्यसको कारण भन्ने बुझिन्छ।
- अन्तराल म्याट्रिक्समा OK स्थितिको अर्थ संक्षेपमा सिफारिस गरिएको कार्य
  गरिएको छ र त्यसको फिक्स्चर वा परीक्षण सफल भएको छ भन्ने हो। यसले पाठ्यक्रमका हरेक
  कार्यान्वयनको प्रमाणीकरण गर्दैन।

## वातावरण

| उपकरण | प्रयोग गरिएको संस्करण | भण्डारको लक्ष्य |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (बिल्ड मेसिनमा उपलब्ध छैन; ठ्याक्कै यही प्याचमा UNVERIFIED) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| अपस्ट्रिम अनुरूपता | `@modelcontextprotocol/conformance@0.2.0-alpha.12` मा `c37eec8` | हेर्नुहोस् [अनुरूपता पिन](#open-decisions-and-defaults) |

सबै स्थानीय रन Windows 11 मा गरिएका थिए। प्याकेज पुनःप्राप्तिमा आन्तरिक मिरर प्रयोग भएकाले सार्वजनिक
npm वा PyPI पुनःप्राप्ति UNVERIFIED छ।

माथिको स्थानीय वातावरणभन्दा फरक छन्
[देखिएका GitHub Actions रनहरू](#observed-github-actions)।
[मितिसहितका टाढाका अवलोकनहरू](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
उही Python क्लाइन्ट प्रयोग गरेर, प्रमाणपत्र वा उपकरण कलबिना गरिएका थिए।

## खण्ड 10 पुनःउत्पादन

| कमाण्ड | नतिजा |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 परीक्षण OK, localhost सहित/127.0.0.1 Origin स्वीकृति र बाह्य-Origin अस्वीकृति |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 परीक्षण OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 सफल |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 सफल |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 सफल |

टाढाका अवलोकनसम्बन्धी परिवर्तनपछि डिसेम्बर 5 मा पाँचैवटा कमाण्ड पुनः चलाइए।
loopback-Origin परिवर्तनपछि 3.17 प्रोटोकल परीक्षण र दुवै अपस्ट्रिम
सर्भर रन पुनः चलाइए: पाठको सर्भरमा 29 ज्ञात, 0 अप्रत्याशित र 0 बासी
आधाररेखा जाँच छन्, र सन्दर्भ फिक्स्चरले आधाररेखाबिना सबै 37 आवश्यक परिदृश्यहरू
पास गर्छ। विस्तारित माइग्रेसन सुइट पनि छुट्टै रूपमा सफल भयो: **25 परीक्षण,
21 उपपरीक्षण**; यसका पाँच अवलोकन परीक्षणमा loopback वा स्थिर फ्रेमहरू मात्र प्रयोग हुन्छन्।

3.18 HTTP तयार-अवस्था प्रोब अब पहिलो चिसो रनमा समयसीमा सकिएर विफल हुँदैन। सुधार
मा छ [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
कुनै assertion कमजोर पारिएको छैन।

### नमुना CI र भाषा सुइटहरू

नमुना रनर [`samples_ci.py`](../../../.github/scripts/samples_ci.py)हो, यसलाई चलाउने
हो [`samples.json`](../../../.github/samples.json)। यसका आफ्नै एकाइ परीक्षण सफल छन् (55 OK,
टाढाको क्याप्चर परिवर्तन हुँदा अफलाइन माइग्रेसन सुइट छानिने कुरा सहित).
यी प्रत्येक सुइटका नतिजा हुन्, पाठ्यक्रमभरको उत्तीर्ण दर होइनन्।

| इकोसिस्टम | नतिजा | नचलाइएको, र कारण |
| --- | --- | --- |
| npm (TypeScript) | सफल | कुनै छैन |
| pip (Python) | सफल | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` UNVERIFIED (AI Toolkit होस्ट चाहिन्छ)। मोड्युल 05 को सुइट कमाण्ड सफल हुन्छ (33 सफल)तर मिरर पुरानो भएकाले यसको CI स्थापना UNVERIFIED छ `openai==3.61.0`, यो अपस्ट्रिम Dependabot पिन |
| NuGet (.NET) | सफल | कुनै छैन |
| Maven (Java) | सफल | कुनै छैन |
| Cargo (Rust) | सफल | `03-llm-client` र `06-http-streaming` का लागि HTTP सर्भरलाई C कम्पाइलर चाहिन्छ `ring`/`aws-lc-sys`; यो मेसिनमा UNVERIFIED |
| अपस्ट्रिम अनुरूपता | पछिल्ला स्थानीय रनहरू: 32 आवश्यक क्लाइन्ट परिदृश्य सफल (402 जाँच); 37 आवश्यक फिक्स्चर-सर्भर परिदृश्य सफल; दुवै नकारात्मक नियन्त्रण अपेक्षाअनुसार ठ्याक्कै विफल; मानक सर्भरमा 29 ज्ञात, 0 अप्रत्याशित र 0 बासी विफलता | यसअघिका GitHub Actions `def2bac38` ले सर्भर मात्र समेटेका थिए र 34 मानक विफलता थिए; यसले पछिल्लो कामको प्रमाणीकरण गर्दैन |

साधारण `pytest` मा `05-AdvancedTopics` प्रयोग गर्दा प्रयोगशालाका फोल्डरहरू
पुनरावर्ती रूपमा सङ्कलन हुन्थे, जहाँ `client.py` र `server.py` नामहरू जुध्छन्।
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) अब त्यसको दायरा सीमित गर्छ
मोड्युल सुइटमा, CI कमाण्डसँग मेल खाने गरी। प्रयोगशालाहरूका आफ्नै
`unittest` कमाण्डहरू छन्।

### देखिएका GitHub Actions

यो [अनुरूपता रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
मा सफलतापूर्वक **2026-12-05 at 01:58:02 UTC** का लागि
`def2bac38bfe60a1c4e59e6d28f708eaef134846`पूरा भयो। यसका लगहरूले देखाउँछन्:

- मानक सर्भर: आधाररेखामा रहेका 34 ज्ञात विफलता, 0 अप्रत्याशित, 0 बासी।
- फिक्स्चर सर्भर: कुनै आवश्यक जाँच विफल भएन।
- नकारात्मक फिक्स्चर: अपेक्षित तीन संस्करण जाँचमा मात्रै exit 1।

त्यही संशोधनको [नमुना CI रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
मा सफलतापूर्वक **2026-12-05 at 02:08:12 UTC**:
सबै **58 काम** सफल भए (छनोट प्रक्रिया र 57 नमुना काम)। यसमा समावेश छन्
TypeScript प्रमाणीकरण परीक्षण, wire ड्राइभरहरू, Python/.NET सम्झौताहरू र Java/Rust सुइटहरू।
वर्कफ्लो चलाइएको थियो `ubuntu-24.04`मा; नयाँ अफलाइन टाढा-अवलोकन परीक्षणसहित पाँचवटा पाठ 3.20 भाषा काम
सफल भए। यी वर्कफ्लोका कामका नतिजा हुन्
पाठ्यक्रमभरका परीक्षण-केस उत्तीर्ण दर होइनन्।

यी रनहरूले यहाँका पुराना प्रमाणलाई प्रतिस्थापन गर्छन् `da9ffd081`, प्रतिवेदनको
पहिलेको Linux प्रमाणीकरण बाँकी रहेको सावधानीसमेत। यी प्रमाणले उल्लेख गरिएको संशोधनलाई मात्र पुष्टि गर्छन्;
कतारमा रहेको काम वा अघिल्लो संशोधनको सफलता कुनै नयाँ कमिटको प्रमाणीकरण होइन।

### अनुरूपता अनुगमन, डिसेम्बर 5

नयाँ [क्लाइन्ट गेट](../.github/conformance/README.md#sdk-client-and-negative-client)
मा विफलता आधाररेखा छैन। सबै 32 आवश्यक परिदृश्य सफल छन्, जसमा
issuer-negative केसहरू, scope step-up, मेटाडेटा, हेडर मिररिङ र MRTR समावेश छन्।
थप सात जानकारीमूलक परिदृश्यलाई यो
ड्राइभरले स्पष्ट रूपमा समर्थन गर्दैन; तिनका अपस्ट्रिम विफलता छुट्टै राखिएका छन्।

मेटाडेटा हराएको क्लाइन्ट केवल
`request-metadata:sep-2575-client-populates-meta`मा विफल हुन्छ। सातवटा रनर परीक्षणले
हराएका नतिजा, अप्रत्याशित सफलता र गलत विफलता जाँच्छन्। दुई वास्तविक गेटवे परीक्षणले
सुधारिएको subscription stream र पहिचान मेटाडेटा जाँच्छन्। खण्ड §10 का पाँचै
कमाण्डले परिवर्तनपछि पनि अभिलेखित उत्तीर्ण सङ्ख्या कायम राख्छन्।

बफर गरिएका listen
प्रतिक्रिया सुधारेर, replica संस्करण मेटाडेटा थपेर, र 3.17 HTTP भाषा पोर्टहरूमा
loopback-मात्र Origin स्वीकार गरेर मानक आधाररेखा 34 बाट 29 मा घट्यो।
बाँकी प्रत्येक प्रविष्टिलाई `not implemented in lesson scope`लेबल गरिएको छ;
दुई-उपकरणको टोकरी नमुनाले ती अपस्ट्रिम फिक्स्चर क्षमता उपलब्ध गराउँदैन।
यसबाट अलग रूपमा, पूरा सन्दर्भ फिक्स्चरले आधाररेखाबिना सबै 37 आवश्यक सर्भर परिदृश्य पास गर्छ।
फिक्स्चरको त्यो नतिजाले पाठ्यक्रमको नमुनालाई प्रमाणित गर्दैन।

पिन गरिएको `json-schema-ref-no-deref` क्लाइन्ट मोकमा स्पष्ट रूपमा
छानिएको पुरानो lifecycle चाहिन्छ। यसले पास गरेको कुराले सुरक्षित `$ref` ह्यान्डलिङ प्रमाणित गर्छ, जुलाईको wire
समर्थन होइन। ड्राइभरले त्यो अपवादलाई अन्य wire प्रमाणसँगै अभिलेख गर्छ।

## अद्यावधिक गरिएको अन्तराल म्याट्रिक्स

प्रत्येक पङ्क्तिले त्यस क्षेत्रका लागि संक्षेपमा प्रयोग भएको भाषा कायम राख्छ। संक्षेपका पङ्क्ति नम्बरहरूले
लेखापरीक्षण गरिएको कमिट जनाउँछन्।

| विशिष्टता क्षेत्र | पहिले | अहिले | प्रमाण | बाँकी वा अवरोध |
| --- | --- | --- | --- | --- |
| आधुनिक अनुरोध आवरण र संस्करण त्रुटिहरू | OK | OK | मा टिप्पणीसहितको आवरण [पहिलो सर्भर](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) जाँचहरू `-32022` सँग `supported`/`requested` | कुनै छैन |
| के क्लाइन्टले पहिले खोज गर्नुपर्छ? | गलत | OK | [निरीक्षक](../03-GettingStarted/13-mcp-inspector/README.md) अब “यो क्लाइन्टले पहिले खोज गर्छ” भन्छ र सुरुका दुई मान्य अनुरोध देखाउँछ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) पठाउँछ `tools/list` पाँच भाषामा पहिलो आधुनिक अनुरोधका रूपमा | कुनै छैन |
| पहिचान क्षेत्रहरू र प्रमाणीकरण | असङ्गत | OK | [सुरक्षा](../02-Security/README.md) र [मूल अवधारणाहरू](../01-CoreConcepts/README.md) सहमत छन्: पहिचान SHOULD हो र नमुनाको परिपाटी पनि हो। [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | कुनै छैन |
| Stdio अनुकूलता र fallback | अपर्याप्त | OK | स्थिर peer हरू [पाठ 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 परीक्षण, टाढा-अवलोकन सुरक्षासहित) साथै TypeScript, C#, Rust र Java पोर्टहरू। अनुमति त्रुटिलाई fallback बाट अलग राखिएको छ | टाढाका अवलोकनले होस्ट गरिएको जुलाई समर्थन प्रमाणित गर्दैनन् |
| कुनै session छैन; सर्भरले जारी गरेका ह्यान्डलहरू | OK | OK | मा “दाबी टिकट” भन्ने शब्दावली [3.17](../03-GettingStarted/17-stateless-core/README.md); caller A को ह्यान्डल caller B लाई अस्वीकृत गरियो [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | कुनै छैन |
| आवश्यक HTTP हेडर र अप्रचलित GET | OK | OK | मा पुनःप्रयोग गरिएका नकारात्मक हेडर केसहरू [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), समावेश गरी `test_tools_list_without_mcp_name_passes` | कुनै छैन |
| अनुकूलित प्यारामिटर मिररिङ र गेटवे नीति | अपर्याप्त | OK | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md): गोप्य नभएका एनोटेसनसहित `region`, मान्य/अमान्य एनोटेसन, body नमिल्नु; Python (44 परीक्षण) र [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ऐच्छिक APIM नीति प्रत्यक्ष गेटवेमा लागू गरिएको छैन (UNVERIFIED; सशुल्क स्रोत छैनन्) |
| SSE प्रतिक्रिया हराउनु, पुनःप्रयास | अपर्याप्त | OK | गेटवेमा प्रतिक्रिया हराउने परीक्षण (नयाँ अनुरोध ID ले लेखाइ दोहोर्‍याउँदैन); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [realtime ट्रेसहरू](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Realtime ट्रेसमा इन-मेमोरी यातायात प्रयोग हुन्छ |
| Subscription र अनुरोध सूचनाहरू | अपर्याप्त | OK | [पाठ 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, फिल्टर, subscription ID, विच्छेद र पुनःसुन्ने, `test_graceful_close_then_relisten_and_refetch`; [wire रेकर्डर](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python मात्र |
| क्यास क्षेत्रहरू र स्थिर उपकरण क्रम | OK | OK | 3.17 जाँचहरू; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | कुनै छैन |
| निजी क्यास, पृष्ठाङ्कन, prompt-cache अर्थशास्त्र | अपर्याप्त | OK | [क्यासिङ प्रयोगशाला](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: चिसो/न्यानो/म्याद सकिएका गणना, फरक cursor, caller परिवर्तन, एउटा `listChanged` अमान्यकरण, MRTR कहिल्यै क्यास हुँदैन, prompt-prefix स्थिरता छुट्टै मापन गरिएको); [TypeScript पोर्ट](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix स्थिरता provider cache hit मा होइन, बाइटमा मापन गरिन्छ |
| स्रोत र आरक्षित त्रुटिहरू | ठीक | ठीक | त्रुटिको द्रुत सन्दर्भ [2026-07-28 को मार्गदर्शिकामा](../01-CoreConcepts/mcp-2026-07-28.md) समेट्छ `-32021`, पुरानो-सर्भर `-32002` र आरक्षित दायरा | कुनै छैन |
| हटाइएका विधि र पदावनत Logging | ठीक | ठीक | सन्दर्भ कार्डमा लग-स्तरसम्बन्धी टिप्पणी; `ping` र `logging/setLevel` फिर्ता `404` सँग `-32601` मा [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | कुनै छैन |
| MCP हपमा ट्रेस प्रसारण | आंशिक | ठीक | W3C `traceparent`/`tracestate`/`baggage` गेटवे परीक्षणहरूमा दाबी; दुई प्रक्रियाबीच सहसम्बन्धित ट्रेसहरू [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | कुनै exporter backend चलाइएको छैन |
| MRTR र `resultType` | ठीक | ठीक | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) अज्ञात मान अस्वीकार गर्छ र “अनुपस्थित भनेको पूर्ण” भन्ने कुरा अघिल्ला peers मा मात्र लागू गर्छ | कुनै छैन |
| URL-मोड elicitation | आंशिक | ठीक | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ठ्याक्कै गन्तव्य, सहमति, पूर्व-प्राप्ति नगर्ने, फ्रेममा गोप्य जानकारी नराख्ने, नतिजाका लागि पुनःप्रयास, कुनै `elicitation/complete`; Java समानता [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | कुनै ब्राउजर सुरु हुँदैन; गन्तव्य loopback fixture हो |
| Roots/Sampling अनुकूलता अवधारणाका रूपमा | ठीक | ठीक | [3.14](../03-GettingStarted/14-sampling/README.md) यसको URL र redirect कायम राख्छ; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) स्पष्ट arguments बाट सुरु हुन्छ; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “मोडेललाई सीधै कल गर्नुहोस्” हो | कुनै छैन |
| सामान्य extension वार्ता | आंशिक | ठीक | मा extension सहित र बिना उही अनुरोध [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) र [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA को समर्थन-नभएको fallback | कुनै छैन |
| Extension प्रकाशन नीति | पुरानो | ठीक | Experimental, Beta र Stable, साथै package, wire र host समर्थनको भिन्नता [2026-07-28 को मार्गदर्शिकामा](../01-CoreConcepts/mcp-2026-07-28.md) | कुनै छैन |
| Async Tasks | आंशिक | ठीक | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md): वैकल्पिक रूपमा सक्षम गर्ने, तत्काल बनाम task, पुनःसुरु, jitter सहित polling, `tasks/update`, अन्तिम नतिजा, रद्द गर्ने आशय, गलत caller; Python (२१ परीक्षण) र C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks specification यहाँ निश्चित गरिएको छ `ext-tasks@cc9aaac`; TypeScript वा Rust Tasks प्रयोगशाला छैन |
| MCP Apps | ठीक | ठीक | मा UI-बिनाको host सँग तुलना [3.15](../03-GettingStarted/15-mcp-apps/README.md) | कुनै छैन |
| Enterprise व्यवस्थित प्रमाणीकरण र M2M extension | छुटेको | ठीक | [Enterprise वैकल्पिक अभ्यास](../05-AdvancedTopics/mcp-enterprise-auth/README.md): सात HTTP transcripts, Python (३३ परीक्षण) र TypeScript (13); तीन अलग-अलग लक्षित समूह, गलत लक्षित समूह अस्वीकार र समर्थन-नभएको fallback | स्थानीय issuers मात्र: वास्तविक Entra र Okta, SAML assertions र fixture का `server/discover` अप्रमाणित छन् |
| Skills, Server Cards, Events | छुटेको | ठीक | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) चरण र मितिसहित; मा एउटा सीमित वैकल्पिक अभ्यास [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (१७ परीक्षण); मा card र skill जाँचहरू [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills केवल host-पक्षमा परीक्षण गरिन्छ |
| OAuth, resource metadata, CIMD/DCR | ठीक | ठीक | मा दर्ताको क्रम उल्लेख गरिएको छ [सुरक्षा](../02-Security/README.md); DCR fallback परीक्षण कायम राखिएको छ | कुनै छैन |
| RFC 9207 को mix-up जाँचहरू | ठीक | ठीक | पाठले लिंक गर्छ `flow.test.ts` केसलाई र तीन issuers को नाम दिन्छ | कुनै छैन |
| Scopes र step-up | आंशिक | ठीक | scopes को एकीकरण, सीमित पुनःप्रयास, अस्वीकार गर्दा विद्यमान पहुँच कायम: गेटवे step-up परीक्षणहरू | PKCE ब्राउजर प्रवाह छैन (अप्रमाणित) |
| Refresh tokens र path-आधारित issuer खोज | आंशिक | ठीक | Enterprise परीक्षणहरूमा path-सहित issuer खोजको क्रम र अस्वीकृत refresh token; कुनैले पनि पहुँच विस्तार गर्दैन | कुनै छैन |
| Token passthrough, deputy, SSRF, handle चोरी | ठीक | ठीक | आधुनिक endpoints का लागि “State-handle hijacking” [सुरक्षा](../02-Security/README.md) | कुनै छैन |
| Tool poisoning, छिराइएको tool output, supply chain | आंशिक | ठीक | मा अफलाइन gate [खोज-बनाम-विश्वास](../06-CommunityContributions/discover-vs-trust/README.md): विवरण परिवर्तन भएमा नयाँ स्वीकृति आवश्यक हुन्छ, output डेटा नै रहन्छ; tool-design जाँचहरू | कुनै छैन |
| Registry/खोज/प्रकाशन | आंशिक | ठीक | स्थानीय `server.json` निश्चित schema विरुद्ध प्रमाणीकरण गरिएको; package पहिचान र namespace मिलाइएको; सार्वजनिक रूपमा पेश गरिएको छैन | कुनै छैन |
| Inspector, contracts र regression | आंशिक | ठीक | [`conformance.yml`](../../../.github/workflows/conformance.yml) अब SDK client का ३२ आवश्यक परिदृश्य र fixture-server का ३७ आवश्यक परिदृश्य, सुरक्षित राखिएका wire अभिलेखहरू, र दुवै भूमिकाका लागि ठ्याक्कै-विफलता नकारात्मक नियन्त्रणहरू समावेश छन्; [अनुवर्ती नतिजाहरू](#conformance-follow-up-december-5) | प्रामाणिक server ले २९ जाँचहरूलाई यसरी लेबल गरेर राख्छ `not implemented in lesson scope`; fixture को सफा नतिजाले यसलाई प्रमाणित गर्दैन। एउटा upstream client mock स्पष्ट रूपमा पुरानो हो; सात सूचनात्मक परिदृश्यहरू यो driver ले समर्थन गर्दैन। Inspector 2.17.0 अझै अप्रमाणित छ |
| ठूलो परिमाण, serverless र लागत/विलम्ब | आंशिक | ठीक | [दुई-replica प्रयोगशाला](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): अलग प्रक्रियाहरू, साझा store, पुनःचक्रित replica, विलम्ब र सहसम्बन्धित ट्रेसहरू (७ परीक्षण) | ACA deployment वैकल्पिक अभ्यास हो, चलाइएको छैन (अप्रमाणित; सशुल्क) |
| Tool डिजाइन र संरचित नतिजाहरू | आंशिक | ठीक | [Tool डिजाइन](../08-BestPractices/tool-design/README.md) (३७ परीक्षण): array र scalar outputs, schema विफलता, सीमित संयोजन, स्थानीय-मात्र `$ref` | मोडेलको tool छनोटले प्रत्यक्ष मोडेल होइन, नियतात्मक stub प्रयोग गर्छ |
| खाली pagination cursor | ठीक | ठीक | खाली र नदिइएका cursors लाई छुट्टाछुट्टै परीक्षण गरिएको छ [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | कुनै छैन |
| भाषाहरूबीच migration | असंगत | ठीक | एउटा [साझा wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [कार्डहरू](../../../03-GettingStarted/20-migrate-legacy-peer/cards) प्रति भाषा; [क्षमता म्याट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) सहित [मिति भएका Learn captures](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) र अपेक्षित रूपमा असमर्थित आधुनिक probe | Go र Ruby केवल सन्दर्भ टिप्पणी हुन्; Foundry hosted revisions अझै अप्रमाणित छन् |
| योगदानकर्ताका लागि मार्गदर्शन र प्रमाणको ताजापन | पुरानो | ठीक | [AGENTS.md](../AGENTS.md) 00–12, C# 2.4.1 पङ्क्ति र स्पष्ट supersession नियम प्रयोग गर्छ | कुनै छैन |

## मानक जाँचसूचीको समेटाइ

| जाँचसूचीको बुँदा | पाठ | परीक्षण | नतिजा |
| --- | --- | --- | --- |
| M1 कुनै sessions छैनन्; handles प्रमाणीकरण होइनन् | [3.17](../03-GettingStarted/17-stateless-core/README.md), [सुरक्षा](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B लाई caller A को handle प्रयोग गर्न दिइएन); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | परीक्षण गरिएको |
| M2 कुनै initialize छैन; प्रति-अनुरोध `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [पहिलो server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | परीक्षण गरिएको |
| M3 `server/discover`; stdio probe नियमहरू | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) र ports | परीक्षण गरिएको |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | परीक्षण गरिएको (Python) |
| M5 छैन `ping`/`logging/setLevel`; प्रति-अनुरोध `logLevel` | [2026-07-28 को मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | परीक्षण गरिएको |
| M6 Tasks वैकल्पिक; प्राप्त गर्नुहोस्/अपडेट/रद्द | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | परीक्षण गरिएको |
| M7 MRTR `input_required`, नयाँ ID, अस्पष्ट bound state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | परीक्षण गरिएको |
| M8 `resultType`; अज्ञात अस्वीकार; अनुपस्थित केवल पुराना peers का लागि | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | परीक्षण गरिएको |
| M9 SSE पुनःसुरु छैन; नयाँ ID; app-स्तरको replay सुरक्षा | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | परीक्षण गरिएको |
| m1 Extension वार्ता | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md), [Beta वैकल्पिक अभ्यास](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | परीक्षण गरिएको |
| m2 मा W3C trace keys `_meta` | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md), [दुई replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | परीक्षण गरिएको |
| m3 नियतात्मक `tools/list` क्रम | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | परीक्षण गरिएको |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; प्रमाणपत्र होइन | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | परीक्षण गरिएको |
| m5 `ttlMs`/`cacheScope`; निजी caches; TTL polling होइन | [Caching प्रयोगशाला](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | परीक्षण गरिएको |
| m6 स्रोत छुटेको `-32602`; पुरानो स्वीकार गर्नुहोस् `-32002` | [2026-07-28 को मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` परीक्षण गरिएको; स्वीकार गर्ने `-32002` सिकाइन्छ (पुरानो resource server fixture छैन) |
| m7 RFC 9207 `iss` | [सुरक्षा](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise परीक्षणहरू | परीक्षण गरिएको |
| m8 DCR `application_type` | [सुरक्षा](../02-Security/README.md), [enterprise transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR परीक्षण; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षण गरिएको |
| m9 issuer का आधारमा कुञ्जीबद्ध Credentials | [सुरक्षा](../02-Security/README.md) | `flow.test.ts`; enterprise का Python र TypeScript परीक्षणहरू | परीक्षण गरिएको |
| m10 JSON Schema 2020-12; कुनै पनि JSON मान; नेटवर्क छैन `$ref`; सीमित संयोजन | [उपकरण डिजाइन](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 आउटपुट-स्किमा परीक्षणहरू | परीक्षण गरिएको |
| m11 छैन `elicitation/complete`; संवेदनशील इनपुटका लागि URL मोड | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | परीक्षण गरिएको |
| m12 त्रुटि विनियोजन | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` गेटवे, `-32021` Tasks, `-32022` 3.17 | परीक्षण गरिएको; "कहिल्यै उत्सर्जन नगर्नुहोस् `-32002` वा `-32042`" सिकाइन्छ |
| D1 Roots, Sampling, प्रोटोकल लगिङ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | प्रतिस्थापन परीक्षण गरियो: स्पष्ट ह्यान्डल अस्वीकार `test_advanced.py`मा; प्रत्येक अनुरोधको `logLevel` मा [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | प्रतिस्थापनहरू परीक्षण गरिए; 2027-07-28 को योग्यताको मिति सिकाइन्छ, हटाउने वाचा होइन |
| D2 पुरानो HTTP+SSE | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | पुरानो bare `404` मा `05-AdvancedTopics/tests/conftest.py` | परीक्षण गरिएको |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | केही छैन | सिकाइन्छ: हालको कुनै नमुनाले Sampling पठाउँदैन |
| D4 DCR अनुकूलता-मात्र | [सुरक्षा](../02-Security/README.md) | DCR fallback परीक्षण कायम राखियो | परीक्षण गरिएको |
| PR 2710 संख्यात्मक सीमाहरू | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | केही छैन | सिकाइन्छ: रनटाइममा कुनै प्रभाव नपार्ने स्किमा जनरेटरको सुधार |
| SEP-2596 जीवनचक्र, SEP-1850 प्रक्रिया | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | केही छैन | RPC का रूपमा होइन, प्रक्रियाका रूपमा सिकाइन्छ |
| SEP-2207 रिफ्रेस टोकनहरू | [इन्टरप्राइज वैकल्पिक पाठ्यक्रम](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | रिफ्रेस टोकन परीक्षण अस्वीकार गरियो | परीक्षण गरिएको |
| SEP-2350 स्कोप सञ्चय | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md) | स्तर-वृद्धि परीक्षणहरू | परीक्षण गरिएको |
| SEP-2351 AS मेटाडेटा क्रम | [इन्टरप्राइज वैकल्पिक पाठ्यक्रम](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | पाथसहितको issuer परीक्षण | परीक्षण गरिएको |
| PR 2463 सूची = अधिकृत सेट, खाली हुन सक्छ | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md), [क्यासिङ प्रयोगशाला](../04-PracticalImplementation/caching/README.md) | मा कलर परिवर्तन `test_caching.py` | सिकाइन्छ; प्रति-कलर सूचीहरू अभ्यास गरिन्छ, खाली अधिकृत सूची भने गरिँदैन |
| पृष्ठाङ्कन: खाली कर्सर, एउटा स्कोप, जिटर/ब्याकअफ | [पृष्ठाङ्कन](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | परीक्षण गरिएको |
| रद्दीकरण र HTTP फ्रेमिङ | [प्रोटोकल सुविधाहरू](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` खाली) | परीक्षण गरिएको |
| SSE keep-alive, `X-Accel-Buffering: no` | [प्रोटोकल सुविधाहरू](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | परीक्षण गरिएको |
| stdio जीवनचक्र, बन्द गर्ने प्रक्रिया, अनुरोध-ID को विशिष्टता | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [रियलटाइम](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin बन्द परीक्षणहरू; अनुरोध-ID परीक्षण [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | परीक्षण गरिएको |
| फर्ममा गोप्य जानकारी छैन; Roots ले लागू गर्दैनन्; completions 100 मा सीमित | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | फ्रेमभित्र गोप्य जानकारीका परीक्षणहरू `test_url_mode.py` | फर्महरू परीक्षण गरिए; 100 को सीमा सिकाइन्छ (कुनै पाठ्यक्रम नमुनाले completion कार्यान्वयन गर्दैन) |
| SEP-2484 एउटा SEP गेट हो | [अनुरूपता README](../.github/conformance/README.md) | केही छैन | सिकाइन्छ |
| विस्तार: Apps (स्थिर) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | मौजुदा Apps होस्ट परियोजना | UI नभएको होस्टसँग तुलना गरेर सिकाइन्छ |
| विस्तार: EMA, Client Credentials (स्थिर) | [इन्टरप्राइज वैकल्पिक पाठ्यक्रम](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षण गरिएको (स्थानीय issuers) |
| विस्तार: Tasks (बीटा) | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` कार्यको ID हो; रद्द गर्नु completion होइन | परीक्षण गरिएको |
| विस्तार: Skills, Server Cards, Events (बीटा) | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | परीक्षण गरिएको (वैकल्पिक पाठ्यक्रम) |
| विस्तार: Experimental | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | केही छैन | सिकाइन्छ: संशोधनहरू pin गर्नुहोस्, वैकल्पिक पाठ्यक्रम मात्र |

## परिवर्तनहरूको सारांश

| संक्षिप्त खण्ड | विषय | के परिवर्तन भयो | फाइलहरू | परीक्षणहरू | नतिजा |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | अन्तर 1: निजी क्यासिङ | दुई-प्रिन्सिपल क्यास क्लाइन्ट; एउटा `listChanged` अमान्यकरण; MRTR कहिल्यै क्यास गरिँदैन | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | सफल |
| §1, §6.2 | अन्तर 2: सुन्ने र पुनःप्राप्त गर्ने | दुईवटा क्याप्चर गरिएका स्ट्रिम, पुनः सुन्ने र अपरेसन कुञ्जीसहितको पाठ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | सफल |
| §1, §6.3 | अन्तर 3: टिकाउ Tasks | Python र C मा Tasks प्रयोगशाला# (2.4.1 Tasks प्याकेज) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | सफल |
| §1, §6.5 | अन्तर 4: गेटवे | `x-mcp-header` मिररिङ, प्रमाणित नीति, स्तर-वृद्धि र W3C ट्रेस | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | सफल |
| §1, §6.7 | अन्तर 5: माइग्रेसन गेट | पाँच भाषाका स्थिर peers सहितको पाठ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | सफल |
| §2 | SDK माइग्रेसन कार्डहरू | TypeScript, Python, C#, Rust र Java कार्डहरू; Go/Ruby सन्दर्भ टिप्पणी; तह र टुलिङसम्बन्धी टिप्पणीहरू | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | पाठ 3.20 सुइटहरू | सफल |
| §2, §4 | C# 2.4.1 | रिग्रेसन रनपछि pin हरू 2.4.0 बाट सारिए; Tasks प्याकेज थपियो | `.csproj` मोड्युल 03–05 अन्तर्गतका फाइलहरू | NuGet सुइटहरू | सफल |
| §3 | अन्तर म्याट्रिक्सका पङ्क्तिहरू | बाँकी टिप्पणीहरूसहित सबै 36 पङ्क्ति अहिले OK छन् | हेर्नुहोस् [अन्तर म्याट्रिक्स](#updated-gap-matrix) | सूचीअनुसार | सफल |
| §4 | 3.18 तयारी जाँच | जाँचले वास्तविक प्रतिक्रियाको प्रतीक्षा गर्छ; कुनै assertion कमजोर पारिएको छैन | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 रन | सफल |
| §4 | Java र Rust समकक्षता | केवल Core भएको Java 3.17/3.18 fixtures र Java 3.20 को पुरानो-peer पोर्ट; Discover चयनसहित Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven र Cargo सुइटहरू | सफल |
| §4 | होस्ट गरिएका सेवासम्बन्धी सावधानीहरू | Foundry पृष्ठहरूले होस्ट गरिएको endpoint को संशोधन प्रमाणित नभएको उल्लेख गर्छन् | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | केही छैन (गद्य) | सम्पन्न |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | पुराना नेभिगेसन लेबल हटाइए, URL कायम राखिए; जीवनचक्रसम्बन्धी वाक्यहरू पुनर्लेखन गरिए | पाठका README हरू | केही छैन (गद्य) | सम्पन्न |
| §5 | रियलटाइम र sidecars | "पछि फेरि सोध्नुहोस्", "परिवर्तन हुँदा मलाई भन्नुहोस्", "प्रगति कस्तो छ भन्नुहोस्" सँगसँगै, प्रत्येकका लागि एउटा विफलता ट्रेस | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | सफल |
| §6.4 | URL-मोड सहमति | फर्म बनाम URL मोड, ठ्याक्कै गन्तव्य, सहमति, पूर्व-प्राप्ति नगर्ने, नतिजाका लागि पुनःप्रयास | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | सफल |
| §6.6 | Discover भनेको विश्वास होइन | Registry, Server Cards, `server/discover` र `tools/list` तुलना गरिए; स्थानीय `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | सफल |
| §6.8 | इन्टरप्राइज वैकल्पिक पाठ्यक्रम | प्रयोगकर्ता प्रत्यायोजन, M2M, EMA ID-JAG, तीन दर्शकवर्ग, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | सफल |
| §6.9 | दुई replicas | छुट्टाछुट्टै प्रक्रियाहरू, साझा भण्डार, पुनःप्रयोग गरिएको replica, latency र traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | सफल; ACA अप्रमाणित |
| §3 | उपकरण डिजाइन | संरचित नतिजा र स्किमा सुरक्षा | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | सफल |
| §3 | बीटा विस्तारहरू | चरण-लेबलसहितको तुलना र एउटा Events वैकल्पिक पाठ्यक्रम | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | सफल |
| §3, §7 | अनुरूपता गेट | पिन गरिएका क्लाइन्ट र सर्भर सुइटहरू; नकारात्मक नियन्त्रणहरू; स्ट्रिमिङ/पहिचान/क्यानोनिकल सर्भरमा origin मर्मत | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [गेटवे](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 क्लाइन्ट परिदृश्य, 37 fixture-server परिदृश्य, दुवै नकारात्मक नियन्त्रण र गेटवे रिग्रेसन परीक्षणहरू | Fixture सफलतापूर्वक पास हुन्छ; पाठको नमुनामा स्पष्ट रूपमा निर्दिष्ट गरिएका 29 आधारभूत जाँचहरू कायम छन् |
| §7 पछि | मिति दिइएका टाढाका अवलोकनहरू | जुलाईको अस्वीकृत discovery जाँच र स्वतन्त्र रूपमा छानिएको पुरानो जडानले 2025-06-18 मा वार्ता गरेको कुरा क्याप्चर गरियो; कुनै credentials वा tool calls छैनन् | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | पाँच `RemoteObservationTests` 25-परीक्षणको माइग्रेसन सुइटमा; स्थानीय peers र कायम राखिएका frames मात्र | सफल; जुलाईमा टाढाको समर्थन छ भन्ने दाबी छैन |
| §8 | कभरेज | प्रत्येक चेकलिस्ट वस्तुको म्यापिङ गरिएको | हेर्नुहोस् [कभरेज](#coverage-of-the-normative-checklist) | सूचीअनुसार | सम्पन्न |
| §0.7 | योगदानकर्ताका लागि मार्गदर्शन | 00–12 दायरा, मिति दिइएको SDK तालिका, प्रतिस्थापन नियम | [AGENTS.md](../AGENTS.md), [परिवर्तन-सूची](../changelog.md) | केही छैन (गद्य) | सम्पन्न |
| §10 | सङ्कलन सुधार | Bare `pytest` मोड्युल 05 मा हुँदा मोड्युलको सुइट मात्र चलाउँछ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 सफल | सफल |

## रोडम्यापका सम्पन्नताको परिभाषाहरू

| चरण | सम्पन्नताको परिभाषा | स्थिति |
| --- | --- | --- |
| अहिले | सिकारुको मार्गमा सार्वभौमिक ह्यान्डशेक वा पहिलो-कलसम्बन्धी दाबी छैन | पूरा भयो: Inspector र क्लाइन्टका पाठहरू पुनर्लेखन गरिए; साझा ट्रान्सक्रिप्टले पठाउँछ `tools/list` पहिलो |
| अहिले | कुञ्जीहरू प्रिन्सिपलहरूबीच मिसिएमा क्यास परीक्षण असफल हुन्छ | पूरा भयो: `test_caching.py` विभाजन र कलर-परिवर्तन परीक्षणहरू |
| अहिले | CI ले ठ्याक्कै upstream संस्करण, संशोधन र परिदृश्यको नाम दिन्छ; नकारात्मक fixture ले job असफल गराउँछ | पूरा भयो: `conformance.yml` संस्करण, संशोधन र आवश्यकताहरूको सेट pin गर्छ; `broken_server.py` असफल हुन्छ `sep-2575`. [GitHub Actions प्रमाण](#observed-github-actions) उल्लेख गरिएको संशोधनमा |
| अहिले | .NET प्याचको मूल्याङ्कन गरियो | पूरा: 2.4.1 समीक्षा गरियो र पिनहरू अद्यावधिक गरिए |
| अर्को | दुई अलग-अलग प्रवाहहरू समेटिए | पूरा: 3.19 वायर रेकर्डर |
| अर्को | क्लाइन्ट पुनः सुरु भएपछि पनि एउटा कार्य कायम रहन्छ; स्पष्ट रूपमा opt-in नगरेसम्म Tasks प्रयोग हुँदैनन् | पूरा: `test_tasks.py` |
| अर्को | हेडर/बडीको एकरूपता र पहिचान प्रमाणित गरियो | पूरा: गेटवे परीक्षणहरू |
| अर्को | कुनै परीक्षणलाई उत्पादन क्रेडेन्सियल चाहिँदैन | पूरा: स्थानीय issuer, loopback peer र स्थिर डेटा मात्र |
| पछि | प्रत्येक कोषका लागि प्रमाण वा UNVERIFIED कारणसहितको क्षमता म्याट्रिक्स | पूरा: [क्षमता म्याट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| पछि | मिति उल्लेख गरिएका रिमोट अवलोकनहरू | सार्वजनिक Learn endpoint का लागि पूरा: [UTC मिति भएका फ्रेमहरू र पुनरुत्पादन](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) अपेक्षित रूपमा असमर्थित जुलाई प्रोबलाई 2025-06-18 को क्याटलगबाट अलग राख्नुहोस्। Foundry र अन्तरक्रियात्मक होस्टहरू अझै UNVERIFIED छन् |
| पछि | प्रकाशनपछि Beta एक्सटेन्सन र मार्च २०२७ को लक्ष्य पुनः जाँच्नुहोस् | ब्रीफको आवश्यकताअनुसार ट्याग गरिएको स्थिर संशोधन उपलब्ध नहुँदासम्म स्थगित |

### कार्यान्वयन स्वीकृतिको मेलमिलाप

Now चरणको सर्भर स्मोक गेट §3 को सिफारिसको सम्पूर्णता थिएन।
अनुगमनमा परिदृश्यअनुसार काम गर्ने SDK क्लाइन्ट, आवश्यक सबै ३२ क्लाइन्ट
परिदृश्यहरू, छुट्टै क्लाइन्ट CI काम र सुरक्षित राखिएका नतिजाहरू समावेश छन्।
[अनुरूपता सीमाहरू](../.github/conformance/README.md#read-the-results-with-care)
अझै पनि पूर्ण fixture कभरेजलाई आधिकारिक बास्केट सर्भरबाट अलग राख्छन्, र
असमर्थित जानकारीमूलक परिदृश्यहरूलाई आवश्यक विफलताहरूबाट अलग राख्छन्।

पहिले खुला रहेका कार्यान्वयनका प्रविष्टिहरूलाई तिनका कमिटहरू
र कार्यान्वयन प्रमाणसँग मिलाएर जाँचियो। प्रयोगकर्ताको अनुरोधअनुसार
अनुवादहरू स्वचालित रूपमा तयार हुने भएकाले अनुवाद ट्र्याकिङ समावेश गरिएको छैन।

## खुला निर्णयहरू र पूर्वनिर्धारित विकल्पहरू

मर्मतकर्ताहरूले यी पूर्वनिर्धारित विकल्पहरू पुष्टि गर्नुपर्छ।

1. **आवश्यक अन्तरसञ्चालन गेट:** Python र TypeScript। आधिकारिक
   अनुरूपता लक्ष्य lesson 3.17 को Python सर्भर हो।
2. **ग्यारेन्टी गरिएका एक्सटेन्सनहरू:** Apps (स्थिर) र Tasks (Beta)। बाँकी सबै
   ऐच्छिक हुन्।
3. **सशुल्क क्लाउड परिनियोजन:** ऐच्छिक विकल्प हो, मूल्याङ्कन गरिने नतिजा होइन।
4. **हरेक कोषको कुनै प्रत्याभूति छैन:** Java का एक्सटेन्सन सीमाहरू, होस्ट गरिएका दुई
   चेतावनीहरू र हराइरहेको Go मोड्युल क्षमता म्याट्रिक्समा उल्लेख छन्।
5. **अनुरूपता पिन:** ब्रीफमा v0.1.16 उल्लेख थियो, जुन जुलाईको
   आवश्यकतासमूहभन्दा अघिको हो। गेटले पिन गर्छ `0.2.0-alpha.12` मा `c37eec8` सहित
   `--requirements 2026-07-28`। त्यसलाई जुलाईको आवश्यकतासमूह
   समेट्ने पहिलो स्थिर रिलीजले प्रतिस्थापन गर्नुहोस्।

### मर्मतकर्ताका टिप्पणीहरू

- TypeScript, C# र Rust `Auto` मा फर्कन्छन् `initialize` stdio पछि
  `-32010`। ल्याबहरूले यस्तो डाउनग्रेड हुन नदिन सुरक्षा गर्छन्; यो सुरक्षा अभ्यास हो,
  स्पेसिफिकेसनको नियम होइन। अहिलेसम्म कुनै अपस्ट्रिम issue दर्ता गरिएको छैन।
- केही lockfile का URL मा आन्तरिक npm proxy `resolved` देखिन्छ।
- Aspire र Foundry का नमुनाहरूले अझै पनि निर्भरता ट्रान्जिटिभ रूपमा पुराना MCP प्याकेजहरू तान्छन्।
- `openai==3.61.0` (अपस्ट्रिम Dependabot पिन) बिल्ड मेसिनको
  मिररमा थिएन; मोड्युल 05 को CI इन्स्टललाई स्थानीय रूपमा पुनरुत्पादन गर्न सकिएन।
- markdownlint (का पूर्वनिर्धारित नियमहरूले) आधार
  कमिटको तुलनामा कुनै नयाँ नियम उल्लङ्घन देखाउँदैनन्, लाइन लम्बाइ (MD013, जुन विद्यमान आधाररेखा हो,) र
  `08-BestPractices/tool-design/README.md`मा एउटा MD034 बाहेक। त्यो एक्लो इमेल ठेगाना जानाजानी राखिएको हो:
  `test_lesson_readme_lists_every_fixture_request` README ले
  प्रत्येक fixture अनुरोध जस्ताको तस्तै समावेश गरेको छ कि छैन भनेर जाँच गर्छ।

## UNVERIFIED वस्तुहरू

| वस्तु | कारण |
| --- | --- |
| Python 3.13.17 मा स्थानीय Windows रनहरू | स्थानीय रूपमा 3.13.14 मात्र उपलब्ध थियो; देखिएको Linux workflow 3.13.17 का लागि कन्फिगर गरिएको छ |
| सार्वजनिक npm र PyPI पुनःप्राप्ति | पुनःप्राप्तिहरूमा आन्तरिक मिरर प्रयोग गरियो |
| क्लाइन्ट गेटका जानकारीमूलक परिदृश्यहरू | कार्यान्वयन नगरिएका सातवटा एक्सटेन्सन/रिलीजपछिका केसहरूलाई जुलाईका लागि असमर्थितका रूपमा राखिएको छ, स्कोर गरिँदैन। आवश्यक परिदृश्यहरू परीक्षण गरिन्छन् |
| Inspector 2.17.0 | अन्तरक्रियात्मक ब्राउजर सत्र आवश्यक पर्छ |
| APIM नीति | लागू गरिएको छैन; सशुल्क गेटवे चाहिन्छ |
| ACA दुई-प्रतिकृति परिनियोजन | ऐच्छिक सशुल्क विकल्प |
| वास्तविक Entra वा Okta, SAML, PKCE ब्राउजर प्रवाह | डिजाइनअनुसार स्थानीय issuer मात्र |
| C कम्पाइलर चाहिने स्थानीय Windows Rust नमुनाहरू | स्थानीय मेसिनमा कम्पाइलर छैन; तिनका नमुना CI कामहरू उल्लेखित संशोधनमा Linux मा सफल भए |
| मोड्युल 10 को AI Toolkit होस्ट एकीकरण | यसको अफलाइन नमुना CI काम सफल भयो; तर यसले वास्तविक AI Toolkit होस्ट परीक्षण गर्दैन |
| Foundry का होस्ट गरिएका संशोधनहरू र अन्तरक्रियात्मक-होस्ट अन्तरसञ्चालन | मिति उल्लेख गरिएको रिमोट अवलोकनले सार्वजनिक Learn endpoint र Python SDK क्लाइन्टलाई मात्र समेट्छ; कुनै tenant endpoint, वास्तविक क्रेडेन्सियल, Inspector वा VS Code प्रयोग गरिएको थिएन |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` वास्तविक peer बाट | सुइटले SDK सीधै प्रयोग गर्छ; ती त्रुटिहरू पठाउने कुनै स्थिर peer छैन, त्यसैले तिनलाई समेट्न stub transport प्रयोग गरिन्छ |
| यसपछिको Tasks स्पेसिफिकेसन `ext-tasks@cc9aaac` | Beta एक्सटेन्सन परिवर्तन हुन सक्छ |
| TypeScript वा Rust Tasks; Rust 3.18; Python बाहेकका सदस्यताहरू | ब्रीफमा आवश्यक भनिएका भाषाहरूभन्दा बाहिर |

## अनुवाद अनुगमन

प्रयोगकर्ताको अनुरोधअनुसार समावेश गरिएको छैन: अनुवादहरू स्वचालित रूपमा तयार हुन्छन्।
अनुवाद गरिएका कुनै फाइल वा अनुवाद कन्फिगरेसन परिवर्तन गरिएका छैनन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->