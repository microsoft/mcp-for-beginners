# प्रोडक्शन-अंतराल संक्षिप्त विवरण: कार्यान्वयन रिपोर्ट

यह पाठ्यक्रम लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**रिपोर्ट की तारीख:** 2026-12-05.
**संक्षिप्त विवरण:** “MCP for Beginners: where the current course stops short of production”,
जिसका ऑडिट किया गया `063e064` स्थिर संशोधन 2026-07-28 के विरुद्ध।
**शाखा का आधार:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**दायरा:** मॉड्यूल 00–12, रूट दस्तावेज़ों और CI में अंग्रेज़ी स्रोत। इनमें कोई फ़ाइल
`translations/` या `translated_images/` संपादित नहीं की गई।

> [!NOTE]
> यह रिपोर्ट उन खुले-अंतराल संबंधी कथनों का स्थान लेती है जो
> [2026-07-28 माइग्रेशन इन्वेंटरी](mcp-2026-07-28-migration.md) में मौजूद हैं, जहाँ दोनों
> में असहमति है। उस इन्वेंटरी को दिनांकित ऑडिट इतिहास के रूप में अपरिवर्तित रखा गया है।

## परिणामों को कैसे पढ़ें

**छूटा हुआ क्लाइंट/सर्वर गेट अब लागू किया गया है.** योजना का मिलान
5 दिसंबर को करने पर पता चला कि मूल गेट केवल सर्वरों का परीक्षण करता था। अनुवर्ती बदलाव
में सभी 32 आवश्यक अपस्ट्रीम क्लाइंट परिदृश्य और एक नकारात्मक क्लाइंट जोड़ा गया है, जबकि
साक्ष्य बरकरार रखा गया है। शिक्षण/फ़िक्स्चर
मानदंडों के अनुसार मैट्रिक्स की 36 पंक्तियाँ OK हैं; यह उत्पादन-तत्परता का प्रमाणपत्र नहीं है। पाँच मानक
सर्वर विफलताएँ ठीक की गईं; **29 को स्पष्ट रूप से इस रूप में आधाररेखा में रखा गया है कि वे
पाठ्यक्रम के दायरे में लागू नहीं हैं**.

- **परीक्षित** का अर्थ है कि चेक-इन किया गया परीक्षण इस व्यवहार को परखता है और नीचे दिए गए
  परिवेश में सफल हुआ।
- **पढ़ाया गया** का अर्थ है कि पाठ में नियम समझाया गया है, लेकिन पाठ्यक्रम के नमूने में उसके लिए कोई
  निष्पादन योग्य सतह नहीं है। कारण बताया गया है।
- **असत्यापित** का अर्थ है कि जाँच नहीं चलाई गई और उसका कारण बताया गया है।
- अंतराल मैट्रिक्स में OK स्थिति का अर्थ है कि संक्षिप्त विवरण में सुझाई गई कार्रवाई
  की गई और उसका फ़िक्स्चर या परीक्षण सफल हुआ। यह पाठ्यक्रम के हर
  कार्यान्वयन को प्रमाणित नहीं करता।

## परिवेश

