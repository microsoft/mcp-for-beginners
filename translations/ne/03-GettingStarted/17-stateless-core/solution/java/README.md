# Java सहितको स्टेटलेस कोर

> यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रत्येक अनुरोधको मेटाडेटा, स्पष्ट ह्यान्डलहरू र विभिन्न प्रतिकृतिहरूमा
प्रमाणीकरण सिक्नुहोस्, आधिकारिक MCP Java SDK प्रयोग गरेर।
[पाठ र स्थानीय प्रयोगका लागि मात्र भएको पहिचानसम्बन्धी चेतावनी](../../README.md) HTTP
मोड चलाउनुअघि।

यो पोर्टले SDK को आधुनिक API मात्र प्रयोग गर्छ, `io.modelcontextprotocol.modern`। यसले
पुरानो `io.modelcontextprotocol.server` र
`io.modelcontextprotocol.client` प्याकेजहरू वा Spring प्रयोग गर्दैन। यसको व्यवहार Python,
TypeScript र C# समाधानहरूजस्तै छ र उही भाषा-निरपेक्ष परीक्षणहरू सफलतापूर्वक पार गर्छ।

## पूर्वापेक्षा र सेटअप

Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, र
मानक लाइब्रेरीका परीक्षण रनरहरूका लागि Python 3.13.17 प्रयोग गर्नुहोस्। यो डाइरेक्टरीमा:

```powershell
mvn -B -ntp clean verify
```

यसले कम्पाइल गर्छ `--release 25`; तीनवटा JUnit परीक्षण चलाउँछ र दुईवटा
चलाउन मिल्ने JAR बनाउँछ: `target\server.jar` र `target\client.jar`। कम्पाइलेसनले
चेतावनीहरूलाई त्रुटि मान्छ।

