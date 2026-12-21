# MCP Apps

यो पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** उन्नत; ऐच्छिक। **योजना बनाउनुपर्ने समय:** ६०–१२० मिनेट,
सेटअपबाहेक। **पूर्वापेक्षा:** यसमा सर्भर बनाउनुहोस् र परीक्षण गर्नुहोस्
[मुख्य सिकाइ मार्ग](../README.md#your-learning-path).

**ऐच्छिक मार्ग:** अन्वेषण गर्नुहोस्
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) वा
सिकाइ मार्गमा [फर्कनुहोस्](../README.md#your-learning-path).

MCP Apps ले सर्भरलाई उपकरणको नतिजासँगै अन्तरक्रियात्मक इन्टरफेस उपलब्ध गराउन दिन्छ
। त्यससँग मिल्ने होस्टले त्यो इन्टरफेस देखाउन सक्छ, जसले गर्दा सिक्ने व्यक्तिले
छुट्टै फ्रन्टएन्ड नबनाई नतिजासँग काम गर्न सक्छ।

## अवलोकन

यस पाठमा MCP Apps एक्सटेन्सनको परिचय दिइन्छ र मिल्दो होस्टमा सरल एप कसरी
बनाउने र चलाएर हेर्ने भन्ने देखाइन्छ।

## सिकाइका उद्देश्यहरू

पूरा TypeScript नमुनाको लागि `code/typescript/my-app`, चलाउनुहोस्
`npm ci` त्यसपछि `npm test` त्यस डाइरेक्टरीबाट। परीक्षणले UI बनाउँछ
र stdio मार्फत आधिकारिक SDK क्लाइन्ट प्रयोग गरी हरेक उपकरण चलाउँछ र हरेक
स्रोत पढ्छ। नमुनाहरूमा modular SDK 2.4.0, MCP Apps extension 2.0.4,
र प्रोटोकल `2026-07-28`.

यो पाठको अन्त्यसम्ममा, तपाईंले यी काम गर्न सक्नुहुनेछ:

- MCP Apps के हुन् भन्ने व्याख्या गर्नुहोस्।
- MCP Apps कहिले प्रयोग गर्ने भन्ने बताउनुहोस्।
- आफ्नै MCP Apps बनाउनुहोस् र एकीकृत गर्नुहोस्।

## MCP Apps — यो कसरी काम गर्छ

MCP Apps को अवधारणा भनेको मूलतः रेन्डर गरिने कम्पोनेन्टजस्तो प्रतिक्रिया उपलब्ध गराउनु हो। यस्तो कम्पोनेन्टमा दृश्य सामग्री र अन्तरक्रियात्मकता दुवै हुन सक्छन्, उदाहरणका लागि बटन थिच्ने, प्रयोगकर्ताको इनपुट र अरू धेरै। पहिले सर्भर पक्ष र हाम्रो MCP सर्भरबाट सुरु गरौँ। MCP App कम्पोनेन्ट बनाउन तपाईंले एउटा उपकरण र एप्लिकेसन स्रोत दुवै सिर्जना गर्नुपर्छ। यी दुई भाग resourceUri मार्फत जोडिएका हुन्छन्। 
तलका अंशहरूले विभिन्न भाग देखाउँछन्; सबै आयात, स्रोत
[पूरा नमुना](./code/typescript/README.md) दर्ता
र सुरु गर्ने निर्देशनहरूका लागि त्यो प्रयोग गर्नुहोस्।

यहाँ एउटा उदाहरण छ। यसमा के-के समावेश छ र कुन भागले के गर्छ भन्ने दृश्य रूपमा बुझ्ने प्रयास गरौँ:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

यो दृश्यले कम्पोनेन्ट र त्यसको तर्क बनाउने संरचना देखाउँछ।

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

अब ब्याकएन्ड र फ्रन्टएन्डका जिम्मेवारीहरू वर्णन गरौँ।

### ब्याकएन्ड

यहाँ हामीले दुईवटा काम गर्नुपर्छ:

- हामीले अन्तरक्रिया गर्न चाहेका उपकरणहरू दर्ता गर्ने।
- कम्पोनेन्ट परिभाषित गर्ने। 

**उपकरण दर्ता गर्ने**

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

अघिल्लो कोडले यसको व्यवहार वर्णन गर्छ र `get-time`नामको उपकरण उपलब्ध गराउँछ। यसले कुनै इनपुट लिँदैन, तर हालको समय दिन्छ। हामीसँग उपकरणहरूका लागि एउटा `inputSchema` परिभाषित गर्ने सुविधा पनि छ, जहाँ प्रयोगकर्ताको इनपुट स्वीकार गर्नुपर्ने हुन्छ। 

**कम्पोनेन्ट दर्ता गर्ने**

त्यही फाइलमा हामीले कम्पोनेन्ट पनि दर्ता गर्नुपर्छ:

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

ध्यान दिनुहोस्, हामीले `resourceUri` कम्पोनेन्टलाई यसका उपकरणहरूसँग जोड्न प्रयोग गरेका छौँ। UI फाइल लोड गरी कम्पोनेन्ट फर्काउने कलब्याक पनि ध्यान दिनलायक छ।

### कम्पोनेन्टको फ्रन्टएन्ड

ब्याकएन्डमा जस्तै, यहाँ पनि दुईवटा भाग छन्:

- शुद्ध HTML मा लेखिएको फ्रन्टएन्ड।
- घटनाहरू सम्हाल्ने र के गर्ने भन्ने निर्धारण गर्ने कोड, उदाहरणका लागि उपकरण चलाउने वा अभिभावक विन्डोलाई सन्देश पठाउने।

**प्रयोगकर्ता इन्टरफेस**

प्रयोगकर्ता इन्टरफेस हेरौँ।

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

**घटना जडान**

अन्तिम भाग घटना जडान हो। यसको अर्थ हाम्रो UI को कुन भागमा घटना ह्यान्डलर चाहिन्छ र घटना भएमा के गर्ने भनेर पहिचान गर्नु हो:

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

माथिको उदाहरणमा देखिएझैँ, DOM तत्वहरूलाई घटनासँग जोड्ने यो सामान्य कोड हो। विशेष रूपमा उल्लेख गर्नुपर्ने कुरा `callServerTool` को कल हो, जसले अन्ततः ब्याकएन्डमा उपकरण चलाउँछ।

## MCP Apps समर्थन भएका र नभएका होस्टहरू

MCP Apps нь `io.modelcontextprotocol/ui`.
नामको ऐच्छिक, स्थिर एक्सटेन्सन हो। यसलाई समर्थन गर्ने होस्टले प्रत्येक अनुरोधमा
`io.modelcontextprotocol/clientCapabilities` मार्फत एक्सटेन्सन उपलब्ध भएको जनाउँछ।
[एक्सटेन्सनहरूको विवरण](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ले एक्सटेन्सन उल्लेख नगरिएको अवस्थालाई असमर्थित मान्नुपर्ने बताउँछ। साथै,
UI-संवर्धित उपकरण उपलब्ध गराउने सर्भरले पनि UI एक्सटेन्सन समर्थन नगर्ने क्लाइन्टहरूका लागि अर्थपूर्ण पाठ सामग्री फर्काउनुपर्छ।
।

| चरण | यो घोषणा गर्ने होस्ट `io.modelcontextprotocol/ui` | एक्सटेन्सन नभएको होस्ट |
| --- | --- | --- |
| उपकरणहरूको सूची | पढ्छ `_meta.ui.resourceUri` र सम्भवतः `ui://` स्रोतलाई अग्रिम लोड गर्छ। | सामान्य उपकरण देख्छ र UI मेटाडेटा प्रयोग गर्न सक्दैन। |
| उपकरण चलाउने | UI स्रोत रेन्डर गर्छ, सामान्यतया `_meta.ui.csp`लागू गर्ने स्यान्डबक्स गरिएको iframe मा, र नतिजा त्यसलाई दिन्छ। | उपकरणको `content`जस्तै, `get-time`. |
| पछिल्ला कार्यहरू | एपले `callServerTool()` होस्टमार्फत चलाउँछ। | मोडेल वा प्रयोगकर्ताले उपकरणहरू सिधै चलाउँछ। |
| सर्भरले के मान्न सक्छ | एक्सटेन्सन उपलब्ध भएको घोषणा गरिएको छ भन्ने मात्र। होस्टले अझै पनि रेन्डर नगर्ने निर्णय गर्न सक्छ। | रेन्डर गर्नेबारे केही पनि होइन। पाठको नतिजा आफैँमा पूर्ण हुनुपर्छ। |

यस पाठको नमुनाका हरेक उपकरणले पाठ नतिजा फर्काउँछ, त्यसैले इन्टरफेस रेन्डर गर्न नसक्ने
होस्टमा पनि यसले काम गर्छ। नमुनाको
[सर्भर परीक्षण](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ले UI एक्सटेन्सन उपलब्ध भएको नजनाउने सामान्य SDK क्लाइन्ट प्रयोग गर्छ,
हरेक उपकरण चलाउँछ र प्रत्येक नतिजाको पाठ जाँच गर्छ। राम्रो अभ्यासका रूपमा, जानकारी इन्टरफेसमा मात्र नराख्नुहोस् र
प्रोटोकल
को समर्थनलाई `2026-07-28` MCP Apps को समर्थन नठान्नुहोस्; यसको सट्टा
उपलब्ध भएको घोषणा गरिएको एक्सटेन्सन जाँच्नुहोस्।

## प्रयोगकर्ताको इनपुट सम्हाल्ने

अहिलेसम्म हामीले बटन थिच्दा उपकरण चलाउने कम्पोनेन्ट हेरेका छौँ। अब इनपुट फिल्डजस्ता थप UI तत्वहरू राखेर उपकरणमा आर्गुमेन्ट पठाउन सकिन्छ कि हेरौँ। एउटा FAQ सुविधा बनाऔँ। यसको काम यसरी हुनुपर्छ:

- प्रयोगकर्ताले खोज्नुपर्ने कुञ्जीशब्द, उदाहरणका लागि "Shipping", टाइप गर्ने इनपुट तत्व र बटन हुनुपर्छ। यसले ब्याकएन्डमा रहेको FAQ डेटामा खोज्ने उपकरण चलाउनुपर्छ।
- माथि उल्लेख गरिएको FAQ खोजीलाई समर्थन गर्ने उपकरण।

पहिले ब्याकएन्डमा आवश्यक समर्थन थपौँ:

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

यहाँ हामीले `inputSchema` कसरी भर्छौँ र त्यसलाई `zod` स्किमा कसरी दिन्छौँ भन्ने देखिन्छ:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

माथिको स्किमामा हामी `query` नामको इनपुट प्यारामिटर घोषणा गर्छौँ र यसको पूर्वनिर्धारित मान "shipping" भएको ऐच्छिक प्यारामिटर हो भनेर बताउँछौँ। 

ठीक छ, अब *mcp-app.html* मा गएर यसका लागि कस्तो UI बनाउनुपर्छ हेरौँ:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

देखिने लेबलले इनपुट पहिचान गराउँछ। त्यसपछि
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

मा घटनाहरू जडान गर्नुहोस्।

- माथिको कोडमा हामी:
- अन्तरक्रियात्मक UI तत्वहरूको सन्दर्भ बनाउँछौँ। `app.callServerTool()` बटन थिचिएको घटना सम्हालेर इनपुट तत्वको मान निकाल्छौँ र `name` लाई `arguments` र `query` लाई मानका रूपमा पठाएर चलाउँछौँ। 

तपाईंले `callServerTool` चलाउँदा वास्तवमा के हुन्छ भने, यसले अभिभावक विन्डोमा सन्देश पठाउँछ र त्यो विन्डोले MCP सर्भर चलाउँछ।

### चलाएर हेर्नुहोस्

यसलाई चलाएर हेर्दा अब यस्तो देखिनुपर्छ:
यी तस्बिरहरूले उदाहरण देखाउँछन्; होस्टका इन्टरफेस फरक हुन सक्छन्।

![लोड हुँदै गरेको प्रतिक्रिया र Get FAQ Response बटनसहितको FAQ क्वेरी फिल्ड](../../../../translated_images/ne/faq.f78abe6b2cc68c83.webp)

र यहाँ "warranty" जस्तो इनपुट दिएर प्रयास गरिएको छ

![एक वर्षको वारेन्टी प्रतिक्रिया र सर्भर समय देखाइएको Warranty क्वेरी](../../../../translated_images/ne/faq-input.3e276f1c3d7e061e.webp)

यो कोड चलाउन [कोड खण्ड](./code/README.md)

## मा जानुहोस्

Visual Studio Code मा परीक्षण **नमुना सर्भर चलिरहेको बेला** सत्रका रूपमा
Copilot **लक्ष्य छान्नुहोस्।**, MCP: Add Server **चलाउनुहोस्,**, HTTP
`http://127.0.0.1:3001/mcp`चयन गरी **प्रविष्ट गर्नुहोस्। सर्भरको नाम राख्नुहोस्, त्यसपछि** >
**Global**. छान्नुहोस्। स्वीकार गर्नुअघि विश्वाससम्बन्धी कुनै पनि सूचनाहरू जाँच्नुहोस्। अन्य कन्फिगरेसन गन्तव्यहरूका लागि
[कन्फिगरेसन सन्दर्भ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
हेर्नुहोस्।

होस्टलाई `get-faq` प्रयोग गर्न भन्नुहोस्
र उपकरण चलाउने विवरणहरू निरीक्षण गर्नुहोस्। मोडेलको छनोट र होस्ट इन्टरफेस फरक हुन सक्छन्:

![Copilot Global](../../../../translated_images/ne/vscode-run.16cbab9436499f32.webp)

VS Code ले Search FAQ उपकरण चलाउन अनुमति माग्छ।

![उदाहरणका लागि, होस्टले FAQ इन्टरफेस रेन्डर गर्न सक्छ:](../../../../translated_images/ne/vscode-ui.f2771dcfce25ca0f.webp)

## VS Code मा वारेन्टीको प्रतिक्रिया देखाइएको FAQ इन्टरफेस।

अभ्यास

ढुङ्गा-कागज-कैंची खेल बनाउनुहोस्। यसमा निम्न कुराहरू हुनुपर्छ:

- UI:
- विकल्पहरू भएको ड्रपडाउन सूची
- छनोट पेस गर्ने बटन

कसले के छान्यो र कसले जित्यो भन्ने देखाउने लेबल

- सर्भर:

## इनपुटका रूपमा "choice" लिने ढुङ्गा-कागज-कैंची उपकरण हुनुपर्छ। यसले कम्प्युटरको छनोट पनि देखाउनुपर्छ र विजेता निर्धारण गर्नुपर्छ

[समाधान](./assignment/README.md)

## सारांश

MCP Apps ले सर्भरलाई डेटासँगै इन्टरफेस उपलब्ध गराउन दिन्छ। होस्टले
इन्टरफेसलाई iframe मा देखाउन र त्यसका सन्देशहरू सर्भरमा पठाउन सक्छ।
JavaScript र React का लाइब्रेरीहरूले यो सञ्चार व्यवस्थापन गर्न मद्दत गर्छन्।

## मुख्य सिकाइ

तपाईंले सिकेका कुराहरू:

- डेटा र UI सुविधा दुवै उपलब्ध गराउन चाहँदा MCP Apps उपयोगी हुन सक्ने नयाँ मानक हो।
- होस्टहरूले एप इन्टरफेसलाई iframe मा अलग राख्न सक्छन्। तर अलग राख्दैमा
  एप, यसका अनुमतिहरू र होस्टका सुरक्षा नियन्त्रणहरूको समीक्षा गर्नुको सट्टा त्यसले काम गर्दैन।

## आफ्नो बुझाइ जाँच्नुहोस्

एपलाई iframe मा राख्दैमा त्यसलाई विश्वास गर्न सुरक्षित हुन्छ? हुँदैन। एप, अनुमतिहरू,
सन्देश सम्हाल्ने तरिका र होस्टका सुरक्षा नियन्त्रणहरूको पनि समीक्षा गर्नुहोस्।

## अब के गर्ने

फर्कनुहोस् [सिकाइ मार्गमा](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->