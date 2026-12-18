# Java के साथ स्टेटलेस कोर

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

आधिकारिक MCP Java SDK के साथ खोज, प्रति-अनुरोध मेटाडेटा, स्पष्ट हैंडल और बहु-प्रतिकृति
प्राधिकरण सीखें। पढ़ें
[पाठ और केवल-स्थानीय पहचान संबंधी चेतावनी](../../README.md) HTTP
मोड चलाने से पहले।

यह पोर्ट केवल SDK के आधुनिक API का उपयोग करता है, `io.modelcontextprotocol.modern`का। यह
पुराने `io.modelcontextprotocol.server` और
`io.modelcontextprotocol.client` पैकेजों या Spring का उपयोग नहीं करता। यह Python,
TypeScript और C# समाधानों जैसा व्यवहार करता है और समान भाषा-निरपेक्ष परीक्षण पास करता है।

## पूर्वापेक्षाएँ और सेटअप

स्टैंडर्ड-लाइब्रेरी परीक्षण रनर के लिए Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x और Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:
यहाँ:

```powershell
mvn -B -ntp clean verify
```

यह इसके साथ कंपाइल होता है `--release 25`, तीन JUnit परीक्षण चलाता है और दो
चलाने योग्य जार बनाता है: `target\server.jar` और `target\client.jar`। कंपाइलेशन में
चेतावनियों को त्रुटि माना जाता है।

निर्धारित संस्करण हैं:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` साथ ही Jackson 3 JSON
  मैपर).
- `tomcat-embed-core` 11.0.29, वह सर्वलेट कंटेनर जो SDK चलाता है
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, जो stderr पर लॉग करता है ताकि STDIO साफ़ रहे।
- JUnit 6.1.3।

SDK स्वयं इसमें शामिल करता है `reactor-core` 3.9.0-RC1, जो वह संस्करण है
`mcp-core` जिसे 2.2.0 घोषित करता है। यह नमूना इसे ओवरराइड नहीं करता।

सोर्स फ़ाइलें यहाँ हैं `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` इसमें दो टूल और साझा बास्केट स्टोर हैं:
  कॉलर से बंधे सर्वर-जारी हैंडल, 300-सेकंड की समय-सीमा और
  100-बास्केट की सीमा।
- `StatelessServer.java` STDIO पर एक SDK `McpServer` चलाता है, या `--http`
  गेटवे के पीछे दो Tomcat प्रतिकृतियाँ चलाता है।
- `LocalBoundary.java` Origin, Host और
  जाँचों वाला सर्वलेट फ़िल्टर है। यह ट्रांसपोर्ट
  कॉन्टेक्स्ट के ज़रिए कॉलर को SDK तक पहुँचाता है।
- `Gateway.java` एक राउंड-रॉबिन HTTP गेटवे है जो `X-Replica` हेडर
  हर प्रतिक्रिया में जोड़ता है।
- `StatelessClient.java` SDK क्लाइंट है: खोज, असमर्थित-संस्करण
  जाँच, कैश संकेत और ऐसा हैंडल जो दूसरी प्रतिकृति पर भी जारी रहता है।

## चलाएँ

```powershell
java -jar target\client.jar
```

क्लाइंट लॉन्च करता है `target\server.jar` STDIO पर और यह प्रिंट करता है:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

क्लाइंट संशोधन को पिन करता है और वास्तविक खोज करता है; इसमें कोई पुराना
फ़ॉलबैक नहीं है।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
java -jar target\server.jar --http
```

यह प्रिंट करता है `{"url":"http://127.0.0.1:8017/mcp"}`। उपयोग करें `--port 0` कोई
खाली पोर्ट चुनने के लिए। दूसरे टर्मिनल में:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

अपेक्षा करें `Created on A; continued on B` (या `B` फिर `A`) और
`Documents: guide`। सर्वर को Ctrl+C से रोकें।

## सत्यापित करें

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