निर्धारित संस्करणहरू यी हुन्:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` साथै Jackson 3 JSON
  म्यापर).
- `tomcat-embed-core` 11.0.29, SDK चलाउने servlet कन्टेनर
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, जसले STDIO सफा रहोस् भनेर stderr मा लग गर्छ।
- JUnit 6.1.3।

SDK आफैँले समावेश गर्छ `reactor-core` 3.9.0-RC1, जुन
`mcp-core` 2.2.0 ले घोषणा गरेको संस्करण हो। यो नमुनाले त्यसलाई ओभरराइड गर्दैन।

स्रोत फाइलहरू यहाँ छन् `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` यसमा दुईवटा उपकरण र साझा basket स्टोर छन्:
  कलरमा बाँधिएका सर्भरद्वारा जारी गरिएका ह्यान्डलहरू, ३०० सेकेन्डको म्याद, र
  १०० वटा basket को सीमा।
- `StatelessServer.java` ले एउटा SDK चलाउँछ `McpServer` STDIO मा, वा `--http`
  दुईवटा Tomcat प्रतिकृतिहरूलाई gateway पछाडि चलाउँछ।
- `LocalBoundary.java` Origin, Host र
  शिक्षण टोकन जाँच गर्ने servlet filter हो। यसले transport
  context मार्फत कलरलाई SDK सम्म पुर्‍याउँछ।
- `Gateway.java` ले round-robin HTTP gateway को काम गर्छ, जसले प्रत्येक प्रतिक्रियामा `X-Replica` हेडर थप्छ
  ।
- `StatelessClient.java` SDK client हो: खोज, असमर्थित संस्करणको
  जाँच, क्यास सङ्केतहरू र अर्को प्रतिकृतिमा पनि जारी रहने ह्यान्डल।

## चलाउनुहोस्

```powershell
java -jar target\client.jar
```

क्लाइन्टले सुरु गर्छ `target\server.jar` STDIO मार्फत र यो देखाउँछ:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

क्लाइन्टले संशोधन संस्करण स्थिर राख्छ र पुरानो
fallback बिना वास्तविक खोज गर्छ।

HTTP का लागि, यो सर्भर चलिरहने गरी राख्नुहोस्:

```powershell
java -jar target\server.jar --http
```

यसले देखाउँछ `{"url":"http://127.0.0.1:8017/mcp"}`। प्रयोग गर्नुहोस् `--port 0` छान्न
खाली पोर्ट। अर्को टर्मिनलमा:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

अपेक्षा गर्नुहोस् `Created on A; continued on B` (वा `B` त्यसपछि `A`) र
`Documents: guide`। Ctrl+C थिचेर सर्भर रोक्नुहोस्।

## जाँच गर्नुहोस्

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

अपेक्षा गर्नुहोस्:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकल परीक्षण:** पाँचवटा परीक्षण सफल।
- **ट्रान्सक्रिप्ट परीक्षण:** का सबै नौ चरण पुनः चलाउने एउटा परीक्षण सफल।
  साझा wire ट्रान्सक्रिप्ट।
- **इन्स्पेक्टर:** क्रमअनुसार सूचीबद्ध दुईवटा उपकरण: `create_basket` त्यसपछि
  `add_document`.

परीक्षणहरूले आफ्नै सर्भर सुरु र बन्द गर्छन्। API को स्रोत र प्रमाणका
सीमाहरू [पाठमा छन्](../../README.md#inspector-and-source-provenance).

## यहाँ Java SDK ले के गर्छ र के गर्दैन

SDK ले प्रोटोकलको मूल भाग सम्हाल्छ। यो नमुनाले यसका लागि त्यसैमा भर पर्छ:

- `server/discover` र प्रत्येक अनुरोधको `_meta` आवरण। बिनाको अनुरोध
  `_meta` ले Invalid Params दिन्छ (`-32602`)। असमर्थित संस्करणले
  `-32022`दिन्छ, र समर्थित संस्करणहरू `data.supported`.
- क्यास सङ्केतहरू। `ToolsFeature.ofSync` पूर्वनिर्धारित रूपमा `tools/list` मा `ttlMs=0` र
  `cacheScope=private`। रिपोजिटरीले उपकरणहरू निश्चित क्रममै फर्काउँछ।
- जाँच गर्ने कि `Mcp-Method` र `Mcp-Name` हेडरहरू body सँग मेल खान्छन् कि, र नमिलेमा
  `-32020` दिने।
- प्रत्येक उपकरणको इनपुट
  र आउटपुट स्किमाअनुसार उपकरणका आर्गुमेन्ट र संरचित नतिजाहरू प्रमाणीकरण गर्ने।
- मार्फत Host-हेडर जाँच। `DefaultServerTransportSecurityValidator`.
- HTTP मा session हेडर हुँदैन। प्रत्येक अनुरोध अलग्गै सम्हालिने भएकाले
  gateway ले त्यसलाई कुनै पनि प्रतिकृतिमा पठाउन सक्छ।

नमुनाले केही कुरा आफैँ थप्छ, र केही अंश कार्यान्वयन गरिएका छैनन्:

- **Origin प्रमाणीकरण.** पाठले यी मात्र स्वीकार गर्छ `http` Origins
  `localhost` वा `127.0.0.1`; खाली र loopback नभएका Origins ले 403 पाउँछन्।
- **कलरको पहिचान.** Bearer token बाट कलरमा गरिने नक्साङ्कन नमुना कोड हो र
  यसले दस्तावेज गरिएका दुईवटा स्थानीय शिक्षण टोकन मात्र स्वीकार गर्छ। SDK ले
  `contextExtractor` कलरलाई उपकरणहरूसम्म पुर्‍याउने hook दिन्छ। STDIO मा
  हेडरहरू हुँदैनन्, त्यसैले कलर `local-process`.
- **असमर्थित संस्करणको जाँच.** SDK client ले सधैँ आफ्नै प्रोटोकल
  संस्करण पठाउँछ। क्लाइन्टले `1900-01-01` अनुरोधको आवरण हातैले बनाउँछ र
  यसलाई SDK transport को `exchange` विधिमार्फत पठाउँछ।
- **प्रतिकृतिहरू र gateway.** दुवै प्रतिकृति एउटै JVM मा चल्छन् र basket
  स्टोर तथा धेरै चरणमा हुने अनुरोधको अवस्था सुरक्षित गर्ने कुञ्जी साझा गर्छन्। छुट्टाछुट्टै
  प्रक्रियाहरूको समूहलाई डेटाबेस र कन्फिगर गरिएको साझा कुञ्जी चाहिन्छ।
  gateway नमुना कोड हो, SDK को भाग होइन।
- **परीक्षण नगरिएको.** धेरै चरणमा हुने अनुरोधहरू (`input_required`),
  `subscriptions/listen`र स्रोतहरू SDK ले समर्थन गर्छ, तर
  यो पाठमा प्रयोग गरिएका छैनन्, त्यसैले परीक्षणहरूले तिनलाई जाँच्दैनन्।
- **समर्थित छैन.** Java SDK 2.2.0 ले Tasks विस्तारलाई समर्थन गर्दैन
  ([सर्भर](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [क्लाइन्ट](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  यो नमुनाले विस्तार समर्थन गरेको दाबी गर्दैन।
- **API स्थिरता.** 3.0 सम्मका साना संस्करण अद्यावधिकहरूमा आधुनिक API परिवर्तन हुन सक्छ।
- **अस्थायी डाइरेक्टरीहरू.** Tomcat ले यहाँ खाली अस्थायी डाइरेक्टरीहरू बनाउँछ
  `%TEMP%\mcp-for-beginners-17-java`। चलाएपछि तिनलाई मेटाउन सक्नुहुन्छ।

## माइग्रेसनका भिन्नताहरू

2025-11-25 संशोधनका लागि लेखिएको Java सर्भरको तुलनामा भएका परिवर्तनहरू यी हुन्।
स्रोतहरू:
[Java SDK 2.2.0 का रिलिज नोटहरू](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
र [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x शृङ्खलाभित्रका API परिवर्तनका लागि हेर्नुहोस्
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API छनोट.** 2025-11-25 को आसपासको संस्करणको सर्भरले पुरानो
  `io.modelcontextprotocol.server.McpServer`प्रयोग गर्छ। यो सर्भरले प्रयोग गर्छ
  `io.modelcontextprotocol.modern.server.McpServer`। तपाईंले प्रोटोकल छान्नुहुन्छ
  प्याकेज छानेर; कुनै कुरा स्वतः परिवर्तन हुँदैन।
- **ह्यान्डसेक.** बीचको `initialize` र `notifications/initialized` आदानप्रदान
  हटाइएको छ। आधुनिक सर्भरले `initialize` लाई असमर्थित संस्करणको
  त्रुटिसहित अस्वीकार गर्छ। क्लाइन्टहरूले `server/discover`कल गर्छन् वा सिधै अनुरोध पठाउँछन्।
- **क्षमताहरू र संस्करण.** यी कुराहरू प्रत्येक जडानमा एकपटक वार्ता गरिन्थ्यो। अहिले
  प्रत्येक अनुरोधले तिनलाई `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`मा र
  `clientInfo`).
- **सत्रहरू.** अब `Mcp-Session-Id` हेडर वा प्रति-सत्र अवस्था छैन।
  सर्भरले session हेडर पठाउँदैन। अवस्था कलरमा बाँधिएका सर्भरद्वारा जारी गरिएका
  ह्यान्डलहरूमा रहन्छ।
- **HTTP हेडरहरू.** क्लाइन्टहरूले `Mcp-Method` र `Mcp-Name`पठाउँछन्, र सर्भरले
  तिनलाई body सँग मिलाउँछ।
- **क्याटलगहरू.** सर्भरमा दर्ता गरिएका specification हरूको ठाउँमा
  तपाईंले कार्यान्वयन गर्ने रिपोजिटरीहरू आउँछन्, जस्तै `McpSyncToolRepository`जसमा क्यास
  सङ्केतहरू हुन्छन्।
- **सर्भरबाट क्लाइन्टतर्फका अनुरोधहरू.** Sampling, elicitation, roots र ping को ठाउँमा
  नतिजाहरू आएका छन्। `input_required` Roots, sampling र logging लाई
  deprecated गरिएको छ।

पुरानो स्टेटलेस विकल्प (`McpStatelessSyncServer` सहितको
`HttpServletStatelessServerTransport`) 2026-07-28 को प्रोटोकल होइन। यसले अझै पनि
2025-11-25 र त्यसअघिका संशोधनहरू बोल्छ। 2.2.0 का रिलिज नोटहरूमा आधुनिक
प्याकेजको उद्देश्य “यो ‘आधुनिक, स्टेटलेस’ प्रोटोकललाई
‘पुरानो, स्टेटलेस’ कार्यान्वयनबाट छुट्याउनु” हो भनिएको छ। यदि तपाईं Spring AI 2.1.0 प्रयोग गर्नुहुन्छ भने,
`MODERN` मोड स्पष्ट रूपमा छान्नुहोस्; पुरानो पूर्वनिर्धारित विकल्पले सर्भरलाई अनुरूप बनाउँदैन
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->