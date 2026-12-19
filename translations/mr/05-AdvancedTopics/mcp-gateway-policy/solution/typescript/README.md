# TypeScript मधील गेटवे धोरण

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यातील हा पोर्ट [Python fixture](../python/README.md) मॉड्युलर
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` आणि
`@modelcontextprotocol/server`). यात फक्त चाचण्या आहेत; मार्गदर्शक walkthrough नाही
स्क्रिप्ट. आधी वाचा [धड्याचा आढावा](../../README.md) प्रथम.

## पूर्वतयारी आणि सेटअप

Node.js 26.14.0 वापरा. या डिरेक्टरीमध्ये:

```powershell
npm ci
```

`npm ci` यामध्ये अचूक आवृत्त्या इन्स्टॉल करते `package-lock.json`. SDK पॅकेजेस
2.4.0 आवृत्तीवर निश्चित केली आहेत. लॅबमध्ये हे देखील वापरले जाते `jose` लॅब टोकन्सवर स्वाक्षरी करण्यासाठी आणि त्यांची पडताळणी करण्यासाठी
आणि `zod` टूल इनपुट स्कीमा साठी.

## पडताळणी

```powershell
npm test
npm run build
```

27 चाचण्या उत्तीर्ण होण्याची अपेक्षा ठेवा: सारांशात दिसते `tests 27`, `pass 27`, आणि
`fail 0`. `npm run build`
स्रोत आणि चाचण्यांचे strict mode मध्ये type-check करते आणि लिहिते `dist/`.

चाचण्या ऑफलाइन आहेत. फक्त गेटवे loopback पोर्टवर ऐकतो; हा पोर्ट
ऑपरेटिंग सिस्टम निवडते. गेटवे MCP सर्व्हर आणि provider stub ला
प्रक्रियेतच कॉल करतो, त्यामुळे या पोर्टवर सर्व्हर किंवा provider साठी स्वतंत्र listener नाही.

| चाचणी गट | निकष |
| --- | --- |
| "रूटिंग हेडर्स बॉडीशी जुळले पाहिजेत" | `Mcp-Method`, `Mcp-Name`, आणि प्रोटोकॉल आवृत्तीही बॉडीशी जुळली पाहिजे; `tools/list` याशिवाय `Mcp-Name` उत्तीर्ण होते. |
| "Mcp-Param-Region ने भाष्य केलेल्या region आर्ग्युमेंटशी जुळले पाहिजे" | SDK क्लायंट जुळवतो `Region`; अवैध annotations आणि हेडर/बॉडीतील विसंगती नाकारल्या जातात. |
| "प्रमाणीकरण हेडरमधून नव्हे, टोकनमधून होते" | Issuer, audience आणि expiry मधील त्रुटी (401) scope मधील त्रुटींपेक्षा वेगळ्या आहेत (403); ओळख केवळ टोकनमधून मिळते. |
| "अतिरिक्त प्रमाणीकरण" | Challenge, consent, scopes ची एकत्रित यादी, एक पुनर्प्रयत्न, नकार, मर्यादित पुनर्प्रयत्न आणि RFC 9207 `iss`. |
| "W3C trace context MCP hop मधून पुढे जाते" | तोच trace ID, नवीन span IDs, जतन केलेले `tracestate`, आणि टाकून दिलेले संवेदनशील baggage. |
| "टाकून दिलेल्या प्रतिसादासाठी दुसरा side effect न करता पुनर्प्रयत्न होतो" | त्याच operation key सह नवीन request ID दिल्यास एकच बुकिंग होते. |

धड्याचा [वर्तन पडताळा](../../README.md#verify-the-behavior) तक्ता
प्रत्येक चाचणीच्या नावाचा तिच्या निकषाशी संबंध दाखवतो.

## फाइल्स

| फाइल | यात काय आहे |
| --- | --- |
| `src/gateway.ts` | धोरण गेटवे, `startStack()`, आणि टाकून दिलेल्या प्रतिसादाची त्रुटी. |
| `src/mcpParams.ts` | `x-mcp-header` स्कॅनिंग, `Mcp-Param-*` एन्कोडिंग आणि हेडर/बॉडीची पडताळणी. |
| `src/server.ts` | `McpServer` सह `get_forecast` आणि `book_slot`, idempotent `BookingStore`, आणि `ProviderStub`. |
| `src/client.ts` | `HostClient`: हेडर मिररिंग, मर्यादित अतिरिक्त प्रमाणीकरण, trace context आणि सुरक्षित पुनर्प्रयत्न. |
| `src/tokens.ts` | लॅब issuer: HS256 टोकन्स, scope hierarchy, consent आणि code exchange यांसह `iss`. |
| `src/tracing.ts` | W3C `traceparent` पार्सिंग, baggage फिल्टरिंग आणि in-memory span log. |
| `test/gateway.test.ts` | 27 `node:test` चाचण्या चालतात `tsx`. |

## Python fixture मधील फरक

- अवैध `x-mcp-header`
  annotation साठी TypeScript SDK 2.4.0 चेतावणी नोंदवतो आणि तरीही टूल नोंदणी करतो. Python मध्ये `InvalidSignature`.
  म्हणून `src/mcpParams.ts` annotations स्वतः स्कॅन करतो आणि गेटवे तो
  स्कॅन वापरतो.
- SDK रूटिंग-हेडर तपासण्या अंतर्गत ठेवतो, त्यामुळे `src/gateway.ts` तपासतो
  `Mcp-Method`, `Mcp-Name`, तसेच प्रोटोकॉल आवृत्तीचीही स्वतः पडताळणी करतो.
- फक्त Python चाचण्यांमध्ये `resources/read` URI तपासणी, `Origin`
  आणि GET विनंत्या नाकारणे, तसेच नवीन key वापरून दुहेरी बुकिंगचे प्रात्यक्षिक समाविष्ट आहे. TypeScript
  गेटवे देखील `Origin` हेडर्स आणि POST नसलेल्या विनंत्या नाकारतो, पण
  TypeScript मधील कोणतीही चाचणी या मार्गांची चाचणी करत नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->