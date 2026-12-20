# MCP Apps

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** అధునాతనం; ఐచ్ఛికం. **ప్రణాళిక అంచనా:** 60–120 నిమిషాలు, మినహా
సెటప్ సమయం. **ముందస్తు అవసరం:** లో సర్వర్‌ను రూపొందించి పరీక్షించండి
[ప్రధాన అభ్యాస మార్గం](../README.md#your-learning-path).

**ఐచ్ఛిక మార్గం:** అన్వేషించండి
[MRTR ఎలిసిటేషన్](../../05-AdvancedTopics/mcp-protocol-features/README.md) లేదా
తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path).

MCP Apps ద్వారా సర్వర్ ఒక టూల్ ఫలితంతో పాటు ఇంటరాక్టివ్ ఇంటర్‌ఫేస్‌ను అందించగలదు
ఫలితాన్ని చూపించడానికి అనుకూల హోస్ట్ ఆ ఇంటర్‌ఫేస్‌ను ప్రదర్శించగలదు. అప్పుడు అభ్యాసకుడు
ప్రత్యేక ఫ్రంటెండ్‌ను రూపొందించకుండానే ఫలితంతో పని చేయవచ్చు.

## అవలోకనం

ఈ పాఠం MCP Apps ఎక్స్‌టెన్షన్‌ను పరిచయం చేస్తుంది; అనుకూల హోస్ట్‌లో ఒక సరళమైన యాప్‌ను ఎలా రూపొందించి
ప్రయత్నించాలో చూపిస్తుంది.

## అభ్యాస లక్ష్యాలు

పూర్తి TypeScript నమూనా కోసం `code/typescript/my-app`ను అమలు చేయండి
`npm ci` తర్వాత `npm test` ఆ డైరెక్టరీ నుంచి. ఈ పరీక్ష UIని రూపొందించి
stdio ద్వారా అధికారిక SDK క్లయింట్‌ను ఉపయోగించి ప్రతి టూల్‌ను పిలిచి, ప్రతి రిసోర్స్‌ను చదువుతుంది.
ఈ నమూనాలు modular SDK 2.4.0, MCP Apps extension 2.0.4,
మరియు ప్రోటోకాల్ `2026-07-28`.

ఈ పాఠం ముగిసే సరికి, మీరు చేయగలిగేవి:

- MCP Apps అంటే ఏమిటో వివరించండి.
- MCP Apps ఎప్పుడు ఉపయోగించాలో తెలుసుకోండి.
- మీ స్వంత MCP Appsను రూపొందించి ఇంటిగ్రేట్ చేయండి.

## MCP Apps - ఇది ఎలా పనిచేస్తుంది

MCP Apps వెనుక ఉన్న ఆలోచన ఏమిటంటే, ప్రదర్శించాల్సిన ఒక కంపోనెంట్‌లా ఉండే ప్రతిస్పందనను అందించడం. అలాంటి కంపోనెంట్‌లో దృశ్య అంశాలతో పాటు బటన్ క్లిక్‌లు, వినియోగదారు ఇన్‌పుట్ వంటి ఇంటరాక్టివిటీ కూడా ఉండవచ్చు. ముందుగా సర్వర్ వైపు, మన MCP Serverతో ప్రారంభిద్దాం. MCP App కంపోనెంట్‌ను రూపొందించడానికి మీరు ఒక టూల్‌తో పాటు అప్లికేషన్ రిసోర్స్‌ను కూడా సృష్టించాలి. ఈ రెండు భాగాలను resourceUri అనుసంధానిస్తుంది. 
క్రింది భాగాలు ఒక్కొక్కటిగా ఎలా ఉంటాయో వివరిస్తాయి; పూర్తి వివరాల కోసం
[పూర్తి నమూనాను](./code/typescript/README.md) అన్ని imports, రిసోర్స్
రిజిస్ట్రేషన్లు, ప్రారంభ సూచనలతో సహా ఉపయోగించండి.