| टूल | इस्तेमाल किया गया संस्करण | रिपॉज़िटरी का लक्ष्य |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (बिल्ड मशीन पर उपलब्ध नहीं; सटीक पैच पर असत्यापित) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| अपस्ट्रीम अनुरूपता | `@modelcontextprotocol/conformance@0.2.0-alpha.12` यहाँ `c37eec8` | देखें [अनुरूपता पिन](#open-decisions-and-defaults) |

सभी स्थानीय रन Windows 11 पर किए गए। पैकेज रीस्टोर के लिए आंतरिक मिरर का इस्तेमाल हुआ, इसलिए
सार्वजनिक npm या PyPI रीस्टोर असत्यापित है।

ऊपर का स्थानीय परिवेश इससे अलग है
[देखे गए GitHub Actions रन से](#observed-github-actions)।
[दिनांकित दूरस्थ अवलोकनों](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
में वही Python क्लाइंट इस्तेमाल हुआ, बिना क्रेडेंशियल या टूल कॉल के।

## अनुभाग 10 का पुनरुत्पादन

| कमांड | परिणाम |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 परीक्षण सफल, जिनमें localhost/127.0.0.1 Origin की स्वीकृति और बाहरी Origin की अस्वीकृति शामिल हैं |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 परीक्षण सफल |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 सफल |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 सफल |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 सफल |

पाँचों कमांड 5 दिसंबर को दूरस्थ-अवलोकन बदलावों के बाद फिर चलाए गए।
लूपबैक-Origin बदलाव के बाद, 3.17 प्रोटोकॉल परीक्षण और दोनों अपस्ट्रीम
सर्वर रन फिर चलाए गए: पाठ का सर्वर 29 ज्ञात, 0 अप्रत्याशित और 0 पुराने
आधाररेखा चेक दिखाता है, और संदर्भ फ़िक्स्चर बिना आधाररेखा के सभी 37 आवश्यक परिदृश्यों में सफल होता है।
विस्तारित माइग्रेशन सूट भी अलग से सफल हुआ: **25 परीक्षण,
21 सबटेस्ट**; इसके पाँच अवलोकन परीक्षण केवल लूपबैक या स्थिर फ़्रेम इस्तेमाल करते हैं।

3.18 HTTP तत्परता जाँच अब पहली बार ठंडे रन पर टाइम आउट नहीं होती। यह सुधार
यहाँ है [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
कोई अभिकथन कमजोर नहीं किया गया।

### नमूना CI और भाषा सूट

नमूना रनर है [`samples_ci.py`](../../../.github/scripts/samples_ci.py), जिसे संचालित किया जाता है
द्वारा [`samples.json`](../../../.github/samples.json)। इसके अपने यूनिट परीक्षण सफल होते हैं (55 OK,
जिसमें दूरस्थ कैप्चर बदलने पर ऑफ़लाइन माइग्रेशन सूट का चयन शामिल है).
ये प्रति-सूट परिणाम हैं, पूरे पाठ्यक्रम की सफलता दर नहीं।

| इकोसिस्टम | परिणाम | नहीं चलाया गया, और कारण |
| --- | --- | --- |
| npm (TypeScript) | सफल | कोई नहीं |
| pip (Python) | सफल | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` असत्यापित (इसके लिए AI Toolkit होस्ट चाहिए)। मॉड्यूल 05 का सूट कमांड सफल होता है (33 सफल), लेकिन इसका CI इंस्टॉल असत्यापित है क्योंकि मिरर में अद्यतन नहीं है `openai==3.61.0`, यह अपस्ट्रीम Dependabot पिन है |
| NuGet (.NET) | सफल | कोई नहीं |
| Maven (Java) | सफल | कोई नहीं |
| Cargo (Rust) | सफल | `03-llm-client` और `06-http-streaming` HTTP सर्वर को C कंपाइलर चाहिए `ring`/`aws-lc-sys`; इस मशीन पर असत्यापित |
| अपस्ट्रीम अनुरूपता | अनुवर्ती स्थानीय रन: 32 आवश्यक क्लाइंट परिदृश्य सफल (402 चेक); 37 आवश्यक फ़िक्स्चर-सर्वर परिदृश्य सफल; दोनों नकारात्मक नियंत्रण ठीक अपेक्षानुसार विफल; मानक सर्वर में 29 ज्ञात, 0 अप्रत्याशित, 0 पुरानी विफलताएँ | पहले के GitHub Actions रन `def2bac38` में केवल सर्वरों को शामिल किया गया था और 34 मानक विफलताएँ थीं; यह अनुवर्ती बदलाव को प्रमाणित नहीं करता |

सादा `pytest` में `05-AdvancedTopics` लैब फ़ोल्डर इकट्ठा करने के लिए
रिकर्सिव तरीके से इस्तेमाल होता था, जहाँ `client.py` और `server.py` नाम आपस में टकराते हैं।
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) अब यह केवल मॉड्यूल सूट तक सीमित रखता है
जो CI कमांड से मेल खाता है। लैब के अपने
`unittest` कमांड हैं।

### देखे गए GitHub Actions रन

यह [अनुरूपता रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
इस तारीख को सफलतापूर्वक पूरा हुआ **2026-12-05 को 01:58:02 UTC** के लिए
`def2bac38bfe60a1c4e59e6d28f708eaef134846`। इसके लॉग में दिखता है:

- मानक सर्वर: आधाररेखा में 34 ज्ञात विफलताएँ, 0 अप्रत्याशित, 0 पुरानी।
- फ़िक्स्चर सर्वर: कोई आवश्यक जाँच विफल नहीं हुई।
- नकारात्मक फ़िक्स्चर: ठीक तीन अपेक्षित संस्करण जाँचों पर एग्ज़िट 1।

यह [नमूना CI रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
उसी संशोधन के लिए सफलतापूर्वक पूरा हुआ **2026-12-05 को 02:08:12 UTC**:
सभी **58 जॉब** सफल हुए (चयन सहित 57 नमूना जॉब)। इसमें शामिल हैं
TypeScript प्रमाणीकरण परीक्षण, वायर ड्राइवर, Python/.NET कॉन्ट्रैक्ट और Java/Rust सूट।
वर्कफ़्लो इस पर चला `ubuntu-24.04`; पाठ 3.20 की पाँच भाषा जॉब, जिनमें
नए ऑफ़लाइन दूरस्थ-अवलोकन परीक्षण शामिल हैं, सफल हुए। ये वर्कफ़्लो-जॉब
परिणाम हैं, पूरे पाठ्यक्रम के परीक्षण-केस की सफलता दर नहीं।

ये रन यहाँ दिए गए पहले के साक्ष्यों का स्थान लेते हैं `da9ffd081`, जिसमें रिपोर्ट की
पहले की लंबित-Linux-सत्यापन संबंधी चेतावनी भी शामिल है। वे केवल बताए गए संशोधन को प्रमाणित करते हैं;
न कतार में लगी जॉब, न किसी पुराने संशोधन की सफलता नए कमिट को प्रमाणित करती है।

### अनुरूपता अनुवर्ती जाँच, 5 दिसंबर

नया [क्लाइंट गेट](../.github/conformance/README.md#sdk-client-and-negative-client)
की कोई विफलता-आधाररेखा नहीं है। सभी 32 आवश्यक परिदृश्य सफल होते हैं, जिनमें
इश्यूअर-नकारात्मक मामले, स्कोप स्टेप-अप, मेटाडेटा, हेडर मिररिंग और MRTR शामिल हैं।
सात अतिरिक्त सूचनात्मक परिदृश्य इस ड्राइवर द्वारा असमर्थित के रूप में स्पष्ट रूप से चिह्नित हैं;
उनकी अपस्ट्रीम विफलताएँ अलग से सुरक्षित रखी गई हैं।

गायब-मेटाडेटा वाला क्लाइंट केवल
`request-metadata:sep-2575-client-populates-meta`में विफल होता है। रनर के सात परीक्षण गायब नतीजों, अप्रत्याशित सफलताओं और गलत विफलताओं को कवर करते हैं।
दो वास्तविक-गेटवे परीक्षण सुधारी गई सदस्यता स्ट्रीम और पहचान मेटाडेटा को कवर करते हैं। सभी पाँच §10
कमांड बदलावों के बाद भी अपने दर्ज सफलता-गणना को बरकरार रखते हैं।
सभी पाँच §10 कमांड बदलावों के बाद भी अपने दर्ज सफलता-गणना को बरकरार रखते हैं।

बफ़र किए गए listen
जवाबों को ठीक करने, प्रतिकृति संस्करण मेटाडेटा जोड़ने और 3.17 HTTP भाषा पोर्ट में केवल लूपबैक Origins की
अनुमति देने के बाद मानक आधाररेखा 34 से घटकर 29 रह गई।
हर बची हुई प्रविष्टि को इस रूप में चिह्नित किया गया है `not implemented in lesson scope`;
दो-टूल बास्केट नमूना उन अपस्ट्रीम फ़िक्स्चर क्षमताओं को उजागर नहीं करता।
अलग से, पूरा संदर्भ फ़िक्स्चर बिना आधाररेखा के सभी 37 आवश्यक सर्वर परिदृश्यों में सफल होता है।
फ़िक्स्चर का यह परिणाम पाठ्यक्रम के नमूने को प्रमाणित नहीं करता।

पिन किया गया `json-schema-ref-no-deref` क्लाइंट मॉक के लिए स्पष्ट रूप से
चयनित पुराने लाइफ़साइकल की आवश्यकता है। इसकी सफलता सुरक्षित `$ref` हैंडलिंग साबित करती है, जुलाई के वायर समर्थन को नहीं।
ड्राइवर इस अपवाद को अपने अन्य वायर साक्ष्यों के साथ दर्ज करता है।

## अद्यतन अंतराल मैट्रिक्स

हर पंक्ति में क्षेत्र के लिए संक्षिप्त विवरण की शब्दावली रखी गई है। संक्षिप्त विवरण में पंक्ति संख्याएँ
ऑडिट किए गए कमिट को संदर्भित करती हैं।

| विशिष्टता का क्षेत्र | पहले | अब | साक्ष्य | शेष या अवरोधक |
| --- | --- | --- | --- | --- |
| आधुनिक अनुरोध एनवेलप और संस्करण त्रुटियाँ | OK | OK | एनोटेट किया गया एनवेलप [पहला सर्वर](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) जाँचों में `-32022` के साथ `supported`/`requested` | कोई नहीं |
| क्या क्लाइंट को पहले खोज करनी चाहिए? | गलत | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) अब कहता है “यह क्लाइंट पहले खोज करता है” और दो मान्य शुरुआती अनुरोध दिखाता है; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) भेजता है `tools/list` पाँच भाषाओं में पहले आधुनिक अनुरोध के रूप में | कोई नहीं |
| पहचान फ़ील्ड बनाम प्रमाणीकरण | असंगत | OK | [Security](../02-Security/README.md) और [Core Concepts](../01-CoreConcepts/README.md) सहमत हैं: पहचान एक SHOULD है और नमूने में एक परंपरा। [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | कोई नहीं |
| Stdio संगतता और फ़ॉलबैक | अधूरा | OK | स्थिर पीयर्स [पाठ 3.20 में](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 परीक्षण, जिनमें दूरस्थ-अवलोकन सुरक्षा उपाय शामिल हैं) साथ ही TypeScript, C#, Rust और Java पोर्ट। अनुमति त्रुटियों को फ़ॉलबैक से अलग रखा गया है | दूरस्थ अवलोकन होस्टेड जुलाई समर्थन को प्रमाणित नहीं करते |
| कोई सत्र नहीं; सर्वर द्वारा जारी हैंडल | OK | OK | में “क्लेम टिकट” शब्दावली [3.17](../03-GettingStarted/17-stateless-core/README.md); कॉलर A का हैंडल कॉलर B को अस्वीकृत [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | कोई नहीं |
| आवश्यक HTTP हेडर और पुराना GET | OK | OK | नकारात्मक हेडर मामले फिर से इस्तेमाल किए गए [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), जिनमें `test_tools_list_without_mcp_name_passes` | कोई नहीं |
| कस्टम पैरामीटर मिररिंग और गेटवे नीति | अधूरा | OK | [गेटवे लैब](../05-AdvancedTopics/mcp-gateway-policy/README.md): एनोटेशन चिह्नित हैं, गोपनीय नहीं `region`, मान्य/अमान्य एनोटेशन, बॉडी बेमेल; Python (44 परीक्षण) और [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | वैकल्पिक APIM नीति किसी लाइव गेटवे पर लागू नहीं की गई है (असत्यापित; कोई सशुल्क संसाधन नहीं) |
| SSE प्रतिक्रिया गिरना, पुनः प्रयास | अधूरा | OK | गेटवे में प्रतिक्रिया गिरने के परीक्षण (नया अनुरोध ID लिखने की क्रिया को दोहराता नहीं); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [रीयलटाइम ट्रेस](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | रीयलटाइम ट्रेस इन-मेमोरी ट्रांसपोर्ट का इस्तेमाल करते हैं |
| सदस्यताएँ बनाम अनुरोध सूचनाएँ | अधूरा | OK | [पाठ 3.19](../03-GettingStarted/19-subscriptions/README.md): पावती, फ़िल्टर, सदस्यता ID, हटाना और फिर से सुनना, `test_graceful_close_then_relisten_and_refetch`; [वायर रिकॉर्डर](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | केवल Python |
| कैश फ़ील्ड और स्थिर टूल क्रम | OK | OK | 3.17 जाँच; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | कोई नहीं |
| निजी कैश, पृष्ठांकन, प्रॉम्प्ट-कैश अर्थशास्त्र | अधूरा | OK | [कैशिंग लैब](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: ठंडे/गर्म/समाप्त गणनाएँ, अलग-अलग कर्सर, कॉलर बदलाव, एक `listChanged` अमान्यकरण, MRTR कभी कैश नहीं होता, प्रॉम्प्ट-प्रीफ़िक्स स्थिरता अलग से मापी गई); [TypeScript पोर्ट](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | प्रॉम्प्ट-प्रीफ़िक्स स्थिरता बाइट्स में मापी जाती है, प्रदाता के कैश हिट में नहीं |
| संसाधन और आरक्षित त्रुटियाँ | ठीक | ठीक | त्रुटियों का त्वरित संदर्भ [2026-07-28 की मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) में शामिल है `-32021`, पुराने सर्वर `-32002` और आरक्षित रेंज | कोई नहीं |
| हटाए गए मेथड और अप्रचलित Logging | ठीक | ठीक | संदर्भ कार्ड पर लॉग-स्तर का नोट; `ping` और `logging/setLevel` वापस आते हैं `404` के साथ `-32601` में [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | कोई नहीं |
| MCP हॉप पर ट्रेस प्रसार | उथला | ठीक | W3C `traceparent`/`tracestate`/`baggage` गेटवे परीक्षणों में अभिकथन; दो प्रक्रियाओं में सहसंबद्ध ट्रेस [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | कोई exporter backend नहीं चलाया जाता |
| MRTR और `resultType` | ठीक | ठीक | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) अज्ञात मान को अस्वीकार करता है और "अनुपस्थित का अर्थ पूर्ण है" को पहले के peers तक सीमित करता है | कोई नहीं |
| URL-मोड elicitation | उथला | ठीक | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): सटीक गंतव्य, सहमति, पहले से प्राप्ति नहीं, फ़्रेम में कोई secret नहीं, परिणाम के लिए पुनः प्रयास, कोई `elicitation/complete`; Java समतुल्यता [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | कोई ब्राउज़र लॉन्च नहीं होता; गंतव्य loopback fixture है |
| रूट्स/सैंपलिंग, संगतता अवधारणाओं के रूप में | ठीक | ठीक | [3.14](../03-GettingStarted/14-sampling/README.md) अपना URL और redirect बनाए रखता है; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) स्पष्ट arguments से शुरू होता है; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) "किसी मॉडल को सीधे कॉल करें" है | कोई नहीं |
| सामान्य एक्सटेंशन नेगोशिएशन | उथला | ठीक | में एक्सटेंशन के साथ और उसके बिना एक ही अनुरोध [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) और [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA का समर्थन न होने पर fallback | कोई नहीं |
| एक्सटेंशन रिलीज़ नीति | पुराना | ठीक | Experimental, Beta और Stable, तथा पैकेज बनाम wire बनाम host समर्थन, इसमें [2026-07-28 की मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | कोई नहीं |
| Async Tasks | उथला | ठीक | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md): वैकल्पिक भागीदारी, तत्काल बनाम task, पुनः आरंभ, jitter के साथ polling, `tasks/update`, अंतिम परिणाम, रद्द करने का इरादा, गलत caller; Python (21 परीक्षण) और C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks विनिर्देश यहाँ पिन किया गया है `ext-tasks@cc9aaac`; TypeScript या Rust Tasks प्रयोगशाला नहीं है |
| MCP Apps | ठीक | ठीक | में बिना UI वाले host की तुलना [3.15](../03-GettingStarted/15-mcp-apps/README.md) | कोई नहीं |
| एंटरप्राइज़ प्रबंधित प्रमाणीकरण और M2M एक्सटेंशन | अनुपलब्ध | ठीक | [एंटरप्राइज़ वैकल्पिक अभ्यास](../05-AdvancedTopics/mcp-enterprise-auth/README.md): सात HTTP ट्रांसक्रिप्ट, Python (33 परीक्षण) और TypeScript (13); तीन अलग-अलग ऑडियंस, गलत ऑडियंस अस्वीकृति और समर्थन न होने पर fallback | केवल स्थानीय issuers: वास्तविक Entra और Okta, SAML अभिकथन और fixture के `server/discover` असत्यापित हैं |
| Skills, Server Cards, Events | अनुपलब्ध | ठीक | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) में चरण और तारीख सहित; एक सीमित वैकल्पिक अभ्यास [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 परीक्षण)में; card और skill जाँचें [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills का परीक्षण केवल host-साइड पर होता है |
| OAuth, resource metadata, CIMD/DCR | ठीक | ठीक | में पंजीकरण क्रम बताया गया है [सुरक्षा](../02-Security/README.md); DCR fallback परीक्षण यथावत रखा गया है | कोई नहीं |
| RFC 9207 मिक्स-अप जाँचें | ठीक | ठीक | पाठ में इसका लिंक दिया गया है `flow.test.ts` मामले का और तीन issuers के नाम बताता है | कोई नहीं |
| Scopes और step-up | उथला | ठीक | scopes का समुच्चय, सीमित पुनः प्रयास, अस्वीकार करने पर मौजूदा पहुँच बनी रहती है: गेटवे step-up परीक्षण | कोई PKCE ब्राउज़र प्रवाह नहीं (असत्यापित) |
| Refresh tokens और पाथ-आधारित issuer खोज | उथला | ठीक | एंटरप्राइज़ परीक्षणों में पाथयुक्त issuer खोज का क्रम और अस्वीकृत refresh token; इनमें से कोई भी पहुँच का दायरा नहीं बढ़ाता | कोई नहीं |
| Token passthrough, deputy, SSRF, handle चोरी | ठीक | ठीक | आधुनिक endpoints के लिए "State-handle hijacking" [सुरक्षा](../02-Security/README.md) | कोई नहीं |
| Tool poisoning, injected tool output, supply chain | उथला | ठीक | में ऑफ़लाइन गेट [खोज बनाम भरोसा](../06-CommunityContributions/discover-vs-trust/README.md): बदले हुए विवरण के लिए नई स्वीकृति आवश्यक है, आउटपुट डेटा ही रहता है; tool-design जाँचें | कोई नहीं |
| रजिस्ट्री/खोज/प्रकाशन | उथला | ठीक | स्थानीय `server.json` को पिन की गई schema के विरुद्ध सत्यापित किया गया; पैकेज पहचान और namespace का मिलान किया गया; कोई सार्वजनिक सबमिशन नहीं | कोई नहीं |
| Inspector, अनुबंध और प्रतिगमन | उथला | ठीक | [`conformance.yml`](../../../.github/workflows/conformance.yml) अब इसमें SDK क्लाइंट के 32 आवश्यक परिदृश्य और fixture-सर्वर के 37 आवश्यक परिदृश्य, सुरक्षित रखे गए wire रिकॉर्ड, और दोनों भूमिकाओं के लिए सटीक-विफलता वाले नकारात्मक नियंत्रण शामिल हैं; [अनुवर्ती परिणाम](#conformance-follow-up-december-5) | मानक सर्वर में 29 जाँचें लेबल सहित बनी रहती हैं `not implemented in lesson scope`; fixture का सफल परिणाम उसे प्रमाणित नहीं करता। एक upstream क्लाइंट mock को स्पष्ट रूप से legacy बताया गया है; इस driver द्वारा सात सूचनात्मक परिदृश्य समर्थित नहीं हैं। Inspector 2.17.0 असत्यापित बना हुआ है |
| स्केल-आउट, serverless और लागत/विलंबता | उथला | ठीक | [दो-रिप्लिका प्रयोगशाला](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): अलग-अलग प्रक्रियाएँ, साझा store, बदली गई replica, विलंबता और सहसंबद्ध ट्रेस (7 परीक्षण) | ACA परिनियोजन एक वैकल्पिक अभ्यास है, चलाया नहीं गया (असत्यापित; सशुल्क) |
| Tool डिज़ाइन और संरचित परिणाम | उथला | ठीक | [Tool डिज़ाइन](../08-BestPractices/tool-design/README.md) (37 परीक्षण): array और scalar आउटपुट, schema विफलता, सीमित संयोजन, केवल स्थानीय `$ref` | मॉडल का tool चयन live मॉडल के बजाय नियतात्मक stub का उपयोग करता है |
| खाली pagination cursor | ठीक | ठीक | खाली और छोड़े गए cursors का अलग-अलग परीक्षण किया गया है [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | कोई नहीं |
| भाषाओं के बीच माइग्रेशन | असंगत | ठीक | एक [साझा wire ट्रांसक्रिप्ट](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [कार्ड](../../../03-GettingStarted/20-migrate-legacy-peer/cards) प्रति भाषा; [क्षमता मैट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) सहित [तारीख वाले Learn कैप्चर](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) और एक अपेक्षित, असमर्थित आधुनिक probe | Go और Ruby केवल संदर्भ नोट हैं; Foundry पर होस्ट किए गए revisions असत्यापित हैं |
| योगदानकर्ता मार्गदर्शन और साक्ष्य की ताज़गी | पुराना | ठीक | [AGENTS.md](../AGENTS.md) में 00–12, C# 2.4.1 पंक्ति और स्पष्ट अधिलंघन नियम का उपयोग करता है | कोई नहीं |

## मानक चेकलिस्ट का कवरेज

| चेकलिस्ट आइटम | पाठ | परीक्षण | परिणाम |
| --- | --- | --- | --- |
| M1 कोई sessions नहीं; handles प्राधिकरण नहीं हैं | [3.17](../03-GettingStarted/17-stateless-core/README.md), [सुरक्षा](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B को caller A का handle अस्वीकार किया गया); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | परीक्षित |
| M2 initialize नहीं; प्रति-अनुरोध `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [पहला सर्वर](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | परीक्षित |
| M3 `server/discover`; stdio probe नियम | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) और पोर्ट | परीक्षित |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | परीक्षित (Python) |
| M5 नहीं `ping`/`logging/setLevel`; प्रति-अनुरोध `logLevel` | [2026-07-28 की मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | परीक्षित |
| M6 Tasks वैकल्पिक; प्राप्त करें/अद्यतन/रद्द करें | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | परीक्षित |
| M7 MRTR `input_required`, नया ID, अपारदर्शी bound state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | परीक्षित |
| M8 `resultType`; अज्ञात को अस्वीकार किया जाता है; अनुपस्थित केवल पुराने peers के लिए | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | परीक्षित |
| M9 कोई SSE पुनःआरंभ नहीं; नया ID; ऐप-स्तर पर replay सुरक्षा | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md), [साइडकार्स](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | परीक्षित |
| m1 एक्सटेंशन नेगोशिएशन | [Tasks प्रयोगशाला](../05-AdvancedTopics/mcp-tasks/README.md), [Beta वैकल्पिक अभ्यास](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | परीक्षित |
| m2 में W3C trace keys `_meta` | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md), [दो replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | परीक्षित |
| m3 नियतात्मक `tools/list` क्रम | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | परीक्षित |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; क्रेडेंशियल नहीं | [गेटवे प्रयोगशाला](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | परीक्षित |
| m5 `ttlMs`/`cacheScope`; निजी caches; TTL polling नहीं है | [Caching प्रयोगशाला](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | परीक्षित |
| m6 अनुपलब्ध resource `-32602`; पुराना स्वीकार करें `-32002` | [2026-07-28 की मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` परीक्षित; स्वीकार करना `-32002` सिखाया जाता है (कोई पुराना resource server fixture नहीं) |
| m7 RFC 9207 `iss` | [सुरक्षा](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; एंटरप्राइज़ परीक्षण | परीक्षित |
| m8 DCR `application_type` | [सुरक्षा](../02-Security/README.md), [एंटरप्राइज़ ट्रांसक्रिप्ट 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR परीक्षण; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षित |
| m9 क्रेडेंशियल issuer के आधार पर कुंजीबद्ध | [सुरक्षा](../02-Security/README.md) | `flow.test.ts`; एंटरप्राइज़ Python और TypeScript परीक्षण | परीक्षित |
| m10 JSON Schema 2020-12; कोई भी JSON मान; नेटवर्क नहीं `$ref`; सीमित संयोजन | [टूल डिज़ाइन](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 आउटपुट-स्कीमा परीक्षण | परीक्षणित |
| m11 नहीं `elicitation/complete`; संवेदनशील इनपुट के लिए URL मोड | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | परीक्षणित |
| m12 त्रुटि आवंटन | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` गेटवे, `-32021` कार्य, `-32022` 3.17 | परीक्षणित; "कभी उत्सर्जित न करें `-32002` या `-32042`" सिखाया जाता है |
| D1 रूट्स, सैंपलिंग, प्रोटोकॉल लॉगिंग | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | प्रतिस्थापन परीक्षणित: स्पष्ट हैंडल अस्वीकृति `test_advanced.py`में; प्रति-अनुरोध `logLevel` में [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | प्रतिस्थापन परीक्षणित; 2027-07-28 की पात्रता तिथि सिखाई जाती है, इसे हटाने का वादा नहीं किया जाता |
| D2 पुराना HTTP+SSE | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | पुराना bare `404` में `05-AdvancedTopics/tests/conftest.py` | परीक्षणित |
| D3 सैंपलिंग `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | कोई नहीं | सिखाया जाता है: मौजूदा कोई सैंपल Sampling नहीं भेजता |
| D4 केवल DCR संगतता | [सुरक्षा](../02-Security/README.md) | DCR फ़ॉलबैक परीक्षण बरकरार | परीक्षणित |
| PR 2710 संख्यात्मक सीमाएँ | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | कोई नहीं | सिखाया जाता है: स्कीमा जनरेटर का सुधार, रनटाइम पर कोई प्रभाव नहीं |
| SEP-2596 जीवनचक्र, SEP-1850 प्रक्रिया | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md) | कोई नहीं | प्रक्रिया के रूप में सिखाया जाता है, RPC के रूप में नहीं |
| SEP-2207 रीफ़्रेश टोकन | [एंटरप्राइज़ वैकल्पिक](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | रीफ़्रेश टोकन अस्वीकृति परीक्षण | परीक्षणित |
| SEP-2350 स्कोप संचय | [गेटवे लैब](../05-AdvancedTopics/mcp-gateway-policy/README.md) | स्टेप-अप परीक्षण | परीक्षणित |
| SEP-2351 AS मेटाडेटा क्रम | [एंटरप्राइज़ वैकल्पिक](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | पथयुक्त issuer परीक्षण | परीक्षणित |
| PR 2463 सूची = अधिकृत सेट, खाली हो सकती है | [2026-07-28 मार्गदर्शिका](../01-CoreConcepts/mcp-2026-07-28.md), [कैशिंग लैब](../04-PracticalImplementation/caching/README.md) | कॉलर स्विच `test_caching.py` | सिखाया जाता है; प्रति-कॉलर सूचियों का अभ्यास कराया जाता है, खाली अधिकृत सूची का नहीं |
| पृष्ठांकन: खाली कर्सर, एक स्कोप, जिटर/बैकऑफ़ | [पृष्ठांकन](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | परीक्षणित |
| रद्दीकरण और HTTP फ़्रेमिंग | [प्रोटोकॉल सुविधाएँ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` खाली) | परीक्षणित |
| SSE कीप-अलाइव, `X-Accel-Buffering: no` | [प्रोटोकॉल सुविधाएँ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | परीक्षणित |
| stdio जीवनकाल, शटडाउन, अनुरोध-ID की विशिष्टता | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [रीयलटाइम](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin बंद होने के परीक्षण; अनुरोध-ID परीक्षण [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | परीक्षणित |
| फ़ॉर्म में कोई सीक्रेट नहीं; Roots लागू नहीं करते; completions की सीमा 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | फ़्रेम में सीक्रेट होने के परीक्षण `test_url_mode.py` | फ़ॉर्म परीक्षणित; 100 की सीमा सिखाई जाती है (कोई पाठ्यक्रम सैंपल completion लागू नहीं करता) |
| SEP-2484, SEP का प्रवेश-द्वार है | [Conformance README](../.github/conformance/README.md) | कोई नहीं | सिखाया जाता है |
| एक्सटेंशन: Apps (स्थिर) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | मौजूदा Apps होस्ट प्रोजेक्ट | UI के बिना होस्ट की तुलना के साथ सिखाया जाता है |
| एक्सटेंशन: EMA, Client Credentials (स्थिर) | [एंटरप्राइज़ वैकल्पिक](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | परीक्षणित (स्थानीय issuers) |
| एक्सटेंशन: Tasks (बीटा) | [Tasks लैब](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` टास्क ID है; रद्द करना पूरा करना नहीं है | परीक्षणित |
| एक्सटेंशन: Skills, Server Cards, Events (बीटा) | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | परीक्षणित (वैकल्पिक) |
| एक्सटेंशन: प्रायोगिक | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | कोई नहीं | सिखाया जाता है: संशोधनों को पिन करें, केवल वैकल्पिक |

## परिवर्तनों का सारांश

| संक्षिप्त अनुभाग | आइटम | क्या बदला | फ़ाइलें | परीक्षण | परिणाम |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | अंतर 1: निजी कैशिंग | दो-प्रिंसिपल कैश क्लाइंट; एक `listChanged` अमान्यीकरण; MRTR कभी कैश नहीं किया जाता | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | सफल |
| §1, §6.2 | अंतर 2: सुनना और पुनर्प्राप्त करना | दो कैप्चर की गई स्ट्रीम, दोबारा सुनना और एक ऑपरेशन कुंजी वाला पाठ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | सफल |
| §1, §6.3 | अंतर 3: टिकाऊ Tasks | Python और C में Tasks लैब# (2.4.1 Tasks पैकेज) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | सफल |
| §1, §6.5 | अंतर 4: गेटवे | `x-mcp-header` मिररिंग, प्रमाणीकृत नीति, स्टेप-अप और W3C ट्रेस | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | सफल |
| §1, §6.7 | अंतर 5: माइग्रेशन गेट | पाँच भाषाओं में फ़्रीज़ किए गए peers वाला पाठ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | सफल |
| §2 | SDK माइग्रेशन कार्ड | TypeScript, Python, C#, Rust और Java कार्ड; Go/Ruby संदर्भ टिप्पणी; टियर और टूलिंग टिप्पणियाँ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | पाठ 3.20 सुइट | सफल |
| §2, §4 | C# 2.4.1 | रिग्रेशन रन के बाद पिन 2.4.0 से आगे किए गए; Tasks पैकेज जोड़ा गया | `.csproj` मॉड्यूल 03–05 की फ़ाइलें | NuGet सुइट | सफल |
| §3 | अंतर मैट्रिक्स की पंक्तियाँ | शेष टिप्पणियों सहित सभी 36 पंक्तियाँ अब OK हैं | देखें [अंतर मैट्रिक्स](#updated-gap-matrix) | जैसा सूचीबद्ध है | सफल |
| §4 | 3.18 तत्परता जाँच | जाँच वास्तविक प्रतिक्रिया की प्रतीक्षा करती है; कोई assertion कमजोर नहीं किया गया | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 रन | सफल |
| §4 | Java और Rust समता | केवल Core वाला Java 3.17/3.18 फ़िक्स्चर और Java 3.20 का पुराने peer वाला पोर्ट; Discover चयन के साथ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven और Cargo सुइट | सफल |
| §4 | होस्टेड सेवाओं से जुड़ी सावधानियाँ | Foundry पृष्ठ बताते हैं कि होस्टेड endpoint के संशोधन की पुष्टि नहीं की जाती | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | कोई नहीं (विवरणात्मक पाठ) | पूरा |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | पुराने नेविगेशन लेबल हटाए, URLs बरकरार; जीवनचक्र वाले वाक्य फिर से लिखे गए | पाठ के README | कोई नहीं (विवरणात्मक पाठ) | पूरा |
| §5 | रीयलटाइम और साइडकार | "बाद में फिर पूछें", "बदलने पर मुझे बताएं", "बताएं कि काम कैसा चल रहा है" साथ-साथ, हर एक के लिए एक विफलता ट्रेस | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | सफल |
| §6.4 | URL-मोड सहमति | फ़ॉर्म बनाम URL मोड, सटीक गंतव्य, सहमति, प्रीफ़ेच नहीं, परिणाम के लिए पुनः प्रयास | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | सफल |
| §6.6 | Discover भरोसे का प्रमाण नहीं है | Registry, Server Cards, `server/discover` और `tools/list` की तुलना की गई; स्थानीय `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | सफल |
| §6.8 | एंटरप्राइज़ वैकल्पिक | उपयोगकर्ता प्रतिनिधिमंडल, M2M, EMA ID-JAG, तीन ऑडियंस, फ़ॉलबैक | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | सफल |
| §6.9 | दो प्रतिकृतियाँ | अलग प्रक्रियाएँ, साझा स्टोर, पुनर्चक्रित प्रतिकृति, विलंबता और ट्रेस | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | सफल; ACA UNVERIFIED |
| §3 | टूल डिज़ाइन | संरचित परिणाम और स्कीमा सुरक्षा | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | सफल |
| §3 | बीटा एक्सटेंशन | चरण-लेबल वाली तुलना और एक Events वैकल्पिक पाठ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | सफल |
| §3, §7 | अनुरूपता गेट | पिन किए गए क्लाइंट और सर्वर सुइट; नकारात्मक नियंत्रण; स्ट्रीमिंग/पहचान/कैनोनिकल सर्वर में origin सुधार | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [गेटवे](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 क्लाइंट परिदृश्य, 37 फ़िक्स्चर-सर्वर परिदृश्य, दोनों नकारात्मक नियंत्रण और गेटवे रिग्रेशन परीक्षण | फ़िक्स्चर बिना समस्या पास होता है; पाठ का सैंपल स्पष्ट दायरे वाली 29 आधारभूत जाँचें बरकरार रखता है |
| §7 बाद में | दिनांकित दूरस्थ अवलोकन | जुलाई की एक अस्वीकृत discovery जाँच और स्वतंत्र रूप से चुने गए एक पुराने कनेक्शन को 2025-06-18 पर बातचीत करते हुए कैप्चर किया; कोई क्रेडेंशियल या टूल कॉल नहीं | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | पाँच `RemoteObservationTests` 25-परीक्षण वाले माइग्रेशन सुइट में; केवल स्थानीय peers और बरकरार फ़्रेम | सफल; जुलाई में रिमोट समर्थन का कोई दावा नहीं |
| §8 | कवरेज | हर चेकलिस्ट आइटम का मैप किया गया | देखें [कवरेज](#coverage-of-the-normative-checklist) | जैसा सूचीबद्ध है | पूरा |
| §0.7 | योगदानकर्ता मार्गदर्शन | 00–12 का दायरा, दिनांकित SDK तालिका, प्रतिस्थापन नियम | [AGENTS.md](../AGENTS.md), [परिवर्तन-लॉग](../changelog.md) | कोई नहीं (विवरणात्मक पाठ) | पूरा |
| §10 | कलेक्शन सुधार | Bare `pytest` मॉड्यूल 05 में केवल मॉड्यूल सुइट चलाता है | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 पास हुए | सफल |

## रोडमैप में पूर्णता की परिभाषाएँ

| चरण | पूर्णता की परिभाषा | स्थिति |
| --- | --- | --- |
| अभी | सीखने वाले के पथ में किसी सार्वभौमिक हैंडशेक या पहली-कॉल का दावा नहीं | पूरा: Inspector और क्लाइंट पाठ फिर से लिखे गए; साझा ट्रांसक्रिप्ट भेजता है `tools/list` पहला |
| अभी | यदि कुंजियाँ प्रिंसिपल के बीच साझा हों तो कैश परीक्षण विफल हो जाता है | पूरा: `test_caching.py` पार्टिशन और कॉलर-स्विच परीक्षण |
| अभी | CI सटीक अपस्ट्रीम संस्करण, संशोधन और परिदृश्य का नाम बताता है; नकारात्मक फ़िक्स्चर से जॉब विफल होता है | पूरा: `conformance.yml` संस्करण, संशोधन और आवश्यकता-समूह पिन करता है; `broken_server.py` विफल होता है `sep-2575`. [GitHub Actions साक्ष्य](#observed-github-actions) उल्लिखित संशोधन पर |
| अभी | .NET पैच का मूल्यांकन किया गया | पूरा: 2.4.1 की समीक्षा की गई और पिन अपडेट किए गए |
| अगला | दो अलग-अलग स्ट्रीम कैप्चर की गईं | पूरा: 3.19 वायर रिकॉर्डर |
| अगला | क्लाइंट रीस्टार्ट होने के बाद भी टास्क बना रहता है; ऑप्ट-इन के बिना Tasks का उपयोग नहीं होता | पूरा: `test_tasks.py` |
| अगला | हेडर/बॉडी की संगति और पहचान सत्यापित | पूरा: गेटवे परीक्षण |
| अगला | किसी भी परीक्षण के लिए प्रोडक्शन क्रेडेंशियल की आवश्यकता नहीं | केवल स्थानीय जारीकर्ता, लूपबैक पीयर और स्थिर डेटा |
| बाद में | हर सेल के लिए साक्ष्य सहित क्षमता मैट्रिक्स या UNVERIFIED होने का कारण | पूरा: [क्षमता मैट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| बाद में | तारीख़ सहित रिमोट अवलोकन | सार्वजनिक Learn एंडपॉइंट के लिए पूरा: [UTC तारीख़ वाले फ़्रेम और पुनरुत्पादन](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) अपेक्षित रूप से असमर्थित जुलाई प्रोब को 2025-06-18 के कैटलॉग से अलग रखते हैं। Foundry और इंटरैक्टिव होस्ट अब भी UNVERIFIED हैं |
| बाद में | प्रकाशन के बाद Beta एक्सटेंशन और मार्च 2027 के लक्ष्य की फिर से जाँच करें | टैग वाला स्थिर संशोधन उपलब्ध होने तक स्थगित, जैसा कि ब्रीफ़ में अपेक्षित है |

### कार्यान्वयन स्वीकृति का मिलान

Now-चरण का सर्वर स्मोक गेट §3 की पूरी अनुशंसा नहीं था। इसके
अनुवर्ती कार्य में परिदृश्य-जागरूक SDK क्लाइंट, सभी 32 आवश्यक क्लाइंट
परिदृश्य, एक अलग क्लाइंट CI जॉब और सुरक्षित रखे गए परिणाम शामिल हैं।
[अनुरूपता संबंधी सीमाएँ](../.github/conformance/README.md#read-the-results-with-care)
अब भी पूर्ण-फ़िक्स्चर कवरेज को कैनोनिकल बास्केट सर्वर से अलग रखती हैं, और
असमर्थित सूचनात्मक परिदृश्यों को आवश्यक विफलताओं से अलग रखती हैं।

कार्यान्वयन की पहले खुली प्रविष्टियों का उनके कमिट और निष्पादन साक्ष्यों से मिलान किया गया।
उपयोगकर्ता के अनुरोध पर अनुवाद ट्रैकिंग शामिल नहीं है
क्योंकि अनुवाद अपने-आप बनाए जाते हैं।

## खुले निर्णय और डिफ़ॉल्ट

मेंटेनरों को इन डिफ़ॉल्ट की पुष्टि करनी चाहिए।

1. **आवश्यक इंटरऑपरेबिलिटी गेट:** Python और TypeScript। कैनोनिकल
   अनुरूपता लक्ष्य पाठ 3.17 का Python सर्वर है।
2. **गारंटीकृत एक्सटेंशन:** ऐप्स (स्थिर) और Tasks (Beta)। बाकी सब
   वैकल्पिक है।
3. **सशुल्क क्लाउड परिनियोजन:** वैकल्पिक चयन, मूल्यांकन का परिणाम नहीं।
4. **हर सेल के लिए कोई वादा नहीं:** Java की एक्सटेंशन सीमाएँ, होस्ट किए गए दोनों
   अपवाद और अनुपलब्ध Go मॉड्यूल क्षमता मैट्रिक्स में बताए गए हैं।
5. **अनुरूपता पिन:** ब्रीफ़ में v0.1.16 का नाम था, जो जुलाई की
   आवश्यकताओं से पहले का है। गेट पिन करता है `0.2.0-alpha.12` पर `c37eec8` जिसमें
   `--requirements 2026-07-28`. इसे पहली स्थिर रिलीज़ से बदलें जो
   जुलाई की आवश्यकताएँ शामिल करती हो।

### मेंटेनर के नोट

- TypeScript, C# और Rust `Auto` पर वापस चले जाते हैं `initialize` stdio के बाद
  `-32010`। लैब इस डाउनग्रेड से बचाव करते हैं; यह बचाव अभ्यास है,
  स्पेक का नियम नहीं। अभी तक कोई अपस्ट्रीम इश्यू दर्ज नहीं किया गया है।
- कुछ लॉकफ़ाइलों के URL में आंतरिक npm प्रॉक्सी `resolved` दिखाई देता है।
- Aspire और Foundry के नमूने अब भी पुराने MCP पैकेज ट्रांज़िटिव रूप से खींचते हैं।
- `openai==3.61.0` (अपस्ट्रीम Dependabot पिन) बिल्ड मशीन के
  मिरर में उपलब्ध नहीं था; मॉड्यूल 05 का CI इंस्टॉल स्थानीय रूप से दोहराया नहीं जा सका।
- markdownlint (के डिफ़ॉल्ट नियमों में) बेस कमिट की तुलना में कोई नया नियम उल्लंघन नहीं दिखता
  सिवाय पंक्ति की लंबाई (MD013, जो पहले से ही बेसलाइन में है,) और एक MD034 के
  `08-BestPractices/tool-design/README.md`में। वह बिना लेबल वाला ईमेल जानबूझकर रखा गया है:
  `test_lesson_readme_lists_every_fixture_request` यह जाँचता है कि README में
  हर फ़िक्स्चर अनुरोध शब्दशः मौजूद है।

## UNVERIFIED आइटम

| आइटम | कारण |
| --- | --- |
| Python 3.13.17 पर स्थानीय Windows रन | स्थानीय रूप से केवल 3.13.14 उपलब्ध था; देखा गया Linux वर्कफ़्लो 3.13.17 के लिए कॉन्फ़िगर है |
| सार्वजनिक npm और PyPI रिस्टोर | रिस्टोर में आंतरिक मिरर का उपयोग किया गया |
| क्लाइंट गेट के सूचनात्मक परिदृश्य | सात लागू न किए गए एक्सटेंशन/रिलीज़ के बाद के मामले असमर्थित के रूप में रखे गए हैं, जुलाई के लिए उनका स्कोर नहीं किया गया। आवश्यक परिदृश्यों का परीक्षण किया जाता है |
| Inspector 2.17.0 | इसके लिए इंटरैक्टिव ब्राउज़र सत्र आवश्यक है |
| APIM नीति | लागू नहीं की गई; इसके लिए सशुल्क गेटवे चाहिए |
| ACA की दो-प्रतिरूप परिनियोजन | वैकल्पिक सशुल्क चयन |
| वास्तविक Entra या Okta, SAML, PKCE ब्राउज़र फ़्लो | डिज़ाइन के अनुसार केवल स्थानीय जारीकर्ता |
| स्थानीय Windows Rust नमूने जिन्हें C कंपाइलर चाहिए | स्थानीय मशीन पर कंपाइलर नहीं है; उनके नमूना CI जॉब बताए गए संशोधन पर Linux में सफल हुए |
| मॉड्यूल 10 AI Toolkit होस्ट एकीकरण | इसका ऑफ़लाइन नमूना CI जॉब सफल हुआ; इससे वास्तविक AI Toolkit होस्ट का परीक्षण नहीं होता |
| Foundry होस्ट किए गए संशोधन और इंटरैक्टिव-होस्ट इंटरऑपरेबिलिटी | तारीख़ सहित रिमोट अवलोकन में केवल सार्वजनिक Learn एंडपॉइंट और Python SDK क्लाइंट शामिल हैं; किसी टेनेंट एंडपॉइंट, वास्तविक क्रेडेंशियल, Inspector या VS Code का उपयोग नहीं किया गया |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` किसी वास्तविक पीयर से | सुइट सीधे SDK का उपयोग करता है; कोई स्थिर पीयर ये त्रुटियाँ नहीं भेजता, इसलिए इनके लिए स्टब ट्रांसपोर्ट इस्तेमाल होता है |
| से आगे Tasks स्पेक `ext-tasks@cc9aaac` | Beta एक्सटेंशन बदल सकता है |
| TypeScript या Rust Tasks; Rust 3.18; गैर-Python सब्सक्रिप्शन | ब्रीफ़ की आवश्यक भाषाओं के दायरे से बाहर |

## अनुवाद संबंधी अनुवर्ती कार्य

उपयोगकर्ता के अनुरोध पर शामिल नहीं: अनुवाद अपने-आप बनाए जाते हैं।
अनुवादित फ़ाइलों या अनुवाद कॉन्फ़िगरेशन में कोई बदलाव नहीं किया गया।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->