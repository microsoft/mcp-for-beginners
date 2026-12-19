# Java स्थलांतर कार्ड

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP पीअरला 2025-11-25 आवृत्तीवरून पुढील आवृत्तीवर नेण्यासाठी हे कार्ड वापरा:
2026-07-28. यात फक्त मुख्य वैशिष्ट्यांची समतुल्यता समाविष्ट आहे; विस्तारांसाठीचे सराव यात नाहीत.

## लायब्ररी निवडा

- **अधिकृत SDK.** MCP Java SDK 2.2.0 वापरा (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API येथे आहे `io.modelcontextprotocol.modern.server` (एंट्री
  पॉइंटमध्ये `McpServer`) आणि `io.modelcontextprotocol.modern.client` (एंट्री पॉइंटमध्ये
  `McpClient`). जुने `io.modelcontextprotocol.server` आणि
  `io.modelcontextprotocol.client` पॅकेजेस बदललेली नाहीत आणि अजूनही पुढील आवृत्त्यांशी संवाद साधतात:
  जुन्या आवृत्त्या. पॅकेज निवडून तुम्ही प्रोटोकॉल निवडता. पाहा
  [2.2.0 रिलीझ नोट्स](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  आणि
  [आधुनिक सर्व्हर मार्गदर्शक](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** आधुनिक प्रोटोकॉल स्पष्टपणे निवडा. हे सेटिंग नसल्यास, सर्व्हर किंवा कनेक्शन जुन्या प्रोटोकॉलवरच राहते:
  सेटिंगमुळे सर्व्हर किंवा कनेक्शन जुन्या प्रोटोकॉलवरच राहते:
  - सर्व्हर: `spring.ai.mcp.server.protocol=MODERN`. पाहा
    [MCP 2026-07-28 ("आधुनिक") सर्व्हर्स](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - क्लायंट: प्रत्येक `protocol: MODERN` एंट्रीवर सेट करा. पाहा
    `spring.ai.mcp.client.streamable-http.connections.<name>` एंट्री. पाहा
    [MCP 2026-07-28 ("आधुनिक") कनेक्शन्स](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** अधिकृत MCP SDK नाही. या
  [SDK यादीत](https://modelcontextprotocol.io/docs/sdk) Java साठी
  `modelcontextprotocol/java-sdk` Java साठी उल्लेख आहे. LangChain4j नमुन्यात
  2026-07-28 अनुरूपता दिसत नाही.

## जुना स्टेटलेस म्हणजे जुलैचा स्टेटलेस नाही

SDK चा जुना स्टेटलेस सर्व्हर (`McpStatelessSyncServer` यासह
`HttpServletStatelessServerTransport`) 2025-11-25 आणि त्यापूर्वीच्या आवृत्त्यांशी संवाद साधतो
आवृत्त्या. सेशन्सशिवाय चालवल्याने तो 2026-07-28 सर्व्हर होत नाही.
2.2.0 रिलीझ नोट्समध्ये नवीन प्रोटोकॉलसाठी स्वतंत्र पॅकेज तयार केल्याचे म्हटले आहे, "जेणेकरून
या 'आधुनिक, स्टेटलेस' प्रोटोकॉलला 'जुन्या, स्टेटलेस'
अंमलबजावणीपासून वेगळे ओळखता येईल".

## काय बदलते

- यात `initialize` हँडशेक नाही. आधुनिक सर्व्हर `initialize`
  असमर्थित आवृत्तीची त्रुटी देऊन नाकारतो. क्लायंट कॉल करतात `server/discover`किंवा थेट
  विनंती पाठवतात.
- प्रत्येक विनंतीमध्ये प्रोटोकॉल आवृत्ती, क्लायंट क्षमता आणि क्लायंटची
  माहिती असते `_meta`. एन्व्हलप नसल्यास Invalid Params (`-32602`)त्रुटी येते, आणि
  असमर्थित आवृत्तीमुळे `-32022`.
- त्रुटी येते. यात `Mcp-Session-Id` हेडर नाही. स्थिती सर्व्हरने जारी केलेल्या हँडल्समध्ये असते
  जी कॉल करणाऱ्याशी जोडलेली असतात.
- HTTP क्लायंट पाठवतात `Mcp-Method` आणि `Mcp-Name`, आणि सर्व्हर ती तपासतो
  बॉडीच्या (`-32020` विसंगतीवर).
- सर्व्हरकडून सुरू केल्या जाणाऱ्या विनंत्यांच्या जागी अनेक फेऱ्यांतील विनंत्या येतात:
  सर्व्हर निकाल परत करतो, ज्यामध्ये `resultType: "input_required"`असते. Roots,
  सॅम्पलिंग आणि लॉगिंग
  [नापसंत केलेली आहेत](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  पाहा
  [बदलांची नोंद](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## स्तर आणि विस्तार

Java ला [SDK यादीत](https://modelcontextprotocol.io/docs/sdk).
स्तर 2 आहे. [SDK स्तर पृष्ठावर](https://modelcontextprotocol.io/community/sdk-tiers) असे म्हटले आहे:
स्तर 2 SDKs "सक्रियपणे देखभाल केले जातात आणि संपूर्ण विनिर्देशाला समर्थन देण्याच्या दिशेने काम करत आहेत". कोणताही स्तर विस्तारांसाठी समर्थनाची हमी देत नाही: त्याच पृष्ठावर असे म्हटले आहे की
Tasks सारखे प्रोटोकॉल विस्तार "कोणत्याही स्तरासाठी आवश्यक नाहीत". Java SDK
2.2.0 मध्ये Tasks हे
"अजून समर्थित नाही" याखाली नमूद केले आहे;
[सर्व्हरसाठी](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
आणि
[क्लायंटसाठी "Tasks सह विस्तार" नमूद केले आहेत](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
या कार्डवरून Java विस्तारांना समर्थन देते असा दावा करू नका.

## समतुल्यता तपासा

Java मधील पोर्ट
[स्टेटलेस मुख्य धड्याची](../../17-stateless-core/solution/java/README.md) चाचणी
Python, TypeScript आणि C# समाधानांप्रमाणेच भाषा-निरपेक्ष चाचण्या चालवतो.
Temurin JDK 25.0.5.1+2, Maven 3.9.x आणि Python 3.13.17 वापरा. येथून
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

अपेक्षित:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकॉल चाचणी:** `Ran 5 tests` आणि `OK`.
- **ट्रान्स्क्रिप्ट चाचणी:** `Ran 1 test` आणि `OK`. ही चाचणी सर्व नऊ पायऱ्या पुन्हा चालवते
  सामायिक वायर ट्रान्स्क्रिप्टच्या.

या तपासण्यांमध्ये शोध, प्रत्येक विनंतीचे एन्व्हलप आणि आवृत्तीच्या त्रुटी,
निश्चित टूल क्रमासह कॅशे संकेत, तसेच दोन प्रतिकृतींमध्ये कॉल करणाऱ्याशी जोडलेले हँडल समाविष्ट आहेत. त्यात अनेक फेऱ्यांतील विनंत्या,
संसाधने किंवा कोणताही विस्तार समाविष्ट नाही.
`subscriptions/listen`यांचा समावेश नाही

## जुन्या पीअरचा सराव करा

ही [Java जुन्या-पीअरची चाचणी](../solution/java/README.md) SDK 2.2.0 चे आधुनिक आणि जुने क्लायंट
Python समाधानाप्रमाणेच त्याच गोठवलेल्या Python पीअर्सशी जोडते आणि वायर तपासते. तोच JDK आणि Maven, तसेच Python 3.10 किंवा
नंतरची आवृत्ती वापरा. येथे
म्हणून `python`येथून
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

अपेक्षित `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. या चाचण्यांनी
SDK 2.2.0 विषयी पुढील निरीक्षण केले:

- **स्वयंचलित फॉलबॅक नाही.** आधुनिक क्लायंट कधीही
  `initialize`पाठवत नाही, तर जुना क्लायंट नेहमीच पाठवतो. पॅकेज निवडणे म्हणजे
  युग निवडणे; त्यामुळे समाधानात फॉलबॅक फक्त तुम्ही तो सुरू केल्यासच होतो.
- **आधुनिक क्लायंट स्वतःहून तपासणी करत नाही.** आधी `discover()` कॉल करा.
  हे न केल्यास, `tools/call` 2025-11-25 पीअरला केलेली विनंती कोणतीही त्रुटी न देता यशस्वी होते,
  कारण क्लायंट अनुपस्थित `resultType` ला पूर्ण समजतो. फक्त ट्रेस
  गार्ड हे पकडतो.
- **आधुनिक क्लायंट `structuredContent`** ची पडताळणी करत नाही
  `outputSchema`. समाधान SDK च्या
  `JsonSchemaValidator`चा वापर करून पडताळणी करते. जुना क्लायंट फक्त तुम्ही
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 आणि 403 हे `McpHttpStatusException`** स्थितीसह,
  हेडर्स आणि बॉडीसह येतात, त्यामुळे `WWW-Authenticate` चॅलेंज टिकून राहते.
  समाधान त्यांच्यानंतर कधीही `initialize` पाठवत नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->