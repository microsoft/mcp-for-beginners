# मॉड्यूल 02 माइग्रेशन साक्ष्य

सत्यापन किया गया **3 दिसंबर, 2026 (UTC)**. यह रिपोर्ट अंग्रेज़ी के
मॉड्यूल 02 के पाठों और `samples/cimd-dcr-auth`, पूरे पाठ्यक्रम को नहीं।
यह माइग्रेशन अलग निर्भरता अपडेट पर आधारित है, जो
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
यह उस पुल अनुरोध को मर्ज, संशोधित या प्रतिस्थापित नहीं करता।

## लक्ष्य और स्रोत-आधार

- प्रोटोकॉल: [MCP `2026-07-28`][spec], नवीनतम आधिकारिक स्थिर संशोधन
  सत्यापन की तारीख पर देखा गया।
- रनटाइम: Node.js **26.14.0**, npm **11.21.3**.
- आधिकारिक TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, आधिकारिक रिलीज़ स्रोत से commit पर निर्मित
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  निर्मित CLI का `--version` लौटाता है `2.17.0`.

नमूना सत्यापित SDK घोषणाओं और इन अपस्ट्रीम स्रोतों का अनुसरण करता है:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([आधुनिक सर्विंग फ़ैक्टरी][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([प्रिमिटिव पंजीकरण और स्कोप चुनौतियाँ][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth ऑर्केस्ट्रेशन और issuer बाइंडिंग][oauth]).

ये स्रोत-संदर्भ हैं, यह दावा नहीं कि पाठ्यक्रम का नमूना कॉपी किया गया है
किसी अपस्ट्रीम नमूने से। पाठ्यक्रम के परीक्षण मौलिक एकीकरण कोड हैं।

## मूल कमांड के परिणाम

यहाँ से चलाएँ `02-Security/samples/cimd-dcr-auth` ऊपर दिए गए रनटाइम के साथ:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| जाँच | देखा गया परिणाम |
| --- | --- |
| स्वच्छ lockfile इंस्टॉलेशन | सफल |
| TypeScript strict बिल्ड | सफल |
| मूल परीक्षण | 21 सफल, जिनमें मूल 12 परीक्षण शामिल हैं |
| वास्तविक Inspector CLI एकीकरण | 1 सफल: टूल सूचीबद्ध करना, दोनों टूल कॉल करना |
| पहले का मूल npm audit | Exit 0; कोई निष्कर्ष नहीं मिला |
| अंतिम audit रीफ़्रेश | असत्यापित: HTTP 429; registry TLS का सीधा अनुरोध विफल |

`test:inspector` को आवश्यक है `INSPECTOR_CLI` इंस्टॉल किए गए या
स्रोत से बनाए गए 2.17.0 CLI एंट्री पॉइंट का नाम बताने के लिए। यह उस फ़ाइल को उसी Node
एक्ज़िक्यूटेबल के साथ चलाता है जिसका उपयोग टेस्ट रनर करता है। यह Inspector को वैश्विक रूप से इंस्टॉल नहीं करता और न ही
किसी व्यक्ति के सहेजे गए OAuth क्रेडेंशियल का उपयोग करता है।

Inspector के npm आर्टिफ़ैक्ट का सत्यापन नहीं किया गया: कॉन्फ़िगर की गई registry ने
audit की तैयारी के दौरान 2.17.0 आर्टिफ़ैक्ट उपलब्ध नहीं कराया। यहाँ सफल
निष्पादन आधिकारिक **स्रोत बिल्ड**, का प्रमाण है,
इसका नहीं `npx` कि हर registry में वह रिलीज़ उपलब्ध होती है।

कॉन्फ़िगर की गई registry के विरुद्ध अंतिम advisory रीफ़्रेश में HTTP
`429 Too Many Requests`मिला। एक अलग अनुरोध `registry.npmjs.org` विफल हुआ
उसका TLS handshake; TLS सत्यापन बंद नहीं किया गया था। पहले के एक सफल
audit में कोई निष्कर्ष नहीं मिला, लेकिन दोनों विफल रीफ़्रेश स्वच्छ audit नहीं हैं।

## परीक्षण क्या जाँचते हैं

रिसोर्स सर्वर परीक्षणों और सामान्य स्टार्टअप, दोनों में एक ही एप्लिकेशन फ़ैक्टरी और JWT सत्यापक का उपयोग करता है।
प्रोडक्शन में प्रमाणीकरण को बायपास करने का कोई तरीका नहीं है।
अलग-थलग issuer केवल `test/` के अंतर्गत मौजूद है और हर फ़िक्स्चर के लिए नई हस्ताक्षर-कुंजियाँ
बनाता है।

- वास्तविक HTTP `server/discover`, `tools/list`, और दोनों `tools/call`
  ऑपरेशन; आधुनिक अनुरोध मेटाडेटा और मिरर किए गए हेडर।
- `resultType: "complete"`, निजी discovery/सूची कैश संकेत, असमर्थित
  वर्शन `-32022`, पुराने initialization को अस्वीकार करना, और `405` के लिए
  सेशन-शैली के GET/DELETE ऑपरेशन।
- JWT सत्यापन, अनुपस्थित और गलत प्रारूप वाला authorization, समाप्ति, issuer,
  audience, client पहचान, scopes, Host और Origin का व्यवहार।
- `403 insufficient_scope` पहले खोजे जा सकने वाले scope challenge के साथ
  `greet` चलता है; `registration-info` सत्यापित कॉल करने वालों के लिए उपलब्ध रहता है।
- रिसोर्स संकेतकों के साथ आधिकारिक SDK S256 authorization-code एक्सचेंज।
  परीक्षण issuer कोड को उसकी चुनौती, client, redirect URI
  और resource से बाँधता है, फिर एक वास्तविक JWT जारी करता है जिसे रिसोर्स सर्वर स्वीकार करता है।
- एक्सचेंज से पहले RFC 9207 issuer जाँच, issuer का सटीक मिलान, और
  दूसरा authorization server चुनते समय issuer-कुंजीबद्ध पंजीकरण।
- DCR अनुरोध/प्रतिक्रिया संगतता, CIMD पहचानकर्ता/दस्तावेज़ का आकार, और
  सेवा विफलताओं को प्रमाणीकरण
  की सफलता या अमान्य user-token फ़ॉलबैक के बजाय त्रुटियों के रूप में बनाए रखना।

इस नमूने में resources, prompts, subscriptions, application state handles या MRTR
इंटरैक्शन उपलब्ध होने का दावा नहीं किया गया है। उनकी सुरक्षा आवश्यकताएँ
पाठों में समझाई गई हैं, उन्हें लागू किए गए परीक्षण कवरेज के रूप में प्रस्तुत नहीं किया गया है।

## दस्तावेज़ीकरण और कवरेज की सीमाएँ

सभी छह अंग्रेज़ी सुरक्षा पाठ और नमूना README लक्ष्य
संशोधन और वर्तमान authorization/सुरक्षा स्रोतों की पहचान करते हैं। दिए गए संदर्भ
लिंक सुधार शामिल हैं। अनुवाद और अनूदित चित्र अपरिवर्तित हैं;
अनुवाद कार्यप्रवाह को इन्हें इन अंग्रेज़ी स्रोतों से फिर से बनाना होगा।

अनुवाद स्रोत, इनके सापेक्ष `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

मानक सीमित Markdown lint अब भी **विफल हो रहा है** मौजूदा फ़ॉर्मैटिंग के कारण:
अपरिवर्तित सुरक्षा आधाररेखा के 666 की तुलना में 659 निष्कर्ष, मूल सात दस्तावेज़ों में।
पंक्ति लंबाई को छोड़कर की गई अलग तुलना में
278 की तुलना में 272 निष्कर्ष मिलते हैं। माइग्रेशन स्वच्छ lint
परिणाम का दावा नहीं करता और न ही repository-व्यापी lint नियमों को दबाता है।

सीमित Markdown लिंक ऑडिट में सभी 37 स्थानीय फ़ाइल लिंक सही पाए गए और
नए अनुरोध-मॉडल एंकर जाँचे गए। 77 अलग-अलग बाहरी URL में से 75 ने
सफलतापूर्वक जवाब दिया। ISO 27001 पृष्ठ ने HTTP 403 लौटाया, और लिंक किया गया Microsoft
Tech Community API Management लेख HTTP 400 लौटाया; दोनों
**असत्यापित हैं**, इन्हें न तो निश्चित रूप से टूटा हुआ माना गया है, न चुपचाप सफल गिना गया है।
कच्चे HTML लिंक, कोड ब्लॉक के भीतर के URL और असंबंधित एंकर
इस जाँच का हिस्सा नहीं थे।

OAuth परीक्षण loopback issuer के साथ सहमति और redirect का अनुकरण करते हैं।
ये वास्तविक पहचान-प्रदाता के/ब्राउज़र परीक्षण नहीं हैं। सार्वजनिक HTTPS CIMD
होस्टिंग और फ़ेचिंग, वास्तविक उपयोगकर्ता सहमति, प्रदाता डैशबोर्ड सेटिंग,
refresh-token नीति, क्लाउड परिनियोजन और प्रोडक्शन SSRF/आउटबाउंड ट्रैफ़िक
प्रवर्तन अब भी **असत्यापित है**. अनुरक्षण में रहने वाले authorization प्रदाता का उपयोग करें
और लागू करें [वर्तमान authorization][auth] और [सुरक्षा मार्गदर्शन][security]
परिनियोजन से पहले।

निर्भरता ऑडिट पैकेज-मैनेजर का किसी एक समय का परिणाम है, न कि
सुरक्षा मंज़ूरी, GitHub अलर्ट का निपटारा या हर
टूल के व्यवहार का ऑडिट। कच्चे अलर्ट रिकॉर्ड और निजी ऑडिट डेटा
इस सार्वजनिक रिपोर्ट में शामिल नहीं हैं।

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->