# Java माइग्रेसन कार्ड

> यो पाठले लक्ष्य राख्छ [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP peer लाई 2025-11-25 संशोधनबाट
2026-07-28 मा सार्न यो कार्ड प्रयोग गर्नुहोस्। यसले मुख्य सुविधाहरूको समानता मात्र समेट्छ र यसमा एक्सटेन्सन अभ्यासहरू छैनन्।

## लाइब्रेरी छान्नुहोस्

- **आधिकारिक SDK.** MCP Java SDK 2.2.0 प्रयोग गर्नुहोस् (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API यसमा छ `io.modelcontextprotocol.modern.server` (प्रवेश
  बिन्दु `McpServer`) र `io.modelcontextprotocol.modern.client` (प्रवेश बिन्दु
  `McpClient`). पुराना `io.modelcontextprotocol.server` र
  `io.modelcontextprotocol.client` प्याकेजहरू अपरिवर्तित छन् र अझै पनि
  पुराना संशोधनहरू बोल्छन्। प्याकेज छानेर तपाईंले प्रोटोकल छान्नुहुन्छ। हेर्नुहोस्
  [2.2.0 रिलिज नोटहरू](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  र
  [आधुनिक सर्भर गाइड](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** आधुनिक प्रोटोकल स्पष्ट रूपमा छान्नुहोस्।
  सेटिङबिना, सर्भर वा जडान पुरानै प्रोटोकलमा रहन्छ:
  - सर्भर: `spring.ai.mcp.server.protocol=MODERN`. हेर्नुहोस्
    [MCP 2026-07-28 ("आधुनिक") सर्भरहरू](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - क्लाइन्ट: प्रत्येकमा सेट गर्नुहोस् `protocol: MODERN` यसमा
    `spring.ai.mcp.client.streamable-http.connections.<name>` प्रवेश। हेर्नुहोस्
    [MCP 2026-07-28 ("आधुनिक") जडानहरू](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** आधिकारिक MCP SDK होइन।
  [SDK सूची](https://modelcontextprotocol.io/docs/sdk) मा
  `modelcontextprotocol/java-sdk` Java का लागि नाम दिइएको छ। LangChain4j नमुनाले
  2026-07-28 अनुरूपता देखाउँदैन।

## पुरानो स्टेटलेस भनेको जुलाईको स्टेटलेस होइन

SDK को पुरानो स्टेटलेस सर्भर (`McpStatelessSyncServer` सँग
`HttpServletStatelessServerTransport`) 2025-11-25 र त्यसभन्दा अघिका संशोधनहरू बोल्छ
यसलाई सत्रबिना चलाउँदा पनि यो 2026-07-28 सर्भर बन्दैन।
2.2.0 रिलिज नोटहरूले नयाँ प्रोटोकललाई यसको आफ्नै प्याकेजमा राखिएको बताउँछन्, "ताकि
यो 'आधुनिक, स्टेटलेस' प्रोटोकललाई 'पुरानो, स्टेटलेस' कार्यान्वयनबाट
छुट्याउन सकियोस्"।

## के परिवर्तन हुन्छ

- कुनै `initialize` ह्यान्डशेक छैन। आधुनिक सर्भरले `initialize`
  असमर्थित संस्करण त्रुटिसहित अस्वीकार गर्छ। क्लाइन्टहरूले `server/discover`कल गर्छन्, वा सिधै
  अनुरोध पठाउँछन्।
- हरेक अनुरोधमा प्रोटोकल संस्करण, क्लाइन्टका क्षमताहरू र क्लाइन्टको जानकारी
  यसमा हुन्छ `_meta`। इनभेलप नभएमा Invalid Params (`-32602`)हुन्छ, र
  असमर्थित संस्करणमा `-32022`.
- कुनै `Mcp-Session-Id` हेडर छैन। अवस्था सर्भरले जारी गरेका ह्यान्डलहरूमा रहन्छ
  जुन कलकर्तासँग बाँधिएका हुन्छन्।
- HTTP क्लाइन्टहरूले पठाउँछन् `Mcp-Method` र `Mcp-Name`, र सर्भरले तिनलाई
  बडीसँग जाँच्छ (`-32020` मेल नमिलेमा).
- सर्भरले सुरु गर्ने अनुरोधहरूलाई धेरै राउन्ड-ट्रिप हुने अनुरोधहरूले प्रतिस्थापन गर्छन्: सर्भरले
  यससहित नतिजा फर्काउँछ `resultType: "input_required"`. Roots,
  sampling, र logging
  [बहिष्कृत](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  हेर्नुहोस्
  [परिवर्तन सूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## टियर र एक्सटेन्सनहरू

Java को टियर 2 हो [SDK सूचीमा](https://modelcontextprotocol.io/docs/sdk).
त [SDK टियर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers) मा भनिएको छ
टियर 2 SDK हरू "सक्रिय रूपमा मर्मत गरिएका छन् र विनिर्देशनको पूर्ण
समर्थनतर्फ काम गरिरहेका छन्"। टियरले एक्सटेन्सन समर्थनको ग्यारेन्टी गर्दैन: त्यही पृष्ठमा
Tasks जस्ता प्रोटोकल एक्सटेन्सनहरू "कुनै पनि टियरका लागि आवश्यक छैनन्" भनिएको छ। Java SDK
2.2.0 ले Tasks लाई यसका लागि "अझै समर्थित छैन" अन्तर्गत सूचीबद्ध गर्छ
[सर्भर](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
र यसका लागि "Tasks सहितका एक्सटेन्सनहरू" सूचीबद्ध गर्छ
[क्लाइन्ट](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
यो कार्डका आधारमा Java ले एक्सटेन्सन समर्थन गर्छ भन्ने दाबी नगर्नुहोस्।

## समानता जाँच चलाउनुहोस्

यसको Java पोर्ट
[स्टेटलेस कोर पाठ](../../17-stateless-core/solution/java/README.md) ले
Python, TypeScript र C समाधानहरूमा भएका जस्तै भाषा-निरपेक्ष परीक्षणहरू चलाउँछ।# समाधानहरू।
Temurin JDK 25.0.5.1+2, Maven 3.9.x, र Python 3.13.17 प्रयोग गर्नुहोस्। यहाँबाट
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

अपेक्षित नतिजा:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकल परीक्षण:** `Ran 5 tests` र `OK`.
- **ट्रान्सक्रिप्ट परीक्षण:** `Ran 1 test` र `OK`. परीक्षणले साझा wire ट्रान्सक्रिप्टका सबै नौ चरणहरू
  पुनः चलाउँछ।

यी जाँचहरूले खोज, प्रत्येक अनुरोधको इनभेलप र संस्करणसम्बन्धी त्रुटिहरू,
निश्चित उपकरण क्रमसहितका क्यास सङ्केतहरू, र दुईवटा प्रतिकृतिमा कलकर्तासँग
बाँधिएको ह्यान्डल समेट्छन्। तिनले धेरै राउन्ड-ट्रिप हुने अनुरोधहरू,
`subscriptions/listen`, स्रोतहरू वा कुनै पनि एक्सटेन्सन समेट्दैनन्।

## पुरानो peer अभ्यास चलाउनुहोस्

यो [Java पुरानो-peer अभ्यास](../solution/java/README.md) ले SDK 2.2.0 का
आधुनिक र पुराना क्लाइन्टहरूलाई Python समाधानमा जस्तै स्थिर राखिएका Python peer सँग
जोड्छ र wire जाँच्छ। उही JDK र Maven, अनि Python 3.10 वा
त्यसपछिको संस्करण `python`को रूपमा प्रयोग गर्नुहोस्। यहाँबाट
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

अपेक्षित नतिजा `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`। परीक्षणहरूले
SDK 2.2.0 बारे यी कुरा देखाए:

- **स्वचालित रूपमा पुरानोतर्फ जाने विकल्प छैन.** आधुनिक क्लाइन्टले कहिल्यै
  `initialize`पठाउँदैन, र पुरानो क्लाइन्टले सधैँ पठाउँछ। प्याकेज छान्नु भनेको
  कुन युग रोज्ने भन्ने हो, त्यसैले समाधानले तपाईंले अनुमति दिएमा मात्र पुरानो विकल्प रोज्छ।
- **आधुनिक क्लाइन्टले आफैँ परीक्षण गर्दैन.** पहिले `discover()` कल गर्नुहोस्।
  त्यसबिना, `tools/call` 2025-11-25 peer सँग सफल हुन्छ र कुनै त्रुटि आउँदैन,
  किनभने क्लाइन्टले अनुपस्थित `resultType` लाई पूर्ण मान्छ। यसलाई केवल ट्रेस
  गार्डले समात्छ।
- **आधुनिक क्लाइन्टले `structuredContent`** लाई
  `outputSchema`सँग जाँच्दैन। समाधानले SDK को
  `JsonSchemaValidator`प्रयोग गरेर जाँच्छ। पुरानो क्लाइन्टले मात्र तपाईंले
  `enableCallToolSchemaCaching(true)`.
- **कल गर्दा जाँच्छ। HTTP 401 र 403 `McpHttpStatusException`** स्थिति,
  हेडर र बडीसहित आउँछन्, त्यसैले `WWW-Authenticate` च्यालेन्ज कायम रहन्छ।
  समाधानले तिनपछि कहिल्यै `initialize` पठाउँदैन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->