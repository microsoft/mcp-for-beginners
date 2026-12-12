# Java माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 संशोधन से Java MCP peer को स्थानांतरित करने के लिए इस कार्ड का उपयोग करें
2026-07-28 पर। इसमें केवल मुख्य सुविधाओं की समानता शामिल है और इसमें एक्सटेंशन अभ्यास नहीं हैं।

## लाइब्रेरी चुनें

- **आधिकारिक SDK.** MCP Java SDK 2.2.0 का उपयोग करें (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API इसमें उपलब्ध है `io.modelcontextprotocol.modern.server` (प्रवेश
  बिंदु `McpServer`) और `io.modelcontextprotocol.modern.client` (प्रवेश बिंदु
  `McpClient`)। पुराना `io.modelcontextprotocol.server` और
  `io.modelcontextprotocol.client` पैकेज अपरिवर्तित हैं और अब भी
  पुराने संशोधनों के अनुरूप हैं। पैकेज चुनकर आप प्रोटोकॉल चुनते हैं। देखें
  [2.2.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  और
  [आधुनिक सर्वर गाइड](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** आधुनिक प्रोटोकॉल को स्पष्ट रूप से चुनें। इसके बिना
  सेटिंग, सर्वर या कनेक्शन पुराने प्रोटोकॉल पर ही रहता है:
  - सर्वर: `spring.ai.mcp.server.protocol=MODERN`। देखें
    [MCP 2026-07-28 ("आधुनिक") सर्वर](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - क्लाइंट: इसे सेट करें `protocol: MODERN` प्रत्येक
    `spring.ai.mcp.client.streamable-http.connections.<name>` प्रवेश बिंदु पर। देखें
    [MCP 2026-07-28 ("आधुनिक") कनेक्शन](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** आधिकारिक MCP SDK नहीं है।
  [SDK सूची](https://modelcontextprotocol.io/docs/sdk) में
  `modelcontextprotocol/java-sdk` Java के लिए। LangChain4j का उदाहरण
  2026-07-28 के अनुरूपता को नहीं दर्शाता।

## पुराना स्टेटलेस, जुलाई वाला स्टेटलेस नहीं है

SDK का पुराना स्टेटलेस सर्वर (`McpStatelessSyncServer` के साथ
`HttpServletStatelessServerTransport`) 2025-11-25 और उससे पहले के संशोधनों के अनुरूप है
संशोधन। इसे बिना सेशन के चलाने से यह 2026-07-28 वाला सर्वर नहीं बन जाता।
2.2.0 रिलीज़ नोट्स में नया प्रोटोकॉल अपने अलग पैकेज में रखा गया है, ताकि
इस 'आधुनिक, स्टेटलेस' प्रोटोकॉल को 'पुराने, स्टेटलेस' कार्यान्वयन से
अलग पहचाना जा सके।

## क्या बदलता है

- कोई `initialize` हैंडशेक नहीं है। आधुनिक सर्वर असमर्थित-संस्करण त्रुटि के साथ `initialize`
  अस्वीकार करता है। क्लाइंट यह कॉल करते हैं `server/discover`, या सीधे एक
  अनुरोध भेजते हैं।
- हर अनुरोध में प्रोटोकॉल संस्करण, क्लाइंट क्षमताएँ और क्लाइंट की
  जानकारी शामिल होती है `_meta`। लिफ़ाफ़ा न होने पर Invalid Params (`-32602`)त्रुटि मिलती है, और
  असमर्थित संस्करण पर यह त्रुटि मिलती है `-32022`.
- कोई `Mcp-Session-Id` हेडर नहीं है। स्थिति सर्वर द्वारा जारी हैंडल में रहती है
  जो कॉलर से बँधे होते हैं।
- HTTP क्लाइंट भेजते हैं `Mcp-Method` और `Mcp-Name`और सर्वर इन्हें जाँचता है
  बॉडी के विरुद्ध (`-32020` मेल न खाने पर).
- सर्वर द्वारा शुरू किए गए अनुरोधों की जगह कई चरणों वाले अनुरोध आते हैं:
  सर्वर इसके साथ परिणाम लौटाता है `resultType: "input_required"`रूट्स,
  सैंपलिंग और लॉगिंग को
  [अप्रचलित घोषित किया गया है](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  देखें
  [चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## टियर और एक्सटेंशन

SDK सूची में Java टियर 2 पर है [SDK सूची](https://modelcontextprotocol.io/docs/sdk).
SDK [टियर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers) कहता है
टियर 2 SDK का "सक्रिय रूप से रखरखाव किया जाता है और वे पूर्ण विनिर्देश समर्थन की दिशा में काम कर रहे हैं"।
टियर कभी भी एक्सटेंशन समर्थन की गारंटी नहीं देता: उसी पृष्ठ पर कहा गया है कि
Tasks जैसे प्रोटोकॉल एक्सटेंशन "किसी भी टियर के लिए आवश्यक नहीं हैं"। Java SDK
2.2.0 में सर्वर के लिए Tasks को "अभी तक समर्थित नहीं" के अंतर्गत सूचीबद्ध किया गया है
[सर्वर](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
और क्लाइंट के लिए "Tasks सहित एक्सटेंशन" सूचीबद्ध हैं
[क्लाइंट](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
इस कार्ड के आधार पर Java में एक्सटेंशन समर्थन का दावा न करें।

## समानता जाँच चलाएँ

का Java पोर्ट
[स्टेटलेस कोर पाठ](../../17-stateless-core/solution/java/README.md) चलाता है
वही भाषा-निरपेक्ष परीक्षण जो Python, TypeScript और C# समाधानों के लिए हैं।
Temurin JDK 25.0.5.1+2, Maven 3.9.x और Python 3.13.17 का उपयोग करें। यहाँ से
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

अपेक्षा करें:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकॉल परीक्षण:** `Ran 5 tests` और `OK`.
- **ट्रांसक्रिप्ट परीक्षण:** `Ran 1 test` और `OK`। परीक्षण साझा वायर ट्रांसक्रिप्ट के सभी नौ चरणों को फिर से चलाता है
  ।

इन जाँचों में खोज, प्रति-अनुरोध लिफ़ाफ़ा और संस्करण त्रुटियाँ,
निश्चित टूल क्रम वाले कैश संकेत, और दो प्रतिकृतियों में कॉलर से बँधा हैंडल शामिल हैं।
इनमें कई चरणों वाले अनुरोध,
`subscriptions/listen`रिसोर्स या कोई एक्सटेंशन शामिल नहीं है।

## पुराने peer का अभ्यास चलाएँ

यह [Java पुराने-peer का अभ्यास](../solution/java/README.md) SDK 2.2.0 के आधुनिक और पुराने क्लाइंट को
Python समाधान वाले उन्हीं स्थिर Python peers से जोड़ता है और वायर की जाँच करता है। वही JDK और Maven, तथा Python 3.10 या
उसके बाद का संस्करण उपयोग करें
के रूप में `python`। यहाँ से
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

अपेक्षा करें `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`। परीक्षणों ने
SDK 2.2.0 के बारे में यह देखा:

- **स्वचालित फ़ॉलबैक नहीं होता.** आधुनिक क्लाइंट कभी नहीं भेजता
  `initialize`और पुराना क्लाइंट हमेशा भेजता है। पैकेज चुनना
  युग चुनना है, इसलिए समाधान फ़ॉलबैक केवल तभी करता है जब आप इसकी अनुमति देते हैं।
- **आधुनिक क्लाइंट अपने-आप जाँच नहीं करता.** पहले `discover()` कॉल करें।
  इसके बिना, एक `tools/call` 2025-11-25 peer को भेजने पर बिना किसी त्रुटि के सफल होता है,
  क्योंकि क्लाइंट अनुपस्थित `resultType` को पूर्ण मान लेता है। केवल ट्रेस
  गार्ड ही इसे पकड़ता है।
- **आधुनिक क्लाइंट इसकी पुष्टि नहीं करता `structuredContent`** के विरुद्ध
  `outputSchema`। समाधान SDK के
  `JsonSchemaValidator`का उपयोग करके पुष्टि करता है। पुराना क्लाइंट पुष्टि केवल तभी करता है जब आप कॉल करें
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 और 403 इसके रूप में आते हैं `McpHttpStatusException`** स्थिति,
  हेडर और बॉडी के साथ, इसलिए `WWW-Authenticate` चैलेंज बना रहता है।
  समाधान इनके बाद कभी नहीं भेजता `initialize` ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->