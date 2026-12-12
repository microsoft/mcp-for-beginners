# MCP Apps

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** అధునాతనం; ఐచ్ఛికం. **అంచనా సమయం:** 60–120 నిమిషాలు; మినహాయించి
సెటప్ సమయం. **ముందస్తు అవసరం:** కోర్ లెర్నింగ్ పాత్‌లో సర్వర్‌ను రూపొందించి పరీక్షించండి
[కోర్ లెర్నింగ్ పాత్](../README.md#your-learning-path).

**ఐచ్ఛిక పాత్:** పరిచయం చేసుకోండి
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) లేదా
తిరిగి వెళ్లండి [లెర్నింగ్ పాత్‌కు](../README.md#your-learning-path).

ఒక టూల్ ఫలితంతో పాటు ఇంటరాక్టివ్ ఇంటర్‌ఫేస్‌ను అందించడానికి MCP Apps సర్వర్‌ను అనుమతిస్తుంది
అనుకూలమైన హోస్ట్ ఆ ఇంటర్‌ఫేస్‌ను ప్రదర్శించగలదు; తద్వారా అభ్యాసకుడు
ప్రత్యేక ఫ్రంట్‌ఎండ్‌ను రూపొందించకుండానే ఫలితంతో పని చేయగలరు.

## అవలోకనం

ఈ పాఠం MCP Apps ఎక్స్‌టెన్షన్‌ను పరిచయం చేసి, అనుకూలమైన హోస్ట్‌లో ఒక సరళమైన యాప్‌ను ఎలా రూపొందించి
ప్రయత్నించాలో చూపిస్తుంది.

## అభ్యాస లక్ష్యాలు

పూర్తి TypeScript నమూనా కోసం `code/typescript/my-app`అమలు చేయండి
`npm ci` తర్వాత `npm test` ఆ డైరెక్టరీ నుంచి. పరీక్ష UIని రూపొందిస్తుంది
మరియు stdio ద్వారా అధికారిక SDK క్లయింట్‌ను ఉపయోగించి ప్రతి టూల్‌ను పిలిచి, ప్రతి రిసోర్స్‌ను చదువుతుంది.
ఈ నమూనాలు modular SDK 2.4.0, MCP Apps extension 2.0.4,
మరియు ప్రోటోకాల్‌ను ఉపయోగిస్తాయి `2026-07-28`.

ఈ పాఠం చివరికి, మీరు చేయగలిగేవి:

- MCP Apps అంటే ఏమిటో వివరించండి.
- MCP Apps ఎప్పుడు ఉపయోగించాలో తెలుసుకోండి.
- మీ స్వంత MCP Appsను రూపొందించి సమగ్రపరచండి.

## MCP Apps — ఇది ఎలా పనిచేస్తుంది

MCP Apps ఆలోచన ఏమిటంటే, ప్రాథమికంగా రెండర్ చేయాల్సిన ఒక కాంపోనెంట్‌లా ఉండే ప్రతిస్పందనను అందించడం. అటువంటి కాంపోనెంట్‌లో దృశ్య రూపంతో పాటు బటన్ క్లిక్‌లు, వినియోగదారు ఇన్‌పుట్ వంటి ఇంటరాక్టివ్ అంశాలు కూడా ఉండవచ్చు. సర్వర్ వైపు, అంటే మన MCP Serverతో ప్రారంభిద్దాం. MCP App కాంపోనెంట్‌ను సృష్టించాలంటే, ఒక టూల్‌తో పాటు అప్లికేషన్ రిసోర్స్‌ను కూడా సృష్టించాలి. ఈ రెండు భాగాలను resourceUri అనుసంధానిస్తుంది. 
క్రింది భాగాలు ఈ అంశాలను వివరిస్తాయి;
[పూర్తి నమూనాను](./code/typescript/README.md) అన్ని దిగుమతులు, రిసోర్స్
రిజిస్ట్రేషన్లు, ప్రారంభ సూచనల కోసం ఉపయోగించండి.

ఇదిగో ఒక ఉదాహరణ. ఇందులో ఏమేమి ఉంటాయో, ప్రతి భాగం ఏం చేస్తుందో దృశ్యరూపంలో చూద్దాం:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ఈ దృశ్య చిత్రం కాంపోనెంట్‌ను మరియు దాని లాజిక్‌ను సృష్టించే నిర్మాణాన్ని వివరిస్తుంది.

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

ఇప్పుడు బ్యాకెండ్, ఫ్రంట్‌ఎండ్‌ల బాధ్యతలను విడివిడిగా వివరిద్దాం.

### బ్యాకెండ్

ఇక్కడ మనం రెండు పనులు చేయాలి:

- మనకు పరస్పర చర్య అవసరమైన టూల్‌లను నమోదు చేయడం.
- కాంపోనెంట్‌ను నిర్వచించడం. 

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

ముందున్న కోడ్ ప్రవర్తనను వివరిస్తుంది; ఇందులో `get-time`అనే టూల్‌ను అందిస్తుంది. దీనికి ఇన్‌పుట్‌లు అవసరం లేదు, కానీ ప్రస్తుత సమయాన్ని అందిస్తుంది. ఇన్‌పుట్‌ను స్వీకరించాల్సిన టూల్‌ల కోసం `inputSchema` నిర్వచించే సామర్థ్యం కూడా మనకు ఉంది. 

**కాంపోనెంట్‌ను నమోదు చేయడం**

అదే ఫైల్‌లో, కాంపోనెంట్‌ను కూడా నమోదు చేయాలి:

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

మనం `resourceUri` ను ఉపయోగించి కాంపోనెంట్‌ను దాని టూల్‌లతో అనుసంధానిస్తున్నామని గమనించండి. UI ఫైల్‌ను లోడ్ చేసి కాంపోనెంట్‌ను తిరిగి ఇచ్చే callback కూడా గమనించదగినది.

### కాంపోనెంట్ ఫ్రంట్‌ఎండ్

బ్యాకెండ్‌లాగే, ఇక్కడ కూడా రెండు భాగాలు ఉన్నాయి:

- స్వచ్ఛమైన HTMLలో రాసిన ఫ్రంట్‌ఎండ్.
- ఈవెంట్‌లను, ఉదాహరణకు టూల్‌లను పిలవడం లేదా పేరెంట్ విండోతో సందేశాలు పంపడం వంటి పనులను నిర్వహించే కోడ్.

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

చివరి భాగం ఈవెంట్‌ల అనుసంధానం. అంటే, మన UIలో ఏ భాగానికి ఈవెంట్ హ్యాండ్లర్‌లు అవసరమో, ఈవెంట్‌లు వచ్చినప్పుడు ఏం చేయాలో గుర్తిస్తాం:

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

పై కోడ్‌లో కనిపిస్తున్నట్లుగా, DOM ఎలిమెంట్‌లను ఈవెంట్‌లకు అనుసంధానించే సాధారణ కోడ్ ఇది. ముఖ్యంగా గమనించాల్సింది `callServerTool` కు చేసే కాల్; అది చివరకు బ్యాకెండ్‌లోని టూల్‌ను పిలుస్తుంది.

## MCP Appsకు మద్దతు ఉన్న, లేని హోస్ట్‌లు

MCP Apps అనేది స్థిరమైన, ఐచ్ఛిక ఎక్స్‌టెన్షన్; దీని పేరు `io.modelcontextprotocol/ui`.
దీనికి మద్దతు ఇచ్చే హోస్ట్ ఆ ఎక్స్‌టెన్షన్‌ను
`io.modelcontextprotocol/clientCapabilities` లో ప్రతి అభ్యర్థనపై ప్రకటిస్తుంది. ఈ
[ఎక్స్‌టెన్షన్‌ల అవలోకనం](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
విడిచిపెట్టిన ఎక్స్‌టెన్షన్‌కు మద్దతు లేదని పరిగణించాలని చెబుతుంది. అలాగే, UI మెరుగుదలలున్న టూల్‌లను అందించే సర్వర్
UI ఎక్స్‌టెన్షన్‌కు మద్దతు లేని క్లయింట్‌ల కోసం కూడా అర్థవంతమైన టెక్స్ట్ కంటెంట్‌ను
తిరిగి ఇవ్వాలని చెబుతుంది.

| దశ | ప్రకటించే హోస్ట్ `io.modelcontextprotocol/ui` | ఎక్స్‌టెన్షన్ లేని హోస్ట్ |
| --- | --- | --- |
| టూల్‌ల జాబితా | చదువుతుంది `_meta.ui.resourceUri` మరియు ముందుగానే `ui://` రిసోర్స్‌ను లోడ్ చేయవచ్చు. | సాధారణ టూల్‌ను చూస్తుంది; UI మెటాడేటాతో దానికి ప్రయోజనం ఉండదు. |
| టూల్‌ను పిలవడం | UI రిసోర్స్‌ను సాధారణంగా శాండ్‌బాక్స్‌డ్ iframeలో రెండర్ చేస్తుంది; అది `_meta.ui.csp`ను అమలు చేసి, ఫలితాన్ని దానికి అందిస్తుంది. | టూల్ యొక్క `content`ను మాత్రమే చూపిస్తుంది; ఉదాహరణకు `get-time`. |
| నుంచి వచ్చిన సమయ స్ట్రింగ్. | తదుపరి చర్యలు `callServerTool()` యాప్ | ను హోస్ట్ ద్వారా పిలుస్తుంది. |
| మోడల్ లేదా వినియోగదారు నేరుగా టూల్‌లను పిలుస్తారు. | సర్వర్ ఊహించగలిగేది | ఎక్స్‌టెన్షన్ ప్రకటించబడిందనే విషయం మాత్రమే. అయినా హోస్ట్ దాన్ని రెండర్ చేయకూడదని నిర్ణయించవచ్చు. |

రెండరింగ్ గురించి ఏమీ ఊహించలేం. టెక్స్ట్ ఫలితం స్వతంత్రంగా అర్థవంతంగా ఉండాలి.
ఈ పాఠంలోని నమూనాలోని ప్రతి టూల్ టెక్స్ట్ ఫలితాన్ని ఇస్తుంది కాబట్టి, ఇంటర్‌ఫేస్‌ను రెండర్ చేయలేని
[సర్వర్ పరీక్ష](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) సాధారణ SDK క్లయింట్‌ను ఉపయోగిస్తుంది
అది UI ఎక్స్‌టెన్షన్‌ను ప్రకటించదు; ప్రతి టూల్‌ను పిలిచి, ప్రతి ఫలితంలోని టెక్స్ట్‌ను తనిఖీ చేస్తుంది.
అభ్యాసంగా, సమాచారాన్ని ఇంటర్‌ఫేస్‌లో మాత్రమే ఉంచవద్దు; అలాగే
ప్రోటోకాల్‌కు మద్దతును `2026-07-28` MCP Appsకు మద్దతుగా పరిగణించవద్దు; బదులుగా
ప్రకటించిన ఎక్స్‌టెన్షన్‌ను తనిఖీ చేయండి.

## వినియోగదారు ఇన్‌పుట్‌ను నిర్వహించడం

ఇప్పటివరకు, క్లిక్ చేసినప్పుడు టూల్‌ను పిలిచే బటన్ ఉన్న కాంపోనెంట్‌ను చూశాం. ఇన్‌పుట్ ఫీల్డ్ వంటి మరిన్ని UI అంశాలను జోడించి, టూల్‌కు ఆర్గ్యుమెంట్‌లను పంపగలమేమో చూద్దాం. FAQ ఫంక్షనాలిటీని అమలు చేద్దాం. అది ఇలా పనిచేయాలి:

- వినియోగదారు "Shipping" వంటి కీవర్డ్‌తో వెతకడానికి, బటన్‌తో పాటు ఇన్‌పుట్ ఎలిమెంట్ ఉండాలి. ఇది FAQ డేటాలో శోధించే బ్యాకెండ్ టూల్‌ను పిలవాలి.
- పేర్కొన్న FAQ శోధనకు మద్దతిచ్చే టూల్.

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

ఇక్కడ మనం చూస్తున్నది, ఎలా నింపాలో `inputSchema` మరియు దానికి `zod` స్కీమాను ఎలా అందించాలో:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

పై స్కీమాలో, `query` అనే ఇన్‌పుట్ పరామితి ఉందని, దానికి ఐచ్ఛికంగా "shipping" అనే డిఫాల్ట్ విలువ ఉంటుందని ప్రకటిస్తున్నాం. 

సరే, ఇప్పుడు ముందుకు వెళ్లి *mcp-app.html* లో మనం ఏ UIని సృష్టించాలో చూద్దాం:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

కనిపించే లేబుల్ ఇన్‌పుట్‌ను గుర్తిస్తుంది. తరువాత, ఈవెంట్‌లను అనుసంధానించండి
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
- బటన్ క్లిక్‌ను నిర్వహించి, ఇన్‌పుట్ ఎలిమెంట్ విలువను తీసి, అలాగే `app.callServerTool()` ను `name` మరియు `arguments` తో పిలుస్తాం; ఇక్కడ చివరిది `query` ను విలువగా పంపుతుంది. 

మీరు `callServerTool` ను పిలిచినప్పుడు, అది పేరెంట్ విండోకు సందేశాన్ని పంపుతుంది; ఆ విండో చివరకు MCP Serverను పిలుస్తుంది.

### ప్రయత్నించండి

ఇది ప్రయత్నించినప్పుడు, మనకు ఇప్పుడు ఈ విధంగా కనిపించాలి:
ఈ చిత్రాలు ఉదాహరణను చూపిస్తాయి; హోస్ట్ ఇంటర్‌ఫేస్‌లు మారవచ్చు.

![లోడింగ్ ప్రతిస్పందనతో FAQ ప్రశ్న ఫీల్డ్, Get FAQ Response బటన్](../../../../translated_images/te/faq.f78abe6b2cc68c83.webp)

మరియు "warranty" వంటి ఇన్‌పుట్‌తో ప్రయత్నించినప్పుడు ఇలా కనిపిస్తుంది

![ఒక సంవత్సరం వారంటీ ప్రతిస్పందన, సర్వర్ సమయంతో కనిపించే వారంటీ ప్రశ్న](../../../../translated_images/te/faq-input.3e276f1c3d7e061e.webp)

ఈ కోడ్‌ను అమలు చేయడానికి, వెళ్లండి [కోడ్ విభాగానికి](./code/README.md)

## Visual Studio Codeలో పరీక్షించడం

నమూనా సర్వర్ నడుస్తున్నప్పుడు, **Copilot** ను VS Code సెషన్
లక్ష్యంగా ఎంచుకోండి. అమలు చేయండి **MCP: Add Server**, ఎంచుకోండి **HTTP**, మరియు నమోదు చేయండి
`http://127.0.0.1:3001/mcp`. సర్వర్‌కు పేరు పెట్టి, ఆపై ఎంచుకోండి **Global** >
**Copilot Global**. అంగీకరించే ముందు, విశ్వసనీయతకు సంబంధించిన ఏవైనా ప్రాంప్ట్‌లను సమీక్షించండి. ఇతర కాన్ఫిగరేషన్ గమ్యస్థానాల కోసం
[కాన్ఫిగరేషన్ సూచనలను](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
చూడండి.

హోస్ట్‌ను ఉపయోగించమని అడగండి `get-faq` మరియు టూల్-కాల్ వివరాలను పరిశీలించండి. మోడల్ యొక్క
ఎంపిక, హోస్ట్ ఇంటర్‌ఫేస్ మారవచ్చు:

![Search FAQ టూల్‌ను అమలు చేయడానికి VS Code అనుమతి కోరుతుంది.](../../../../translated_images/te/vscode-run.16cbab9436499f32.webp)

ఉదాహరణకు, హోస్ట్ FAQ ఇంటర్‌ఫేస్‌ను రెండర్ చేయవచ్చు:

![వారంటీ ప్రతిస్పందనను చూపిస్తున్న VS Codeలోని FAQ ఇంటర్‌ఫేస్.](../../../../translated_images/te/vscode-ui.f2771dcfce25ca0f.webp)

## అసైన్‌మెంట్

రాక్ పేపర్ సిజర్స్ గేమ్‌ను రూపొందించండి. ఇందులో ఇవి ఉండాలి:

UI:

- ఎంపికలతో కూడిన డ్రాప్‌డౌన్ జాబితా
- ఎంపికను సమర్పించడానికి ఒక బటన్
- ఎవరు ఏది ఎంచుకున్నారు, ఎవరు గెలిచారు అని చూపించే లేబుల్

సర్వర్:

- "choice"ను ఇన్‌పుట్‌గా తీసుకునే rock paper scissor టూల్ ఉండాలి. కంప్యూటర్ ఎంపికను కూడా చూపించి, విజేతను నిర్ణయించాలి

## పరిష్కారం

[పరిష్కారం](./assignment/README.md)

## సారాంశం

MCP Apps ద్వారా సర్వర్ తన డేటాతో పాటు ఇంటర్‌ఫేస్‌ను కూడా అందించగలదు. హోస్ట్
ఆ ఇంటర్‌ఫేస్‌ను iframeలో ప్రదర్శించి, దాని సందేశాలను సర్వర్‌కు చేరవేయగలదు.
JavaScript, React లైబ్రరీలు ఆ సమాచార మార్పిడిని నిర్వహించడంలో సహాయపడతాయి.

## ముఖ్యాంశాలు

మీరు నేర్చుకున్నది ఇదిగో:

- డేటా, UI ఫీచర్‌లు రెండింటినీ అందించాలనుకున్నప్పుడు ఉపయోగపడే కొత్త ప్రమాణం MCP Apps.
- హోస్ట్‌లు యాప్ ఇంటర్‌ఫేస్‌లను iframeలో వేరుచేయగలవు. అయితే, వేరుచేయడం మాత్రమే
  యాప్, దాని అనుమతులు, హోస్ట్ భద్రతా నియంత్రణలను సమీక్షించాల్సిన అవసరాన్ని తొలగించదు.

## మీ అవగాహనను పరీక్షించుకోండి

యాప్‌ను iframeలో ఉంచడం మాత్రమే దాన్ని విశ్వసించడం సురక్షితం చేస్తుందా? కాదు. యాప్‌ను, అనుమతులను,
సందేశాల నిర్వహణను, హోస్ట్ భద్రతా నియంత్రణలను కూడా సమీక్షించండి.

## తర్వాత ఏమిటి

తిరిగి వెళ్లండి [లెర్నింగ్ పాత్‌కు](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->