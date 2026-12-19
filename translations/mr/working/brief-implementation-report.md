# उत्पादनातील अंतराचा संक्षिप्त अहवाल: अंमलबजावणी अहवाल

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**अहवालाची तारीख:** 2026-12-05.
**संक्षिप्त अहवाल:** "MCP for Beginners: where the current course stops short of production",
याचे परीक्षण केले `063e064` स्थिर आवृत्ती 2026-07-28 शी तुलना करून.
**शाखेचा आधार:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**व्याप्ती:** मॉड्यूल 00–12 मधील इंग्रजी स्रोत, रूट दस्तऐवज आणि CI. खालील कोणतीही फाइल
`translations/` किंवा `translated_images/` संपादित केलेली नाही.

> [!NOTE]
> हा अहवाल यातील अपूर्णतेविषयीच्या खुल्या नोंदींची जागा घेतो:
> [2026-07-28 स्थलांतर सूची](mcp-2026-07-28-migration.md) जिथे दोन्ही
> नोंदींमध्ये मतभेद आहेत. ती सूची दिनांकित लेखापरीक्षण इतिहास म्हणून अपरिवर्तित ठेवली आहे.

## निकाल कसे वाचावेत

**गहाळ क्लायंट/सर्व्हर गेट आता कार्यान्वित केले आहे.** आराखड्याशी ताळमेळ
५ डिसेंबरला केलेल्या तपासणीत मूळ गेटमध्ये फक्त सर्व्हरचीच चाचणी होत असल्याचे आढळले. पुढील कामात
सर्व 32 आवश्यक upstream क्लायंट परिस्थिती आणि एक नकारात्मक क्लायंट जोडला आहे;
पुरावा जतन केला आहे. शिक्षणासाठीच्या/फिक्स्चर
निकषांनुसार खालील 36 मॅट्रिक्स पंक्ती OK आहेत; ही उत्पादन-तयारीची
प्रमाणपत्र नाही. सर्व्हरमधील पाच प्रमाणभूत **अपयश दुरुस्त केली;
आणि 29 स्पष्टपणे धड्याच्या व्याप्तीत अंमलात न आणलेली म्हणून नोंदवली आहेत**.

- **चाचणी केलेले** म्हणजे तपासलेल्या कोडमधील चाचणीत संबंधित वर्तन तपासले गेले आणि खालील
  परिसरात ती उत्तीर्ण झाली.
- **शिकवलेले** म्हणजे धड्यात नियम स्पष्ट केला आहे, पण अभ्यासक्रमातील नमुन्यात त्यासाठी
  कार्यान्वित करता येईल असा भाग नाही. कारण दिले आहे.
- **असत्यापित** म्हणजे कारणासह न चालवलेली तपासणी.
- अंतर मॅट्रिक्समधील OK स्थितीचा अर्थ संक्षिप्त अहवालात सुचवलेली कृती
  केली गेली आणि तिचे फिक्स्चर किंवा चाचणी उत्तीर्ण झाली. याचा अर्थ अभ्यासक्रमातील प्रत्येक
  अंमलबजावणी प्रमाणित झाली असा नाही.

## परिसर

