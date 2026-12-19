# TypeScript मध्ये कॅटलॉग कॅश करा

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

या [कॅशिंग धड्याच्या](../README.md) पोर्टमध्ये तोच कॅटलॉग दिला जातो
TypeScript SDK वापरून. प्रत्येक
परिस्थितीत सर्व्हरपर्यंत पोहोचणाऱ्या विनंत्या
[विनंती-मोजणी तक्त्यात](../README.md#count-the-requests-that-reach-the-server),
मोजल्या जातात, म्हणून आधी Python धडा पूर्ण करा.

## पूर्वतयारी आणि सेटअप

Node.js 26.14.0 वापरा. या निर्देशिकेत:

```powershell
npm ci
npm run build
```

मॉड्युलर क्लायंट, सर्व्हर आणि कोअर पॅकेजेस 2.4.0 वर निश्चित केले आहेत, तर Zod
4.6.7, `@types/node` 26.0.0 वर आणि TypeScript 6.0.3 वर निश्चित केले आहेत.

हा `cross-spawn` ओव्हरराइड अपस्ट्रीम 7.1.1 रिलीझ कमिट निश्चित करतो
`f408280b07671b1c24d22c7282259016da80403a`, रिपॉझिटरीच्या पद्धतीनुसार
पॅच केलेल्या Windows process-spawning अवलंबित्वासाठी. npm लॉकफाइलमधील
आर्काइव्हची अखंडता तपासते; TLS बायपासची गरज नाही.

## चालवा

```powershell
npm run client
```

क्लायंट सर्व्हरला stdio द्वारे सुरू करतो आणि प्रत्येक वाचनातून काय परत आले ते दाखवतो.
Python धड्याप्रमाणे, प्रतिसाद क्रमांक पुन्हा दिसल्यास क्लायंटने ते वाचन
त्याच्या कॅशमधून दिले आहे:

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

प्रत्यक्ष आउटपुट आणखी ओळींमध्ये इंडेंट केलेले असते. प्रत्येक अहवाल-वाचनासाठी दोन
विनंत्या लागतात: एक `input_required` फेरी, त्यानंतर उत्तर असलेला पुन्हा प्रयत्न.
यापैकी काहीही कॅश होत नाही, त्यामुळे क्रमांक वगळले जातात.

`npm start` MCP क्लायंटसाठी stdio द्वारे तोच कॅटलॉग उपलब्ध करून देतो.

## फाइल्स समजून घ्या

| फाइल | कार्य |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | कॅटलॉग सर्व्हर, प्रत्येक `RequestLog` त्याच्यापर्यंत पोहोचणाऱ्या विनंतीची नोंद आणि फिक्स्चर बेअरर टोकन्समागील प्रक्रियेतील Streamable HTTP एंडपॉइंट. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` प्रमाणीकरण संदर्भासाठी, `createCatalogClient()`, आणि `readWithInput()` MRTR फेऱ्यांसाठी. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) आणि [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | वरील stdio डेमो. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | विनंती-मोजणीच्या प्रत्येक परिस्थितीसाठी एक चाचणी. |

सर्व्हर लो-लेव्हल `Server` वापरतो, कारण कॅटलॉग स्वतःचे
पृष्ठ नियंत्रित करतो. तो यादीचा संकेत सर्व्हरभर सेट करतो `cacheHints` आणि परत करतो
`ttlMs` तसेच `cacheScope` प्रत्येक वाचनावर, Python सर्व्हरप्रमाणे.

`createCatalogClient()` निश्चित करतो `2026-07-28`, पास करतो `cachePartition` आणि एक
पर्यायी सामायिक `responseCacheStore`, तसेच MRTR स्वयंपूर्ती बंद करतो.
पुढील विभागात याचे कारण स्पष्ट केले आहे.

## TypeScript क्लायंट कॅश कसा करतो

TypeScript क्लायंटमध्ये कॅशिंग डीफॉल्टने सुरू असते आणि प्रत्येक
क्लायंटसाठी स्वतंत्र इन-मेमरी स्टोअर असतो. चाचण्यांत दिसणारे त्याचे Python क्लायंटपेक्षा वेगळेपण असे:

| वर्तन | Python `mcp` 2.3.0 | TypeScript क्लायंट 2.4.0 |
| --- | --- | --- |
| कर्सरशिवाय यादी | फक्त पहिले पृष्ठ कॅश करतो. | प्रत्येक पृष्ठावरून जातो आणि पहिल्या पृष्ठाच्या संकेतांखाली एकत्रित निकाल कॅश करतो. इथली पहिली यादी-विनंती दोन विनंत्या पाठवते. |
| कर्सरसह यादी, यासह `""` | नेहमी सर्व्हरपर्यंत पोहोचते. एखादी `-32602` त्रुटी कॅश केलेले पहिले पृष्ठ काढून टाकते. | नेहमी सर्व्हरपर्यंत पोहोचते. एखादी `-32602` त्रुटी काहीही काढून टाकत नाही, त्यामुळे प्रयोगाला `cacheMode: 'refresh'` पुन्हा सुरुवात करता येते. |
| खाजगी विभाजन | `CacheConfig(partition=...)` | हा `cachePartition` पर्याय. |
| घड्याळ | `CacheConfig(clock=...)` | `Date.now`, क्लायंट तयार करताना वाचले जाते. चाचण्या याची नक्कल करतात `Date` सुरुवातीलाच. |
| यादीत बदल किंवा संसाधन अद्ययावत होणे, एखाद्या `subscriptions/listen` स्ट्रीमवर | SDK आपोआप नोंद काढून टाकतो. | SDK आपोआप नोंद काढून टाकतो. |
| मार्गे मिळालेला निकाल `input_required`, किंवा पूर्वतयारी केलेला पुन्हा प्रयत्न | कधीही कॅश होत नाही. | `readResource()` स्वयंपूर्ती झालेल्या देवाणघेवाणीचा अंतिम निकाल कॅश करतो, फक्त URI ला की म्हणून वापरतो आणि नंतरच्या पूर्वतयारी केलेल्या पुन्हा प्रयत्नाला ती नोंद देतो. |

विनिर्देशानुसार, उत्तर असलेला पुन्हा प्रयत्न केल्यावर मिळालेले निकाल `inputResponses` किंवा
`requestState` **कधीही** कॅश केले जाऊ नयेत. तसेच क्लायंटनी **कधीही** कॅश केलेला प्रतिसाद
अशा विनंतीसाठी देऊ नये जिची पद्धत किंवा पॅरामीटर्स तो प्रतिसाद निर्माण करणाऱ्या
विनंतीपेक्षा वेगळी आहेत. शेवटची ओळ या दोन्ही नियमांचे उल्लंघन करते. कॅनरी चाचणी
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` हे सिद्ध करते: पूर्वतयारी केलेल्या `json` पुन्हा प्रयत्नाला कॅश केलेला `csv` अहवाल मिळतो.

म्हणून प्रयोगातील क्लायंट `inputRequired: { autoFulfill: false }`सेट करतो. त्यानंतर
`readResource()` असलेला `input_required` निकाल नाकारतो
`UNSUPPORTED_RESULT_TYPE`, आणि `readWithInput()` प्रत्येक फेरी चालवतो
`client.request()`, जो प्रतिसाद कॅश वाचत किंवा लिहित नाही. SDK अद्ययावत केल्यानंतर
कॅनरी चाचणी अयशस्वी होऊ लागल्यास, हा प्रतिबंध काढून टाकण्यापूर्वी
रिलीझच्या नोंदी तपासा.

विनिर्देशात प्रत्येक पृष्ठ स्वतंत्रपणे कॅश करता येण्याजोगा प्रतिसाद म्हणून वर्णन केले आहे.
एकत्रित निकाल ही SDK ची रचना-निवड आहे; इथे ती सुरक्षित राहते कारण
सर्व्हर प्रत्येक पृष्ठावर एकच `cacheScope` लागू करतो, जसे विनिर्देश
आवश्यक ठरवतो.

## पडताळणी करा

```powershell
npm test
```

अपेक्षा `pass 8` आणि `fail 0`. चाचण्या सर्व्हरला प्रक्रियेतच चालवतात
सानुकूल `fetch`सह Streamable HTTP वर, त्यामुळे कोणतेही पोर्ट ऐकत नाही. ही
फिक्स्चर टोकन्स `Bearer local-alice` आणि `Bearer local-bob` पडताळलेल्या क्रेडेन्शियल्सच्या जागी वापरले आहेत; ते खरे प्रमाणीकरण नाहीत.
ते खरे प्रमाणीकरण नाहीत.

सराव म्हणून, `cachePartition()` स्थिर मूल्य परत करायला लावा आणि
चाचण्या पुन्हा चालवा. कॉलर-बदल चाचणी अयशस्वी होते, कारण बॉबला अॅलिसचे
कॅश केलेले प्रोफाइल दिले जाते:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

पुढे जाण्यापूर्वी हॅश पूर्ववत करा.

## स्रोताचा उगम

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` आणि
  `ClientResponseCache` प्रकाशित `dist` बंडलमध्ये.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` आणि `acceptedContent()`.
- [कॅशिंग विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  आणि [पृष्ठांकन विनिर्देश](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->