ఇదిగో ఒక ఉదాహరణ. ఇందులో ఏమేం ఉన్నాయి, ఏ భాగం ఏమి చేస్తుందో చూద్దాం:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

కంపోనెంట్‌ను, దాని లాజిక్‌ను రూపొందించే నిర్మాణాన్ని ఈ దృశ్య చిత్రం వివరిస్తుంది.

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

ఇప్పుడు బ్యాకెండ్, ఫ్రంటెండ్‌ల బాధ్యతలను వరుసగా వివరిద్దాం.

### బ్యాకెండ్

ఇక్కడ మనం రెండు పనులు చేయాలి:

- మనకు పరస్పరం పనిచేయాల్సిన టూల్స్‌ను నమోదు చేయడం.
- కంపోనెంట్‌ను నిర్వచించడం. 

**టూల్‌ను నమోదు చేయడం**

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

ముందున్న కోడ్ ప్రవర్తనను వివరిస్తుంది; ఇది అనే టూల్‌ను అందుబాటులో ఉంచుతుంది `get-time`. దీనికి ఇన్‌పుట్‌లు ఏవీ అవసరం లేదు, కానీ ప్రస్తుత సమయాన్ని అందిస్తుంది. వినియోగదారు ఇన్‌పుట్‌ను స్వీకరించాల్సిన టూల్స్ కోసం `inputSchema` ను నిర్వచించే అవకాశం కూడా మనకు ఉంది. 

**కంపోనెంట్‌ను నమోదు చేయడం**

అదే ఫైల్‌లో, మనం కంపోనెంట్‌ను కూడా నమోదు చేయాలి:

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

మనం ఎలా ప్రస్తావించామో గమనించండి `resourceUri` కంపోనెంట్‌ను దాని టూల్స్‌తో అనుసంధానించడానికి. UI ఫైల్‌ను లోడ్ చేసి కంపోనెంట్‌ను తిరిగి ఇచ్చే callback కూడా గమనించదగినది.

### కంపోనెంట్ ఫ్రంటెండ్

బ్యాకెండ్‌లాగే, ఇక్కడ కూడా రెండు భాగాలు ఉన్నాయి:

- స్వచ్ఛమైన HTMLలో రాసిన ఫ్రంటెండ్.
- ఈవెంట్‌లను నిర్వహించి ఏమి చేయాలో చూసే కోడ్; ఉదాహరణకు టూల్స్‌ను పిలవడం లేదా పేరెంట్ విండోకు సందేశాలు పంపడం.

**వినియోగదారు ఇంటర్‌ఫేస్**

వినియోగదారు ఇంటర్‌ఫేస్‌ను చూద్దాం.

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

**ఈవెంట్‌ల అనుసంధానం**

చివరి భాగం ఈవెంట్‌ల అనుసంధానం. అంటే, మన UIలో ఏ భాగానికి ఈవెంట్ హ్యాండ్లర్లు అవసరమో, ఈవెంట్‌లు వచ్చినప్పుడు ఏమి చేయాలో గుర్తించడం:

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

పైన చూస్తున్నట్లుగా, DOM ఎలిమెంట్‌లను ఈవెంట్‌లకు అనుసంధానించే సాధారణ కోడ్ ఇది. దీనిలోని `callServerTool` పిలుపు బ్యాకెండ్‌లో ఒక టూల్‌ను పిలుస్తుంది; దీనిని ప్రత్యేకంగా గమనించాలి.

## MCP Apps మద్దతు ఉన్న, లేని హోస్ట్‌లు

