# उदाहरण: मूलभूत होस्ट

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

स्थानिक संदर्भ होस्ट, जो सध्याच्या MCP सर्व्हरशी जोडतो आणि
वेगळ्या origin च्या iframe sandbox द्वारे tool UI प्रदर्शित करतो. तो उत्पादन-स्तरीय
मनमानी अविश्वसनीय अनुप्रयोगांसाठी सुरक्षा सीमा नाही.

हा मूलभूत होस्ट स्थानिक विकासादरम्यान MCP Apps तपासण्यासाठी देखील वापरता येतो.

## तुम्ही काय शिकाल

होस्टला स्थानिक app server शी जोडा आणि तो tool UI कसा प्रदर्शित करतो ते तपासा.

## पूर्वतयारी

Node.js 26.14.0 LTS आणि ब्राउझर वापरा. संपूर्ण repository clone पासून सुरुवात करा आणि
पुनरावलोकन करा [MCP Apps धड्याचे](../../../README.md).

## मुख्य फाइल्स

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React होस्ट
  टूल निवड, पॅरामीटर्स आणि iframe व्यवस्थापनासाठी.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - बाह्य
  व्हॅलिडेशन आणि द्विदिश संदेश रिले असलेला iframe प्रॉक्सी.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - सर्व्हर कनेक्शन,
  टूल कॉलिंग आणि AppBridge सेटअप.

## सुरुवात करणे

चालवा `npm test` Vitest 4 सह थीम regression तपासणीसाठी, आणि
`npm run build` दोन्ही होस्ट पेजेसचे type-check आणि bundle करण्यासाठी.
प्रथम तयार करा आणि सुरू करा [App server](../../../code/typescript/README.md).
त्यानंतर, या डिरेक्टरीतून होस्ट सुरू करा:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

डीफॉल्टनुसार, होस्ट याला जोडतो `http://127.0.0.1:3001/mcp` पिन केलेल्या discovery सह, SSE किंवा legacy fallback शिवाय. दोन्ही होस्ट पोर्ट
`2026-07-28` 8080 आणि 8081 मोकळे असणे आवश्यक आहे. सर्व्हर फक्त
यांनाच बाइंड होतात `127.0.0.1` आणि नाकारतात
सूचीत नसलेले Hosts आणि Origins. वेगवेगळे MCP endpoints कॉन्फिगर करण्यासाठी JSON
मधील array वापरा `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

ब्राउझरमध्ये, सर्व्हर निवडा आणि `get-time` टूल, त्यानंतर निवडा **कॉल
टूल**. परत आलेला timestamp आणि प्रदर्शित केलेला इंटरफेस तपासा; timestamp
बदलतो.

## रचना

UI वेगळा ठेवण्यासाठी हे उदाहरण double-iframe sandbox pattern वापरते:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**दोन iframe का??**

- बाह्य iframe वेगळ्या origin वर चालतो (पोर्ट 8081), ज्यामुळे थेट
  होस्टमध्ये प्रवेश रोखला जातो.
- अंतर्गत iframe ला HTML मिळतो `srcdoc` द्वारे आणि sandbox ने मर्यादित केला जातो
  attributes.
- संदेश बाह्य iframe मधून जातात; तो त्यांची पडताळणी करून त्यांना रिले करतो.

Origin वेगळे ठेवणे आणि sandbox निर्बंध यांमुळे होस्ट DOM मधील प्रवेश कमी होतो.
बाह्य app content वर विश्वास ठेवण्यापूर्वी संदेश व्हॅलिडेशन, CSP, परवानगी असलेले resource domains, authorization,
आणि deployment कॉन्फिगरेशन तपासा.

## समस्यानिवारण

होस्ट कनेक्ट होत नसल्यास, app server येथे चालू आहे का ते तपासा
`http://127.0.0.1:3001/mcp` आणि 8080 व 8081 पोर्ट मोकळे आहेत का ते पाहा.
इंटरफेस दिसत नसल्यास, tool result तपासा आणि app
server चे UI पुन्हा तयार करा.

## तुमची समज तपासा

iframe निर्बंधांमुळे app ची सुरक्षा नियंत्रणे तपासण्याची गरज संपते का? नाही.
संदेश व्हॅलिडेशन, परवानग्या आणि deployment सेटिंग्जही तपासा.

## सारांश

होस्ट MCP सर्व्हरशी जोडतो आणि त्याच्याशी लिंक केलेले app resource प्रदर्शित करतो.

## पुढे काय

परत जा [MCP Apps धड्याकडे](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->