| साधन | वापरलेली आवृत्ती | भांडाराचे लक्ष्य |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (बिल्ड मशीनवर उपलब्ध नाही; अचूक पॅचवर असत्यापित) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream अनुरूपता | `@modelcontextprotocol/conformance@0.2.0-alpha.12` येथे `c37eec8` | पहा [अनुरूपता पिन](#open-decisions-and-defaults) |

सर्व स्थानिक चाचण्या Windows 11 वर चालवल्या. पॅकेज पुनर्स्थापना अंतर्गत मिरर वापरून केल्या, त्यामुळे
सार्वजनिक npm किंवा PyPI पुनर्स्थापना असत्यापित आहे.

वरील स्थानिक परिसर हा यापेक्षा वेगळा आहे:
[निरीक्षणात आलेल्या GitHub Actions रन](#observed-github-actions)पासून. त्या
[दिनांकित दूरस्थ निरीक्षणांमध्ये](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
तीच Python क्लायंट वापरली; क्रेडेन्शियल किंवा टूल कॉल वापरले नाहीत.

## विभाग 10 ची पुनरावृत्ती

| कमांड | निकाल |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 चाचण्या OK, localhost सह/127.0.0.1 Origin स्वीकारणे आणि बाह्य-Origin नाकारणे |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 चाचण्या OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 उत्तीर्ण |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 उत्तीर्ण |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 उत्तीर्ण |

दूरस्थ निरीक्षणांतील बदलांनंतर 5 डिसेंबरला पाचही कमांड पुन्हा चालवल्या.
लूपबॅक-Origin बदलानंतर 3.17 प्रोटोकॉल चाचण्या आणि दोन्ही upstream
सर्व्हर रन पुन्हा चालवले: धड्यातील सर्व्हरमध्ये 29 ज्ञात, 0 अनपेक्षित आणि 0 कालबाह्य
बेसलाइन तपासण्या आहेत; संदर्भ फिक्स्चर बेसलाइनशिवाय आवश्यक असलेल्या सर्व 37 परिस्थिती उत्तीर्ण करते. विस्तारित स्थलांतर संच स्वतंत्रपणे
उत्तीर्ण झाला **25 चाचण्या,
21 उपचाचण्या**; त्याच्या पाच निरीक्षण चाचण्या फक्त लूपबॅक किंवा गोठवलेल्या फ्रेम्स वापरतात.

3.18 HTTP सज्जता प्रोब आता पहिल्या थंड रनवर टाइमआउट होत नाही. ही दुरुस्ती
यामध्ये आहे [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
कोणताही assertion कमकुवत केलेला नाही.

### नमुना CI आणि भाषा संच

नमुना रनर [`samples_ci.py`](../../../.github/scripts/samples_ci.py)द्वारे चालवला जातो
आणि [`samples.json`](../../../.github/samples.json)त्याच्या स्वतःच्या युनिट चाचण्या उत्तीर्ण होतात (55 OK,
दूरस्थ कॅप्चर बदलल्यास ऑफलाइन स्थलांतर संच निवडण्यासह).
हे प्रत्येक संचाचे निकाल आहेत; संपूर्ण अभ्यासक्रमाचा उत्तीर्णतेचा दर नाही.

| परिसंस्था | निकाल | न चालवलेले, आणि का |
| --- | --- | --- |
| npm (TypeScript) | उत्तीर्ण | काहीही नाही |
| pip (Python) | उत्तीर्ण | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` असत्यापित (AI Toolkit होस्ट आवश्यक आहे)मॉड्यूल 05 ची संच कमांड उत्तीर्ण होते (33 उत्तीर्ण), परंतु मिरर मागे असल्यामुळे त्याची CI स्थापना असत्यापित आहे `openai==3.61.0`, upstream Dependabot पिन |
| NuGet (.NET) | उत्तीर्ण | काहीही नाही |
| Maven (Java) | उत्तीर्ण | काहीही नाही |
| Cargo (Rust) | उत्तीर्ण | `03-llm-client` आणि `06-http-streaming` HTTP सर्व्हरला यासाठी C कंपाइलर आवश्यक आहे `ring`/`aws-lc-sys`; या मशीनवर असत्यापित |
| Upstream अनुरूपता | पुढील स्थानिक रन: 32 आवश्यक क्लायंट परिस्थिती उत्तीर्ण (402 तपासण्या); 37 आवश्यक फिक्स्चर-सर्व्हर परिस्थिती उत्तीर्ण; दोन्ही नकारात्मक नियंत्रण अपेक्षेप्रमाणेच अपयशी; प्रमाणभूत सर्व्हरमध्ये 29 ज्ञात, 0 अनपेक्षित आणि 0 कालबाह्य अपयश | यावेळच्या आधीचे GitHub Actions `def2bac38` मध्ये फक्त सर्व्हर आणि 34 प्रमाणभूत अपयश तपासले होते; ते पुढील तपासणीची पुष्टी करत नाही |

साध्या `pytest` मधील `05-AdvancedTopics` लॅब फोल्डर गोळा करण्यासाठी पूर्वी वापरले जात असे
पुनरावृत्तीने, जिथे `client.py` आणि `server.py` नावे एकमेकांशी जुळतात.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) आता त्याची मर्यादा घालते
मॉड्यूल संचापुरती, CI कमांडशी जुळणारी. लॅबमध्ये त्यांच्या स्वतःच्या
`unittest` कमांड आहेत.

### निरीक्षणात आलेले GitHub Actions

ही [अनुरूपता रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
यशस्वीरित्या पूर्ण झाली **2026-12-05 रोजी 01:58:02 UTC वाजता** यासाठी
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. तिच्या लॉगमध्ये दिसते:

- प्रमाणभूत सर्व्हर: बेसलाइनमध्ये 34 ज्ञात अपयश, 0 अनपेक्षित, 0 कालबाह्य.
- फिक्स्चर सर्व्हर: आवश्यक तपासण्यांमध्ये एकही अपयश नाही.
- नकारात्मक फिक्स्चर: अपेक्षित असलेल्या नेमक्या तीन आवृत्ती तपासण्यांवर एक्झिट 1.

ही [नमुना CI रन](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
त्याच आवृत्तीसाठी यशस्वीरित्या पूर्ण झाली **2026-12-05 रोजी 02:08:12 UTC वाजता**:
सर्व **58 जॉब** यशस्वी झाले (निवड आणि 57 नमुना जॉब). यात समाविष्ट आहेत
TypeScript प्रमाणीकरण चाचण्या, वायर ड्रायव्हर, Python/.NET करार आणि Java/Rust संच.
वर्कफ्लो चालला `ubuntu-24.04`; नवीन ऑफलाइन दूरस्थ-निरीक्षण चाचण्यांसह धडा 3.20 मधील पाच भाषा जॉब
उत्तीर्ण झाले. हे वर्कफ्लो-जॉबचे
निकाल आहेत; संपूर्ण अभ्यासक्रमातील चाचणी-प्रकरणांचा उत्तीर्णतेचा दर नाही.

हे रन येथील पूर्वीच्या पुराव्यांची जागा घेतात `da9ffd081`, अहवालातील
पूर्वीची प्रलंबित-Linux-तपासणीची सूचना यासह. हे फक्त नमूद केलेल्या आवृत्तीची पुष्टी करतात;
प्रलंबित जॉब किंवा जुन्या आवृत्तीतील यश, नव्या कमिटची पुष्टी करत नाही.

### अनुरूपता पुढील तपासणी, ५ डिसेंबर

नवीन [क्लायंट गेट](../.github/conformance/README.md#sdk-client-and-negative-client)
याची कोणतीही अपयश-बेसलाइन नाही. आवश्यक असलेल्या सर्व 32 परिस्थिती उत्तीर्ण होतात; यात समाविष्ट आहेत
issuer-नकारात्मक प्रकरणे, scope step-up, मेटाडेटा, हेडर मिररिंग आणि MRTR.
याशिवाय सात माहितीपर परिस्थितींना हा
ड्रायव्हर स्पष्टपणे समर्थन देत नाही; त्यांची upstream अपयशे स्वतंत्रपणे जतन केली आहेत.

मेटाडेटा नसताना क्लायंट फक्त
`request-metadata:sep-2575-client-populates-meta`अपयशी होते. सात रनर चाचण्या
गहाळ निकाल, अनपेक्षित यश आणि चुकीची अपयशे तपासतात. दोन वास्तविक-गेटवे चाचण्या
दुरुस्त सदस्यता प्रवाह आणि ओळख मेटाडेटा तपासतात. §10 मधील पाचही
कमांड बदलांनंतरही त्यांचे नोंदवलेले उत्तीर्णतेचे आकडे कायम ठेवतात.

बफर केलेले listen
प्रतिसाद दुरुस्त केल्यानंतर, प्रतिकृती आवृत्ती मेटाडेटा जोडल्यावर आणि
3.17 HTTP भाषा-पोर्टमध्ये फक्त लूपबॅक Origins अनुमत केल्यानंतर प्रमाणभूत बेसलाइन 34 वरून 29 झाली.
उरलेली प्रत्येक नोंद अशी चिन्हांकित आहे `not implemented in lesson scope`;
दोन-टूल बास्केट नमुन्यात त्या upstream फिक्स्चर क्षमता उपलब्ध नाहीत.
स्वतंत्रपणे, संपूर्ण संदर्भ फिक्स्चर बेसलाइनशिवाय आवश्यक असलेल्या सर्व 37 सर्व्हर परिस्थिती उत्तीर्ण करते.
फिक्स्चरचा हा निकाल धड्यातील नमुन्याला प्रमाणित करत नाही.

पिन केलेल्या `json-schema-ref-no-deref` क्लायंट मॉकसाठी स्पष्टपणे
निवडलेली जुनी जीवनचक्र आवृत्ती आवश्यक आहे. त्याचे उत्तीर्ण होणे सुरक्षित `$ref` हाताळणी सिद्ध करते, जुलै वायर
समर्थन नव्हे. ड्रायव्हर हा अपवाद इतर वायर पुराव्यांसह नोंदवतो.

## अद्ययावत अंतर मॅट्रिक्स

प्रत्येक पंक्तीमध्ये त्या क्षेत्रासाठी संक्षिप्त अहवालातील शब्दरचना कायम ठेवली आहे. अहवालातील ओळींचे क्रमांक
तपासलेल्या कमिटचा संदर्भ देतात.

| विशिष्टतेचे क्षेत्र | पूर्वी | आता | पुरावा | उर्वरित अडथळा किंवा मर्यादा |
| --- | --- | --- | --- | --- |
| आधुनिक विनंती लिफाफा आणि आवृत्ती त्रुटी | OK | OK | येथे लिफाफ्याचे भाष्य [पहिला सर्व्हर](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) तपासण्या `-32022` यासह `supported`/`requested` | काहीही नाही |
| क्लायंटने आधी शोध घेणे आवश्यक आहे का? | चुकीचे | OK | [निरीक्षक](../03-GettingStarted/13-mcp-inspector/README.md) आता म्हणतो, “हा क्लायंट आधी शोध घेतो” आणि दोन वैध पहिल्या विनंत्या दाखवतो; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) पाठवतो `tools/list` पाच भाषांमध्ये पहिली आधुनिक विनंती म्हणून | काहीही नाही |
| ओळख फील्ड विरुद्ध प्रमाणीकरण | विसंगत | OK | [सुरक्षा](../02-Security/README.md) आणि [मूलभूत संकल्पना](../01-CoreConcepts/README.md) यात सहमती आहे: ओळख ही SHOULD आहे आणि नमुन्यातील संकेत आहे. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | काहीही नाही |
| Stdio सुसंगतता आणि पर्यायी मार्ग | अपुरे | OK | गोठवलेले पीअर [धडा 3.20 मध्ये](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 चाचण्या, दूरस्थ-निरीक्षण सुरक्षा उपायांसह) तसेच TypeScript, C#, Rust आणि Java पोर्ट. परवानगी त्रुटी पर्यायी मार्गापासून वेगळ्या ठेवल्या आहेत | दूरस्थ निरीक्षणे होस्ट केलेल्या जुलै समर्थनाची पुष्टी करत नाहीत |
| सत्रे नाहीत; सर्व्हरने दिलेले हँडल | OK | OK | येथे “क्लेम तिकीट” ही शब्दरचना [3.17](../03-GettingStarted/17-stateless-core/README.md); कॉलर A चे हँडल कॉलर B साठी नाकारले [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | काहीही नाही |
| आवश्यक HTTP हेडर आणि कालबाह्य GET | OK | OK | येथे नकारात्मक हेडर प्रकरणांचा पुन्हा वापर [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), यासह `test_tools_list_without_mcp_name_passes` | काहीही नाही |
| सानुकूल पॅरामीटर मिररिंग आणि गेटवे धोरण | अपुरे | OK | [गेटवे लॅब](../05-AdvancedTopics/mcp-gateway-policy/README.md): गोपनीय नसलेले भाष्य `region`, वैध/अवैध भाष्ये, बॉडी विसंगती; Python (44 चाचण्या) आणि [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | पर्यायी APIM धोरण थेट गेटवेवर लागू केलेले नाही (असत्यापित; सशुल्क संसाधने नाहीत) |
| SSE प्रतिसाद गळणे, पुन्हा प्रयत्न | अपुरे | OK | गेटवेमधील गळालेल्या प्रतिसादाच्या चाचण्या (नवीन विनंती ID मुळे लेखनाची पुनरावृत्ती होत नाही); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [रिअलटाइम ट्रेस](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | रिअलटाइम ट्रेस इन-मेमरी ट्रान्सपोर्ट वापरतात |
| सदस्यता विरुद्ध विनंती सूचना | अपुरे | OK | [धडा 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, फिल्टर, सदस्यता ID, बंद करा आणि पुन्हा ऐकणे, `test_graceful_close_then_relisten_and_refetch`; [वायर रेकॉर्डर](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | फक्त Python |
| कॅशे फील्ड आणि स्थिर टूल क्रम | OK | OK | 3.17 तपासण्या; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | काहीही नाही |
| खासगी कॅशे, पृष्ठांकन, प्रॉम्प्ट-कॅशे अर्थकारण | अपुरे | OK | [कॅशिंग लॅब](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: थंड/उबदार/कालबाह्य मोजण्या, वेगवेगळे कर्सर, कॉलर बदल, एक `listChanged` अवैधीकरण, MRTR कधीही कॅश होत नाही; प्रॉम्प्ट-प्रीफिक्स स्थिरता स्वतंत्रपणे मोजली); [TypeScript पोर्ट](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | प्रॉम्प्ट-प्रीफिक्स स्थिरता प्रदात्याच्या कॅशे हिट्सऐवजी बाइट्समध्ये मोजली जाते |
| संसाधन आणि राखीव त्रुटी | ठीक | ठीक | मधील त्रुटींचा झटपट संदर्भ [2026-07-28 च्या मार्गदर्शकात](../01-CoreConcepts/mcp-2026-07-28.md) यांचा समावेश आहे `-32021`, जुन्या सर्व्हरवरील `-32002` आणि राखीव श्रेणीवरील | काहीही नाही |
| काढून टाकलेल्या पद्धती आणि अवनत Logging | ठीक | ठीक | संदर्भ कार्डवरील लॉग-स्तराची नोंद; `ping` आणि `logging/setLevel` परतावा `404` यासह `-32601` मध्ये [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | काहीही नाही |
| MCP हॉपवरील ट्रेस प्रसारण | अपुरे | ठीक | W3C `traceparent`/`tracestate`/`baggage` गेटवे चाचण्यांमधील दावे; दोन प्रक्रियांमधील परस्परसंबंधित ट्रेस [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | कोणतेही एक्सपोर्टर बॅकएंड चालवले जात नाही |
| MRTR आणि `resultType` | ठीक | ठीक | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) अज्ञात मूल्य नाकारते आणि “अनुपस्थित म्हणजे पूर्ण” हे आधीच्या peers पुरते मर्यादित ठेवते | काहीही नाही |
| URL-मोड elicitation | अपुरे | ठीक | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): अचूक गंतव्य, संमती, प्रीफेच नाही, फ्रेममध्ये गुपित नाही, परिणामासाठी पुन्हा प्रयत्न, कोणताही `elicitation/complete`; Java समतुल्यता [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ब्राउझर सुरू केला जात नाही; गंतव्य loopback fixture आहे |
| Roots/सुसंगतता-संकल्पना म्हणून Sampling | ठीक | ठीक | [3.14](../03-GettingStarted/14-sampling/README.md) त्याचा URL आणि redirect कायम ठेवतो; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) स्पष्ट वितर्कांना प्राधान्य देतो; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “मॉडेलला थेट कॉल करा” असे आहे | काहीही नाही |
| सर्वसाधारण extension वाटाघाटी | अपुरे | ठीक | मधील extension सह आणि त्याशिवाय समान विनंती [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) आणि [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA समर्थन नसल्यास वापरायचा पर्याय | काहीही नाही |
| Extension प्रकाशन धोरण | कालबाह्य | ठीक | Experimental, Beta आणि Stable, तसेच package, wire आणि host समर्थन, यांची माहिती [2026-07-28 च्या मार्गदर्शकात](../01-CoreConcepts/mcp-2026-07-28.md) | काहीही नाही |
| Async Tasks | अपुरे | ठीक | [Tasks प्रयोगशाळा](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, तात्काळ विरुद्ध task, रीस्टार्ट, jitter सह polling, `tasks/update`, अंतिम परिणाम, रद्द करण्याचा हेतू, चुकीचा caller; Python (21 चाचण्या) आणि C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks spec येथे निश्चित केले आहे `ext-tasks@cc9aaac`; TypeScript किंवा Rust Tasks प्रयोगशाळा नाही |
| MCP Apps | ठीक | ठीक | मधील UI नसलेल्या host ची तुलना [3.15](../03-GettingStarted/15-mcp-apps/README.md) | काहीही नाही |
| Enterprise व्यवस्थापित प्रमाणीकरण आणि M2M extension | गहाळ | ठीक | [Enterprise ऐच्छिक भाग](../05-AdvancedTopics/mcp-enterprise-auth/README.md): सात HTTP प्रतिलेख, Python (33 चाचण्या) आणि TypeScript (13); तीन वेगवेगळे प्रेक्षक, चुकीच्या प्रेक्षकाला नकार आणि समर्थन नसल्यास वापरायचा पर्याय | फक्त स्थानिक issuers: वास्तविक Entra आणि Okta, SAML दावे आणि fixture चे `server/discover` अपडताळलेले आहेत |
| Skills, Server Cards, Events | गहाळ | ठीक | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) मध्ये टप्पा आणि तारीख; एक मर्यादित ऐच्छिक भाग [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 चाचण्या); कार्ड आणि skill तपासण्या [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills ची चाचणी फक्त host-side वर होते |
| OAuth, resource metadata, CIMD/DCR | ठीक | ठीक | मधील नोंदणीचा क्रम स्पष्ट केला आहे [सुरक्षा](../02-Security/README.md); DCR पर्यायी चाचणी कायम ठेवली आहे | काहीही नाही |
| RFC 9207 मिक्स-अप तपासण्या | ठीक | ठीक | धडा पुढील दुवा देतो `flow.test.ts` प्रकरण आणि तीन issuers ची नावे सांगतो | काहीही नाही |
| Scopes आणि step-up | अपुरे | ठीक | Scopes चा संच, मर्यादित पुनर्प्रयत्न, नकार दिल्यास विद्यमान प्रवेश कायम: gateway step-up चाचण्या | PKCE ब्राउझर प्रवाह नाही (अपडताळलेले) |
| Refresh tokens आणि path-आधारित issuer शोध | अपुरे | ठीक | Enterprise चाचण्यांमध्ये pathful issuer शोधाचा क्रम आणि नाकारलेला refresh token; यांपैकी कशानेही प्रवेशाची व्याप्ती वाढत नाही | काहीही नाही |
| Token passthrough, deputy, SSRF, handle चोरी | ठीक | ठीक | मधील आधुनिक endpoints साठी “State-handle hijacking” [सुरक्षा](../02-Security/README.md) | काहीही नाही |
| Tool poisoning, इंजेक्ट केलेला tool output, पुरवठा साखळी | अपुरे | ठीक | मधील ऑफलाइन गेट [शोधा-विरुद्ध-विश्वास](../06-CommunityContributions/discover-vs-trust/README.md): बदललेल्या वर्णनासाठी नव्याने मंजुरी आवश्यक, output माहितीच राहतो; tool-डिझाइन तपासण्या | काहीही नाही |
| Registry/शोध/प्रकाशन | अपुरे | ठीक | स्थानिक `server.json` निश्चित schema विरुद्ध पडताळलेले; package ओळख आणि namespace यांचा मेळ; कोणतेही सार्वजनिक सबमिशन नाही | काहीही नाही |
| Inspector, करार आणि regression | अपुरे | ठीक | [`conformance.yml`](../../../.github/workflows/conformance.yml) आता यात SDK client च्या आवश्यक 32 प्रसंगांचा आणि fixture-server च्या आवश्यक 37 प्रसंगांचा समावेश आहे; wire नोंदी जतन केल्या आहेत आणि दोन्ही भूमिकांसाठी अचूक-विफलता नकारात्मक नियंत्रणे आहेत; [पुढील परिणाम](#conformance-follow-up-december-5) | अधिकृत server मध्ये 29 तपासण्या कायम आहेत, ज्यांना असे लेबल दिले आहे `not implemented in lesson scope`; fixture चा स्वच्छ निकाल त्याचे प्रमाणीकरण करत नाही. एक upstream client mock स्पष्टपणे जुना आहे; सात माहितीपर प्रसंग या driver द्वारे समर्थित नाहीत. Inspector 2.17.0 अपडताळलेलेच आहे |
| विस्तारमान, serverless आणि खर्च/विलंब | अपुरे | ठीक | [दोन-replica प्रयोगशाळा](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): स्वतंत्र प्रक्रिया, सामायिक store, पुन्हा वापरलेला replica, विलंब आणि परस्परसंबंधित ट्रेस (7 चाचण्या) | ACA deployment हा ऐच्छिक भाग आहे; चालवलेला नाही (अपडताळलेले; सशुल्क) |
| Tool डिझाइन आणि संरचित परिणाम | अपुरे | ठीक | [Tool डिझाइन](../08-BestPractices/tool-design/README.md) (37 चाचण्या): array आणि scalar outputs, schema अपयश, मर्यादित संयोजन, फक्त स्थानिक `$ref` | मॉडेलची tool निवड प्रत्यक्ष मॉडेलऐवजी निर्धारक stub वापरते |
| रिकामा pagination cursor | ठीक | ठीक | मधील रिकामे आणि वगळलेले cursors स्वतंत्रपणे तपासले आहेत [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | काहीही नाही |
| भाषांमधील स्थलांतर | विसंगत | ठीक | एक [सामायिक wire प्रतिलेख](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [कार्ड](../../../03-GettingStarted/20-migrate-legacy-peer/cards) प्रति भाषा; [क्षमता मॅट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) सह [दिनांकित Learn नोंदी](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) आणि अपेक्षित असमर्थित आधुनिक probe | Go आणि Ruby या फक्त संदर्भ नोंदी आहेत; Foundry hosted revisions अपडताळलेलेच आहेत |
| योगदानकर्त्यांसाठी मार्गदर्शन आणि पुराव्याची अद्ययावतता | कालबाह्य | ठीक | [AGENTS.md](../AGENTS.md) मध्ये 00–12, C# 2.4.1 ची ओळ आणि स्पष्ट supersession नियम वापरला आहे | काहीही नाही |

## मानक तपासणीसूचीचे व्याप्ती-आवरण

| तपासणीसूचीतील बाब | धडा | चाचणी | निकाल |
| --- | --- | --- | --- |
| M1 कोणतेही sessions नाहीत; handles हे authorization नाहीत | [3.17](../03-GettingStarted/17-stateless-core/README.md), [सुरक्षा](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (caller B ला caller A चा handle वापरण्यास नकार); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | चाचणी केलेली |
| M2 initialize नाही; प्रत्येक विनंतीसाठी `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [पहिला server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | चाचणी केलेली |
| M3 `server/discover`; stdio probe नियम | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) आणि ports | चाचणी केलेली |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | चाचणी केलेली (Python) |
| M5 नाही `ping`/`logging/setLevel`; प्रत्येक विनंतीसाठी `logLevel` | [2026-07-28 चा मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | चाचणी केलेली |
| M6 Tasks opt-in; मिळवा/अपडेट/रद्द करा | [Tasks प्रयोगशाळा](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | चाचणी केलेली |
| M7 MRTR `input_required`, नवीन ID, अपारदर्शक आणि मर्यादित state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | चाचणी केलेली |
| M8 `resultType`; अज्ञात नाकारले जाते; अनुपस्थित फक्त जुन्या peers साठी | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | चाचणी केलेली |
| M9 SSE पुन्हा सुरू करणे नाही; नवीन ID; app-स्तरीय replay सुरक्षितता | [Gateway प्रयोगशाळा](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | चाचणी केलेली |
| m1 Extension वाटाघाटी | [Tasks प्रयोगशाळा](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ऐच्छिक भाग](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | चाचणी केलेली |
| m2 मधील W3C trace keys `_meta` | [Gateway प्रयोगशाळा](../05-AdvancedTopics/mcp-gateway-policy/README.md), [दोन replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | चाचणी केलेली |
| m3 निर्धारक `tools/list` क्रम | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | चाचणी केलेली |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; credentials नाहीत | [Gateway प्रयोगशाळा](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | चाचणी केलेली |
| m5 `ttlMs`/`cacheScope`; खाजगी caches; TTL म्हणजे polling नव्हे | [Caching प्रयोगशाळा](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | चाचणी केलेली |
| m6 हरवलेले resource `-32602`; जुने स्वीकारा `-32002` | [2026-07-28 चा मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` चाचणी केले; स्वीकारणे `-32002` शिकवले आहे (जुन्या resource server चे fixture नाही) |
| m7 RFC 9207 `iss` | [सुरक्षा](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise चाचण्या | चाचणी केलेली |
| m8 DCR `application_type` | [सुरक्षा](../02-Security/README.md), [enterprise प्रतिलेख 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR चाचणी; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | चाचणी केलेली |
| m9 Issuer नुसार keyed credentials | [सुरक्षा](../02-Security/README.md) | `flow.test.ts`; enterprise Python आणि TypeScript चाचण्या | चाचणी केलेली |
| m10 JSON Schema 2020-12; कोणतेही JSON मूल्य; नेटवर्क नाही `$ref`; मर्यादित संयोजन | [साधनाची रचना](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 आउटपुट-स्कीमा चाचण्या | चाचणी केलेले |
| m11 नाही `elicitation/complete`; संवेदनशील इनपुटसाठी URL मोड | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | चाचणी केलेले |
| m12 त्रुटींचे वाटप | [2026-07-28 मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` गेटवे, `-32021` कार्ये, `-32022` 3.17 | चाचणी केलेले; "कधीही उत्सर्जित करू नका `-32002` किंवा `-32042`" असे शिकवले आहे |
| D1 रूट्स, सॅम्पलिंग, प्रोटोकॉल लॉगिंग | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | प्रतिस्थापनेची चाचणी केली: येथे स्पष्टपणे हँडल नाकारले `test_advanced.py`; प्रत्येक विनंतीसाठी `logLevel` मध्ये [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | प्रतिस्थापनांची चाचणी केली; 2027-07-28 ही पात्रतेची तारीख शिकवली आहे, काढून टाकण्याचे आश्वासन नाही |
| D2 जुने HTTP+SSE | [2026-07-28 मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | जुने बेअर `404` मध्ये `05-AdvancedTopics/tests/conftest.py` | चाचणी केलेले |
| D3 सॅम्पलिंग `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | काहीही नाही | शिकवले आहे: सध्याचा कोणताही नमुना Sampling पाठवत नाही |
| D4 केवळ DCR सुसंगतता | [सुरक्षा](../02-Security/README.md) | DCR फॉलबॅक चाचणी कायम ठेवली | चाचणी केलेले |
| PR 2710 संख्यात्मक मर्यादा | [2026-07-28 मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | काहीही नाही | शिकवले आहे: रनटाइम पृष्ठभाग नसलेली स्कीमा जनरेटर दुरुस्ती |
| SEP-2596 जीवनचक्र, SEP-1850 प्रक्रिया | [2026-07-28 मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md) | काहीही नाही | RPC म्हणून नव्हे, तर प्रक्रिया म्हणून शिकवले आहे |
| SEP-2207 रिफ्रेश टोकन्स | [एंटरप्राइझ ऐच्छिक अभ्यास](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | रिफ्रेश टोकन नाकारण्याची चाचणी | चाचणी केलेले |
| SEP-2350 स्कोप संचयन | [गेटवे प्रयोगशाळा](../05-AdvancedTopics/mcp-gateway-policy/README.md) | स्टेप-अप चाचण्या | चाचणी केलेले |
| SEP-2351 AS मेटाडेटा क्रम | [एंटरप्राइझ ऐच्छिक अभ्यास](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | पथयुक्त issuer चाचणी | चाचणी केलेले |
| PR 2463 सूची = अधिकृत संच, रिकामी असू शकते | [2026-07-28 मार्गदर्शक](../01-CoreConcepts/mcp-2026-07-28.md), [कॅशिंग प्रयोगशाळा](../04-PracticalImplementation/caching/README.md) | कॉलर बदल `test_caching.py` | शिकवले आहे; प्रत्येक कॉलरसाठीच्या सूचींचा सराव केला आहे, रिकाम्या अधिकृत सूचीचा नाही |
| पृष्ठांकन: रिकामा कर्सर, एक स्कोप, जिटर/बॅकऑफ | [पृष्ठांकन](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | चाचणी केलेले |
| रद्द करणे आणि HTTP फ्रेमिंग | [प्रोटोकॉल वैशिष्ट्ये](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` रिकामे) | चाचणी केलेले |
| SSE कीप-अलाइव्ह, `X-Accel-Buffering: no` | [प्रोटोकॉल वैशिष्ट्ये](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | चाचणी केलेले |
| stdio जीवनचक्र, शटडाउन, विनंती-ID ची अद्वितीयता | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [रीअलटाइम](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-बंद चाचण्या; विनंती-ID चाचणी येथे [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | चाचणी केलेले |
| फॉर्ममध्ये गुपिते नाहीत; Roots अंमलबजावणी करत नाहीत; completions ची मर्यादा 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | फ्रेममधील गुपितांच्या चाचण्या येथे `test_url_mode.py` | फॉर्मची चाचणी केली; 100 ची मर्यादा शिकवली आहे (कोर्समधील कोणताही नमुना completion लागू करत नाही) |
| SEP-2484 हा SEP गेट आहे | [Conformance README](../.github/conformance/README.md) | काहीही नाही | शिकवले आहे |
| विस्तार: Apps (स्थिर) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | विद्यमान Apps होस्ट प्रकल्प | UI नसलेल्या होस्टशी तुलना करून शिकवले आहे |
| विस्तार: EMA, Client Credentials (स्थिर) | [एंटरप्राइझ ऐच्छिक अभ्यास](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | चाचणी केलेले (स्थानिक issuers) |
| विस्तार: Tasks (बीटा) | [Tasks प्रयोगशाळा](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` हा task ID आहे; cancel म्हणजे completion नव्हे | चाचणी केलेले |
| विस्तार: Skills, Server Cards, Events (बीटा) | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | चाचणी केलेले (ऐच्छिक अभ्यास) |
| विस्तार: Experimental | [तुलना पृष्ठ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | काहीही नाही | शिकवले आहे: आवृत्त्या निश्चित करा, केवळ ऐच्छिक अभ्यास |

## बदलांचा सारांश

| संक्षिप्त विभाग | बाब | काय बदलले | फाइल्स | चाचण्या | निकाल |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | अंतर 1: खाजगी कॅशिंग | दोन-principal कॅश क्लायंट; एक `listChanged` अवैधीकरण; MRTR कधीही कॅश केले जात नाही | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | उत्तीर्ण |
| §1, §6.2 | अंतर 2: ऐकणे आणि पुनर्प्राप्ती | दोन नोंदवलेल्या streams, पुन्हा ऐकणे आणि operation key यांसह धडा 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | उत्तीर्ण |
| §1, §6.3 | अंतर 3: टिकाऊ Tasks | Python आणि C मधील Tasks प्रयोगशाळा# (2.4.1 Tasks पॅकेज) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | उत्तीर्ण |
| §1, §6.5 | अंतर 4: गेटवे | `x-mcp-header` मिररिंग, प्रमाणीकृत धोरण, स्टेप-अप आणि W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | उत्तीर्ण |
| §1, §6.7 | अंतर 5: स्थलांतर गेट | पाच भाषांतील स्थिर peers सह धडा 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | उत्तीर्ण |
| §2 | SDK स्थलांतर कार्ड्स | TypeScript, Python, C#, Rust आणि Java कार्ड्स; Go/Ruby संदर्भ नोंद; स्तर आणि टूलिंगविषयक नोंदी | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | धडा 3.20 संच | उत्तीर्ण |
| §2, §4 | C# 2.4.1 | प्रतिगमन चाचण्यांनंतर pins 2.4.0 वरून हलवले; Tasks पॅकेज जोडले | `.csproj` modules 03–05 अंतर्गत फाइल्स | NuGet संच | उत्तीर्ण |
| §3 | अंतर मॅट्रिक्सच्या ओळी | उर्वरित नोंदींसह आता सर्व 36 ओळी OK | पहा [अंतर मॅट्रिक्स](#updated-gap-matrix) | यादीप्रमाणे | उत्तीर्ण |
| §4 | 3.18 तयारी तपासणी | तपासणी वास्तविक प्रतिसादाची वाट पाहते; कोणतीही assertion कमकुवत केलेली नाही | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 रन | उत्तीर्ण |
| §4 | Java आणि Rust समानता | केवळ Core Java 3.17/3.18 fixtures आणि Java 3.20 जुने-peer पोर्ट; Discover निवडीसह Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven आणि Cargo संच | उत्तीर्ण |
| §4 | होस्ट केलेल्या सेवेविषयी मर्यादा | Foundry पृष्ठांवर होस्ट केलेल्या endpoint ची revision प्रमाणित नसल्याचे नमूद आहे | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | काहीही नाही (गद्य) | पूर्ण |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | जुनी नेव्हिगेशन लेबले निवृत्त केली, URL कायम ठेवले; जीवनचक्रविषयक वाक्ये पुन्हा लिहिली | धड्यांचे README | काहीही नाही (गद्य) | पूर्ण |
| §5 | रीअलटाइम आणि साइडकार्स | "नंतर पुन्हा विचारा", "बदलल्यावर मला कळवा", "कसे चालले आहे ते सांगा" यांची एकत्र तुलना; प्रत्येकी एक अपयश trace | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | उत्तीर्ण |
| §6.4 | URL-मोड संमती | Form विरुद्ध URL मोड, अचूक गंतव्य, संमती, पूर्व-फेच नाही, निकालासाठी पुनःप्रयत्न | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | उत्तीर्ण |
| §6.6 | Discover म्हणजे विश्वास नव्हे | Registry, Server Cards, `server/discover` आणि `tools/list` तुलना केली; स्थानिक `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | उत्तीर्ण |
| §6.8 | एंटरप्राइझ ऐच्छिक अभ्यास | वापरकर्ता delegation, M2M, EMA ID-JAG, तीन audiences, फॉलबॅक | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | उत्तीर्ण |
| §6.9 | दोन replicas | वेगळ्या प्रक्रिया, सामायिक store, पुनर्वापरलेला replica, latency आणि traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | उत्तीर्ण; ACA UNVERIFIED |
| §3 | साधनाची रचना | संरचित परिणाम आणि स्कीमा सुरक्षितता | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | उत्तीर्ण |
| §3 | बीटा विस्तार | टप्प्यांची लेबले असलेली तुलना आणि एक Events ऐच्छिक अभ्यास | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | उत्तीर्ण |
| §3, §7 | Conformance गेट | निश्चित केलेले client आणि server संच; नकारात्मक नियंत्रणे; streaming/ओळख/canonical server मधील origin दुरुस्ती | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [गेटवे](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 client परिस्थिती, 37 fixture-server परिस्थिती, दोन्ही नकारात्मक नियंत्रणे आणि gateway प्रतिगमन चाचण्या | Fixture स्वच्छपणे उत्तीर्ण; धड्याच्या नमुन्यात स्पष्टपणे व्याप्ती निश्चित केलेल्या 29 मूलभूत तपासण्या कायम |
| §7 नंतर | दिनांकित दूरस्थ निरीक्षणे | जुलैचा नाकारलेला discovery probe आणि स्वतंत्रपणे निवडलेल्या legacy connection ने 2025-06-18 शी negotiation केल्याची नोंद; credentials किंवा tool calls नाहीत | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | पाच `RemoteObservationTests` 25-चाचण्यांच्या स्थलांतर संचात; केवळ स्थानिक peers आणि जतन केलेल्या frames | उत्तीर्ण; जुलैमध्ये remote समर्थन असल्याचा दावा नाही |
| §8 | व्याप्ती | प्रत्येक checklist बाबीची नोंद केली | पहा [व्याप्ती](#coverage-of-the-normative-checklist) | यादीप्रमाणे | पूर्ण |
| §0.7 | योगदानकर्त्यांसाठी मार्गदर्शन | 00–12 व्याप्ती, दिनांकित SDK तक्ता, supersession नियम | [AGENTS.md](../AGENTS.md), [बदलनोंद](../changelog.md) | काहीही नाही (गद्य) | पूर्ण |
| §10 | संच दुरुस्ती | बेअर `pytest` module 05 मधील रन फक्त module संच चालवतो | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 उत्तीर्ण | उत्तीर्ण |

## रोडमॅपमधील पूर्णतेच्या व्याख्या

| टप्पा | पूर्णतेची व्याख्या | स्थिती |
| --- | --- | --- |
| आता | शिकणाऱ्याच्या मार्गात सार्वत्रिक handshake किंवा पहिल्या-call चा दावा नाही | पूर्ण: Inspector आणि client धडे पुन्हा लिहिले; सामायिक transcript पाठवतो `tools/list` प्रथम |
| आता | keys principals मध्ये गेल्यास cache चाचणी अपयशी ठरते | पूर्ण: `test_caching.py` विभाजन आणि caller-switch चाचण्या |
| आता | CI मध्ये upstream ची अचूक आवृत्ती, revision आणि scenario नमूद आहेत; नकारात्मक fixture मुळे job अपयशी ठरते | पूर्ण: `conformance.yml` आवृत्ती, revision आणि requirement set निश्चित करते; `broken_server.py` अपयशी ठरते `sep-2575`. [GitHub Actions पुरावा](#observed-github-actions) नमूद केलेल्या revision वर |
| आता | .NET पॅचचे मूल्यांकन केले | पूर्ण: 2.4.1 चे पुनरावलोकन केले आणि पिन अद्ययावत केले |
| पुढे | दोन स्वतंत्र प्रवाह नोंदवले | पूर्ण: 3.19 वायर रेकॉर्डर |
| पुढे | क्लायंट रीस्टार्टनंतरही टास्क टिकतो; स्पष्ट संमतीशिवाय Tasks वापरले जात नाहीत | पूर्ण: `test_tasks.py` |
| पुढे | हेडर/बॉडीमधील सुसंगतता आणि ओळख सत्यापित | पूर्ण: गेटवे चाचण्या |
| पुढे | कोणत्याही चाचणीला उत्पादन क्रेडेन्शियल्सची गरज नाही | पूर्ण: फक्त स्थानिक issuers, loopback peers आणि गोठवलेला डेटा |
| नंतर | प्रत्येक सेलसाठी पुराव्यासह क्षमता मॅट्रिक्स किंवा UNVERIFIED असण्याचे कारण | पूर्ण: [क्षमता मॅट्रिक्स](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| नंतर | दिनांकित रिमोट निरीक्षणे | सार्वजनिक Learn endpoint साठी पूर्ण: [UTC दिनांकित फ्रेम्स आणि पुनरुत्पादन](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) अपेक्षेप्रमाणे असमर्थित जुलै प्रोबला 2025-06-18 च्या कॅटलॉगपासून वेगळे करा. Foundry आणि परस्परसंवादी होस्ट UNVERIFIED राहतात |
| नंतर | प्रकाशनानंतर Beta extensions आणि मार्च 2027 चे लक्ष्य पुन्हा तपासा | संक्षिप्तात आवश्यक असल्याप्रमाणे, टॅग केलेली स्थिर आवृत्ती उपलब्ध होईपर्यंत पुढे ढकलले |

### अंमलबजावणी स्वीकृतीचा मेळ

Now-टप्प्यातील सर्व्हर स्मोक गेट ही §3 मधील संपूर्ण शिफारस नव्हती. या
पाठपुराव्यात प्रसंग-जाणकार SDK क्लायंट, आवश्यक असलेले सर्व 32 क्लायंट
प्रसंग, स्वतंत्र क्लायंट CI जॉब आणि जतन केलेले परिणाम समाविष्ट आहेत. या
[अनुरूपतेच्या मर्यादा](../.github/conformance/README.md#read-the-results-with-care)
अजूनही पूर्ण-fixture कव्हरेजला अधिकृत बास्केट सर्व्हरपासून वेगळे ठेवतात, आणि
असमर्थित माहितीपर प्रसंगांना आवश्यक अपयशांपासून वेगळे ठेवतात.

पूर्वीच्या खुल्या अंमलबजावणी नोंदींचा त्यांच्या कमिट्सशी
आणि अंमलबजावणीच्या पुराव्याशी मेळ घालण्यात आला. वापरकर्त्याच्या विनंतीनुसार भाषांतराचा मागोवा
वगळला आहे, कारण भाषांतरे आपोआप तयार होतात.

## खुले निर्णय आणि पूर्वनिर्धारित पर्याय

देखभालकर्त्यांनी या पूर्वनिर्धारित पर्यायांची पुष्टी करावी.

1. **आवश्यक इंटरऑपरेबिलिटी गेट:** Python तसेच TypeScript. अधिकृत
   अनुरूपता लक्ष्य lesson 3.17 Python सर्व्हर आहे.
2. **हमी दिलेली extensions:** Apps (स्थिर) आणि Tasks (Beta). बाकी सर्व
   ऐच्छिक आहे.
3. **सशुल्क क्लाउड डिप्लॉयमेंट:** ऐच्छिक पर्याय आहे, मूल्यांकनाचा परिणाम नाही.
4. **प्रत्येक सेलसाठी हमी नाही:** Java च्या extension मर्यादा, होस्ट केलेल्या दोन
   अटी आणि Go मॉड्यूलची अनुपलब्धता क्षमता मॅट्रिक्समध्ये नमूद केली आहे.
5. **अनुरूपता पिन:** संक्षिप्तात v0.1.16 नमूद होते, जे जुलैच्या
   आवश्यकतासंचापूर्वीचे आहे. गेटमध्ये पिन केले आहे `0.2.0-alpha.12` येथे `c37eec8` सह
   `--requirements 2026-07-28`. त्याऐवजी जुलैचा संच
   समाविष्ट करणारे पहिले स्थिर प्रकाशन वापरा.

### देखभालकर्त्यांसाठी नोंदी

- TypeScript, C# आणि Rust `Auto` परत वापरतात `initialize` stdio नंतर
  `-32010`. लॅब्स या अवनतीपासून बचाव करतात; हा बचाव सराव आहे,
  स्पेकचा नियम नाही. अद्याप कोणतीही upstream समस्या नोंदवलेली नाही.
- काही lockfiles च्या URL मध्ये अंतर्गत npm प्रॉक्सी `resolved` दिसते.
- Aspire आणि Foundry नमुने अजूनही संक्रमणाद्वारे MCP ची जुनी पॅकेजेस घेतात.
- `openai==3.61.0` (upstream Dependabot पिन) बिल्ड मशीनच्या
  मिररमध्ये नव्हती; मॉड्यूल 05 ची CI इन्स्टॉल प्रक्रिया स्थानिकरीत्या पुन्हा चालवता आली नाही.
- markdownlint (ची डीफॉल्ट नियमावली) मूळ
  कमिटच्या तुलनेत ओळींच्या लांबीव्यतिरिक्त कोणतेही नवीन नियमभंग दाखवत नाही (MD013, आधीपासूनचा आधारभूत नियमभंग) आणि
  `08-BestPractices/tool-design/README.md`मधील एक MD034. तो साधा ईमेल मुद्दाम ठेवला आहे:
  `test_lesson_readme_lists_every_fixture_request` README मध्ये
  प्रत्येक fixture विनंती जशीच्या तशी आहे याची पडताळणी करतो.

## UNVERIFIED बाबी

| बाब | कारण |
| --- | --- |
| Python 3.13.17 वर स्थानिक Windows रन | स्थानिकरीत्या फक्त 3.13.14 उपलब्ध होते; निरीक्षण केलेला Linux workflow 3.13.17 साठी कॉन्फिगर केलेला आहे |
| सार्वजनिक npm आणि PyPI पुनर्स्थापना | पुनर्स्थापनेसाठी अंतर्गत मिरर वापरले |
| क्लायंट गेटमधील माहितीपर प्रसंग | अंमलात न आणलेली सात extension/प्रकाशनोत्तर प्रकरणे असमर्थित म्हणून ठेवली आहेत; जुलैसाठी त्यांचे गुणांकन केलेले नाही. आवश्यक प्रसंगांची चाचणी केली जाते |
| Inspector 2.17.0 | परस्परसंवादी ब्राउझर सत्र आवश्यक आहे |
| APIM धोरण | लागू केलेले नाही; सशुल्क गेटवे लागेल |
| ACA ची दोन प्रतिकृती असलेली तैनाती | पर्यायी सशुल्क ऐच्छिक बाब |
| वास्तविक Entra किंवा Okta, SAML, PKCE ब्राउझर प्रवाह | रचनेनुसार केवळ स्थानिक issuers |
| C कंपायलरची गरज असलेले स्थानिक Windows Rust नमुने | स्थानिक मशीनवर कंपायलर नाही; नमूद केलेल्या आवृत्तीवर त्यांचे नमुना CI जॉब्स Linux वर यशस्वी झाले |
| मॉड्यूल 10 AI Toolkit होस्ट एकत्रीकरण | त्याचा ऑफलाइन नमुना CI जॉब यशस्वी झाला; मात्र त्यातून वास्तविक AI Toolkit होस्टची चाचणी होत नाही |
| Foundry चे होस्ट केलेले revisions आणि परस्परसंवादी-होस्ट इंटरऑपरेबिलिटी | दिनांकित रिमोट निरीक्षणात फक्त सार्वजनिक Learn endpoint आणि Python SDK क्लायंटचा समावेश आहे; कोणताही tenant endpoint, वास्तविक क्रेडेन्शियल, Inspector किंवा VS Code वापरलेले नाही |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` वास्तविक peer कडून | संच थेट SDK वापरतो; कोणताही गोठवलेला peer त्या त्रुटी पाठवत नाही, म्हणून stub transport त्यांची चाचणी करतो |
| Tasks स्पेकच्या पलीकडील `ext-tasks@cc9aaac` | Beta extension बदलू शकते |
| TypeScript किंवा Rust Tasks; Rust 3.18; Python-बाहेरील subscriptions | संक्षिप्तातील आवश्यक भाषांच्या बाहेर |

## भाषांतराचा पाठपुरावा

वापरकर्त्याच्या विनंतीनुसार वगळले: भाषांतरे आपोआप तयार होतात.
भाषांतरित फाइल्स किंवा भाषांतर कॉन्फिगरेशनमध्ये कोणतेही बदल केलेले नाहीत.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->