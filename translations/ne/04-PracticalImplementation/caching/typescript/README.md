# TypeScript मा क्याटलग क्यास गर्नुहोस्

> यो पाठ लक्षित छ [MCP विशिष्टीकरण 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो पोर्ट [क्यासिङ पाठ](../README.md) ले उही क्याटलग उपलब्ध गराउँछ
TypeScript SDK प्रयोग गरेर। यसका परीक्षणहरूले प्रत्येक
परिदृश्यमा सर्भरसम्म पुग्ने अनुरोधहरूको सङ्ख्या
[अनुरोध-गणना तालिका](../README.md#count-the-requests-that-reach-the-server),
बाट देखाउँछन्, त्यसैले पहिले Python पाठ पूरा गर्नुहोस्।

## पूर्वावश्यकताहरू र सेटअप

Node.js 26.14.0 प्रयोग गर्नुहोस्। यस डाइरेक्टरीमा:

```powershell
npm ci
npm run build
```

मोड्युलर क्लाइन्ट, सर्भर र कोर प्याकेजहरू 2.4.0 मा पिन गरिएका छन्, Zod भने
4.6.7, `@types/node` 26.0.0 मा र TypeScript 6.0.3 मा पिन गरिएको छ।

यो `cross-spawn` ले अपस्ट्रीम 7.1.1 रिलीज कमिट पिन गर्छ
`f408280b07671b1c24d22c7282259016da80403a`—रिपोजिटरीको परम्पराअनुसार
प्याच गरिएको Windows प्रक्रिया-स्पोनिङ निर्भरताका लागि। npm ले
लकफाइलको अभिलेख अखण्डता प्रमाणित गर्छ; TLS बाइपास आवश्यक पर्दैन।

## चलाउनुहोस्

```powershell
npm run client
```

क्लाइन्टले stdio मार्फत सर्भर सुरु गर्छ र प्रत्येक रिडले के फर्कायो भनेर प्रिन्ट गर्छ।
Python पाठमा जस्तै, प्रतिक्रिया नम्बर दोहोरिएमा क्लाइन्टले त्यो रिड
आफ्नो क्यासबाट उपलब्ध गराएको हो:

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

वास्तविक आउटपुट थप धेरै लाइनमा फैलिएको हुन्छ। प्रत्येक रिपोर्ट रिडका लागि दुई
अनुरोध लाग्छन्: एउटा `input_required` राउन्ड, त्यसपछि जवाफ बोकेको पुनःप्रयास।
दुवै क्यास हुँदैनन्, त्यसैले नम्बरहरू बीचमा छुट्छन्।

`npm start` कुनै पनि MCP क्लाइन्टका लागि stdio मार्फत उही क्याटलग उपलब्ध गराउँछ।

## फाइलहरू बुझ्नुहोस्

| फाइल | यसले के गर्छ |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | क्याटलग सर्भर, प्रत्येक सर्भरसम्म पुग्ने अनुरोधको `RequestLog` लग, र फिक्स्चर bearer token पछाडि रहेको in-process Streamable HTTP endpoint। |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` प्रमाणीकरण सन्दर्भका लागि `createCatalogClient()`, र `readWithInput()` MRTR राउन्डहरूका लागि। |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) र [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | माथिको stdio डेमो। |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | प्रत्येक अनुरोध-गणना परिदृश्यका लागि एउटा परीक्षण। |

सर्भरले low-level `Server` प्रयोग गर्छ, किनकि क्याटलगले आफ्नै
पृष्ठहरू नियन्त्रण गर्छ। यसले सूची सङ्केत सर्वरभरि सेट गर्छ `cacheHints` मार्फत र फर्काउँछ
`ttlMs` र `cacheScope` प्रत्येक रिडमा, Python सर्भरले जस्तै।

`createCatalogClient()` पिन गर्छ `2026-07-28`, पास गर्छ `cachePartition` र एउटा
वैकल्पिक साझा `responseCacheStore`, अनि MRTR को स्वचालित पूर्ति बन्द गर्छ।
अर्को खण्डले यसको कारण बताउँछ।

## TypeScript क्लाइन्टले कसरी क्यास गर्छ

TypeScript क्लाइन्टले पूर्वनिर्धारित रूपमा क्यास गर्छ र प्रत्येक
क्लाइन्टको आफ्नै इन-मेमोरी स्टोर हुन्छ। परीक्षणहरूले देखाउने यसका भिन्नताहरू यस्ता छन्:

| व्यवहार | Python `mcp` 2.3.0 | TypeScript क्लाइन्ट 2.4.0 |
| --- | --- | --- |
| कर्सरबिनाको सूची | पहिलो पृष्ठ मात्र क्यास गर्छ। | सबै पृष्ठहरू हेर्छ र पहिलो पृष्ठका सङ्केतहरूअन्तर्गत एउटा समग्र नतिजा क्यास गर्छ। यहाँ पहिलो पटकको सूचीले दुई अनुरोध पठाउँछ। |
| कर्सरसहितको सूची, जसमा `""` | सधैँ सर्भरसम्म पुग्छ। एउटा `-32602` त्रुटिले क्यास गरिएको पहिलो पृष्ठ हटाउँछ। | सधैँ सर्भरसम्म पुग्छ। एउटा `-32602` त्रुटिले केही पनि हटाउँदैन, त्यसैले प्रयोगशालाले `cacheMode: 'refresh'` फेरि सुरु गर्न पास गर्छ। |
| निजी विभाजन | `CacheConfig(partition=...)` | यो `cachePartition` विकल्प। |
| घडी | `CacheConfig(clock=...)` | `Date.now`, क्लाइन्ट बनाउँदा पढिन्छ। परीक्षणहरूले `Date` लाई नक्कली बनाउँछन्। |
| कुनै `subscriptions/listen` स्ट्रिममा सूची परिवर्तन वा स्रोत अद्यावधिक | SDK ले प्रविष्टि स्वतः हटाउँछ। | SDK ले प्रविष्टि स्वतः हटाउँछ। |
| मार्फत प्राप्त नतिजा `input_required`, वा बीउ दिइएको पुनःप्रयास | कहिल्यै क्यास हुँदैन। | `readResource()` स्वतः पूरा भएको आदानप्रदानको अन्तिम नतिजा URI मात्रलाई कुञ्जी बनाएर क्यास गर्छ, र पछि बीउ दिइएको पुनःप्रयासमा त्यो प्रविष्टि उपलब्ध गराउँछ। |

विशिष्टीकरणअनुसार जवाफ बोकेको पुनःप्रयासबाट आएका नतिजाहरू `inputResponses` वा
`requestState` **अवश्य पनि हुँदैन** क्यास गरिनु। यसले क्लाइन्टहरूले **अवश्य पनि हुँदैन** उपलब्ध गराउनु
त्यस्तो अनुरोधका लागि क्यास गरिएको प्रतिक्रिया, जसको विधि वा प्यारामिटरहरू
त्यो प्रतिक्रिया उत्पादन गर्ने अनुरोधभन्दा फरक छन्। अन्तिम पङ्क्तिले दुवै नियम तोड्छ। canary परीक्षणले
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` यो प्रमाणित गर्छ: बीउ दिइएको `json` पुनःप्रयासले क्यास गरिएको `csv` रिपोर्ट पाउँछ।

त्यसैले प्रयोगशालाको क्लाइन्टले सेट गर्छ `inputRequired: { autoFulfill: false }`. त्यसपछि
`readResource()` ले `input_required` नतिजा अस्वीकार गर्छ, जसमा
`UNSUPPORTED_RESULT_TYPE`रहेको हुन्छ, र `readWithInput()` हरेक राउन्डलाई
`client.request()`मार्फत चलाउँछ, जसले प्रतिक्रिया क्यास न पढ्छ न लेख्छ। यदि
SDK अपग्रेडपछि canary असफल हुन थाल्यो भने, यो सुरक्षा हटाउनुअघि
रिलीज नोटहरू जाँच गर्नुहोस्।

विशिष्टीकरणले प्रत्येक पृष्ठलाई स्वतन्त्र रूपमा क्यास गर्न मिल्ने प्रतिक्रियाका रूपमा वर्णन गर्छ।
समग्र नतिजा SDK को डिजाइन छनोट हो; यहाँ यो सुरक्षित रहन्छ, किनकि
सर्भरले प्रत्येक पृष्ठमा एउटै `cacheScope` लागू गर्छ, जसरी विशिष्टीकरणले
आवश्यक ठान्छ।

## प्रमाणित गर्नुहोस्

```powershell
npm test
```

अपेक्षा गर्नुहोस् `pass 8` र `fail 0`. परीक्षणहरूले सर्भरलाई प्रक्रियाभित्रै चलाउँछन्
अनुकूलित `fetch`सहितको Streamable HTTP मार्फत, त्यसैले कुनै पोर्टमा सुनिरहेको हुँदैन।
फिक्स्चर टोकनहरू `Bearer local-alice` र `Bearer local-bob` को स्थानमा प्रयोग हुन्छन्
प्रमाणित प्रमाणहरू; ती वास्तविक प्रमाणीकरण होइनन्।

अभ्यासका लागि, `cachePartition()` लाई स्थिर मान फर्काउने बनाउनुहोस् र
परीक्षणहरू फेरि चलाउनुहोस्। कलर-स्विच परीक्षण असफल हुन्छ, किनकि Bob लाई Alice को
क्यास गरिएको प्रोफाइल दिइन्छ:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

जारी राख्नुअघि ह्यास पुनःस्थापित गर्नुहोस्।

## स्रोतको उत्पत्ति

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` र
  `ClientResponseCache` प्रकाशित `dist` बन्डलमा।
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` र `acceptedContent()`.
- [क्यासिङ विशिष्टीकरण](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  र [पृष्ठाङ्कन विशिष्टीकरण](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->