# MCP Apps

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** उन्नत; वैकल्पिक। **अनुमानित समय:** 60–120 मिनट, इसमें शामिल नहीं
सेटअप। **पूर्वापेक्षा:** बनाएँ और सर्वर का परीक्षण करें
[मुख्य शिक्षण पथ](../README.md#your-learning-path).

**वैकल्पिक पथ:** जानें
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) या
शिक्षण पथ पर [लौटें](../README.md#your-learning-path).

MCP Apps सर्वर को टूल
के परिणाम के साथ एक इंटरैक्टिव इंटरफ़ेस देने की सुविधा देता है। संगत होस्ट उस इंटरफ़ेस को प्रदर्शित कर सकता है, जिससे शिक्षार्थी अलग फ़्रंटएंड बनाए बिना परिणाम के साथ काम कर सकता है।
इस परिणाम के साथ अलग फ़्रंटएंड बनाए बिना काम कर सकता है।

## अवलोकन

यह पाठ MCP Apps एक्सटेंशन का परिचय देता है और दिखाता है कि संगत होस्ट में एक सरल ऐप कैसे बनाएँ और
आज़माएँ।

## सीखने के उद्देश्य

TypeScript के पूरे नमूने के लिए `code/typescript/my-app`चलाएँ
`npm ci` इसके बाद `npm test` उस डायरेक्टरी से। परीक्षण UI बनाता है
और stdio पर आधिकारिक SDK क्लाइंट का उपयोग करके हर टूल को कॉल करता है और हर रिसोर्स को पढ़ता है।
नमूनों में modular SDK 2.4.0, MCP Apps extension 2.0.4,
और protocol `2026-07-28`.

इस पाठ के अंत तक, आप यह कर सकेंगे:

- समझाएँ कि MCP Apps क्या हैं।
- बताएँ कि MCP Apps का उपयोग कब करना चाहिए।
- अपने MCP Apps बनाएँ और एकीकृत करें।

## MCP Apps — यह कैसे काम करता है

MCP Apps का विचार ऐसा उत्तर देना है जो मूलतः रेंडर किया जाने वाला एक कंपोनेंट हो। ऐसे कंपोनेंट में दृश्य सामग्री और इंटरैक्टिविटी, जैसे बटन क्लिक, उपयोगकर्ता इनपुट और अन्य चीज़ें हो सकती हैं। आइए सर्वर साइड और अपने MCP Server से शुरुआत करें। MCP App कंपोनेंट बनाने के लिए आपको एक टूल और एप्लिकेशन रिसोर्स, दोनों बनाने होंगे। ये दोनों हिस्से एक resourceUri से जुड़े होते हैं। 
नीचे दिए गए अंश इन हिस्सों को दर्शाते हैं; सभी इम्पोर्ट, रिसोर्स
[पंजीकरण](./code/typescript/README.md) और स्टार्टअप निर्देशों के लिए
पूरा नमूना देखें।

यहाँ एक उदाहरण है। आइए देखें कि इसमें क्या-क्या शामिल है और हर हिस्सा क्या करता है:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

यह दृश्य कंपोनेंट और उसके लॉजिक को बनाने की संरचना दर्शाता है।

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

अब बैकएंड और फ़्रंटएंड की ज़िम्मेदारियों का वर्णन करते हैं।

### बैकएंड

यहाँ हमें दो काम करने हैं:

- उन टूल को पंजीकृत करना जिनके साथ हम इंटरैक्ट करना चाहते हैं।
- कंपोनेंट परिभाषित करना। 

**टूल पंजीकृत करना**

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

पिछला कोड व्यवहार का वर्णन करता है, जिसमें `get-time`नाम का टूल उपलब्ध कराया गया है। यह कोई इनपुट नहीं लेता, लेकिन अंततः वर्तमान समय देता है। हम टूल के लिए `inputSchema` परिभाषित कर सकते हैं, जहाँ हमें उपयोगकर्ता इनपुट स्वीकार करना होता है। 

**कंपोनेंट पंजीकृत करना**

उसी फ़ाइल में, हमें कंपोनेंट भी पंजीकृत करना होगा:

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

ध्यान दें कि हम `resourceUri` का उल्लेख कंपोनेंट को उसके टूल से जोड़ने के लिए करते हैं। कॉलबैक भी ध्यान देने योग्य है, जहाँ हम UI फ़ाइल लोड करके कंपोनेंट लौटाते हैं।

### कंपोनेंट का फ़्रंटएंड

बैकएंड की तरह, यहाँ भी दो हिस्से हैं:

- शुद्ध HTML में लिखा गया फ़्रंटएंड।
- ऐसा कोड जो इवेंट और उनके जवाब में की जाने वाली कार्रवाई संभालता है, जैसे टूल कॉल करना या पैरेंट विंडो को संदेश भेजना।

**यूज़र इंटरफ़ेस**

आइए यूज़र इंटरफ़ेस देखते हैं।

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

**इवेंट वायरिंग**

अंतिम हिस्सा इवेंट वायरिंग है। इसका मतलब है यह पहचानना कि हमारे UI के किन हिस्सों को इवेंट हैंडलर चाहिए और इवेंट होने पर क्या करना है:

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

जैसा कि आप ऊपर देख सकते हैं, यह DOM एलिमेंट को इवेंट से जोड़ने का सामान्य कोड है। यहाँ जिस कॉल का उल्लेख करना ज़रूरी है, वह `callServerTool` है, जो अंततः बैकएंड पर एक टूल कॉल करती है।

## MCP Apps समर्थन वाले और बिना समर्थन वाले होस्ट

MCP Apps एक वैकल्पिक, स्थिर एक्सटेंशन है जिसका नाम `io.modelcontextprotocol/ui`.
इसे समर्थन देने वाला होस्ट इस एक्सटेंशन की जानकारी
`io.modelcontextprotocol/clientCapabilities` हर अनुरोध पर देता है।
[एक्सटेंशन का अवलोकन](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
कहता है कि एक्सटेंशन का उल्लेख न होने पर उसे असमर्थित मानें, और UI-संवर्धित टूल देने वाले सर्वर को भी उन क्लाइंट के लिए सार्थक टेक्स्ट सामग्री लौटानी चाहिए
जो
UI एक्सटेंशन का समर्थन नहीं करते।

| चरण | विज्ञापित एक्सटेंशन वाला होस्ट `io.modelcontextprotocol/ui` | एक्सटेंशन के बिना होस्ट |
| --- | --- | --- |
| टूल सूचीबद्ध करना | पढ़ता है `_meta.ui.resourceUri` और संभवतः पहले से लोड करता है `ui://` रिसोर्स को। | एक सामान्य टूल देखता है और UI मेटाडेटा का उपयोग नहीं कर सकता। |
| टूल कॉल करना | UI रिसोर्स को रेंडर करता है, आमतौर पर ऐसे सैंडबॉक्स वाले iframe में जो `_meta.ui.csp`लागू करता है, और परिणाम उसे देता है। | केवल टूल का `content`दिखाता है, जैसे `get-time`. |
| से मिला समय-संबंधी टेक्स्ट। | आगे की कार्रवाइयाँ `callServerTool()` ऐप कॉल करता है | होस्ट के माध्यम से। |
| मॉडल या उपयोगकर्ता सीधे टूल कॉल करता है। | सर्वर क्या मान सकता है | केवल इतना कि एक्सटेंशन का विज्ञापन किया गया था। होस्ट फिर भी रेंडर न करने का निर्णय ले सकता है। |

रेंडरिंग के बारे में कुछ भी नहीं। टेक्स्ट परिणाम अपने आप में पर्याप्त होना चाहिए।
इस पाठ के नमूने का हर टूल टेक्स्ट परिणाम लौटाता है, इसलिए यह ऐसे होस्ट में भी काम करता है जो इंटरफ़ेस रेंडर नहीं कर सकता। नमूने का
[सर्वर परीक्षण](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) एक साधारण SDK क्लाइंट का उपयोग करता है
जो UI एक्सटेंशन का विज्ञापन नहीं करता, हर टूल को कॉल करता है और हर परिणाम में टेक्स्ट की जाँच करता है। अभ्यास के तौर पर, जानकारी केवल इंटरफ़ेस में न रखें और
protocol
के समर्थन को MCP Apps के समर्थन के बराबर न मानें; इसके बजाय `2026-07-28` विज्ञापित एक्सटेंशन
की जाँच करें।

## उपयोगकर्ता इनपुट संभालना

अब तक हमने ऐसा कंपोनेंट देखा है जिसमें एक बटन है, जिसे क्लिक करने पर टूल कॉल होता है। आइए इनपुट फ़ील्ड जैसे और UI एलिमेंट जोड़ें और देखें कि क्या हम टूल को आर्ग्युमेंट भेज सकते हैं। आइए FAQ सुविधा लागू करें। इसे इस तरह काम करना चाहिए:

- एक बटन और इनपुट एलिमेंट होना चाहिए, जहाँ उपयोगकर्ता खोजने के लिए कोई कीवर्ड लिखे, जैसे "Shipping"। इससे बैकएंड पर एक टूल कॉल होना चाहिए, जो FAQ डेटा में खोज करे।
- ऐसा टूल जो बताए गए FAQ खोज का समर्थन करता हो।

पहले बैकएंड में ज़रूरी समर्थन जोड़ें:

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

यहाँ हम `inputSchema` में मान भरते हैं `zod` और इसे इस तरह एक स्कीमा देते हैं:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

ऊपर दिए गए स्कीमा में हम घोषित करते हैं कि हमारे पास `query` नाम का इनपुट पैरामीटर है और यह वैकल्पिक है, जिसका डिफ़ॉल्ट मान "shipping" है। 

ठीक है, अब आगे बढ़ते हैं *mcp-app.html* यह देखने के लिए कि हमें कौन-सा UI बनाना है:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

दिखाई देने वाला लेबल इनपुट की पहचान बताता है। अब इवेंट वायर करने के लिए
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

ऊपर दिए गए कोड में हम:

- इंटरैक्टिव UI एलिमेंट के संदर्भ बनाते हैं।
- बटन क्लिक को संभालकर इनपुट एलिमेंट का मान निकालते हैं और यह भी कॉल करते हैं `app.callServerTool()` के साथ `name` और `arguments` जहाँ बाद वाला पास करता है `query` मान के रूप में। 

जब आप `callServerTool` कॉल करते हैं, तो वास्तव में क्या होता है? यह पैरेंट विंडो को एक संदेश भेजता है और वह विंडो MCP Server को कॉल करती है।

### इसे आज़माएँ

इसे आज़माने पर हमें अब यह दिखाई देना चाहिए:
ये चित्र उदाहरण दिखाते हैं; होस्ट के इंटरफ़ेस अलग-अलग हो सकते हैं।

![लोडिंग प्रतिक्रिया और Get FAQ Response बटन के साथ FAQ क्वेरी फ़ील्ड](../../../../translated_images/hi/faq.f78abe6b2cc68c83.webp)

और यहाँ हम "warranty" जैसे इनपुट के साथ इसे आज़माते हैं

![Warranty क्वेरी पर एक-वर्ष की वारंटी प्रतिक्रिया और सर्वर का समय दिखाते हुए](../../../../translated_images/hi/faq-input.3e276f1c3d7e061e.webp)

इस कोड को चलाने के लिए यहाँ जाएँ [Code अनुभाग](./code/README.md)

## Visual Studio Code में परीक्षण

नमूना सर्वर चलने पर, चुनें **Copilot** को VS Code सत्र के रूप में
लक्ष्य। चलाएँ **MCP: Add Server**, चुनें **HTTP**, और दर्ज करें
`http://127.0.0.1:3001/mcp`. सर्वर को नाम दें, फिर चुनें **Global** >
**Copilot Global**. स्वीकार करने से पहले विश्वास संबंधी किसी भी संदेश की समीक्षा करें। अन्य कॉन्फ़िगरेशन स्थानों के लिए
[कॉन्फ़िगरेशन संदर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
देखें।

होस्ट से उपयोग करने को कहें `get-faq` और टूल-कॉल का विवरण देखें। मॉडल का
चयन और होस्ट का इंटरफ़ेस अलग-अलग हो सकता है:

![VS Code, Search FAQ टूल चलाने की अनुमति माँगता है।](../../../../translated_images/hi/vscode-run.16cbab9436499f32.webp)

उदाहरण के लिए, होस्ट FAQ इंटरफ़ेस रेंडर कर सकता है:

![VS Code में FAQ इंटरफ़ेस, जिसमें वारंटी संबंधी प्रतिक्रिया दिखाई गई है।](../../../../translated_images/hi/vscode-ui.f2771dcfce25ca0f.webp)

## असाइनमेंट

पत्थर-कागज़-कैंची का खेल बनाएँ। इसमें ये चीज़ें होनी चाहिए:

UI:

- विकल्पों वाली एक ड्रॉप-डाउन सूची
- चयन सबमिट करने के लिए एक बटन
- एक लेबल, जो दिखाए कि किसने क्या चुना और कौन जीता

सर्वर:

- इसमें rock paper scissor टूल होना चाहिए, जो इनपुट के रूप में "choice" ले। इसे कंप्यूटर का चयन भी दिखाना चाहिए और विजेता तय करना चाहिए

## समाधान

[समाधान](./assignment/README.md)

## सारांश

MCP Apps सर्वर को अपने डेटा के साथ एक इंटरफ़ेस देने की सुविधा देता है। होस्ट
इंटरफ़ेस को iframe में प्रदर्शित कर सकता है और उसके संदेश सर्वर तक पहुँचा सकता है।
JavaScript और React की लाइब्रेरी इस संचार को प्रबंधित करने में मदद करती हैं।

## मुख्य बातें

आपने यह सीखा:

- MCP Apps एक नया मानक है, जो डेटा और UI सुविधाएँ साथ देने में उपयोगी हो सकता है।
- होस्ट ऐप इंटरफ़ेस को iframe में अलग-थलग रख सकते हैं। केवल अलगाव से
  ऐप, उसकी अनुमतियों और होस्ट के सुरक्षा नियंत्रणों की समीक्षा करने की ज़रूरत समाप्त नहीं होती।

## अपनी समझ जाँचें

क्या ऐप को iframe में रखने भर से उस पर भरोसा करना सुरक्षित हो जाता है? नहीं। ऐप,
अनुमतियों, संदेशों के प्रबंधन और होस्ट के सुरक्षा नियंत्रणों की भी समीक्षा करें।

## आगे क्या

लौटें [शिक्षण पथ पर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->