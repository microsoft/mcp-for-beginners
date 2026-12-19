# टाइपस्क्रिप्टमधील बहु-राउंड-ट्रिप इनपुट

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

टाइप केलेले elicitation सहाय्यक, स्वाक्षरी केलेली स्थिती, स्पष्ट वापरकर्ता इनपुट आणि पुनर्प्रयत्न शिका
नवीन ID सह. वाचा [ओळख आणि replay सीमा](../../README.md#protect-continuation-state).

## पूर्वतयारी आणि सेटअप

standard-library test runner साठी Node.js 26.14.0 आणि Python 3.13.17 वापरा.
या निर्देशिकेत:

```powershell
npm ci
npm run build
```

मॉड्युलर क्लायंट/सर्व्हर/कोअर पॅकेजेसची आवृत्ती 2.4.0 निश्चित आहे, Node adapter ची आवृत्ती
2.1.2, Zod ची 4.6.7, आणि TypeScript ची 6.0.3 आहे. मॉड्युलर SDK साठी किमान समर्थित आवृत्ती
2.0.0 आहे; या नमुन्यात नवीन repository लक्ष्य वापरले आहे.

हा `cross-spawn` upstream 7.1.1 रिलीज कमिटला पिन करतो
`f408280b07671b1c24d22c7282259016da80403a`, repository च्या पद्धतीनुसार
पॅच केलेल्या Windows process-spawning dependency साठी. npm lockfile च्या
आर्काइव्ह अखंडतेची पडताळणी करते; TLS bypass ची गरज नाही.

## चालवा

```powershell
npm run client
```

अपेक्षित परिणाम `input_required: original request has ended`. टाइप करा `brief` जेव्हा
सूचित केले जाईल तेव्हा. या `complete:` सामग्री अॅरेमध्ये असते `brief note about MCP`.
यासह पुन्हा करा `decline` किंवा `cancel`; नोट नसलेला त्रुटी परिणाम अपेक्षित आहे.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
npm start -- --http
```

दुसऱ्या टर्मिनलमध्ये:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

परस्परसंवाद तोच आहे. Ctrl+C ने सर्व्हर थांबवा.

## पडताळा

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

पाच चाचण्या यशस्वी झालेल्या आणि `preview_note` साधनाची अपेक्षा करा. चाचण्या स्वतःचे सर्व्हर सुरू करतात आणि थांबवतात.
त्यांचे स्वतःचे सर्व्हर. Inspector शोध तपासतो; SDK client चाचण्या
संपूर्ण राउंड ट्रिप तपासतात. पहा [API स्रोत आणि पुरावे](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->