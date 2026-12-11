# TypeScript में कैटलॉग कैश करें

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस [कैशिंग पाठ का पोर्ट](../README.md) के साथ वही कैटलॉग उपलब्ध कराता है
TypeScript SDK। इसके परीक्षण हर
परिदृश्य में सर्वर तक पहुँचने वाले अनुरोधों की संख्या गिनते हैं, जो
[अनुरोध-गणना तालिका](../README.md#count-the-requests-that-reach-the-server),
से लिए गए हैं, इसलिए पहले Python पाठ पूरा करें।

## पूर्वापेक्षाएँ और सेटअप

Node.js 26.14.0 का उपयोग करें। इस निर्देशिका में:

```powershell
npm ci
npm run build
```

मॉड्यूलर क्लाइंट, सर्वर और core पैकेज 2.4.0 पर पिन हैं, Zod
4.6.7, `@types/node` 26.0.0 पर और TypeScript 6.0.3 पर।

यह `cross-spawn` override upstream 7.1.1 रिलीज़ कमिट को पिन करता है
`f408280b07671b1c24d22c7282259016da80403a`, जो रिपॉज़िटरी की परंपरा का पालन करता है
पैच की गई Windows प्रक्रिया-स्पॉनिंग निर्भरता के लिए। npm
लॉकफ़ाइल के आर्काइव की अखंडता की जाँच करता है; TLS बायपास की ज़रूरत नहीं है।

## चलाएँ

```powershell
npm run client
```

क्लाइंट सर्वर को stdio पर शुरू करता है और दिखाता है कि हर read से क्या मिला।
Python पाठ की तरह, यदि प्रतिक्रिया संख्या दोहराई जाती है, तो इसका अर्थ है कि क्लाइंट ने
वह read अपने कैश से दिया:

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

वास्तविक आउटपुट कई और पंक्तियों में फैला है। हर रिपोर्ट read में दो
अनुरोध लगते हैं: एक `input_required` राउंड, फिर एक retry जिसमें उत्तर शामिल होता है।
इनमें से कोई भी कैश नहीं होता, इसलिए संख्याएँ आगे छलाँग लगाती हैं।

`npm start` किसी भी MCP क्लाइंट के लिए stdio पर वही कैटलॉग उपलब्ध कराता है।

## फ़ाइलों को समझें

| फ़ाइल | इसका काम |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | कैटलॉग सर्वर, हर उस अनुरोध का `RequestLog` जो उस तक पहुँचता है, और fixture bearer tokens के पीछे एक in-process Streamable HTTP endpoint। |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` प्राधिकरण संदर्भ के लिए, `createCatalogClient()`और `readWithInput()` MRTR राउंड के लिए। |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) और [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | ऊपर दिया गया stdio डेमो। |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | अनुरोध-गणना के हर परिदृश्य के लिए एक परीक्षण। |

सर्वर निम्न-स्तरीय `Server` का उपयोग करता है, क्योंकि कैटलॉग अपने
पृष्ठों को नियंत्रित करता है। यह सूची संकेत सर्वर-स्तर पर `cacheHints` के साथ सेट करता है और लौटाता है
`ttlMs` और `cacheScope` हर read पर, Python सर्वर की तरह।

`createCatalogClient()` पिन करता है `2026-07-28`, पास करता है `cachePartition` और एक
वैकल्पिक साझा `responseCacheStore`, और MRTR के स्वतः-पूर्ति व्यवहार को बंद करता है।
अगला अनुभाग बताता है कि ऐसा क्यों है।

## TypeScript क्लाइंट कैश कैसे करता है

TypeScript क्लाइंट डिफ़ॉल्ट रूप से कैश करता है; हर
क्लाइंट का अपना निजी, मेमोरी में रखा स्टोर होता है। यह Python क्लाइंट से उन तरीकों में अलग है जिन्हें परीक्षण स्पष्ट करते हैं:

| व्यवहार | Python `mcp` 2.3.0 | TypeScript क्लाइंट 2.4.0 |
| --- | --- | --- |
| कर्सर के बिना सूची | केवल पहला पृष्ठ कैश करता है। | हर पृष्ठ पर जाता है और पहले पृष्ठ के संकेतों के अंतर्गत एक समेकित परिणाम कैश करता है। यहाँ पहली बार सूची लेने पर दो अनुरोध भेजे जाते हैं। |
| कर्सर वाली सूची, जिसमें शामिल है `""` | हमेशा सर्वर तक पहुँचती है। एक `-32602` त्रुटि कैश किए गए पहले पृष्ठ को हटा देती है। | हमेशा सर्वर तक पहुँचती है। एक `-32602` त्रुटि कुछ भी नहीं हटाती, इसलिए लैब इसे पास कर देती है `cacheMode: 'refresh'` दोबारा शुरू करने के लिए। |
| निजी विभाजन | `CacheConfig(partition=...)` | यह `cachePartition` विकल्प। |
| घड़ी | `CacheConfig(clock=...)` | `Date.now`, जिसे क्लाइंट बनाते समय पढ़ा जाता है। परीक्षण पहले `Date` का मॉक करते हैं। |
| किसी `subscriptions/listen` स्ट्रीम पर सूची में बदलाव या संसाधन अपडेट | SDK अपने-आप प्रविष्टि हटा देता है। | SDK अपने-आप प्रविष्टि हटा देता है। |
| इसके माध्यम से प्राप्त परिणाम `input_required`, या पहले से दिए गए retry का परिणाम | कभी कैश नहीं होता। | `readResource()` URI को अकेली कुंजी बनाकर स्वतः-पूर्ति वाले लेन-देन का अंतिम परिणाम कैश करता है, और बाद के पहले से दिए गए retry को वही प्रविष्टि देता है। |

विनिर्देश कहता है कि ऐसे retry से मिले परिणाम, जिसमें `inputResponses` या
`requestState` **MUST NOT** शामिल हो, कैश नहीं किए जाने चाहिए। यह भी कहता है कि क्लाइंट **MUST NOT** ऐसी अनुरोध के लिए कैश की गई प्रतिक्रिया
दे, जिसका method या पैरामीटर उस अनुरोध से अलग हो जिसने वह प्रतिक्रिया बनाई थी। आखिरी पंक्ति दोनों नियमों का उल्लंघन करती है। canary परीक्षण
इसे साबित करता है: पहले से दिया गया
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` retry, कैश की गई `json` रिपोर्ट प्राप्त करता है। `csv` इसलिए लैब क्लाइंट

सेट करता है। फिर `inputRequired: { autoFulfill: false }`एक
`readResource()` परिणाम को `input_required` के साथ अस्वीकार करता है, और
`UNSUPPORTED_RESULT_TYPE`हर राउंड को इसके माध्यम से चलाता है `readWithInput()` , जो प्रतिक्रिया कैश को न पढ़ता है, न लिखता है। यदि
`client.request()`SDK अपग्रेड के बाद canary परीक्षण विफल होने लगे, तो इस सुरक्षा उपाय को हटाने से पहले रिलीज़ नोट देखें।
विनिर्देश हर पृष्ठ को स्वतंत्र रूप से कैश की जा सकने वाली प्रतिक्रिया बताता है।
समेकित परिणाम SDK का डिज़ाइन विकल्प है; यहाँ यह सुरक्षित रहता है, क्योंकि

सर्वर हर पृष्ठ पर एक ही
लागू करता है, जैसा विनिर्देश
अनिवार्य करता है। `cacheScope` जाँचें
अपेक्षा करें

## और

```powershell
npm test
```

। परीक्षण सर्वर को प्रक्रिया के भीतर `pass 8` पर एक कस्टम `fail 0`के साथ चलाते हैं, इसलिए कोई पोर्ट सुनने के लिए खुला नहीं रहता।
fixture tokens `fetch`और
मान्य क्रेडेंशियल का स्थान लेते हैं; ये वास्तविक प्रमाणीकरण नहीं हैं। `Bearer local-alice` अभ्यास के तौर पर, `Bearer local-bob` से एक स्थिर मान लौटवाएँ और
परीक्षण फिर चलाएँ। कॉलर बदलने वाला परीक्षण विफल होगा, क्योंकि Bob को Alice की

कैश की गई प्रोफ़ाइल मिलती है: `cachePartition()` आगे बढ़ने से पहले हैश को पहले जैसा करें।
स्रोत की जानकारी
और

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

प्रकाशित

## बंडल में।

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` और
  `ClientResponseCache` कैशिंग विनिर्देश `dist` और
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` पृष्ठांकन विनिर्देश `acceptedContent()`.
- [कैशिंग विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  और [पृष्ठांकन विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->