अपेक्षित परिणाम:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकॉल परीक्षण:** पाँच परीक्षण पास हुए।
- **ट्रांसक्रिप्ट परीक्षण:** एक परीक्षण, जो
  साझा वायर ट्रांसक्रिप्ट के सभी नौ चरणों को दोहराता है।
- **इंस्पेक्टर:** सूचीबद्ध दो टूल, इस क्रम में: `create_basket` फिर
  `add_document`.

परीक्षण अपने सर्वर शुरू और बंद करते हैं। API का स्रोत और साक्ष्य की
सीमाएँ यहाँ दी गई हैं: [पाठ](../../README.md#inspector-and-source-provenance).

## यहाँ Java SDK क्या करता है और क्या नहीं

SDK प्रोटोकॉल के मुख्य भाग को संभालता है। यह नमूना इसके लिए इस पर निर्भर करता है:

- `server/discover` और प्रति-अनुरोध `_meta` एनवेलप। बिना
  `_meta` के अनुरोध Invalid Params देता है (`-32602`)। असमर्थित संस्करण मिलने पर
  `-32022`प्राप्त होता है, जिसमें समर्थित संस्करण सूचीबद्ध होते हैं `data.supported`.
- कैश संकेत। `ToolsFeature.ofSync` डिफ़ॉल्ट `tools/list` है `ttlMs=0` और
  `cacheScope=private`। रिपॉज़िटरी टूल को एक निश्चित क्रम में लौटाती है।
- यह जाँचना कि `Mcp-Method` और `Mcp-Name` हेडर बॉडी से मेल खाते हैं; मेल न खाने पर
  `-32020` दिया जाता है।
- प्रत्येक टूल की इनपुट
  और आउटपुट स्कीमा के अनुसार टूल तर्कों और संरचित परिणामों का सत्यापन।
- के ज़रिए Host-हेडर की जाँच। `DefaultServerTransportSecurityValidator`.
- HTTP पर कोई session हेडर नहीं होता। हर अनुरोध अलग से संभाला जाता है, इसलिए
  गेटवे उसे किसी भी प्रतिकृति तक भेज सकता है।

नमूना कुछ चीज़ें स्वयं जोड़ता है, और कुछ हिस्से लागू नहीं किए गए हैं:

- **Origin सत्यापन.** पाठ केवल `http` Origins को
  `localhost` या `127.0.0.1`के लिए स्वीकार करता है; खाली और नॉन-लूपबैक Origins को 403 मिलता है।
- **कॉलर की पहचान.** बेयरर-टोकन से कॉलर का मैपिंग नमूना कोड है और
  केवल दो दस्तावेज़ीकृत स्थानीय शिक्षण टोकन स्वीकार करता है। SDK वह
  `contextExtractor` हुक देता है जो कॉलर को टूल तक पहुँचाता है। STDIO पर
  कोई हेडर नहीं होता, इसलिए कॉलर `local-process`.
- **असमर्थित-संस्करण जाँच.** SDK क्लाइंट हमेशा अपना प्रोटोकॉल
  संस्करण भेजता है। क्लाइंट `1900-01-01` अनुरोध एनवेलप हाथ से बनाता है और
  इसे SDK ट्रांसपोर्ट की `exchange` विधि के ज़रिए भेजता है।
- **प्रतिकृतियाँ और गेटवे.** दोनों प्रतिकृतियाँ एक JVM में चलती हैं और बास्केट
  स्टोर तथा बहु-राउंड-ट्रिप अनुरोध स्थिति को सील करने वाली कुंजी साझा करती हैं। अलग-अलग
  प्रक्रियाओं वाले फ़्लीट को डेटाबेस और कॉन्फ़िगर की गई साझा कुंजी की ज़रूरत होगी।
  गेटवे नमूना कोड है, SDK का हिस्सा नहीं।
- **जिनका परीक्षण नहीं किया गया.** बहु-राउंड-ट्रिप अनुरोध (`input_required`),
  `subscriptions/listen`और संसाधन SDK द्वारा समर्थित हैं, लेकिन इस पाठ
  में उपयोग नहीं किए जाते, इसलिए परीक्षण उनकी जाँच नहीं करते।
- **समर्थित नहीं.** Java SDK 2.2.0 में Tasks एक्सटेंशन समर्थित नहीं है
  ([सर्वर](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [क्लाइंट](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  यह नमूना एक्सटेंशन समर्थन का कोई दावा नहीं करता।
- **API स्थिरता.** आधुनिक API में 3.0 तक माइनर रिलीज़ के दौरान बदलाव हो सकते हैं।
- **अस्थायी डायरेक्टरियाँ.** Tomcat यहाँ खाली अस्थायी डायरेक्टरियाँ बनाता है
  `%TEMP%\mcp-for-beginners-17-java`। रन पूरा होने के बाद आप इन्हें हटा सकते हैं।

## माइग्रेशन में अंतर

ये 2025-11-25 संशोधन के लिए लिखे गए Java सर्वर से हुए बदलाव हैं।
स्रोत:
[Java SDK 2.2.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
और [स्पेसिफ़िकेशन चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x लाइन के भीतर API में हुए बदलावों के लिए देखें
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API का चयन.** 2025-11-25 के दौर का सर्वर पुराने
  `io.modelcontextprotocol.server.McpServer`का उपयोग करता है। यह सर्वर उपयोग करता है
  `io.modelcontextprotocol.modern.server.McpServer`। आप प्रोटोकॉल का चयन
  पैकेज चुनकर करते हैं; कुछ भी अपने-आप स्विच नहीं होता।
- **हैंडशेक.** और `initialize` का `notifications/initialized` आदान-प्रदान
  हटा दिया गया है। आधुनिक सर्वर `initialize` को असमर्थित-संस्करण
  त्रुटि के साथ अस्वीकार करता है। क्लाइंट कॉल करते हैं `server/discover`, या सीधे अनुरोध भेजते हैं।
- **क्षमताएँ और संस्करण.** इनका हर कनेक्शन पर एक बार बातचीत करके निर्धारण होता था। अब
  हर अनुरोध इन्हें इसमें लेकर आता है `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, और
  `clientInfo`).
- **सेशन.** कोई `Mcp-Session-Id` हेडर या प्रति-सेशन स्थिति नहीं होती।
  सर्वर कोई session हेडर नहीं भेजता। स्थिति कॉलर से बंधे सर्वर-जारी हैंडल में रहती है।
  कॉलर से बंधे होते हैं।
- **HTTP हेडर.** क्लाइंट भेजते हैं `Mcp-Method` और `Mcp-Name`, और सर्वर
  उन्हें बॉडी से मिलाकर जाँचता है।
- **कैटलॉग.** सर्वर पर पंजीकृत स्पेसिफ़िकेशनों की जगह
  आपके द्वारा लागू किए गए रिपॉज़िटरी आते हैं, जैसे `McpSyncToolRepository`, जिनमें कैश
  संकेत होते हैं।
- **सर्वर से क्लाइंट को अनुरोध.** सैंपलिंग, एलिसिटेशन, रूट्स और पिंग की जगह
  लेते हैं `input_required` परिणाम। रूट्स, सैंपलिंग और लॉगिंग
  अप्रचलित हैं।

पुराना स्टेटलेस विकल्प (`McpStatelessSyncServer` के साथ
`HttpServletStatelessServerTransport`) 2026-07-28 का प्रोटोकॉल नहीं है। यह अब भी
2025-11-25 और उससे पहले के संशोधन बोलता है। 2.2.0 रिलीज़ नोट्स के अनुसार आधुनिक
पैकेज मौजूद है, "इस 'आधुनिक, स्टेटलेस' प्रोटोकॉल को
'पुराने, स्टेटलेस' कार्यान्वयन से अलग पहचान देने के लिए"। Spring AI 2.1.0 का उपयोग करने पर
`MODERN` मोड स्पष्ट रूप से चुनें; पुराना डिफ़ॉल्ट सर्वर को अनुरूप नहीं बनाता
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->