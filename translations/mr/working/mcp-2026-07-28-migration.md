# MCP 2026&#45;07&#45;28 स्थलांतर सूची

हा धडा लक्ष्यित करतो [MCP तपशील 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**सूचीची तारीख:** 2026-12-04.
**आधाररेषा:** `752147d06c4577ba597d187625e29159ffa7b783`.
**स्थिती:** स्तर 1 स्थलांतर, स्तर 2 काढून टाकणे आणि स्तर 3 नमुन्यांचे परिणाम यांसह सूची;
संपूर्ण रिपॉझिटरी पूर्ण झाल्याचे प्रमाणपत्र नाही&#46;
स्तर 1 (स्थलांतर) परिणाम नोंदवले आहेत
[स्तर 1 चे परिणाम](#layer-1-outcomes-migration-pr)&#46; प्रत्यक्ष हटवण्याच्या नोंदी
मध्ये [काढून टाकण्याची नोंदवही](#removal-ledger) आणि
[स्तर 2 चे परिणाम](#layer-2-outcomes-removal-pr)&#46; चालवता येणारी नवीन उदाहरणे आणि
उर्वरित त्रुटींच्या नोंदी [स्तर 3 चे परिणाम](#layer-3-outcomes-feature-pr).

## व्याप्ती आणि पद्धत

रिपॉझिटरीमधील कोणतीही फाइल संपादित करण्यापूर्वी, ट्रॅक केलेल्या सर्व 13,887 पथांची यादी तयार केली&#46;
सर्व ट्रॅक केलेल्या भाषांतरांसह मजकूर फाइल्समध्ये विनंती केलेल्या पुढील
आवृत्ती, जीवनचक्र, Roots, Sampling, Logging, वाहतूक, Tasks आणि प्रगतीच्या
नमुने शोधले&#46; अवलंबित्व मॅनिफेस्टची कीवर्ड जुळण्यांपासून स्वतंत्रपणे यादी केली&#46;
सूचीत 77 मॅनिफेस्ट, इंग्रजी धड्यांच्या 160/नमुना README किंवा मॉड्यूल
Markdown नोंदी, जुन्या किंवा नवीन प्रोटोकॉल संज्ञांशी जुळणाऱ्या 156 इंग्रजी फाइल्स आणि
55 भाषा डिरेक्टरींमधील जुळणाऱ्या 2,896 भाषांतरित फाइल्स आढळल्या&#46;
या फाइल्सच्या संख्या आहेत, बिघडलेल्या नमुन्यांची संख्या नाही&#46;

शोधांमध्ये समाविष्ट होते `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, सत्र साठवण,
स्टिकी रूटिंग, `roots/list`, `list_roots`, `listRoots`, roots कॉलबॅक/बदल
सूचना, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, संसाधन सदस्यता, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, आणि क्लायंटकडून सर्व्हरकडे जाणारी प्रगती&#46;
विस्तारित संचात नोटबुक, स्क्रिप्ट, मॅनिफेस्ट आणि लॉकफाइल्सचाही समावेश होता&#46;

बहुतेक नमुने यापूर्वीच्या बदलांमध्ये आधीच पोर्ट केले आहेत&#46; एखादा शब्द जुळणे म्हणजे
जुन्या वायर वर्तनाचा पुरावा नाही&#46; उदाहरणार्थ, नकारात्मक चाचण्या काढलेला
हेडर अनुपस्थित असल्याची खात्री करतात; Apps धड्यात साधनाचे सामान्य नाव `ping`आहे; आणि Java
वापरते `initialize` की जनरेटरसाठी&#46; यांपैकी काहीही प्रोटोकॉल keep&#45;alive नाही&#46;

## अधिकृत स्रोत आणि विनंतीतील फरक

नमुन्यांचे वर्गीकरण करण्यापूर्वी वाचा&#58;

- [अंतिम बदलसूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [बहिष्कृत वैशिष्ट्यांची नोंदणी](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [रिलीज&#45;कँडिडेट ब्लॉग](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK मधील बहिष्करणे](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [अस्तित्वातील स्थलांतर धडा](../01-CoreConcepts/mcp-2026-07-28.md)
- [अंतिम आवृत्तीकरण नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [अंतिम MRTR नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks विस्तार](https://modelcontextprotocol.io/extensions/tasks)

| विनंती केलेला वैशिष्ट्य गट | पडताळलेली स्थिती आणि अंमलबजावणीचा परिणाम |
| --- | --- |
| हँडशेक, प्रोटोकॉल सत्र हेडर, प्रोटोकॉल keep&#45;alive | आधुनिक कोअरमधून काढलेले; नकारात्मक चाचण्या आणि हेतुपुरस्सर सुसंगतता दस्तऐवजीकरण ठेवा, सक्रिय शिफारस केलेला वापर नाही&#46; |
| Roots, Sampling, Logging क्षमता | बहिष्कृत, काढून टाकलेले नाही; काढून टाकण्याची सर्वात आधीची पात्रता 2027&#45;07&#45;28 रोजी किंवा त्यानंतरची आवृत्ती आहे&#46; नवीन उदाहरणांत त्यांची भर घालू नका&#46; |
| Sampling चा पर्याय | अधिकृत नोंदणी थेट provider API ची शिफारस करते&#46; MRTR मुळे अद्याप बहिष्कृत असलेल्या Sampling payload चे वितरण बदलते; Sampling हे सक्रिय, गैर&#45;बहिष्कृत वैशिष्ट्य होत नाही&#46; आधीपासूनची थेट&#45;provider उदाहरणे प्राधान्याने वापरा&#46; |
| Elicitation | MRTR वापरा&#46; अंतिम `inputRequests` मूल्यांमध्ये `method` आणि `params`असतात; RC ब्लॉगमधील कालबाह्य `type`/`schema` आकाराची नक्कल करू नका&#46; |
| Roots चा पर्याय | स्पष्ट tool arguments, resource URI किंवा server configuration वापरा&#46; अंतर्भूत Roots विनंती ही सुसंगततेसाठीची सुविधा आहे, पसंतीची नवीन रचना नाही&#46; |
| विनंती मेटाडेटा | प्रोटोकॉल आवृत्ती आणि क्लायंट क्षमता आवश्यक आहेत; क्लायंटची ओळख SHOULD आहे, MUST नाही&#46; या उदाहरणांत ओळख पाठवा&#46; ती प्रमाणीकरण नाही&#46; |
| शोध आणि HTTP रूटिंग | शोध अंमलात आणा; HTTP हेडरमध्ये पद्धत आणि प्रोटोकॉल आवृत्ती प्रतिबिंबित करा&#46; `Mcp-Name` नाव दिलेल्या ऑपरेशन्सना लागू होते, प्रत्येक RPC ला सरसकट नाही&#46; |
| परिणाम आणि कॅशे संकेत | सामान्य कोअर परिणाम वापरतात `complete`; MRTR वापरते `input_required`&#46; कॅशे करता येणाऱ्या पूर्ण झालेल्या शोध/सूची/वाचन परिणामांना आवश्यक आहे `ttlMs` आणि `cacheScope`; प्रत्येक परिणाम कॅशे करता येत नाही&#46; |
| Tasks | विस्तार यात समाविष्ट करतो `resultType: "task"`&#46; प्रत्येक प्रतिसादाला `complete`मध्ये रूपांतरित करण्याऐवजी ते कायम ठेवा&#46; get/update/cancel; काढून टाकलेली list/परिणाम ऑपरेशन्स पर्याय नाहीत&#46; |
| सूचना आणि स्ट्रीमिंग | बदलांसाठी पर्यायाने सुरू केलेल्या POST&#45;response subscriptions वापरा&#46; प्रगती सर्व्हरकडून क्लायंटकडे आणि विनंतीच्या व्याप्तीत असते&#46; स्वतंत्र GET किंवा इव्हेंट पुन्हा सादर करून/पुन्हा सुरू करण्याची सुविधा नाही&#46; |
| लॉग | stderr वरील भाषा&#45;विशिष्ट logging आणि OpenTelemetry ला प्राधान्य द्या&#46; प्रति&#45;विनंती प्रोटोकॉल logging हे अजूनही बहिष्कृत सुसंगतता&#45;वर्तन आहे, निरीक्षणक्षमतेचे नवे उदाहरण नाही&#46; |
| प्राधिकरण आणि स्कीमा | कोड रिडीम करण्यापूर्वी issuer दिलेला असल्यास त्याची पडताळणी करा; credentials issuer शी बांधा; DCR पेक्षा CIMD/पूर्वनोंदणीला प्राधान्य द्या&#46; स्थानिक संदर्भ आणि मर्यादित पडताळणीसह प्रत्यक्ष JSON Schema 2020&#45;12 समर्थन वापरा&#46; |
| शून्य&#45;जुळणीचा शाब्दिक लेखापरीक्षण | उर्वरित भाषांतरे, आवश्यक ऐतिहासिक स्थलांतर अहवाल/सूचना आणि वैध अंतर्भूत सुसंगतता payload शी विसंगत&#46; कच्च्या जुळण्या नोंदवा आणि प्रत्येक अपवादाचे वर्गीकरण करा; उपयुक्त चाचण्या हटवू नका किंवा शून्य संख्या दाखवण्यासाठी इतिहास पुन्हा लिहू नका&#46; |

बहिष्कृत वैशिष्ट्यांच्या नोंदणीतील, कोणतेही वैशिष्ट्य काढलेले नाहीत हे विधान *अंतर्गत
जीवनचक्र धोरण* बदलसूचीतील तोडणारी काढणी रद्द करत नाही&#46;
ऐतिहासिक रिलीज&#45;कँडिडेट ब्लॉग नव्हे, तर अंतिम तपशील लागू होतो&#46;

## SDK समर्थन

मोठ्या
आवृत्तीवरून प्रोटोकॉल समर्थनाचा अंदाज न बांधता रिलीज नोट्स तपासल्या&#46; समर्थनाची किमान आवृत्ती आणि रिपॉझिटरीमधील चाचणीसाठीचे/पिन केलेले लक्ष्य वेगवेगळे आहेत&#46;
यांनी आवश्यक केलेली सध्याची लक्ष्ये कायम ठेवा [AGENTS.md](../AGENTS.md), त्याऐवजी
आधीच स्थलांतरित केलेले नमुने समर्थन देणाऱ्या पहिल्या रिलीजवर उतरवू नका&#46;
स्थानिक compiler किंवा package mirror उपलब्ध नसल्यामुळे कोणताही नमुना LEGACY ठरत नाही&#46;

| SDK | रिलीज पुराव्याने निश्चित केलेले पहिले स्थिर समर्थन | रिपॉझिटरीचे विद्यमान लक्ष्य | सूचना |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | वापरा `MCPServer` आणि आधुनिक `Client`; प्रत्यक्ष discovery traffic तपासा&#46; |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) आणि त्यास अनुरूप modular packages | 2.4.0; Node adapter 2.1.2 | जुना monolithic/legacy adapter हे लक्ष्य नाही&#46; पॅकेजेसच्या adapter आवृत्त्या स्वतंत्र असतात&#46; |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Discovery/प्रति&#45;विनंती वाटाघाटीची पडताळणी करा, केवळ package references ची नाही&#46; |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | वापरा `io.modelcontextprotocol.modern`&#46; रिलीज नोट्समध्ये स्पष्ट म्हटले आहे की आधुनिक client extensions ना अद्याप समर्थन नाही&#46; |
| Spring AI | [समर्थनाची पडताळणी झालेली 2&#46;1&#46;0 आवृत्ती](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | स्पष्ट `MODERN` server configurations मध्ये उपस्थित आहे&#46; समर्थन देणारी सर्वात जुनी आवृत्ती स्वतंत्रपणे निश्चित झालेली नाही&#46; |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` एकट्याने अजूनही legacy lifecycle निवडते; स्पष्ट discovery lifecycle वापरा&#46; |
| Inspector | [सध्याची स्थिर 2&#46;17&#46;0 आवृत्ती](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | या रिलीजमध्ये सुरक्षा दुरुस्त्या आहेत&#46; जुन्या mirror default चा पर्याय वापरू नका&#46; |

## नमुना सूची आणि निर्णय

कंसातील पथांमधून समकक्ष फोल्डर्स दाखवले आहेत; अतिरिक्त न तपासलेले प्रकल्प नाहीत&#46;
`ok` म्हणजे स्थिर सूचीमध्ये प्रतिबंधित सक्रिय वापर आढळलेला नाही; अंमलबजावणी
खाली नोंदवल्याशिवाय **असत्यापित** राहते&#46; समर्थन देणारी SDK आवृत्ती म्हणजे प्रत्येक पर्यायी विस्तार लागू आहे असा
दावा नाही&#46; सामायिक चाचणी मॅनिफेस्ट त्यांच्या मालक नमुन्याचे SDK वापरतात; केवळ cloud SDK वापरणारी उदाहरणे MCP server SDK नाहीत&#46;
&#45;

| फाइल/फोल्डर | धडा | भाषा/SDK | वापरलेली वैशिष्ट्ये | स्थिती (काढलेले/बहिष्कृत/ठीक) | SDK 2026&#45;07&#45;28 ला समर्थन देते का? (होय/नाही &#43; आवृत्ती) | निर्णय (स्थलांतर / काढून टाका / जुने / ठेवा) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | सुरक्षा | TypeScript modular SDK | आधुनिक HTTP, CIMD, issuer तपासण्या, स्पष्ट DCR सुसंगतता | ठीक | होय, 2&#46;4&#46;0 | ठेवा |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | पहिला server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ठीक | होय, 2&#46;4&#46;0 / Java 2&#46;2&#46;0 सह 2&#46;1&#46;0 / 2.3.0 / 3.12.1 / 2.4.0 | ठेवा |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | क्लायंट | C#, Java, Python, Rust, TypeScript | आधुनिक discovery आणि calculator कॉल्स | ठीक | होय, 2&#46;4&#46;0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ठेवा |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | क्लायंट सूची | C#, Java, Python, TypeScript | संचांनी समाविष्ट केलेली आधुनिक क्लायंट उदाहरणे | ठीक | होय, मालक संचाची पिन केलेली आवृत्ती | ठेवा |
| `03-GettingStarted/02-client/client_example_rust.rs` | अनाथ क्लायंट सूची | Rust | Legacy `serve()` आणि नसलेला समकक्ष calculator पथ | काढले | होय, rmcp 3&#46;12&#46;1 पर्यायाला समर्थन देते | काढून टाका&#58; स्तर 2 मध्ये पूर्ण; चालवता येणाऱ्या Rust उपायाची पुनरावृत्ती |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model client | C#, Java, Python, Rust, TypeScript | थेट provider एकत्रीकरण आणि tool dispatch | ठीक | होय, मालक manifests सध्याची लक्ष्ये वापरतात | ठेवा |
| `03-GettingStarted/04-vscode/solution` | VS Code | Host configuration | स्थानिक calculator सुरू करा | ठीक | होय, संदर्भित आधुनिक servers; host समर्थन स्वतंत्र | ठेवा |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | आधुनिक स्थानिक वाहतूक | ठीक | होय, 2&#46;4&#46;0 / 2.3.0 | ठेवा |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | सध्याचा modular server, पण पॅकेजचे वर्णन कालबाह्य | ठीक | होय, 2&#46;4&#46;0 | स्थलांतर&#58; तपशीलाचे लेबल दुरुस्त करा आणि executable पडताळा&#46; **स्तर 1 मध्ये पूर्ण:** `package.json` वर्णनात आता 2026&#45;07&#45;28 म्हटले आहे; build, कच्चे stdio wire आणि Inspector 2&#46;17&#46;0 पडताळले (परिणाम पहा) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | विनंतीच्या व्याप्तीतील प्रगती आणि stateless कॉल्स | ठीक | होय, 2&#46;4&#46;0 / 2.3.0 | ठेवा |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | आधुनिक client, MODERN server, प्रगती | ठीक | होय, 2&#46;2&#46;0 / Spring AI 2.1.0 | ठेवा |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | स्पष्ट discovery, stateless HTTP | ठीक | होय, 3&#46;12&#46;1 | ठेवा |
| `03-GettingStarted/07-aitk/solution` | Toolkit assignment | Python सूची | Calculator square-root tool | ठीक | होय, संदर्भित Python 2&#46;3&#46;0 उपाय | ठेवा |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | प्रगत server | Python/TypeScript | स्कीमा आणि low&#45;level tool handlers | ठीक | होय, 2&#46;3&#46;0 / 2.4.0 | ठेवा |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | स्थानिक bearer auth | Python/TypeScript | संरक्षित आधुनिक endpoint | ठीक | होय, 2&#46;3&#46;0 / 2.4.0 | ठेवा |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT प्रयोगशाळा | JWT libraries, MCP SDK नाही | Token पडताळणीचे सराव | ठीक | सोबतच्या आधुनिक auth नमुन्यांद्वारे होय; स्वतंत्र MCP dependency नाही | ठेवा |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | व्याप्ती&#45;निश्चित प्रमाणीकरण | Python/TypeScript | JWT access tokens आणि आधुनिक tools | ठीक | होय, 2&#46;3&#46;0 / 2.4.0 | ठेवा |
| `03-GettingStarted/14-sampling/code/python` | क्लायंटच्या मालकीच्या model विनंत्या | Python | बहिष्कृत Sampling अंतर्भूत करणारे MRTR, provider callback, थेट LLM तुलना | बहिष्कृत | होय, 2&#46;3&#46;0; असमर्थित&#45;SDK अपवाद नाही | काढून टाका&#58; स्तर 2 मध्ये पूर्ण; थेट&#45;provider आणि elicitation पर्यायांचे दुवे |
| `03-GettingStarted/14-sampling/solution/python` | उत्पादन-वर्णन असाइनमेंट | Python | MRTR द्वारे तोच कालबाह्य Sampling पेलोड | कालबाह्य | Y, 2.3.0 | काढून टाका: layer 2 मध्ये केले आहे; बदलाच्या नोंदीत उपयुक्त शिकण्याचे मुद्दे कायम ठेवले आहेत |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI संसाधने, sandboxed host, app tool calls | ठीक | Y, core 2.4.0; ext-apps 2.0.4 | ठेवा; application tool name आणि काढून टाकलेला core RPC यांत फरक स्पष्ट करा |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps लाँचर | npm wrapper | child project सुरू करा | ठीक | child manifest मधून Y | ठेवा |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | बाह्य सेवेसाठी Toolbox शोध | ठीक | Y, MCP 2.3.0; live service पडताळलेली नाही | ठेवा |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | कॅल्क्युलेटर | सर्व सहा मुख्य भाषा | Tools, शोध, आधुनिक transports | ठीक | Y, सध्याचे लक्ष्य pins | ठेवा |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | सामायिक तपासण्या | C#, Node, Python | आधुनिक सकारात्मक वर्तन आणि काढलेल्या पद्धतींबाबत नकारात्मक assertions | ठीक | Y, संबंधित sample pins | बदललेल्या गोष्टींशी जोडलेल्या चाचण्याच स्थलांतरित करा/काढलेले samples; नकारात्मक assertions कायम ठेवा |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | व्यावहारिक तैनाती | C#/Aspire | आधुनिक HTTP आणि service defaults | ठीक | Y, MCP 2.4.0; infrastructure projects ला MCP dependency नाही | ठेवा |
| `04-PracticalImplementation/samples/java/containerapp` | सामग्री सुरक्षा | Java/LangChain4j | आधुनिक tool calls आणि बाह्य safety provider | ठीक | Y, आधुनिक client कॉन्फिगर केलेला; provider साठी credentials आवश्यक | ठेवा |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | व्यावहारिक servers | JavaScript, TypeScript, Python | आधुनिक tools/संसाधने/prompts | ठीक | Y, 2.4.0 / 2.3.0 | ठेवा |
| `04-PracticalImplementation/pagination` | पृष्ठांकन | Python | मर्यादित सूचीकरण आणि cursors | ठीक | Y, सामायिक Python 2.3.0 suite | ठेवा |
| `05-AdvancedTopics/samples` आणि root requirements | सामायिक प्रगत suite | Python | स्पष्ट handles, MRTR elicitation, प्रगती, थेट provider, queue transport | ठीक | Y, 2.3.0 | ठेवा; भाषांचा समावेश स्वतंत्रपणे वाढवा |
| `05-AdvancedTopics/mcp-root-contexts` | स्पष्ट context | Python सामायिक suite | स्पष्ट arguments/संसाधने आणि अधिकृत handles, Roots capability नव्हे | ठीक | Y, 2.3.0 | ठेवा: आधीच उपयुक्त पर्याय आहे |
| `05-AdvancedTopics/mcp-sampling` | थेट provider निर्मिती | Python सामायिक suite | Provider Responses API, protocol Sampling नव्हे | ठीक | Y, 2.3.0 | ठेवा: registry ने सुचवलेला पर्याय |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | आधुनिक संरक्षित server | ठीक | Y, 2.2.0 / 2.1.0 | ठेवा |
| `05-AdvancedTopics/web-search-mcp` | वेब शोध | Python सामायिक suite | Search tools आणि थेट provider calls | ठीक | Y, 2.3.0 | ठेवा |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent integration | Python/notebook | स्थानिक MCP bridge आणि cloud सीमा | ठीक | Y, सामायिक 2.3.0 pin; live service पडताळलेली नाही | ठेवा |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hosted agent | Provider/agent SDKs | बाह्य toolbox मंजुरी आणि tool शोध | ठीक | थेट MCP server SDK नाही; बाह्य protocol पडताळलेला नाही | ठेवा; सेवेच्या आवृत्तीबाबतच्या सूचना स्पष्टपणे कायम ठेवा |
| `06-CommunityContributions/samples/python` | CSV योगदान | Python | आधुनिक tools आणि मर्यादित CSV इनपुट | ठीक | Y, 2.3.0 | ठेवा |
| `07-LessonsfromEarlyAdoption/samples/python` | प्रारंभिक अवलंबन परिस्थिती | Python | आधुनिक tools आणि provider-स्वतंत्र चाचण्या | ठीक | Y, 2.3.0 | ठेवा |
| `08-BestPractices/samples/python` | सर्वोत्तम पद्धती | Python | Tool validation, मर्यादित वर्तन, आधुनिक metadata | ठीक | Y, 2.3.0 | ठेवा |
| `08-BestPractices/reliability-sidecars/python` | Reliability sidecar | Python, MCP dependency नाही | Application-स्तरीय retries आणि idempotency | ठीक | Wire SDK नाही; आधुनिक servers सोबत वापरता येते | ठेवा |
| `09-CaseStudy/docs-mcp/solution/python` | दस्तऐवज पुनर्प्राप्ती | Python | आधुनिक documentation tools आणि अभ्यास योजना | ठीक | Y, 2.3.0 | ठेवा |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor दस्तऐवज | Host कॉन्फिगरेशन | VS Code मधील बाह्य server | ठीक | बाह्य host/server चे वर्तन पडताळलेले नाही | ठेवा |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` आणि root pyproject | Workflow प्रयोगशाळा | Python | Browser/हवामान/GitHub tools, शोध, स्पष्ट मंजुरी | ठीक | Y, 2.3.0 | ठेवा |
| `11-MCPServerHandsOnLabs/solution` आणि requirements-test | डेटाबेस/RAG प्रयोगशाळा | Python | आधुनिक tools, MRTR, कालबाह्य protocol logging call | कालबाह्य | Y, 2.3.0 | log उत्सर्जन stderr कडे स्थलांतरित करा आणि त्यावर अवलंबून तपासण्या अद्ययावत करा/docs. **layer 1 मध्ये केले:** `sales_summary` logs stderr कडे, द्वारे `logging`; wire test, पाच lab READMEs आणि `VALIDATION.md` अद्ययावत (परिणाम पाहा) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` इंग्रजी धड्यांतील मजकूर | अभ्यासक्रम | दस्तऐवजीकरण आणि inline snippets | सध्याची स्पष्टीकरणे तसेच ऐतिहासिक/कालबाह्यतेचे संदर्भ | ठीक | snippets साठी संबंधित SDK तक्ता लागू करा | उरलेल्या शिफारसी स्थलांतरित करा/फक्त navigation; अचूक इशारे कायम ठेवा |
| `01-CoreConcepts/mcp-2026-07-28.md` | काय बदलले | ऐतिहासिक तुलना | जाणीवपूर्वक आधीचे/नंतरची wire उदाहरणे | ठीक | चालवता येणारा legacy sample नाही | ठेवा; कधीही हटवू नका |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | ऐतिहासिक पुरावा | दस्तऐवजीकरण | पूर्वीच्या आवृत्त्या आणि नोंदवलेल्या मर्यादा | ठीक | चालवता येणारे samples नाहीत | इतिहास ठेवा; सध्याचे परिणाम जोडा |
| `translations/**`, `translated_images/**` | निर्मित अभ्यासक्रम | निर्मित प्रती | जुन्या protocol संदर्भांसह, आधीच काढून टाकलेले इंग्रजी धडे | कालबाह्य/काढलेले संदर्भ | भाषांतरित मजकुरावरून SDK समर्थन असल्याचा निष्कर्ष काढू नका | बदललेल्या इंग्रजी स्रोतांवरून पुन्हा निर्माण होईपर्यंत जसेच्या तसे ठेवा |

या प्रारंभिक सूचीमध्ये असमर्थित SDK चे कोणतेही LEGACY samples निश्चित झालेले नाहीत.
फक्त या मशीनवर चालत नाही म्हणून आधुनिक क्षमता असलेल्या SDK वर चुकीचा legacy बॅनर लावू नका
वैशिष्ट्य समर्थनातील उणीव gap table मध्ये नोंदवा.

## काढून टाकण्याची नोंद

layer 2 मध्ये layer 1 च्या आधारातून खालील files हटवल्या जातात. खालील paths
ऐतिहासिक नोंदी आहेत; आता अस्तित्वात नसलेल्या files च्या links नाहीत. संरक्षित
what's-changed धडा आणि निर्माण केलेली भाषांतरे अपरिवर्तित आहेत.

| प्रत्यक्ष हटवलेला किंवा कायम ठेवलेला भाग | कारण | त्याऐवजी काय आहे |
| --- | --- | --- |
| हटवा `03-GettingStarted/02-client/client_example_rust.rs` | जुना lifecycle; चालवता येणाऱ्या आधुनिक Rust client ची पुनरावृत्ती असून स्वतंत्र manifest/test entry नाही; अस्तित्वात नसलेल्या शेजारच्या server चा संदर्भ आहे | [आधुनिक Rust उपाय](../03-GettingStarted/02-client/solution/rust/README.md); client धड्यात ती link कायम ठेवून पर्यायाची नोंद जोडली आहे |
| हटवा `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport आधुनिक आहे, पण Sampling अजूनही कालबाह्य आहे; थेट-provider तुलना आधीच्या generation शिकवणीची पुनरावृत्ती करते | [थेट-provider model clients](../03-GettingStarted/03-llm-client/README.md), [थेट निर्मिती](../05-AdvancedTopics/mcp-sampling/README.md), आणि [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| हटवा `03-GettingStarted/14-sampling/solution/README.md` आणि `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | उत्पादन असाइनमेंटमध्ये त्याच कालबाह्य capability ची पुनरावृत्ती आहे आणि हटवलेल्या provider helper वर अवलंबून आहे | [धड्यातील पर्यायाची नोंद](../03-GettingStarted/14-sampling/README.md); पुनरावृत्तीची असाइनमेंट किंवा भविष्यातील तुटलेली sample link नाही |
| यामधील tutorial विभाग आणि snippets काढा `03-GettingStarted/14-sampling/README.md` | जुन्या मजकुरात MRTR मुळे Sampling वर्तमानकाळातील झाले असे चुकीचे दाखवले होते | सध्याच्या ठिकाणी थेट-provider/आधुनिक elicitation आणि अधिकृत कालबाह्यता/changelog links असलेली छोटी पर्यायी नोंद |
| हटवा `03-GettingStarted/tests/python/test_sampling.py`; capability पासून स्वतंत्र संरक्षण तपासण्याच पर्याय म्हणून ठेवा | Sample-विशिष्ट catalog/provider तपासण्यांसाठी आता संबंधित sample नाही; असंबंधित continuation protection हटवल्यास coverage कमी होईल | [फक्त चाचणीसाठी elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regressions](../../../03-GettingStarted/tests/python/test_mrtr.py), आणि विद्यमान [थेट-provider चाचण्या](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` प्रमाणित subject चे binding कायम ठेवतात |
| स्वतंत्र Roots/Module 05 मधील Sampling धड्याच्या folder ची नावे | हटवण्याचे उमेदवार नाहीत: आशयात आधीच स्पष्ट context शिकवले आहे/थेट APIs | सध्याचे पर्याय कायम ठेवा आणि कालबाह्यतेच्या सूचना स्पष्ट करा |
| नावाचा Apps application tool `ping` | काढून टाकलेला core RPC नाही; सामान्य `tools/call` नावे application द्वारे ठरवली जातात | Apps कार्यक्षमता ठेवा; गोंधळ टाळण्यासाठी गरज असल्यासच स्पष्ट करा किंवा नाव बदला |

एकूण 15 files काढल्या: Rust listing, lesson-14 मधील 13 code/documentation
files आणि Sampling test file. धड्याचा मार्ग लहान नोंद म्हणून कायम आहे.
SDK आवृत्त्या बदललेल्या नाहीत; दोन कालबाह्य manifests काढणे म्हणजे आवृत्ती वाढवणे नव्हे.

येणाऱ्या navigation दुरुस्त्यांमध्ये root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, client आणि advanced-server धडे, Apps
navigation, सामायिक Python test documentation आणि सध्याची `changelog.md`
entry समाविष्ट आहे. ऐतिहासिक changelog/audit path मधील उल्लेख इतिहास म्हणून आहेत; सक्रिय
links किंवा सूचना नाहीत. `.github/samples.json` आता यापैकी कोणतेही नोंदवत नाही
काढलेला sample; documentation snippet तपासण्या आता पर्यायी नोंदीत Python fences अपेक्षित धरत नाहीत
आणि CI selection regressions निवृत्त roots नाकारतात.

Continuation ची अखंडता, expiry, request/caller binding आणि तंतोतंत replay
वास्तविक SDK elicitation द्वारे तपासले जातात. फक्त चाचणीसाठी असलेला fixture हा
नवा gap sample, production approval system किंवा layer 3 चा पर्याय नाही.

## अभ्यासक्रमाचा नकाशा

भाषा म्हणजे चालवता येणारा स्रोत किंवा दाखवलेले snippets; भाषांतरे नव्हेत.
Module 03 मध्ये सामान्यतः Python, TypeScript, C#, Java आणि Rust असतात; त्याचा JavaScript
calculator देखील प्रथम श्रेणीचे उदाहरण आहे. Module 05 मुख्यतः Python, तसेच Java
OAuth आणि Python/C# hosted agents यांचा समावेश करतो. खालील भाषांची अनुपस्थिती म्हणजे SDK मधील बिघाड नव्हे.

| Module/धडा | संकल्पना | भाषा किंवा स्वरूप |
| --- | --- | --- |
| 00 परिचय; शब्दकोश | Hosts, clients, servers, संज्ञावली | संकल्पनात्मक |
| 01 मूलभूत संकल्पना; काय बदलले | Tools/संसाधने/prompts, metadata, शोध, ऐतिहासिक diff | Python, JavaScript, C#, Java snippets; स्थलांतर आकृत्या |
| 02 सुरक्षा; सुरक्षा नियंत्रणे; सर्वोत्तम पद्धती आणि झटपट संदर्भ पाने | अधिकृततेच्या सीमा, prompt injection, विश्वास, scopes | संकल्पना, TypeScript CIMD sample |
| 02 Azure Content Safety आणि अंमलबजावणी मार्गदर्शक | Provider सुरक्षा सीमा | व्यावहारिक samples शी जोडलेल्या संकल्पना |
| 03.01 पहिला server | Tools आणि transports | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | शोध, tool सूचीकरण/वापर | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Client-नियंत्रित थेट provider integration | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host कॉन्फिगरेशन | JSON आणि चालवता येणाऱ्या server links |
| 03.05 Stdio | स्थानिक process transport, stderr शिस्त | Python, TypeScript, C# |
| 03.06 HTTP streaming | Stateless HTTP, request-scoped progress | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/model प्रयोग | Python असाइनमेंट आणि host मार्गदर्शन |
| 03.08 चाचणी | Wire assertions आणि provider mocks | सामायिक Python, Node, C#, Java, Rust suites |
| 03.09 तैनाती | Stateless तैनाती आणि authorization | संकल्पनात्मक |
| 03.10 प्रगत | कमी-स्तरीय tools आणि validation | Python, TypeScript |
| 03.11 साधे auth | Bearer/JWT access tokens, scopes | Python, TypeScript |
| 03.12 Hosts | Host-विशिष्ट कॉन्फिगरेशन | JSON आणि मार्गदर्शन |
| 03.13 Inspector | Tool शोध, अंमलबजावणी, debugging | Inspector commands |
| 03.14 Sampling चा पर्यायी धडा | थेट-provider आणि elicitation संदर्भ; layer 2 मध्ये कालबाह्य tutorial काढले | फक्त संदर्भ; चालवता येणारा Sampling demo नाही |
| 03.15 Apps | UI resource, tools, sandboxed host | फक्त TypeScript |
| 03.16 Foundry Toolbox | बाह्य toolbox tools | Python; cloud आवश्यक |
| 03.17 Stateless core | शोध, metadata, स्पष्ट handles, round-robin listeners, खाजगी cache hints | Python, TypeScript, C# |
| 03.18 बहु-फेरी इनपुट | Elicitation, वापरकर्ता निर्णय, संरक्षित state, retry IDs, replay मर्यादा | Python, TypeScript, C# |
| 03 कॅल्क्युलेटर | Tool implementations, errors, आधुनिक wire तपासण्या | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 व्यावहारिक अंमलबजावणी; पृष्ठांकन | Tools/संसाधने/prompts, सामग्री सुरक्षा, तैनाती, पृष्ठांकन | Python, TypeScript, JavaScript, C#, Java; Python मध्ये पृष्ठांकन |
| 05.01 Integration | Provider सीमा | सामायिक Python |
| 05.02 Multimodal | प्रकारबद्ध प्रतिमा/ऑडिओ/मजकूर सामग्री | सामायिक Python |
| 05.03 OAuth | OAuth-संरक्षित आधुनिक MCP | Java/Spring AI |
| 05.04 स्पष्ट context | अनुमतिप्राप्त arguments, resource URIs, कालबाह्य होणारे handles | सामायिक Python |
| 05.05 Routing | Application routing; header मार्गदर्शन | सामायिक Python; चालवता येणारा header gateway नाही |
| 05.06 थेट निर्मिती | थेट provider API, budgets, failure handling | सामायिक Python |
| 05.07 स्केलिंग | प्रतिकृती आणि अनुप्रयोगाची स्थिती | संकल्पनात्मक; चालवता येणारे राउंड-रॉबिन उदाहरण नाही |
| 05.08 सुरक्षा | प्रत्येक ऑपरेशनसाठी अधिकृतता | Python दुवे आणि मार्गदर्शन |
| 05.09 वेब शोध | प्रदाता-समर्थित साधने | Python |
| 05.10 रिअल-टाइम स्ट्रीमिंग | मर्यादित प्रगती/रद्दीकरण | सामायिक Python; चालवता येणारे सदस्यता उदाहरण नाही |
| 05.11 रिअल-टाइम शोध | संदर्भ-जाणिवेच्या क्वेरी | सामायिक Python |
| 05.12 Entra | ओळख आणि अधिकृतता | मार्गदर्शन; क्लाउडची सीमा |
| 05.13 Foundry एजंट एकत्रीकरण | MCP ब्रिज आणि प्रदाता विलगीकरण | Python/नोटबुक |
| 05.14 संदर्भ अभियांत्रिकी | संदर्भ बजेट आणि पुनर्प्राप्ती | सामायिक Python |
| 05.15 सानुकूल वाहतूक | प्रत्यक्ष MCP संदेश वाहून नेणारी इन-प्रोसेस रांग | Python |
| 05.16 प्रोटोकॉल वैशिष्ट्ये | शोध, MRTR elicitation, प्रगती, कॅशे संकेत | सामायिक Python |
| 05.17 विरोधी एजंट | सामायिक साधने, परस्परविरोधी विचारभूमिका | सामायिक Python |
| 05.18 होस्ट केलेला एजंट | टूलबॉक्स शोध, मंजुरी, साधन शोध | Python, C#; क्लाउड आवश्यक |
| 06 समुदाय | योगदान रचना आणि मर्यादित CSV साधने | Python |
| 07 प्रारंभिक अवलंबन; Microsoft सर्व्हर | परिस्थितीतील तडजोडी आणि होस्ट/सेवा सीमा | Python परिस्थिती आणि संकल्पनात्मक मार्गदर्शन |
| 08 सर्वोत्तम पद्धती; विश्वसनीयता साइडकार | प्रमाणीकरण, पुनर्प्रयत्न, idempotency, रद्दीकरण | Python |
| 09 केस स्टडी अनुक्रमणिका | उत्पादन नमुने आणि सूचना | संकल्पनात्मक |
| 09 Azure DevOps/YouTube | बाह्य ऑटोमेशन आणि लेखन-मंजुरी | संकल्पनात्मक/बाह्य |
| 09 API Management | API-ते-साधन गेटवे | बाह्य/क्लाउड मार्गदर्शन |
| 09 Docs MCP, परिस्थिती 1-3 | पुनर्प्राप्ती, अभ्यास योजना, संपादक एकत्रीकरण | Python आणि होस्ट कॉन्फिगरेशन |
| 09 Publora | दूरस्थ प्रकाशन आणि अधिकृतता | बाह्य सेवा मार्गदर्शन |
| 09 प्रवास एजंट | एजंट ऑर्केस्ट्रेशन | बाह्य नमुना मार्गदर्शन |
| 10 प्रयोगशाळा 1 | मॉडेल आणि होस्ट | टूलकिट कॉन्फिगरेशन |
| 10 प्रयोगशाळा 2 | ब्राउझर साधने आणि मॉडेल क्लायंट | Python |
| 10 प्रयोगशाळा 3 | हवामान सर्व्हर आणि Inspector | Python |
| 10 प्रयोगशाळा 4 | अधिकृत GitHub/VS Code ऑटोमेशन | Python |
| 11.00 परिचय | डेटाबेस एकत्रीकरण | Python सामायिक रिटेल सोल्यूशन |
| 11.01 आर्किटेक्चर | रिपॉझिटरी/प्रदाता सीमा | Python सामायिक रिटेल सोल्यूशन |
| 11.02 सुरक्षा | स्टोअर अधिकृतता आणि टेनन्सी | Python सामायिक रिटेल सोल्यूशन |
| 11.03 सेटअप | अवलंबित्वे आणि स्थानिक सेवा | Python, SQL, कंटेनर |
| 11.04 डेटाबेस | स्कीमा, पंक्ती सुरक्षा, व्हेक्टर | SQL |
| 11.05 MCP सर्व्हर | आधुनिक जीवनचक्र आणि MRTR | Python |
| 11.06 साधने | मर्यादित रिटेल क्वेरी | Python |
| 11.07 सिमॅंटिक शोध | एम्बेडिंग सीमा आणि पुनर्प्राप्ती | Python, PostgreSQL/pgvector |
| 11.08 चाचणी | प्रोटोकॉल आणि डेटाबेस एकत्रीकरण | Python |
| 11.09 VS Code | स्थानिक होस्ट कॉन्फिगरेशन | JSON |
| 11.10 तैनाती | संरक्षित दूरस्थ सीमा | मार्गदर्शन; स्थानिक नमुना stdio वापरतो |
| 11.11 मॉनिटरिंग | अनुप्रयोग लॉग आणि मेट्रिक्स | Python; प्रोटोकॉल लॉगिंगसाठी स्थलांतर आवश्यक |
| 11.12 सर्वोत्तम पद्धती | अधिकृतता, अपयश हाताळणी, ऑपरेशन्स | Python सामायिक सोल्यूशन |
| 12 साधने; 12.01 Copilot अॅप | होस्ट सेटअप आणि साधन मंजुरी | कॉन्फिगरेशन आणि मार्गदर्शन |

## उणीवांचे विश्लेषण

P1 म्हणजे मुख्य सर्व्हर/क्लायंटची अचूकता आणि काढून टाकलेल्या शिकवणीची जागा घेणे.
P2 म्हणजे पर्यायी विस्तार, ऑपरेशनल सखोलता आणि अतिरिक्त भाषा-समानता.
P3 म्हणजे पूरक अध्यापन. प्रस्तावित मार्ग अस्तित्वात येईपर्यंत ते दुवे नाहीत.
संपूर्ण रिपॉझिटरीच्या स्रोत-शोधात चालवता येणारा असा स्पष्ट `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`किंवा JSON Schema `2020-12` सराव आढळला नाही.
SDK मध्ये अप्रत्यक्ष समर्थन असणे म्हणजे धड्यात त्या वैशिष्ट्याचा सराव असणे नव्हे.

| संकल्पना | सध्या समाविष्ट आहे? (कुठे) | उणीव | प्रस्तावित नमुना | लक्ष्य मॉड्यूल | भाषा | प्राधान्य (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| स्थितीविरहित विनंत्या आणि स्पष्ट हँडल | [03.17](../03-GettingStarted/17-stateless-core/README.md), स्तर 3 मध्ये जोडले | तीन भाषांसाठी पूर्ण; वितरित स्थिती-जतन व्याप्तीबाहेर आहे | सामायिक अनुप्रयोग स्टोअर, स्पष्ट basket हँडल, दोन लिसनर, affinity नाही | 03 | Python, TypeScript, C# | P1 |
| शोध आणि आवृत्ती निवड | [03.17](../03-GettingStarted/17-stateless-core/README.md), स्तर 3 मध्ये जोडले | तीन भाषांसाठी पूर्ण; Python च्या अचूक आवृत्त्या CI मध्ये पडताळल्या | प्रत्यक्ष STDIO शोध, असमर्थित प्रारंभिक आवृत्तीच्या त्रुटी, HTTP पुनर्प्राप्ती, फक्त आधुनिक SDK क्लायंट | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), स्तर 3 मध्ये जोडले | तीन भाषांसाठी पूर्ण; Python च्या अचूक आवृत्त्या CI मध्ये पडताळल्या | असंवेदनशील वापरकर्ता इनपुट, स्वीकारणे/नकार देणे/रद्द करणे, संरक्षित स्थिती, अचूक प्रतिध्वनी आणि नवीन IDs | 03 | Python, TypeScript, C# | P1 |
| Roots ची जागा घेणे | [03.17](../03-GettingStarted/17-stateless-core/README.md), स्तर 3 मध्ये जोडले | तीन भाषांसाठी पूर्ण | सामान्य आर्ग्युमेंट म्हणून allowlist केलेल्या दस्तऐवज-कळा; मनमानी पथ किंवा Roots क्षमता नाही | 03 | Python, TypeScript, C# | P1 |
| Sampling ची जागा घेणे | 03.03 मध्ये थेट प्रदाता क्लायंट; 05.06 मध्ये निर्मिती; [पर्यायी नोंद](../03-GettingStarted/14-sampling/README.md) | पुन्हा वापर आणि नवीन क्रॉस-लँग्वेज वापरकर्ता-इनपुट/संदर्भ दुव्यांद्वारे पूर्ण | Sampling payload चे दुबार नमुना नाही; MRTR मुळे Sampling पुन्हा समर्थित होत नाही | 03 आणि 05 | विद्यमान Python, TypeScript, C#, Java, Rust क्लायंट | P1 |
| बदल सूचना-सदस्यता | प्रोटोकॉल स्ट्रीमिंग/धड्यांमधील गद्य | चालवता येणारा opt-in stream, acknowledgement, notification tagging, disconnect cleanup नाही | `mcp-subscriptions` | 05 | Python, TypeScript, C# स्रोत पडताळणीनंतर | P2 |
| Tasks विस्तार | मुख्य संकल्पना आणि स्थलांतर धड्यातील गद्य | चालवता येणारे टिकाऊ task/मिळवा/अद्ययावत करा/रद्द करा जीवनचक्र नाही | `mcp-tasks` स्पष्ट विस्तार वाटाघाटी आणि अंतिम त्रुटींसह | 05 | Python, TypeScript, C# स्रोत पडताळणीनंतर; Java 2.2 आधुनिक क्लायंट विस्तारातील उणीव निश्चित | P2 |
| MCP Apps | चालवता येणारा TypeScript सर्व्हर/03.15 मधील होस्ट | Python/C# समता आणि होस्ट मॅट्रिक्स | दुसरी TypeScript प्रत न बनवता विद्यमान धडा वाढवा | 03.15 | Python, C# फक्त विस्तार SDK API पडताळल्यास | P2 |
| कॅशे व्याप्ती आणि रूटिंग हेडर | [03.17](../03-GettingStarted/17-stateless-core/README.md) गेटवे आणि वायर तपासण्या | हेडर सुसंगतता/खाजगी शून्य-TTL संकेत समाविष्ट; कॅशे-हिट विलगीकरण अद्याप पुढे ढकलले | कॅशे अंमलबजावणी किंवा कॅशे पुनर्वापराची चाचणी केल्याचा दावा नाही | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry आणि stderr | stderr लॉगर आणि मॉनिटरिंगविषयक गद्य | ट्रेस-संदर्भ प्रसाराचा सराव नाही; रिटेल अजूनही नापसंत प्रोटोकॉल लॉग तयार करते | `mcp-observability`, स्पष्ट `_meta` संदर्भ आणि stderr कॅप्चर | 05 | Python, TypeScript, C# स्रोत पडताळणीनंतर | P2 |
| अधिकृतता अधिक मजबूत करणे | TypeScript CIMD नमुना आणि issuer चाचण्या | अतिरिक्त भाषा-समता; बाह्य auth सेवा तपासलेली आहे असे गृहीत धरता येत नाही | दुसरा धडा बनवण्याऐवजी विद्यमान auth धडा वाढवा | 02 | Python, C# पडताळलेल्या auth SDK समर्थनानंतर | P2 |
| संपूर्ण JSON Schema 2020-12 | नेहमीचे तयार केलेले स्कीमा | केंद्रित `$defs`/`$ref`/composition आणि non-object आउटपुटचे प्रात्यक्षिक नाही | `mcp-json-schema` फक्त स्थानिक संदर्भ-निराकरण आणि validation मर्यादांसह | 05 | Python, TypeScript, C# स्रोत पडताळणीनंतर | P2 |
| स्थलांतरापूर्वी/नंतर | संरक्षित 01 बदल काय धडा | चालवता येणारा बाजूबाजूचा स्थलांतर diff नाही | पर्यायी उदाहरणे सिद्ध झाल्यावर विद्यमान धड्यात टिपांसह diff जोडा | 01 | आधी Python; जुन्या शिफारसी पुन्हा आणू नका | P3 |

## पडताळणी योजना आणि पुरावे

**सूचीकरण पूर्ण:** सर्व tracked फाइल्सचे स्कॅन, SDK manifests, इंग्रजी विषय नकाशा,
अधिकृत specification तुलना आणि release-note समर्थन तपासण्या.
**स्तर 1 अंमलबजावणीचे पुरावे:** यामध्ये नोंदवले
[स्तर 1 चे निष्कर्ष](#layer-1-outcomes-migration-pr). स्तर 1 मध्ये न बदललेले नमुने पुन्हा चालवले गेले नाहीत, आणि रिपॉझिटरीतील मागील चाचणी-दावे ताजे
पुरावे नाहीत.
प्रारंभिक वातावरण तपासणीत फक्त Windows Store Python launcher आढळला; PATH वर

Node
npm/Java/Maven/Rust आदेश नव्हते, आणि .NET launcher ने स्थापित/SDK नसल्याचे कळवले. Python सूचीकरणाचा प्रयत्न Python प्रक्रिया सुरू करू शकला नाही आणि
थांबवण्यात आला; पूर्ण झालेले सूचीकरण त्याऐवजी PowerShell
चा वापर करून केले./ठोस साधन-अभाव आढळल्यानंतर सामायिक मशीन सेटिंग्ज न बदलता स्वतंत्रपणे साधने उपलब्ध करून देण्याचा प्रयत्न करा.
अनुपलब्ध runtime ला sandbox ला दोष देऊ नका किंवा नमुन्याला LEGACY असे चुकीचे लेबल लावू नका.
बदललेल्या प्रत्येक
नवीन नमुन्यासाठी नोंदवा: अचूक SDK

runtime, build/चाचणी आदेश,/exit code, प्रोटोकॉल/आवृत्ती त्रुटी, विनंती मेटाडेटा,
, कॅशे संकेत,/उघड केलेली वैशिष्ट्ये, आणि Inspector 2.17.0 चा निकाल. नापसंत सूचना आल्यास अपयशी ठरवा. `resultType`कच्च्या HTTP साठी आवश्यक हेडर आणि प्रोटोकॉल सत्र-स्थिती नसल्याची पडताळणी करा.
फक्त चाचण्यांमध्ये प्रदाता सीमा mock करा; प्रत्यक्ष प्रदात्याच्या तपासण्या स्वतंत्रपणे नोंदवा.
पडताळणीसाठी सुरू केलेली प्रत्येक प्रक्रिया बंद करा.
इंग्रजी आणि अनुवादांमध्ये स्थानिक दुव्यांचे लक्ष्य आणि fragment पडताळा; आधीपासूनच्या अनुवादित त्रुटी आणि नव्या प्रतिगमनांमध्ये फरक करा. अनुवाद फाइल्स
हाताने दुरुस्त करता येत नाहीत. बाह्य दुव्यांची उपलब्धता ही स्वतंत्र नेटवर्क

तपासणी आहे; फक्त syntax तपासणारा Markdown grep हा दुवे तपासणारा पर्याय नाही.
कोणताही वर्ग तपासायचा बाकी किंवा अपयशी असताना तुटलेले दुवे शून्य असल्याचा दावा करू नका.
स्तर 1 चे निष्कर्ष
स्थलांतर PR
तारीख: 2026-12-04. शाखा

## केलेले बदल (मार्ग)

बदल `leestott-migrate-samples-mcp-2026-07-28`.

### कारण

| लॉग | Python द्वारे | stderr |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` ऐवजी `sales_summary row_count=<n>` Protocol Logging क्षमता 2026-07-28 रोजी नापसंत झाली; SDK helper ने `logging` (बेसलाइन रनमध्ये 4 सूचना दिल्या) चाचणी सर्व्हरच्या प्रवेशबिंदूमधील कॉल `ctx.session.send_log_message` | stderr ओळ वायर चाचणीत दिसेल अशी करा `MCPDeprecationWarning` (fixture stderr पकडते;) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | कोणतेही नसल्याची खात्री करते `logging.basicConfig(level=logging.INFO)` अगदी | stderr ओळीची खात्री करते, आणि पुन्हा प्रयत्नात log notification पाठवली जात नाही याची खात्री करते |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` प्रोटोकॉल log notification येते या दाव्याची जागा घेते `test_wire_mrtr_and_stderr_logging` धड्यातील मजकूर आता ऑपरेटर लॉग stderr वर जातात आणि प्रोटोकॉल log notification पाठवल्या जात नाहीत असे सांगतो; `notifications/message` एक `io.modelcontextprotocol/logLevel: info`pytest आदेश | इंग्रजी धडे कोडशी सुसंगत ठेवा |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | अद्ययावत पंक्ती आणि "2026-12-04 पुनर्पडताळणी" उपविभाग `08-Testing` फरक आणि पुरावे नोंदवा `-W error` 2026-07-28 असे सांगते | 2025-11-25 होते |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | जुने लेबल; कोड आधीपासून वापरत होता | सह |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` नवीन "December 4, 2026" नोंद (महत्त्वाच्या बदलांसाठी रिपॉझिटरीची पद्धत) | SDK आवृत्ती अद्ययावत करणे `serveStdio` काहीही नाही. प्रत्येक manifest आधीच AGENTS.md मधील लक्ष्य आवृत्त्यांशी जुळते `legacy: "reject"` |
| `changelog.md` | Python | 2.3.0, Node adapter 2.1.2 सह TypeScript 2.4.0, net10.0 वरील C |

### 2.4.0, Java SDK

2.2.0 आणि Spring AI 2.1.0, (3.12.1, Inspector 2.17.0 `mcp`
. वरील SDK तक्त्यातील किमान समर्थित आवृत्त्या स्वतंत्रपणे नोंदवल्या आहेत आणि काहीही downgrade केलेले नाही.# प्रवेशबिंदू पडताळले
स्थिर पुनरावलोकन; बदल आवश्यक नाही `rmcp` क्षेत्र)पुरावा
निकाल

### TypeScript (JavaScript क्लायंट)

| 2026-07-28 ला पिन केले | आधुनिक; बदल नाही | TypeScript |
| --- | --- | --- |
| JavaScript stdio सर्व्हर/आधुनिक; बदल नाही | `versionNegotiation` TypeScript | JavaScript HTTP सर्व्हर |
| प्रति-विनंती वाहतूक/आधुनिक; बदल नाही | `serveStdio(..., { legacy: "reject" })` | C |
| प्रत्येक क्लायंट सेट करतो/; HTTP सर्व्हर वापरतात | `createMcpHandler` आधुनिक; बदल नाही | Java |
| प्रत्येक import आहे# | ; Spring AI सर्व्हर निवडतात `McpClientOptions { ProtocolVersion = "2026-07-28" }`आधुनिक; बदल नाही `WithHttpTransport(o => o.Stateless = true)` | Rust stdio सर्व्हर |
| ते कॉल करतात | पण override करतात `io.modelcontextprotocol.modern.*`फक्त असे. rmcp 3.12.1 मध्ये `MODERN` | उत्तरे |
| , पूर्ण inline सह पहिली विनंती स्वीकारते (`01-first-server/solution/rust`, `samples/rust`) | , आणि नाकारते `.serve(stdio())` कारण `supported_protocol_versions()` हँडशेक नसलेली आवृत्ती सापडत नाही. सूचीकरणातील सूचना `[V_2026_07_28]` क्लायंट बाजूला लागू होते. `serve_server_with_ct_inner` स्रोत वाचनानुसार आधुनिक; `server/discover`अंमलबजावणीद्वारे अपडताळलेले `_meta`Rust toolchain उपलब्ध करून दिलेले नाही; Rust फाइल बदललेली नाही `initialize` प्राथमिकता `negotiate_protocol_version` नोंद `serve()` मार्गदर्शन | होस्ट **कार्यान्वित** (नमुना) |
| Python `docs_client.py` | डीफॉल्ट आहे `PROTOCOL_VERSION` प्रत्यक्ष `send_discover`; `--legacy-server` स्पष्ट बाह्य endpoint साठीच ऐच्छिक आहे; stderr वर सूचना दाखवते आणि bundled demo साठी नाकारले जाते | जाणीवपूर्वक ठेवलेला सुसंगतता पर्याय; बदल नाही |
| Python `ClientSession(*streams)` मध्ये `05-AdvancedTopics/samples/queue_transport.py` | यासह चालवले `python -W error`: शोधात 2026-07-28 सूचीबद्ध होते, `tools/list` आणि `tools/call` यशस्वी होते, exit 0 | आधुनिक; बदल नाही |
| अनाथ `client_example_rust.rs`, lesson-14 Sampling folders | बदलले नाही | काढून टाकण्याच्या स्तराचा भाग |

### पडताळणीचे पुरावे

होस्ट रनटाइम्स एका विलग सत्र फोल्डरमध्ये उपलब्ध करून दिले; कोणतेही सामायिक
पर्यावरण बदलले नाही. Python 3.13.17 (अधिकृत NuGet पॅकेज), Node 26.14.0
(अधिकृताशी पडताळलेला SHA-256 `SHASUMS256.txt`) आणि npm 11.21.3.

| तपासणी | आदेश (दिलेल्या निर्देशिकेतून) | निकाल |
| --- | --- | --- |
| दुरुस्तीपूर्वीचा Labs बेसलाइन | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` मध्ये `11-MCPServerHandsOnLabs/solution` | 39 उत्तीर्ण, 1 वगळलेली, 4 `MCPDeprecationWarning` कडून `server.py:99` |
| फिल्टर जुन्या कोडला पकडतो | जुना कोड वापरून तोच आदेश `server.py` पुनर्स्थापित | 4 अयशस्वी |
| दुरुस्तीनंतरचे Labs | तोच आदेश | 39 उत्तीर्ण, 1 वगळलेली, कोणतीही सूचना नाही (अंतिम रन 2026-12-04 16:42 UTC) |
| Labs स्थापना आणि संकलन (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | तुटलेल्या requirements नाहीत; exit 0 |
| TypeScript stdio बिल्ड | `npm ci` नंतर `npm run build` मध्ये `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio वायर | stdio वरील कच्चे JSON-RPC | `server/discover` परत करते `resultType: "complete"` सह `supportedVersions: ["2026-07-28"]`; `tools/list` आणि `tools/call` यशस्वी होतात; `ping` आणि `initialize` -32601 परत करतात; stdout मध्ये फक्त JSON-RPC असते |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` आणि `tools/call` | यशस्वी |
| Queue transport नमुना | `python -W error queue_transport.py` मध्ये `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` बदललेल्या 7 Markdown फायलींवर, base शी तुलना करून | आधी आणि नंतर 351 निष्कर्ष; कोणतेही नवे निष्कर्ष नाहीत (सर्व आधीपासूनचे, प्रामुख्याने MD013/MD022/जुन्या नोंदींमधील MD032 `changelog.md` नोंदी) |
| स्थानिक दुवे आणि fragments | बदललेल्या 7 Markdown फायलींवरील स्क्रिप्ट | 80 स्थानिक दुवे तपासले, 0 गहाळ, 0 चुकीचे fragments |

### अपडताळलेले घटक आणि अडथळे

- **Labs डेटाबेस चाचण्या.** एक चाचणी वगळली जाते, कारण `TEST_DATABASE_URL` सेट केलेले नाही. थेट PostgreSQL/pgvector उपलब्ध नव्हते.
- **स्थानिक `httpx2` पिन.** `requirements-test.txt` 2.17.0 पिन करते; उपलब्ध असलेला एकमेव index (कालबाह्य Microsoft पॅकेज प्रॉक्सी) कमाल 2.16.2 पर्यंतच उपलब्ध आहे आणि `files.pythonhosted.org` या होस्टवरून TLS handshake अयशस्वी होते. स्थानिक Labs suite 2.16.2 सह चालवली. TLS वगळणारे कोणतेही flags किंवा जागतिक installs वापरले नाहीत. **समन्वयकाने कळवलेले Upstream CI अद्यतन:** [layer 1 Linux Labs job](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) अचूक आवृत्ती स्थापित केली `mcp==2.3.0` आणि `httpx2==2.17.0`; `python -m pytest -q` परत केले `39 passed, 1 skipped in 3.00s` येथे `2026-12-04T16:51:34.6614726Z`. यामुळे CI मधील अचूक-पिन offline Labs अंमलबजावणीची समस्या सुटते; स्थानिक mirror ची मर्यादा नाही.
- **Labs server साठी Inspector.** या बदलासाठी पुन्हा चालवले नाही; आधी नोंदवलेला रन येथे आहे `VALIDATION.md`. stdio वायर चाचणी तेच वर्तन तपासते.
- **Inspector वेब मोड.** Inspector 2.17.0 मध्ये डीफॉल्टने legacy protocol era निवडला जातो, त्यामुळे आधुनिक-प्रोटोकॉल-मात्र servers विरुद्धचे तात्पुरते CLI runs नाकारले जातात, जोपर्यंत `--protocol-era modern` दिलेला नसतो. विद्यमान `npm run inspector` scripts आणि READMEs बदलले नाहीत; वापरकर्ते UI मध्ये आधुनिक era निवडतात. केवळ निरीक्षण म्हणून नोंदवले.
- **TypeScript stdio आवृत्ती पिन करणे.** `serveStdio` पहिल्या विनंतीच्या आवृत्तीशी connection पिन करते. पहिली विनंती म्हणून अवैध `protocolVersion` दिल्यास -32022 परत करते; मात्र वैध पहिल्या विनंतीनंतर वेगळी आवृत्ती नाकारली जात नाही. हे TypeScript SDK 2.4.0 migration note शी सुसंगत आहे आणि नमुन्यातील दोष नाही.
- **layer 1 मध्ये अंमलात आणले नाही:** Java, C# आणि Rust नमुने (JDK नाही/Maven, .NET SDK किंवा Rust toolchain उपलब्ध करून दिले नाहीत; आणि त्या कोडपैकी काहीही बदलले नाही), तसेच layer 1 ने न हाताळलेले नमुना suites. यांना समर्थनातील उणिवा किंवा LEGACY स्थिती समजू नका.
- **रेपॉझिटरी दुव्यांची बेसलाइन (समन्वयकाने कळवलेली).** 8,375 ट्रॅक केलेल्या Markdown फायली आणि 36,470 स्थानिक-लक्ष्य संभाव्य नोंदी तपासल्या; inline-code मधील 56 चुकीचे सकारात्मक निष्कर्ष वगळले. गहाळ स्थानिक लक्ष्ये: इंग्रजी 0, व्युत्पन्न भाषांतरे 2,413 (उदाहरणार्थ `translations/ar/01-CoreConcepts/README.md:71` ते `./mcp-2026-07-28-release-candidate.md`, आणि `translations/ar/02-Security/README.md:492` ते `./mcp-security-best-practices-2025.md`). हे या कामापूर्वीपासून आहेत आणि हाताने संपादित करता येत नाहीत. बाह्य HTTP दुवे (54,630 occurrences) आणि fragments असलेले 973 दुवे तपासले नाहीत, त्यामुळे संपूर्ण रेपॉझिटरीसाठी “एकही तुटलेला दुवा नाही” असा दावा केला जात नाही.

### वर्गीकृत grep अपवाद

अक्षरशः शून्य-मॅच grep जाणूनबुजून तयार केलेला नाही. संरक्षित migration lesson बाहेरील उर्वरित आढळलेले संदर्भ असे आहेत:
संरक्षित migration lesson बाहेरील संदर्भ:

- नकारात्मक assertions, ज्यात `Mcp-Session-Id` अनुपस्थित आहे: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, तसेच Java आणि Rust चाचण्या.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ज्यात असे assert केले आहे की `ping` आणि `logging/setLevel` नाकारले जातात.
- ऐतिहासिक किंवा स्पष्टीकरणात्मक `2025-11-25` मधील मजकूर `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` आणि `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` आणि `03-GettingStarted/tests/python/test_sampling.py` layer 1 मध्ये होते; दोन्ही layer 2 मध्ये काढून टाकले.
- सर्व `translations/` सामग्री, जी संपादित करण्याऐवजी पुन्हा तयार केली जाते.

### भाषांतर पुन्हा तयार करणे आवश्यक असलेल्या इंग्रजी फायली

फक्त Markdown चे भाषांतर केले आहे. `translations/` बदलले नाही.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

नॉन-Markdown बदल (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) आणि हा कामाचा अहवाल पुन्हा तयार करण्याची गरज नाही.

## Layer 2 चे परिणाम (काढून टाकण्याचा PR)

दिनांक: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` येथे
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

हा [काढून टाकण्याचा लेखाजोखा](#removal-ledger) प्रत्येक प्रत्यक्ष हटवलेली गोष्ट आणि तिचे
पर्याय नोंदवतो. SDK bump, नवीन अभ्यासक्रम नमुना किंवा हाताने केलेले भाषांतर संपादन नाही.

### काढून टाकण्याच्या पडताळणीचे पुरावे

स्थानिक runtime: विलग CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, आणि httpx2 **2.16.2**.
Provider ची आवृत्ती निदानासाठीचा पर्याय आहे; रेपॉझिटरीतील
OpenAI 3.61.0 पिन नाही; खालील मर्यादा पहा. कोणतेही manifest downgrade केले नाही.
Node 26.14.0 cache केलेला Inspector 2.17.0 launcher थेट चालवतो;
`MCP_CATALOG_PATH` वापरकर्त्याच्या home ऐवजी सत्रातील artifacts पुरते मर्यादित.
खालील सर्व आदेश, अन्यथा नमूद नसेल तर, रेपॉझिटरीच्या root मधून चालवले.

| तपासणी | आदेश किंवा पुरावा | निकाल |
| --- | --- | --- |
| लक्ष्यित पुढील चाचण्या/auth regressions | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20s मध्ये 11 उत्तीर्ण; कोणत्याही सूचना नाहीत |
| उरलेला Module 03 Python suite | तेच warning flags, `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72s मध्ये 47 उत्तीर्ण; प्रत्यक्ष SDK stdio/HTTP, direct-provider सीमा mocked, कोणत्याही सूचना नाहीत |
| Collection, dependencies, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 संकलित; तुटलेल्या requirements नाहीत; exit 0 |
| Suite निवड आणि registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 उत्तीर्ण; 30 executable suite roots निवडले; निवृत्त नमुना root नाही |
| विद्यमान सध्याचा MRTR पर्याय | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, सात tools, resource/prompt चे परिणाम, `beginner brief about weather`, तीन निरीक्षणे |
| Inspector, फक्त चाचणीसाठीचा fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; पुन्हा चालवा `--method tools/call --tool-name list_records` | सूची दाखवते `record` आणि `list_records`; रिकामी सूची परत करते, `isError: false`; exit 0 |
| Inspector, उरलेला MRTR server | तोच `tools/list` आदेश, यासह `05-AdvancedTopics/samples/advanced_server.py` | सध्याची सात tools; exit 0. SDK client चाचण्यांनी interactive elicitation तपासले/या CLI call ने नाही |
| सर्व इंग्रजी स्थानिक दुवे आणि anchors | फक्त-वाचन `md_link_audit.py --english` layer 1 सत्रातील; या सत्रात JSON अहवालासह | 177 इंग्रजी Markdown फायली, 1,696 स्थानिक दुवे, 0 गहाळ लक्ष्ये, 0 चुकीचे fragments; 1,061 बाह्य दुवे आणले नाहीत |
| संपूर्ण रेपॉझिटरीतील स्थानिक लक्ष्ये | समन्वयकाचे inline/संदर्भासाठीचे PowerShell audit, हटवलेल्या फायली stage केल्यानंतर | 8,372 Markdown फायली, 36,370 स्थानिक destination संभाव्य नोंदी, इंग्रजीतील गहाळ 0; व्युत्पन्न भाषांतरांमध्ये 2,468 गहाळ |
| संरक्षित फायली आणि हटवलेल्या गोष्टी | `git diff --cached --exit-code` भाषांतरे, भाषांतरित प्रतिमा, what's-changed lesson आणि दोन्ही Module 05 पर्यायी lessons यांसाठी; हटवलेल्या सर्व paths चे filesystem अस्तित्व तपासले | संरक्षित सामग्री अपरिवर्तित; हटवलेली लक्ष्ये अनुपस्थित |

कायम ठेवलेले कव्हरेज: अंतरिम `input_required` आणि पूर्ण झालेले परिणाम, शोध,
cache hints, असमर्थित आवृत्तीच्या चुका, elicitation capability नसणे,
छेडछाड केलेली/कालबाह्य स्थिती, बदललेले arguments, चुकीच्या tool चा पुनर्वापर, authenticated
subject binding, स्वीकारलेले/नाकारलेले/रद्द केलेले input आणि एकसारखा replay.
कच्च्या authorization retries आता नवीन JSON-RPC IDs वापरतात. विद्यमान नकारात्मक
काढून टाकलेल्या headers साठीच्या wire assertions/methods अबाधित आहेत.

### काढून टाकण्याच्या उर्वरित मर्यादा

- **Markdown lint स्वच्छ नाही.** डीफॉल्ट `markdownlint-cli2` दहा
  बदललेल्या Markdown फायलींवर 757 निष्कर्ष दाखवतो, layer 1 च्या
  base वरील 747 च्या तुलनेत. फक्त MD013 (80-column ओळीची लांबी) जोडलेल्या ओळींमध्ये दिसते; प्रामुख्याने
  आवश्यक inventory/पुरावा तक्त्यांमध्ये; लांबीव्यतिरिक्त नियमांचे कोणतेही नवे उल्लंघन नाही.
  रेपॉझिटरीमध्ये वाजवी लांबी अपेक्षित आहे, कठोर मर्यादा नाही. विद्यमान
  स्वरूपन या काढून टाकण्याच्या स्तरात पुन्हा लिहिले नाही.
- **स्थानिक dependencies चा अचूक संच: अपडताळलेला.** कॉन्फिगर केलेल्या package proxy मध्ये
  OpenAI फक्त 3.60.0 पर्यंत उपलब्ध आहे, त्यामुळे बदल न केलेली
  `openai==3.61.0` आवश्यकता स्थापित होत नाही. थेट PyPI कडे
  `files.pythonhosted.org`TLS handshake अयशस्वी होते. 47 चाचण्यांच्या रनमध्ये निदानासाठी OpenAI 3.60.0 वापरले;
  त्यातून provider ची अचूक पिन सिद्ध होत नाही. असुरक्षित TLS override,
  सामायिक मशीनची setting किंवा रेपॉझिटरीतील पिन बदल वापरला नाही.
- **व्युत्पन्न भाषांतरे पुन्हा तयार करणे आवश्यक.** 2,468 गहाळ स्थानिक
  लक्ष्यांमध्ये 2,413 लक्ष्यांची बेसलाइन आणि **55 नवीन कालबाह्य दुवे**:
  `translations/<language>/03-GettingStarted/02-client/README.md` अजूनही दुवा देतात
  कडे `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  इंग्रजी client source आता चालवता येणाऱ्या solution कडे निर्देश करते. पुन्हा तयार करा
  सर्व 55 समकक्ष फाइल्स; हाताने संपादित करू नका किंवा खोटा code shim ठेवू नका.
- **दुव्यांची व्याप्ती.** संपूर्ण रेपॉझिटरीचे regex audit त्यातील 54,491
  बाह्य-दुवा संभाव्य नोंदी आणत नाही किंवा fragments असलेल्या 981 संभाव्य नोंदींची पडताळणी करत नाही.
  स्वतंत्र इंग्रजी audit स्थानिक Markdown fragments तपासतो; सर्व
  भाषांतरित anchors किंवा पूर्णपणे render केलेली site नाही. संभाव्य नोंदींची संख्या
  प्रारंभिक audit पेक्षा वेगळी आहे, कारण inline-code मधील चुकीचे सकारात्मक निष्कर्ष आधीच वगळले जातात.
  हे इंग्रजीतील तुटलेल्या स्थानिक संदर्भांची संख्या शून्य असल्याचे दर्शवते; संपूर्ण रेपॉझिटरीत शून्य असल्याचे नाही.
- **बदललेले नाहीत असे नमुना runtimes.** Rust, Java आणि C# स्थानिक पातळीवर चालवले नाहीत;
  संबंधित SDK स्थापित नाही आणि त्यांचा source बदललेला नाही.
  थेट provider calls आणि cloud authorization अद्याप **अपडताळलेले** विनाच
  credentials. नवीन fixture फक्त चाचणीसाठी आहे; तो तैनात करता येणारा नवीन lesson नाही.
- **शून्य grep असल्याचा दावा जाणूनबुजून केलेला नाही.** काढून टाकलेल्या वैशिष्ट्यांचे उल्लेख
  नकारात्मक चाचण्या, ऐतिहासिक नोंदी, अवमूल्यनाची स्पष्टीकरणे,
  संरक्षित what's-changed धडा, अपरिवर्तनीय भाषांतरे आणि Apps
  टूलचे नाव यांत कायम आहेत. सक्रिय lesson-14 Sampling अंमलबजावण्या हटवल्या आहेत; नावे
  शून्य संख्या कृत्रिमरीत्या निर्माण करण्यासाठी लपवलेली नाहीत.

### layer 2 पुन्हा निर्माण करण्यासाठीचे इंग्रजी स्रोत

खाली नमूद केलेल्या जनरेट केलेल्या भाषांमध्ये हे बदललेले इंग्रजी स्रोत पुन्हा निर्माण करा
खाली; अनुवादित फाइल्स हाताने संपादित करू नका:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

या हटवलेल्या स्रोतांच्या जुन्या जनरेट केलेल्या समकक्ष नोंदी जुळवा किंवा काढा
भाषांतर कार्यप्रवाहाद्वारे:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

हा कार्यरत अहवाल आणि Markdown नसलेल्या fixture/कॉन्फिगरेशन/चाचणी फाइल्सना
भाषांतर पुन्हा निर्माण करण्याची गरज नाही. अस्तित्वात असलेले जनरेट केलेले दुवे जुने राहू शकतात
तो कार्यप्रवाह चालवेपर्यंत; या PR मध्ये ते दुरुस्त केल्याचा आभास दिलेला नाही.

### भाषांतर स्वच्छतेची विनंती: अडथळा

पुढील टप्प्यात जुन्या भाषांतरित फाइल्स हटवण्याची विनंती करण्यात आली. ट्रॅक केलेल्या मार्गांची तपासणी
आढळली **खरोखर अनाथ झालेल्या 165 भाषांतरित फाइल्स**: हटवलेल्या इंग्रजीमधील तीन
वरील README मार्गांना सर्व 55 जनरेट केलेल्या भाषांमध्ये समकक्ष फाइल्स आहेत.
भाषांतरित lesson-14 च्या 55 मूळ README फाइल्सना अजूनही इंग्रजी स्रोत आहे (आता
बदललेली नोंद)तसेच, जुन्या Rust
दुव्यांचा समावेश असलेल्या 55 क्लायंट धड्यांनाही. या 110 फाइल्स पुन्हा निर्माण करणे आवश्यक आहे; संपूर्ण फाइल हटवणे नव्हे.

दस्तऐवजीकरण केलेला Co-op Translator कार्यप्रवाह या शाखेत उपलब्ध नाही:
`.github/workflows/` यात फक्त `samples-ci.yml`आहे. रिपॉझिटरीच्या सक्रिय
कार्यप्रवाह यादीत भाषांतर/स्वच्छतेचा कार्यप्रवाहही नाही. परिणामी,
स्वयंचलित स्वच्छता चालवता आली नाही. जनरेट केलेल्या फाइल्स हाताने संपादित केल्या नाहीत किंवा
हटवण्याच्या स्क्रिप्टचा पर्यायी उपाय वापरला नाही. रिपॉझिटरीच्या देखभालकर्त्यांनी मंजूर केलेली भाषांतर प्रक्रिया पुन्हा सुरू करणे आवश्यक आहे, जेणेकरून
165 अनाथ फाइल्स जुळवता येतील आणि प्रभावित स्रोत पुन्हा
निर्माण करता येतील; हे घडल्याचा दावा हा PR करत नाही.

## layer 3 चे परिणाम (feature PR)

दिनांक: 2026-12-04. नवीन नमुन्यांमध्ये पहिल्या समर्थनाच्या किमान आवृत्त्यांवर डाउनग्रेड करण्याऐवजी रिपॉझिटरीमधील विद्यमान target pins वापरले आहेत. जनरेट केलेली भाषांतरे संपादित केलेली नाहीत.
—

### स्टेटलेस कोअर नमुना

जोडला [03.17](../03-GettingStarted/17-stateless-core/README.md) Python सह,
TypeScript आणि C# सर्व्हर आणि SDK क्लायंट. दोन स्वतंत्र HTTP लिसनर मर्यादित in-process store सामायिक करतात; तिसरा लिसनर round-robin पद्धतीने फॉरवर्ड करतो.
हे वेगवेगळ्या लिसनरमधील handles सिद्ध करते; वेगवेगळ्या processes मधील टिकाऊ storage नव्हे.
सर्व लिसनर फक्त loopback वर उपलब्ध आहेत. शिकवण्यासाठी दिलेली सार्वजनिक credentials खऱ्या
authentication साठी नाहीत, आणि
कधीही मालक पुरवत नाही. `clientInfo` —

| अंमलबजावणी | नवीन pins | बिल्ड/चालवण्याचा पुरावा | Inspector 2.17.0, आधुनिक STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17 वर पाच चाचण्या उत्तीर्ण; `-W error`; स्थानिक httpx2 आवृत्ती 2.16.2 होती, त्यामुळे अचूक-pin HTTP पडताळणी **असत्यापित** | `tools/list` आणि `tools/call create_basket` त्याच निदानात्मक वातावरणात उत्तीर्ण |
| TypeScript | मॉड्युलर क्लायंट/सर्व्हर/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; Node 26.14.0 वर पाच चाचण्या उत्तीर्ण | `tools/list` आणि `tools/call create_basket` उत्तीर्ण |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 बिल्ड: शून्य चेतावण्या/त्रुटी; पाच चाचण्या उत्तीर्ण | `tools/list` आणि `tools/call create_basket` उत्तीर्ण |

प्रत्येक भाषेच्या README मध्ये कमांड्स आहेत. सामान्य standard-library चाचणी ड्रायव्हर
प्रत्यक्ष SDK अंमलबजावण्या चालवतो आणि SDK-क्लायंटचा प्रत्यक्ष HTTP
वाहतूक नोंदवतो. तो शोध, प्रत्येक विनंतीवरील मेटाडेटा, जुळणारे रूटिंग
हेडर्स, `complete`, खाजगी/शून्य-TTL tool-list hints, स्थिर tool क्रम,
असमर्थित आवृत्ती (`-32022`), मेटाडेटा नसणे (`-32602`), नामांकित-header
विसंगती (`-32020`), replicas मधील पुढील विनंती, चुकीच्या-मालकाची विनंती नाकारणे, परवानगी नसलेल्या
दस्तऐवज कीज, idempotent additions आणि स्थानिक HTTP boundary नाकारणे यांची पडताळणी करतो.
नवीन STDIO processes स्वतंत्रपणे सुरुवातीच्या आवृत्ती नाकारण्याची चाचणी घेतात.

परीक्षणात TypeScript gateway मधील एक बग आढळला, जो चाचणी recorder च्या
header normalization मुळे लपला होता. थेट chunked विनंत्यांमध्ये दुरुस्तीपूर्वी HTTP 500 पुन्हा दिसला.
आता gateway येणारा `Transfer-Encoding` header
यासोबत `Content-Length` काढून टाकतो आणि buffered body फॉरवर्ड करतो `fetch`.
सामायिक cross-replica चाचणी प्रत्यक्ष chunked creation आणि continuation
विनंत्या recorder शिवाय तिन्ही gateways मधून थेट पाठवते.

कॉन्फिगर केलेल्या proxy मुळे Python चे exact-pin restore अयशस्वी झाले; ते
httpx2 2.16.2 वर थांबते. PyPI कडे केलेल्या सुरक्षित retry मध्ये 2.17.0 सापडले, पण files.pythonhosted.org शी TLS
handshake अयशस्वी झाले. Pins कमी केले नाहीत आणि TLS पडताळणी बंद
केली नाही. खाली नोंदवल्याप्रमाणे exact-pin CI नंतर उत्तीर्ण झाले. Inspector च्या C# shutdown logs
मध्ये त्याच्या स्वयंचलित subscription चे cancellation समाविष्ट आहे; commands शून्य exit code देतात.
ही अवमूल्यनाची चेतावणी नाही किंवा तपासलेला subscriptions धडा नाही.

### अनेक फेऱ्यांचा नमुना

जोडला [03.18](../03-GettingStarted/18-multi-round-trip/README.md) त्याच तीन
भाषांमध्ये, त्याच SDK/आणि runtime pins सह. read-only `preview_note` tool
संवेदनशील नसलेला शैलीविषयक पर्याय विचारतो. Python/आणि TypeScript स्पष्ट retries दाखवतात;
C# SDK चा input handler वापरतो. सर्व क्लायंट निर्णयाची वाट पाहतात.

| अंमलबजावणी | स्थितीचे संरक्षण आणि capability हाताळणी | बिल्ड/चालवण्याचा पुरावा | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, यादृच्छिक key, कॉलर/विनंतीशी binding, दहा-मिनिटांचा TTL; स्पष्ट form-capability gate | पाच चाचण्या उत्तीर्ण; `-W error`; स्थानिक httpx2 2.16.2 असल्याने अचूक 2.17.0 पडताळणी **असत्यापित** | आधुनिक STDIO discovery आणि `tools/list` उत्तीर्ण |
| TypeScript | SDK signed codec, यादृच्छिक key, कॉलर/method शी binding, तपासलेला tool/topic, TTL; SDK प्रत्येक नवीन input विनंतीवर gate लावते | बिल्ड उत्तीर्ण; पाच चाचण्या उत्तीर्ण | आधुनिक STDIO discovery आणि `tools/list` उत्तीर्ण |
| C# | तात्पुरते, वेळ-मर्यादित डेटा संरक्षण; कॉलर/method/tool/topic शी binding; स्पष्ट capability अपवाद | बिल्ड: शून्य चेतावण्या/त्रुटी; पाच चाचण्या उत्तीर्ण | आधुनिक STDIO discovery आणि `tools/list` उत्तीर्ण |

व्याप्तीत raw `input_required` आणि `complete` परिणाम, अनुपस्थित/फक्त-URL
form capability, पुन्हा विचारताना capability तपासणी, स्वीकार/नकार/रद्द करणे, अवैध
शैली, उत्तर नसणे, बदललेली स्थिती, कालबाह्यता, वेगळा कॉलर/topic, आणि
read-only preview ची सुरक्षित replay यांचा समावेश आहे. प्रत्यक्ष SDK क्लायंटची STDIO आणि HTTP वर चाचणी केली जाते, ज्यात नकार
आणि/रद्द करणे/अपरिचित input यांचा समावेश आहे. नोंदवलेली HTTP
वाहतूक नवीन retry IDs, स्थितीचा अचूक प्रतिध्वनी, न बदललेले arguments,
`inputResponses`, form capabilities, metadata आणि routing headers सिद्ध करते.
Inspector च्या चाचण्यांतून फक्त discovery सिद्ध होते, **नव्हे** परस्परसंवादी पूर्णता.

Python आणि C# प्रत्येक tool call वर form capability नसल्यास नकार देतात. TypeScript
नवीन input विनंतीला gate लावते; आधीच्या उत्तरानंतरचा पूर्ण परिणाम
आणखी एक input capability तपासणी मागत नाही. कोणतीही भाषा स्थितीची अखंडता
एकदाच वापर होण्याची अंमलबजावणी मानत नाही. TypeScript tokens encrypted नसून signed आहेत. सर्व keys
process-पुरते आहेत; production identity, टिकाऊ nonce store, वितरित
key service किंवा बाह्य provider तपासल्याचा दावा नाही.

### उर्वरित त्रुटी आणि पडताळणीच्या मर्यादा

- P1 अंमलबजावणी आणि प्राथमिक भाषांमधील समानता उपलब्ध आहे. Python मधील अचूक
  dependency ची अंमलबजावणी ही स्थानिक वातावरणातील अडचण आहे, SDK मधील त्रुटी नाही;
  दोन्ही नवीन Python नमुन्यांसाठी exact-pin Linux CI नंतर उत्तीर्ण झाले.
  layer 2 च्या Linux CI ने स्वतंत्रपणे mcp 2.3.0 इन्स्टॉल केले आणि 47 सामायिक चाचण्या उत्तीर्ण केल्या
  ([चालवा 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  हा या नवीन नमुन्यांचा किंवा httpx2 2.17.0 चा पुरावा नाही.
- P2 subscriptions, Tasks, OpenTelemetry propagation, प्रगत JSON Schema
  चाचण्या, cache-hit isolation आणि अतिरिक्त Apps/auth भाषांमधील समानता
  पुढे ढकलली आहे. विद्यमान TypeScript Apps/आणि CIMD उदाहरणांची पुनरावृत्ती केलेली नाही.
  Java 2.2 मधील modern-client extension ची मर्यादा ही स्वतंत्रपणे
  नोंदवलेली release-note त्रुटी आहे; असमर्थित SDK बद्दल कोणतेही नवीन दावे अनुमानाने केलेले नाहीत.
- दोन्ही नमुना-समूह विद्यमान sample CI यंत्रणेत नोंदणीकृत आहेत. सामायिक
  ड्रायव्हरमधील बदल सर्व सहा नमुने निवडतात; धड्यानुसारच्या चाचण्या संबंधित
  तीन भाषांतील पर्याय निवडतात. selector suite मधील 53 चाचण्या उत्तीर्ण आहेत.
- सर्व आठ नवीन README फाइल्स markdownlint-cli2 0.24.2 सह MD013 बंद ठेवून उत्तीर्ण होतात
  कारण या रिपॉझिटरीत ओळींची कठोर मर्यादा लागू नाही. Dependencies चे
  `node_modules` दस्तऐवजीकरण वगळले आहे.
- इंग्रजीतील स्थानिक targets आणि heading fragments यांची बाह्य URLs आणि जनरेट केलेल्या भाषांतरांपासून स्वतंत्रपणे तपासणी केली आहे. स्टेज केलेल्या स्रोतांच्या तपासणीत
  185 इंग्रजी फाइल्स आणि 1,748 स्थानिक दुवे तपासले: शून्य लक्ष्ये गायब आणि शून्य चुकीचे
  fragments; 1,087 बाह्य दुवे fetch केले नाहीत. बाह्य HTTP उपलब्धता आणि
  जनरेट केलेल्या भाषांतरांची दुरुस्ती
  असत्यापित **आहे** येथे; layer-2 स्वच्छतेचा
  अडथळा कायम आहे. संपूर्ण रिपॉझिटरीत तुटलेले दुवे शून्य असल्याचा दावा केलेला नाही.
- वारंवार केलेल्या tracked-file pattern तपासणीत अजूनही ऐतिहासिक स्पष्टीकरणे,
  नकारात्मक चाचण्या, विद्यमान compatibility मजकूर आणि जनरेट केलेली भाषांतरे आढळतात.
  नवीन सर्व्हर हटवलेल्या operations ची अंमलबजावणी करत नाहीत; सामायिक ड्रायव्हरमधील अनुपस्थितीच्या
  assertions हेतुपुरस्सर आहेत. शून्य जुळणारे परिणाम कृत्रिमरीत्या
  निर्माण करण्यासाठी ऐतिहासिक नोंदी पुसलेल्या नाहीत.

### सुरक्षा विषयक पुढील काम

प्रलंबित मुद्द्यांच्या वर्गीकरणात सुरक्षा दोष नोंदवणारा कोणताही सामान्य खुला मुद्दा आढळला नाही.
Dependabot alerts 1599/1601 मध्ये `python-dotenv==1.2.1` Python मधील
model-client आणि scoped-auth उपाय ओळखले आहेत. एका स्वतंत्र commit मध्ये दोन्ही 1.2.2 वर pin केले आहेत,
ही खालीलसाठीची पहिली दुरुस्त केलेली आवृत्ती आहे:
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
model-client वरील सहा लक्ष्यित/auth चाचण्या warnings ना errors मानून उत्तीर्ण झाल्या.
हे नमुने dotenv फाइल्स लोड करतात; advisory मध्ये प्रभावित rewrite APIs
वापरल्याचे आढळले नाही, त्यामुळे नमुना exploit करता येतो असा दावा केलेला नाही.

थेट GitHub तपासणीनुसार 1599/1601 अजूनही खुले आहेत; ही दुरुस्ती default
शाखेत पोहोचून पुन्हा scan होईपर्यंत. 1602/1603 alerts आता दुरुस्त झाले आहेत; lesson-14
मधील बदल main मध्ये पोहोचला; 1310 आधीच दुरुस्त आहे. कोणतेही alerts हाताने dismiss केलेले नाहीत.

अंतिम npm restore मध्ये दोन transitive `cross-spawn` advisories देखील आढळले,
दोन्ही नवीन TypeScript lockfiles मध्ये: गंभीर
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
आणि उच्च-तीव्रतेचे [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
दोन्हींचा परिणाम resolve केलेल्या 7.0.6 वर होतो आणि 7.1.0 मध्ये त्यांची दुरुस्ती आहे. नमुना क्लायंट
मनमानी commands स्वीकारण्याऐवजी निश्चित executables सुरू करतात; dependency मधील निष्कर्ष म्हणजे
नमुन्यावर प्रत्यक्ष exploit सिद्ध झाल्याचा दावा नाही.

कॉन्फिगर केलेल्या npm mirror मध्ये 7.1.0 उपलब्ध नाही आणि थेट npm registry शी TLS अयशस्वी झाले.
विद्यमान lesson-3.05 पद्धतीनुसार, दोन्ही नवीन manifests आता
`cross-spawn` अपरिवर्तनीय commit वरील upstream 7.1.0 release archive वापरून override करतात
`515dc55a97592a3d96745b8ed47d084baff00f1f`. annotated release tag GitHub द्वारे तपासला;
त्याची tag GPG-verified नाही. npm ने lock entries आणि SHA-512 integrity values तयार केले, आणि
archive ची पडताळणी `npm ci` केली. `npm ls cross-spawn`
प्रत्येक नमुन्यात फक्त 7.1.0 असल्याचे दाखवते. दोन्ही builds आणि TypeScript च्या सर्व दहा चाचण्या
पुन्हा उत्तीर्ण झाल्या. MCP SDK pins बदललेले नाहीत.

त्यानंतरचा `npm audit --json` कॉन्फिगर केलेल्या audit
proxy वर HTTP 429 देऊन अयशस्वी झाला. त्या rate limit नंतर दुसऱ्या नमुन्याचा duplicate audit करण्याचा प्रयत्न केला नाही.
म्हणून नवीन पूर्ण npm audit **असत्यापित**, आहे; शून्य vulnerabilities असल्याचा
दावा नाही. दोन विशिष्ट advisory ranges आणि दुरुस्त केलेली upstream आवृत्ती
GitHub द्वारे स्वतंत्रपणे पडताळली.

### feature PR उघडल्यानंतरचा CI पुरावा

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
वेगळ्या cross-spawn follow-up पूर्वीच्या revision वर यशस्वीरीत्या `271314b463f09e460101b68ab10130c1373491f5`,
पूर्ण झाला. नवीन नमुन्यांच्या सर्व सहा jobs उत्तीर्ण झाल्या.
Python stateless job ने `145239511138` इन्स्टॉल केले `httpx2==2.17.0` आणि उत्तीर्ण केले
5.978s मध्ये पाच चाचण्या; MRTR job ने `145239511018` तीच अचूक pin इन्स्टॉल केली आणि
9.536s मध्ये पाच चाचण्या उत्तीर्ण केल्या. यामुळे त्या अपरिवर्तित Python स्रोतांसाठी अचूक-pin अंमलबजावणी निश्चित होते; स्थानिक mirror ची मर्यादा लपवलेली नाही.
—
सामायिक Python job ने `145239515462` dotenv 1.2.2 इन्स्टॉल केले आणि 47 चाचण्या उत्तीर्ण केल्या.
यानंतरचे फक्त dependency-संबंधित TypeScript बदल स्थानिकरीत्या पुन्हा build आणि test केले;
हा आधीचा CI run त्यांच्या अंतिम lockfiles चा पुरावा नाही.

### layer 3 पुन्हा निर्माण करण्यासाठीचे इंग्रजी स्रोत

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

कार्यरत अहवाल आणि कोड/कॉन्फिगरेशन/चाचणी फाइल्सना भाषांतराची आवश्यकता नाही.
काढून टाकण्याचा स्तर PR 1353 द्वारे आधीच मर्ज झाला आहे; फीचर PR rebase न करता किंवा त्या हटवण्या पुन्हा समाविष्ट न करता main ला लक्ष्य करतो.
rebase न करता किंवा त्या हटवण्या पुन्हा समाविष्ट न करता.

## PR चे विभाजन आणि भाषांतराची पुनर्निर्मिती

1. `chore(samples): migrate to MCP spec 2026-07-28`: ही यादी, उर्वरित
   स्थलांतरणे, अवलंबून असलेल्या चाचण्या/दस्तऐवज आणि प्रत्यक्ष प्रमाणीकरणाचे पुरावे.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: मंजूर व्याप्तीतील
   हटवण्या, पर्यायी नोंदी, दुवे आणि चाचणी संच नोंदणी; कारणे नमूद करा.
3. `feat(samples): add MCP 2026-07-28 samples`: प्रथम P1 नमुने, प्रत्येक
   नवीन नमुन्यासाठी एक कमिट, चालवता येण्याजोगी भाषा-समानता, त्यानंतर केवळ समर्थित आणि पडताळलेल्या बाबींसाठी P2.

प्रत्येक PR मध्ये संबंधित तक्ते, प्रत्यक्ष आवृत्तीतील बदल (यांसह
"none" जर पिन केलेल्या आवृत्त्या आधीच जुळत असतील), अंमलबजावणीचे पुरावे, न सुटलेली तफावत आणि
भाषांतराची पुनर्निर्मिती आवश्यक असलेल्या अचूक इंग्रजी फाइल्स समाविष्ट असल्या पाहिजेत.
नंतरचे PR आधीच्या स्तरावर अवलंबून असतात;
काढून टाकण्याच्या स्तराचे पुनरावलोकन होण्यापूर्वी नवीन मजकूर समाविष्ट करू नका. कोणताही PR आपोआप मर्ज करू नका.

स्तर 1 ची प्रत्यक्ष इंग्रजी-स्रोतांची यादी येथे आहे
[स्तर 1 चे निष्कर्ष](#english-files-needing-translation-regeneration); स्तर 2 ची
यादी येथे आहे [स्तर 2 चे निष्कर्ष](#english-sources-for-layer-2-regeneration).
स्तर 3 ने स्वतःची `git diff --name-only` यादी जोडली पाहिजे. त्यांच्याशी जुळणाऱ्या निर्माण केलेल्या
भाषा आहेत: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

या स्नॅपशॉटपूर्वीच्या इंग्रजी स्थलांतरांसाठीही पुनर्निर्मिती आवश्यक असू शकते:
जुळणाऱ्या 2,896 भाषांतरांमध्ये अद्याप प्रोटोकॉलशी संबंधित संज्ञा आहेत. ही संख्या
यादीतील सूचक आहे; त्या सर्व भाषांतरांमध्ये चुका आहेत याचा पुरावा नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->