MCP Apps అనేది ఐచ్ఛికమైన, స్థిరమైన ఎక్స్‌టెన్షన్; దీని పేరు `io.modelcontextprotocol/ui`.
దీనికి మద్దతు ఇచ్చే హోస్ట్, ప్రతి అభ్యర్థనలో ఎక్స్‌టెన్షన్‌ను
`io.modelcontextprotocol/clientCapabilities` లో ప్రకటిస్తుంది. ఆ
[ఎక్స్‌టెన్షన్‌ల అవలోకనం](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ఎక్స్‌టెన్షన్‌ను పేర్కొనకపోతే దానికి మద్దతు లేదని పరిగణించాలని చెబుతుంది. UI మెరుగుదలలున్న టూల్స్‌ను అందించే సర్వర్
UI ఎక్స్‌టెన్షన్‌కు మద్దతు లేని క్లయింట్ల కోసం కూడా అర్థవంతమైన టెక్స్ట్ కంటెంట్‌ను
తిరిగి ఇవ్వాలి.

| దశ | ఎక్స్‌టెన్షన్‌ను ప్రకటించే హోస్ట్ `io.modelcontextprotocol/ui` | ఎక్స్‌టెన్షన్ లేని హోస్ట్ |
| --- | --- | --- |
| టూల్స్ జాబితా చేయడం | చదువుతుంది `_meta.ui.resourceUri` మరియు ముందుగానే లోడ్ చేయవచ్చు `ui://` రిసోర్స్‌ను. | సాధారణ టూల్‌ను మాత్రమే చూస్తుంది; UI మెటాడేటాతో దానికి పనిలేదు. |
| టూల్‌ను పిలవడం | UI రిసోర్స్‌ను ప్రదర్శిస్తుంది; సాధారణంగా `_meta.ui.csp`ను అమలు చేసే శాండ్‌బాక్స్‌డ్ iframeలో, ఫలితాన్ని దానికి పంపిస్తుంది. | టూల్ యొక్క `content`వంటి ఫలితాన్ని మాత్రమే చూపిస్తుంది; ఉదాహరణకు సమయ స్ట్రింగ్ `get-time`. |
| తదుపరి చర్యలు | యాప్ పిలుస్తుంది `callServerTool()` హోస్ట్ ద్వారా. | మోడల్ లేదా వినియోగదారు నేరుగా టూల్స్‌ను పిలుస్తారు. |
| సర్వర్ ఏమి ఊహించవచ్చు | ఎక్స్‌టెన్షన్ ప్రకటించబడిందని మాత్రమే. అయినా హోస్ట్ దాన్ని ప్రదర్శించకూడదని నిర్ణయించుకోవచ్చు. | ప్రదర్శన గురించి ఏమీ ఊహించలేం. టెక్స్ట్ ఫలితం దానంతట అదే అర్థవంతంగా ఉండాలి. |

ఈ పాఠంలోని నమూనాలో ప్రతి టూల్ టెక్స్ట్ ఫలితాన్ని ఇస్తుంది. కాబట్టి ఇంటర్‌ఫేస్‌ను ప్రదర్శించలేని
హోస్ట్‌లోనూ ఇది పనిచేస్తుంది. నమూనాలోని
[సర్వర్ పరీక్ష](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) సాధారణ SDK క్లయింట్‌ను ఉపయోగిస్తుంది
ఇది UI ఎక్స్‌టెన్షన్‌ను ప్రకటించదు; ప్రతి టూల్‌ను పిలిచి, ప్రతి ఫలితంలోని టెక్స్ట్‌ను
తనిఖీ చేస్తుంది. ఒక మంచి అలవాటుగా, సమాచారాన్ని ఇంటర్‌ఫేస్‌లో మాత్రమే ఉంచవద్దు;
ప్రోటోకాల్‌కు `2026-07-28` మద్దతు ఉందంటే MCP Appsకూ మద్దతు ఉందని భావించవద్దు; బదులుగా
ప్రకటించిన ఎక్స్‌టెన్షన్‌ను తనిఖీ చేయండి.

## వినియోగదారు ఇన్‌పుట్‌ను నిర్వహించడం

ఇప్పటివరకు, క్లిక్ చేసినప్పుడు ఒక టూల్‌ను పిలిచే బటన్ ఉన్న కంపోనెంట్‌ను చూశాం. ఇన్‌పుట్ ఫీల్డ్ వంటి మరిన్ని UI ఎలిమెంట్‌లను జోడించి, టూల్‌కు ఆర్గ్యుమెంట్‌లను పంపగలమో చూద్దాం. FAQ ఫంక్షనాలిటీని అమలు చేద్దాం. అది ఎలా పనిచేయాలో ఇక్కడ ఉంది:

- వినియోగదారు "Shipping" వంటి కీవర్డ్‌ను టైప్ చేయడానికి ఒక బటన్, ఒక ఇన్‌పుట్ ఎలిమెంట్ ఉండాలి. ఇది FAQ డేటాలో వెతికే బ్యాకెండ్ టూల్‌ను పిలవాలి.
- పేర్కొన్న FAQ శోధనకు మద్దతు ఇచ్చే ఒక టూల్.

ముందుగా బ్యాకెండ్‌కు అవసరమైన మద్దతును జోడిద్దాం:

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

ఇక్కడ మనం `inputSchema` ను ఎలా నింపి, దానికి `zod` స్కీమాను ఇలా ఇస్తున్నామో చూడండి:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

పై స్కీమాలో అనే ఇన్‌పుట్ పారామీటర్ ఉందని ప్రకటిస్తున్నాం `query` మరియు దానికి "shipping" అనే డిఫాల్ట్ విలువ ఉండటంతో, అది ఐచ్ఛికమని చెబుతున్నాం. 

సరే, ఇప్పుడు *mcp-app.html* కు వెళ్లి, దీనికి ఏ UI సృష్టించాలో చూద్దాం:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

కనిపించే లేబుల్ ఇన్‌పుట్‌ను గుర్తిస్తుంది. அடுத்து, ఈవెంట్‌లను అనుసంధానించండి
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

పై కోడ్‌లో మనం:

- ఇంటరాక్టివ్ UI ఎలిమెంట్‌లకు రిఫరెన్స్‌లను సృష్టిస్తాం.
- బటన్ క్లిక్‌ను నిర్వహించి, ఇన్‌పుట్ ఎలిమెంట్ విలువను తీస్తాం; అలాగే `app.callServerTool()` ను `name` మరియు `arguments` తో పిలుస్తాం. ఇందులో చివరిది `query` ను విలువగా పంపుతుంది. 

మీరు `callServerTool` ను పిలిచినప్పుడు, అది పేరెంట్ విండోకు సందేశాన్ని పంపుతుంది; ఆ విండో చివరికి MCP Serverను పిలుస్తుంది.

### ప్రయత్నించండి

ఇప్పుడు దీన్ని ప్రయత్నిస్తే, ఈ క్రింది విధంగా కనిపించాలి:
ఈ చిత్రాలు ఉదాహరణను చూపిస్తాయి; హోస్ట్ ఇంటర్‌ఫేస్‌లు వేరుగా ఉండవచ్చు.

![లోడింగ్ ప్రతిస్పందనతో FAQ ప్రశ్న ఫీల్డ్, అలాగే Get FAQ Response బటన్](../../../../translated_images/te/faq.f78abe6b2cc68c83.webp)

మరియు "warranty" వంటి ఇన్‌పుట్‌తో ప్రయత్నించినప్పుడు ఇలా కనిపిస్తుంది

![ఒక సంవత్సరం వారంటీ ప్రతిస్పందన, సర్వర్ సమయంతో కూడిన Warranty ప్రశ్న](../../../../translated_images/te/faq-input.3e276f1c3d7e061e.webp)

ఈ కోడ్‌ను అమలు చేయడానికి, వెళ్లండి [కోడ్ విభాగానికి](./code/README.md)

## Visual Studio Codeలో పరీక్షించడం

నమూనా సర్వర్ నడుస్తున్నప్పుడు, **Copilot** ను VS Code సెషన్‌గా ఎంచుకోండి
లక్ష్యం. అమలు చేయండి **MCP: Add Server**, ఎంచుకోండి **HTTP**, మరియు నమోదు చేయండి
`http://127.0.0.1:3001/mcp`. సర్వర్‌కు పేరు పెట్టి, తర్వాత ఎంచుకోండి **Global** >
**Copilot Global**. అంగీకరించే ముందు ఏవైనా ట్రస్ట్ అభ్యర్థనలను సమీక్షించండి. ఇతర కాన్ఫిగరేషన్ గమ్యస్థానాల కోసం
[కాన్ఫిగరేషన్ సూచికను](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
చూడండి.

హోస్ట్‌ను ఉపయోగించమని అడగండి `get-faq` మరియు టూల్-కాల్ వివరాలను పరిశీలించండి. మోడల్ యొక్క
ఎంపిక, హోస్ట్ ఇంటర్‌ఫేస్ మారవచ్చు:

![Search FAQ టూల్‌ను అమలు చేయడానికి VS Code అనుమతి కోరుతుంది.](../../../../translated_images/te/vscode-run.16cbab9436499f32.webp)

ఉదాహరణకు, హోస్ట్ FAQ ఇంటర్‌ఫేస్‌ను ప్రదర్శించవచ్చు:

![వారంటీ ప్రతిస్పందనను చూపిస్తున్న VS Codeలోని FAQ ఇంటర్‌ఫేస్.](../../../../translated_images/te/vscode-ui.f2771dcfce25ca0f.webp)

## అసైన్‌మెంట్

రాక్ పేపర్ సిజర్స్ గేమ్‌ను రూపొందించండి. ఇందులో ఇవి ఉండాలి:

UI:

- ఎంపికలతో కూడిన డ్రాప్‌డౌన్ జాబితా
- ఎంపికను సమర్పించడానికి ఒక బటన్
- ఎవరు ఏమి ఎంచుకున్నారు, ఎవరు గెలిచారు అనేది చూపించే లేబుల్

సర్వర్:

- "choice"ను ఇన్‌పుట్‌గా తీసుకునే rock paper scissor టూల్ ఉండాలి. అది కంప్యూటర్ ఎంపికను కూడా రూపొందించి, విజేతను నిర్ణయించాలి

## పరిష్కారం

[పరిష్కారం](./assignment/README.md)

## సారాంశం

MCP Apps ద్వారా సర్వర్ తన డేటాతో పాటు ఒక ఇంటర్‌ఫేస్‌ను అందించగలదు. హోస్ట్
ఆ ఇంటర్‌ఫేస్‌ను iframeలో ప్రదర్శించి, దాని సందేశాలను సర్వర్‌కు పంపగలదు.
JavaScript, React లైబ్రరీలు ఈ కమ్యూనికేషన్‌ను నిర్వహించడంలో సహాయపడతాయి.

## ముఖ్యాంశాలు

మీరు నేర్చుకున్నది:

- డేటాతో పాటు UI ఫీచర్‌లను అందించాలనుకున్నప్పుడు ఉపయోగపడే కొత్త ప్రమాణం MCP Apps.
- హోస్ట్‌లు యాప్ ఇంటర్‌ఫేస్‌లను iframeలో వేరుచేయగలవు. వేరుచేయడం ఒక్కటే యాప్‌ను నమ్మదగినదిగా
  చేయదు; యాప్, దాని అనుమతులు, హోస్ట్ భద్రతా నియంత్రణలను కూడా సమీక్షించాలి.

## మీ అవగాహనను పరీక్షించుకోండి

యాప్‌ను iframeలో ఉంచడం మాత్రమే దాన్ని నమ్మదగినదిగా చేస్తుందా? కాదు. సమీక్షించండి
యాప్‌ను, అనుమతులను, సందేశాల నిర్వహణను, హోస్ట్ భద్రతా నియంత్రణలను కూడా.

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [అభ్యాస మార్గానికి](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->