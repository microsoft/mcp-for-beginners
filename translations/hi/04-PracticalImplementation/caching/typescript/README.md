# TypeScript में कैटलॉग कैश करें

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इसका पोर्ट [कैशिंग पाठ](../README.md) उसी कैटलॉग को परोसता है, जिसमें
TypeScript SDK का उपयोग किया गया है। इसके परीक्षण प्रत्येक
परिदृश्य में सर्वर तक पहुँचने वाले अनुरोधों की गिनती करते हैं; इसके लिए
[फ़ेच-गणना तालिका](../README.md#count-the-requests-that-reach-the-server),
देखें, इसलिए पहले Python पाठ पूरा करें।

## पूर्वापेक्षाएँ और सेटअप

Node.js 26.14.0 का उपयोग करें। इस डायरेक्टरी में:

```powershell
npm ci
npm run build
```

मॉड्यूलर क्लाइंट, सर्वर और कोर पैकेज का संस्करण 2.4.0 पर निर्धारित है, और Zod का संस्करण
4.6.7, `@types/node` 26.0.0 तथा TypeScript का 6.0.3 है।

यह `cross-spawn` ओवरराइड अपस्ट्रीम 7.1.1 रिलीज़ कमिट को पिन करता है
`f408280b07671b1c24d22c7282259016da80403a`, रिपॉज़िटरी की परंपरा का पालन करते हुए
पैच की गई Windows प्रक्रिया-स्पॉनिंग डिपेंडेंसी के लिए। npm
लॉकफ़ाइल के आर्काइव की अखंडता सत्यापित करता है; TLS बायपास की ज़रूरत नहीं है।

## चलाएँ

```powershell
npm run client
```

क्लाइंट सर्वर को stdio पर शुरू करता है और दिखाता है कि हर रीड से क्या मिला।
Python पाठ की तरह, प्रतिक्रिया संख्या दोहरने का अर्थ है कि क्लाइंट ने
रीड को अपने कैश से परोसा:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

वास्तविक आउटपुट कई और पंक्तियों में इंडेंट किया गया है। हर रिपोर्ट रीड में दो
अनुरोध लगते हैं: एक `input_required` राउंड, फिर उत्तर साथ लेकर आने वाला रीट्राई।
इनमें से कोई भी कैश नहीं होता, इसलिए संख्याएँ बीच में छूटती हैं।

`npm start` किसी भी MCP क्लाइंट के लिए stdio पर वही कैटलॉग परोसता है।

## फ़ाइलों को समझें

| फ़ाइल | यह क्या करती है |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | कैटलॉग सर्वर, हर अनुरोध तक पहुँचने वाले अनुरोधों की `RequestLog` गिनती करने वाला, और फ़िक्स्चर बियरर टोकन के पीछे एक इन-प्रोसेस Streamable HTTP एंडपॉइंट। |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` प्राधिकरण संदर्भ के लिए, `createCatalogClient()`, और `readWithInput()` MRTR राउंड के लिए। |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) और [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | ऊपर दिया गया stdio डेमो। |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | हर फ़ेच-गणना परिदृश्य के लिए एक परीक्षण। |

सर्वर निम्न-स्तरीय `Server` का उपयोग करता है,
क्योंकि कैटलॉग अपने पृष्ठों को नियंत्रित करता है। यह सूची संकेत सर्वर-व्यापी रूप से `cacheHints` से सेट करता है और लौटाता है
`ttlMs` और `cacheScope` हर रीड पर, Python सर्वर की तरह।

`createCatalogClient()` पिन करता है `2026-07-28`, पास करता है `cachePartition` और एक
वैकल्पिक साझा `responseCacheStore`, और MRTR का स्वतः-पूर्ति व्यवहार बंद करता है।
अगला अनुभाग बताता है कि ऐसा क्यों है।

## TypeScript क्लाइंट कैसे कैश करता है

TypeScript क्लाइंट डिफ़ॉल्ट रूप से कैश करता है और हर
क्लाइंट के लिए एक निजी इन-मेमरी स्टोर रखता है। यह Python क्लाइंट से उन तरीकों में अलग है जिन्हें परीक्षण स्पष्ट करते हैं:

| व्यवहार | Python `mcp` 2.3.0 | TypeScript क्लाइंट 2.4.0 |
| --- | --- | --- |
| कर्सर के बिना सूची | केवल पहले पृष्ठ को कैश करता है। | हर पृष्ठ पर जाता है और पहले पृष्ठ के संकेतों के अंतर्गत एक समेकित परिणाम कैश करता है। यहाँ पहली बार सूची बनाने पर दो अनुरोध जाते हैं। |
| कर्सर के साथ सूची, जिसमें `""` | हमेशा सर्वर तक पहुँचती है। एक `-32602` त्रुटि से कैश किया गया पहला पृष्ठ हट जाता है। | हमेशा सर्वर तक पहुँचती है। एक `-32602` त्रुटि से कुछ भी नहीं हटता, इसलिए लैब को फिर से `cacheMode: 'refresh'` शुरू करना पड़ता है। |
| निजी विभाजन | `CacheConfig(partition=...)` | विकल्प। `cachePartition` विकल्प। |
| घड़ी | `CacheConfig(clock=...)` | `Date.now`, जिसे क्लाइंट बनाते समय पढ़ा जाता है। परीक्षण इसका मॉक बनाते हैं `Date` पहले। |
| किसी `subscriptions/listen` स्ट्रीम पर सूची में बदलाव या संसाधन अपडेट | SDK अपने-आप प्रविष्टि हटा देता है। | SDK अपने-आप प्रविष्टि हटा देता है। |
| इसके ज़रिए प्राप्त परिणाम `input_required`, या सीड किया गया रीट्राई | कभी कैश नहीं होता। | `readResource()` स्वतः-पूरी हुई अदला-बदली का अंतिम परिणाम केवल URI के आधार पर कैश करता है और बाद के सीड किए गए रीट्राई को वही प्रविष्टि परोसता है। |

विनिर्देश कहता है कि ऐसे रीट्राई से मिले परिणाम, जिसमें `inputResponses` या
`requestState` **बिल्कुल नहीं** कैश किए जाने चाहिए। यह भी कहता है कि क्लाइंट **बिल्कुल नहीं** परोस सकते
किसी ऐसे अनुरोध के लिए कैश की गई प्रतिक्रिया, जिसका मेथड या पैरामीटर उस
अनुरोध से अलग हो जिसने उसे उत्पन्न किया था। अंतिम पंक्ति इन दोनों नियमों का उल्लंघन करती है। कैनरी परीक्षण
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` इसे साबित करता है: सीड किया गया `json` रीट्राई कैश की गई `csv` रिपोर्ट पाता है।

इसलिए लैब क्लाइंट सेट करता है `inputRequired: { autoFulfill: false }`। फिर
`readResource()` एक ऐसे `input_required` परिणाम को अस्वीकार करता है जिसमें
`UNSUPPORTED_RESULT_TYPE`हो, और `readWithInput()` हर राउंड को इसके ज़रिए चलाता है
`client.request()`, जो प्रतिक्रिया कैश को न पढ़ता है, न लिखता है। अगर SDK अपग्रेड के बाद
कैनरी परीक्षण विफल होने लगे, तो इस सुरक्षा को हटाने से पहले
रिलीज़ नोट देखें।

विनिर्देश हर पृष्ठ को स्वतंत्र रूप से कैश की जा सकने वाली प्रतिक्रिया बताता है।
समेकित परिणाम SDK का डिज़ाइन विकल्प है; यहाँ यह सुरक्षित रहता है, क्योंकि
सर्वर हर पृष्ठ पर एक ही `cacheScope` लागू करता है, जैसा कि विनिर्देश
अपेक्षा करता है।

## सत्यापित करें

```powershell
npm test
```

अपेक्षा करें `pass 8` और `fail 0`। परीक्षण सर्वर को इन-प्रोसेस,
कस्टम `fetch`के साथ Streamable HTTP पर चलाते हैं, इसलिए कोई पोर्ट पर सुनता नहीं है।
फ़िक्स्चर टोकन `Bearer local-alice` और `Bearer local-bob` इनकी जगह इस्तेमाल होते हैं
मान्यीकृत क्रेडेंशियल; ये वास्तविक प्रमाणीकरण नहीं हैं।

अभ्यास के तौर पर, इसे ऐसा बनाएँ कि `cachePartition()` एक स्थिर मान लौटाए और फिर
परीक्षण दोबारा चलाएँ। कॉलर-स्विच परीक्षण विफल हो जाता है, क्योंकि Bob को Alice की
कैश की गई प्रोफ़ाइल परोसी जाती है:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

आगे बढ़ने से पहले हैश को पहले जैसा करें।

## स्रोत की उत्पत्ति

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` और
  `ClientResponseCache` प्रकाशित `dist` बंडल में।
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` और `acceptedContent()`.
- [कैशिंग विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  और [पृष्ठांकन विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->