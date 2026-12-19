# MCP Apps

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** प्रगत; ऐच्छिक. **नियोजनाचा अंदाज:** ६०–१२० मिनिटे, यात समाविष्ट नाही
सेटअप. **पूर्वअट:** मधील सर्व्हर तयार करा आणि त्याची चाचणी घ्या
[मुख्य शिक्षणमार्ग](../README.md#your-learning-path).

**ऐच्छिक मार्ग:** एक्सप्लोर करा
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) किंवा
शिक्षणमार्गावर [परत जा](../README.md#your-learning-path).

MCP Apps मुळे सर्व्हरला टूलच्या
निकालासोबत परस्परसंवादी इंटरफेस देता येतो. सुसंगत होस्ट तो इंटरफेस
दाखवू शकतो, त्यामुळे स्वतंत्र फ्रंटएंड न बनवता शिकणाऱ्याला निकालासोबत काम करता येते.

## आढावा

या धड्यात MCP Apps एक्स्टेंशनची ओळख करून दिली आहे आणि सुसंगत होस्टमध्ये
एक साधे अॅप कसे तयार करून वापरून पाहायचे ते दाखवले आहे.

## शिकण्याची उद्दिष्टे

मधील संपूर्ण TypeScript नमुन्यासाठी `code/typescript/my-app`चालवा
`npm ci` यानंतर `npm test` त्या डिरेक्टरीमधून. ही चाचणी UI तयार करते
आणि stdio द्वारे अधिकृत SDK क्लायंट वापरून प्रत्येक टूल कॉल करते व प्रत्येक
रिसोर्स वाचते. नमुन्यांमध्ये modular SDK 2.4.0, MCP Apps extension 2.0.4,
आणि protocol वापरले आहे `2026-07-28`.

या धड्याच्या शेवटी, तुम्हाला पुढील गोष्टी करता येतील:

- MCP Apps म्हणजे काय हे स्पष्ट करा.
- MCP Apps कधी वापरायचे ते जाणून घ्या.
- स्वतःचे MCP Apps तयार करा आणि समाकलित करा.

## MCP Apps - हे कसे कार्य करते

MCP Apps ची संकल्पना म्हणजे असा प्रतिसाद देणे, जो प्रत्यक्षात रेंडर करण्यासाठीचा एक घटक असतो. अशा घटकात दृश्यरूप आणि परस्परसंवाद दोन्ही असू शकतात; उदाहरणार्थ, बटणावर क्लिक करणे, वापरकर्त्याचा इनपुट आणि इतर गोष्टी. सर्व्हर-साइड आणि आपल्या MCP Server पासून सुरुवात करूया. MCP App घटक तयार करण्यासाठी तुम्हाला टूल आणि अॅप्लिकेशन रिसोर्स तयार करावा लागतो. हे दोन्ही भाग resourceUri द्वारे जोडलेले असतात. 
खालील तुकडे आवश्यक घटक दाखवतात; सर्व imports, resource
[संपूर्ण नमुना](./code/typescript/README.md) नोंदणी आणि स्टार्टअप सूचना यांसाठी वापरा
नोंदणी आणि स्टार्टअप सूचना.

हे एक उदाहरण आहे. यात काय समाविष्ट आहे आणि प्रत्येक भाग काय करतो, ते पाहूया:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

हे चित्र घटक आणि त्यामागील लॉजिक तयार करण्याची रचना दाखवते.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

आता बॅकएंड आणि फ्रंटएंडच्या जबाबदाऱ्या अनुक्रमे समजून घेऊया.

### बॅकएंड

आपल्याला येथे दोन गोष्टी करायच्या आहेत:

- ज्या टूल्सशी संवाद साधायचा आहे त्यांची नोंदणी करणे.
- घटक परिभाषित करणे. 

**टूलची नोंदणी**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

आधीचा कोड वर्तन स्पष्ट करतो; तो `get-time`नावाचे टूल उपलब्ध करतो. त्याला कोणताही इनपुट लागत नाही, पण त्यातून सध्याची वेळ मिळते. इनपुट स्वीकारण्याची गरज असलेल्या टूल्ससाठी `inputSchema` परिभाषित करण्याची क्षमताही आपल्याकडे आहे. 

**घटकाची नोंदणी**

त्याच फाइलमध्ये आपल्याला घटकाचीही नोंदणी करावी लागेल:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

लक्षात घ्या, आपण `resourceUri` घटकाला त्याच्या टूल्सशी जोडण्यासाठी वापरतो. UI फाइल लोड करून घटक परत देणारा कॉलबॅकही महत्त्वाचा आहे.

### घटकाचा फ्रंटएंड

बॅकएंडप्रमाणेच, येथेही दोन भाग आहेत:

- निव्वळ HTML मध्ये लिहिलेला फ्रंटएंड.
- इव्हेंट हाताळणारा आणि काय करायचे ते ठरवणारा कोड; उदा. टूल्स कॉल करणे किंवा पॅरंट विंडोला संदेश पाठवणे.

**वापरकर्ता इंटरफेस**

वापरकर्ता इंटरफेस पाहूया.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**इव्हेंट जोडणी**

शेवटचा भाग म्हणजे इव्हेंट जोडणी. म्हणजे आपल्या UI मधील कोणत्या भागाला इव्हेंट हँडलर आवश्यक आहेत आणि इव्हेंट घडल्यास काय करायचे, हे ठरवणे:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

वरीलप्रमाणे, DOM घटकांना इव्हेंटशी जोडण्यासाठी हा नेहमीचा कोड आहे. येथे विशेष लक्ष देण्यासारखे म्हणजे `callServerTool` कॉल, जो शेवटी बॅकएंडवरील टूल कॉल करतो.

## MCP Apps समर्थन असलेले आणि नसलेले होस्ट

MCP Apps हे `io.modelcontextprotocol/ui`.
नावाचे ऐच्छिक, स्थिर एक्स्टेंशन आहे. याला समर्थन देणारा होस्ट हे एक्स्टेंशन
`io.modelcontextprotocol/clientCapabilities` प्रत्येक विनंतीमध्ये जाहीर करतो. या
[एक्स्टेंशनच्या आढाव्यात](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
एक्स्टेंशनचा उल्लेख नसल्यास त्याला असमर्थित समजावे, असे सांगितले आहे. तसेच, UI-सुधारित टूल्स देणाऱ्या
सर्व्हरने UI एक्स्टेंशनला समर्थन न देणाऱ्या क्लायंटसाठीही अर्थपूर्ण मजकूर
परिणाम द्यावा.

| टप्पा | जाहीर करणारा होस्ट `io.modelcontextprotocol/ui` | एक्स्टेंशन नसलेला होस्ट |
| --- | --- | --- |
| टूल्सची यादी | वाचतो `_meta.ui.resourceUri` आणि कदाचित `ui://` रिसोर्स आधीच लोड करतो. | सामान्य टूल पाहतो; UI मेटाडेटाचा त्याला उपयोग नसतो. |
| टूल कॉल करणे | UI रिसोर्स रेंडर करतो—सहसा `_meta.ui.csp`लागू करणाऱ्या सँडबॉक्स केलेल्या iframe मध्ये—आणि त्याला निकाल देतो. | फक्त टूलचा `content`निकाल दाखवतो; उदाहरणार्थ, `get-time`. |
| पुढील कृती | अॅप `callServerTool()` होस्टमार्फत कॉल करतो. | मॉडेल किंवा वापरकर्ता थेट टूल्स कॉल करतो. |
| सर्व्हर काय गृहीत धरू शकतो | फक्त एक्स्टेंशन जाहीर केले गेले आहे एवढेच. होस्ट तरीही ते रेंडर न करण्याचा निर्णय घेऊ शकतो. | रेंडर करण्याबाबत काहीही नाही. मजकूराचा निकाल स्वतःपुरता पूर्ण असला पाहिजे. |

या धड्यातील नमुन्यातील प्रत्येक टूल मजकूराचा निकाल देते, त्यामुळे इंटरफेस रेंडर
करू न शकणाऱ्या होस्टमध्येही ते कार्य करते. नमुन्यातील
[सर्व्हर चाचणी](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) साधा SDK क्लायंट वापरते
जो UI एक्स्टेंशन जाहीर करत नाही; तो प्रत्येक टूल कॉल करतो आणि प्रत्येक निकालातील
मजकूर तपासतो. सराव म्हणून, माहिती फक्त इंटरफेसमध्ये देऊ नका आणि
protocol `2026-07-28` ला समर्थन म्हणजे MCP Apps ला समर्थन, असे समजू नका; त्याऐवजी
जाहीर केलेले एक्स्टेंशन तपासा.

## वापरकर्त्याचा इनपुट हाताळणे

आतापर्यंत आपण असे घटक पाहिले, ज्यात बटणावर क्लिक केल्यावर टूल कॉल होते. आता इनपुट फील्डसारखे आणखी UI घटक जोडून टूलला आर्ग्युमेंट पाठवता येतात का ते पाहूया. FAQ कार्यक्षमता तयार करूया. ती अशी कार्य करेल:

- वापरकर्त्याला, उदाहरणार्थ “Shipping” असा शोधशब्द टाइप करता येईल असे बटण आणि इनपुट घटक असावा. यामुळे बॅकएंडवरील FAQ डेटामध्ये शोध घेणारे टूल कॉल झाले पाहिजे.
- उल्लेख केलेल्या FAQ शोधाला समर्थन देणारे टूल.

आधी बॅकएंडमध्ये आवश्यक समर्थन जोडूया:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

येथे आपण `inputSchema` कसे भरतो आणि त्याला `zod` असा स्कीमा देतो, ते दिसते:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

वरील स्कीमामध्ये आपण `query` नावाचा इनपुट पॅरामीटर घोषित केला आहे; तो “shipping” या डीफॉल्ट मूल्यासह ऐच्छिक आहे. 

ठीक आहे, आता पुढे *mcp-app.html* जाऊन यासाठी कोणता UI तयार करायचा ते पाहूया:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

दिसणारे लेबल इनपुटची ओळख करून देते. पुढे, इव्हेंट्स
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

मध्ये जोडूया.

- परस्परसंवादी UI घटकांचे संदर्भ तयार करा.
- बटण क्लिक हाताळून इनपुट घटकाचे मूल्य मिळवा आणि `app.callServerTool()` ला `name` आणि `arguments` सह कॉल करा; येथे शेवटचा पॅरामीटर `query` मूल्य म्हणून देतो. 

तुम्ही `callServerTool` कॉल केल्यावर प्रत्यक्षात काय होते, तर तो पॅरंट विंडोला संदेश पाठवतो आणि ती विंडो शेवटी MCP Server ला कॉल करते.

### वापरून पाहा

हे वापरून पाहिल्यावर आता आपण पुढील गोष्टी पाहायला हव्यात:
ही चित्रे उदाहरण दाखवतात; होस्टचे इंटरफेस वेगवेगळे असू शकतात.

![लोडिंग प्रतिसाद आणि Get FAQ Response बटणासह FAQ क्वेरी फील्ड](../../../../translated_images/mr/faq.f78abe6b2cc68c83.webp)

आणि येथे “warranty” सारखा इनपुट देऊन प्रयत्न केला आहे

![एक वर्षाच्या वॉरंटीचा प्रतिसाद आणि सर्व्हरची वेळ दाखवणारी Warranty क्वेरी](../../../../translated_images/mr/faq-input.3e276f1c3d7e061e.webp)

हा कोड चालवण्यासाठी, येथे जा: [कोड विभाग](./code/README.md)

## Visual Studio Code मध्ये चाचणी

नमुना सर्व्हर चालू असताना, **Copilot** हा VS Code सत्राचा
लक्ष्य म्हणून निवडा. चालवा **MCP: Add Server**, आणि निवडा **HTTP**, त्यानंतर नोंद करा
`http://127.0.0.1:3001/mcp`. सर्व्हरला नाव द्या, मग निवडा **Global** >
**Copilot Global**. स्वीकारण्यापूर्वी विश्वासाबाबतच्या कोणत्याही सूचनांचे पुनरावलोकन करा. इतर कॉन्फिगरेशन ठिकाणांसाठी
[कॉन्फिगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
पहा.

होस्टला `get-faq` वापरण्यास सांगा आणि टूल-कॉलचे तपशील तपासा. मॉडेलची
निवड आणि होस्टचा इंटरफेस वेगवेगळा असू शकतो:

![Search FAQ टूल चालवण्याची परवानगी VS Code मागते.](../../../../translated_images/mr/vscode-run.16cbab9436499f32.webp)

उदाहरणार्थ, होस्ट FAQ इंटरफेस रेंडर करू शकतो:

![वॉरंटीचा प्रतिसाद दाखवणारा VS Code मधील FAQ इंटरफेस.](../../../../translated_images/mr/vscode-ui.f2771dcfce25ca0f.webp)

## असाइनमेंट

रॉक-पेपर-सिझर्सचा खेळ तयार करा. त्यात पुढील गोष्टी असाव्यात:

UI:

- पर्याय असलेली ड्रॉप-डाउन यादी
- निवड सबमिट करण्यासाठी बटण
- कोणी काय निवडले आणि कोण जिंकले हे दाखवणारे लेबल

सर्व्हर:

- “choice” इनपुट घेणारे rock paper scissor tool असावे. तसेच त्याने संगणकाची निवड दाखवून विजेता ठरवावा

## उपाय

[उपाय](./assignment/README.md)

## सारांश

MCP Apps मुळे सर्व्हरला त्याच्या डेटासोबत इंटरफेसही देता येतो. होस्ट
हा इंटरफेस iframe मध्ये दाखवू शकतो आणि त्याचे संदेश सर्व्हरकडे पाठवू शकतो.
JavaScript आणि React साठीच्या लायब्ररी हे संवाद व्यवस्थापित करण्यात मदत करतात.

## मुख्य मुद्दे

तुम्ही पुढील गोष्टी शिकलात:

- डेटा आणि UI दोन्ही वैशिष्ट्ये द्यायची असतील, तेव्हा MCP Apps हे उपयुक्त ठरू शकणारे नवीन मानक आहे.
- होस्ट अॅप इंटरफेस iframe मध्ये अलग ठेवू शकतात. केवळ अलग ठेवणे म्हणजे
  अॅप, त्याच्या परवानग्या आणि होस्टच्या सुरक्षा नियंत्रणांचे पुनरावलोकन करण्याची गरज संपत नाही.

## तुमची समज तपासा

अॅपला iframe मध्ये ठेवले, एवढ्यानेच त्यावर विश्वास ठेवणे सुरक्षित होते का? नाही. अॅप,
परवानग्या, संदेश हाताळणी आणि होस्टच्या सुरक्षा नियंत्रणांचेही पुनरावलोकन करा.

## पुढे काय

यावर परत जा [शिक्षणमार्ग](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->