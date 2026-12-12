# MCP Apps

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** ഉന്നതം; ഐച്ഛികം. **ആസൂത്രിത സമയം:** 60–120 മിനിറ്റ്, ഒഴിവാക്കി
സജ്ജീകരണ സമയം. **മുൻവ്യവസ്ഥ:** ഇതിൽ ഒരു സെർവർ നിർമ്മിച്ച് പരീക്ഷിക്കുക
[പ്രധാന പഠനപാത](../README.md#your-learning-path).

**ഐച്ഛിക പാത:** പര്യവേക്ഷണം ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) അല്ലെങ്കിൽ
തിരികെ പോകുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path).

ഒരു ടൂൾ ഫലത്തോടൊപ്പം സംവേദനാത്മക ഇന്റർഫേസ് നൽകാൻ MCP Apps ഒരു സെർവറിനെ അനുവദിക്കുന്നു
അനുയോജ്യമായ ഒരു ഹോസ്റ്റിന് ആ ഇന്റർഫേസ് പ്രദർശിപ്പിക്കാനാകും; അതിനാൽ പഠിതാവിന് വേറൊരു ഫ്രണ്ട്എൻഡ് നിർമ്മിക്കാതെ
ഫലവുമായി പ്രവർത്തിക്കാനാകും.

## അവലോകനം

ഈ പാഠം MCP Apps എക്സ്റ്റൻഷനെ പരിചയപ്പെടുത്തുകയും അനുയോജ്യമായ ഒരു ഹോസ്റ്റിൽ ലളിതമായ ഒരു ആപ്പ് നിർമ്മിച്ച്
പരീക്ഷിക്കുന്ന വിധം കാണിച്ചുതരുകയും ചെയ്യുന്നു.

## പഠന ലക്ഷ്യങ്ങൾ

പൂർണ്ണമായ TypeScript ഉദാഹരണത്തിനായി `code/typescript/my-app`, പ്രവർത്തിപ്പിക്കുക
`npm ci` തുടർന്ന് `npm test` ആ ഡയറക്ടറിയിൽ നിന്ന്. ഈ പരിശോധന UI നിർമ്മിക്കുകയും
stdio വഴി ഔദ്യോഗിക SDK ക്ലയന്റ് ഉപയോഗിച്ച് എല്ലാ ടൂളുകളും വിളിക്കുകയും എല്ലാ റിസോഴ്സുകളും വായിക്കുകയും ചെയ്യുന്നു.
ഈ ഉദാഹരണങ്ങൾ modular SDK 2.4.0, MCP Apps extension 2.0.4,
പ്രോട്ടോക്കോൾ എന്നിവ ഉപയോഗിക്കുന്നു `2026-07-28`.

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- MCP Apps എന്താണെന്ന് വിശദീകരിക്കുക.
- MCP Apps എപ്പോൾ ഉപയോഗിക്കണമെന്ന് മനസ്സിലാക്കുക.
- നിങ്ങളുടെ സ്വന്തം MCP Apps നിർമ്മിച്ച് സംയോജിപ്പിക്കുക.

## MCP Apps - ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

ഒരു ഘടകമായി റെൻഡർ ചെയ്യാവുന്ന മറുപടി നൽകുക എന്നതാണ് MCP Apps-ന്റെ ആശയം. അത്തരമൊരു ഘടകത്തിൽ ദൃശ്യഘടകങ്ങളും ബട്ടൺ ക്ലിക്കുകൾ, ഉപയോക്തൃ ഇൻപുട്ട് തുടങ്ങിയ ഇടപെടലുകളും ഉണ്ടായിരിക്കാം. ആദ്യം സെർവർ വശവും നമ്മുടെ MCP Server-ഉം നോക്കാം. ഒരു MCP App ഘടകം സൃഷ്ടിക്കാൻ, ഒരു ടൂളും ആപ്ലിക്കേഷൻ റിസോഴ്സും സൃഷ്ടിക്കണം. ഈ രണ്ട് ഭാഗങ്ങളെയും resourceUri ബന്ധിപ്പിക്കുന്നു. 
താഴെയുള്ള ഭാഗങ്ങൾ വ്യത്യസ്ത ഘടകങ്ങൾ കാണിക്കുന്നു; എല്ലാത്തരം ഇറക്കുമതികൾക്കും, റിസോഴ്സ്
[പൂർണ്ണമായ ഉദാഹരണം](./code/typescript/README.md) രജിസ്ട്രേഷനുകൾക്കും തുടക്ക നിർദ്ദേശങ്ങൾക്കും
അത് ഉപയോഗിക്കുക.

ഇതാ ഒരു ഉദാഹരണം. എന്തൊക്കെയാണ് ഉൾപ്പെട്ടിരിക്കുന്നതെന്നും ഓരോ ഭാഗവും എന്താണ് ചെയ്യുന്നതെന്നും ദൃശ്യവൽക്കരിക്കാൻ ശ്രമിക്കാം:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ഒരു ഘടകവും അതിന്റെ യുക്തിയും സൃഷ്ടിക്കുന്നതിനുള്ള ആർക്കിടെക്ചർ ഈ ദൃശ്യരൂപം വിവരിക്കുന്നു.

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

അടുത്തതായി ബാക്കെൻഡിന്റെയും ഫ്രണ്ട്എൻഡിന്റെയും ഉത്തരവാദിത്തങ്ങൾ വിവരിക്കാം.

### ബാക്കെൻഡ്

ഇവിടെ നമ്മൾ ചെയ്യേണ്ടത് രണ്ട് കാര്യങ്ങളാണ്:

- നമ്മൾ ഇടപെടാൻ ആഗ്രഹിക്കുന്ന ടൂളുകൾ രജിസ്റ്റർ ചെയ്യുക.
- ഘടകം നിർവചിക്കുക. 

**ടൂൾ രജിസ്റ്റർ ചെയ്യൽ**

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

മുമ്പത്തെ കോഡ് പെരുമാറ്റം വിവരിക്കുന്നു; അതിൽ `get-time`എന്ന പേരിലുള്ള ഒരു ടൂൾ നൽകുന്നു. ഇതിന് ഇൻപുട്ടുകളൊന്നും ആവശ്യമില്ല, പക്ഷേ നിലവിലെ സമയം നൽകുന്നു. ഉപയോക്തൃ ഇൻപുട്ട് സ്വീകരിക്കേണ്ട ടൂളുകൾക്കായി ഒരു `inputSchema` നിർവചിക്കാനുള്ള സൗകര്യവും നമുക്കുണ്ട്. 

**ഘടകം രജിസ്റ്റർ ചെയ്യൽ**

അതേ ഫയലിൽ, ഘടകവും രജിസ്റ്റർ ചെയ്യണം:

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

നമ്മൾ പരാമർശിക്കുന്നത് ശ്രദ്ധിക്കുക `resourceUri` ഘടകത്തെ അതിന്റെ ടൂളുകളുമായി ബന്ധിപ്പിക്കാൻ. UI ഫയൽ ലോഡ് ചെയ്ത് ഘടകം തിരികെ നൽകുന്ന callback-ഉം ശ്രദ്ധേയമാണ്.

### ഘടകത്തിന്റെ ഫ്രണ്ട്എൻഡ്

ബാക്കെൻഡിനെപ്പോലെ, ഇവിടെയും രണ്ട് ഭാഗങ്ങളുണ്ട്:

- ശുദ്ധമായ HTML-ൽ എഴുതിയ ഫ്രണ്ട്എൻഡ്.
- ഇവന്റുകൾ കൈകാര്യം ചെയ്യുകയും എന്തു ചെയ്യണമെന്ന് നിർവചിക്കുകയും ചെയ്യുന്ന കോഡ്; ഉദാ., ടൂളുകൾ വിളിക്കുക അല്ലെങ്കിൽ പാരന്റ് വിൻഡോയിലേക്ക് സന്ദേശമയയ്ക്കുക.

**ഉപയോക്തൃ ഇന്റർഫേസ്**

ഉപയോക്തൃ ഇന്റർഫേസ് നോക്കാം.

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

**ഇവന്റ് ബന്ധിപ്പിക്കൽ**

അവസാന ഭാഗം ഇവന്റ് ബന്ധിപ്പിക്കലാണ്. നമ്മുടെ UI-യിലെ ഏത് ഭാഗത്തിന് ഇവന്റ് ഹാൻഡ്‌ലറുകൾ വേണമെന്നും ഇവന്റുകൾ ഉണ്ടായാൽ എന്തു ചെയ്യണമെന്നും തിരിച്ചറിയുന്നതാണ് ഇതിന്റെ അർത്ഥം:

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

മുകളിൽ കാണുന്നതുപോലെ, DOM ഘടകങ്ങളെ ഇവന്റുകളുമായി ബന്ധിപ്പിക്കുന്ന സാധാരണ കോഡാണിത്. പ്രത്യേകം ശ്രദ്ധിക്കേണ്ടത് `callServerTool` എന്നുള്ള വിളിയാണ്; ഇത് അവസാനം ബാക്കെൻഡിലെ ഒരു ടൂൾ വിളിക്കുന്നു.

## MCP Apps പിന്തുണയുള്ളതും ഇല്ലാത്തതുമായ ഹോസ്റ്റുകൾ

MCP Apps എന്നത് പേരുള്ള ഒരു ഐച്ഛികവും സ്ഥിരതയുള്ളതുമായ എക്സ്റ്റൻഷനാണ് `io.modelcontextprotocol/ui`.
ഇതിനെ പിന്തുണയ്ക്കുന്ന ഒരു ഹോസ്റ്റ് എക്സ്റ്റൻഷനെ ഇതിൽ പരസ്യപ്പെടുത്തുന്നു
`io.modelcontextprotocol/clientCapabilities` ഓരോ അഭ്യർത്ഥനയിലും. ഈ
[എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
എക്സ്റ്റൻഷൻ ഒഴിവാക്കിയിട്ടുണ്ടെങ്കിൽ അത് പിന്തുണയില്ലാത്തതാണെന്ന് കണക്കാക്കണമെന്നും, UI-യിലൂടെ മെച്ചപ്പെടുത്തിയ ടൂളുകൾ നൽകുന്ന സെർവർ
UI പിന്തുണയ്ക്കാത്ത ക്ലയന്റുകൾക്കായി അർത്ഥവത്തായ ടെക്സ്റ്റ് ഉള്ളടക്കം തുടർന്നും നൽകണമെന്നും
പറയുന്നു.

| ഘട്ടം | പരസ്യപ്പെടുത്തുന്ന ഹോസ്റ്റ് `io.modelcontextprotocol/ui` | എക്സ്റ്റൻഷൻ ഇല്ലാത്ത ഹോസ്റ്റ് |
| --- | --- | --- |
| ടൂളുകൾ പട്ടികപ്പെടുത്തൽ | വായിക്കുന്നു `_meta.ui.resourceUri` കൂടാതെ മുൻകൂട്ടി ലോഡ് ചെയ്തേക്കാം `ui://` റിസോഴ്സ്. | സാധാരണ ടൂൾ കാണുന്നു; UI മെറ്റാഡാറ്റ പ്രയോജനപ്പെടുത്താനാവില്ല. |
| ഒരു ടൂൾ വിളിക്കൽ | UI റിസോഴ്സ് റെൻഡർ ചെയ്യുന്നു; സാധാരണയായി `_meta.ui.csp`പ്രയോഗിക്കുന്ന സാൻഡ്‌ബോക്സിലുള്ള iframe-ൽ, ഫലം അതിലേക്ക് കൈമാറുന്നു. | ടൂളിന്റെ `content`മാത്രം കാണിക്കുന്നു; ഉദാഹരണത്തിന്, ഇതിൽ നിന്നുള്ള സമയ സ്ട്രിംഗ് `get-time`. |
| തുടർനടപടികൾ | ആപ്പ് വിളിക്കുന്നു `callServerTool()` ഹോസ്റ്റ് വഴി. | മോഡലോ ഉപയോക്താവോ ടൂളുകൾ നേരിട്ട് വിളിക്കുന്നു. |
| സെർവറിന് അനുമാനിക്കാവുന്നത് | എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തിയിട്ടുണ്ടെന്ന കാര്യം മാത്രം. ഹോസ്റ്റിന് തുടർന്നും റെൻഡർ ചെയ്യാതിരിക്കാൻ തീരുമാനിക്കാം. | റെൻഡർ ചെയ്യുന്നതിനെക്കുറിച്ച് ഒന്നും അനുമാനിക്കാനാവില്ല. ടെക്സ്റ്റ് ഫലം സ്വയം പര്യാപ്തമായിരിക്കണം. |

ഈ പാഠത്തിലെ ഉദാഹരണത്തിലുള്ള എല്ലാ ടൂളുകളും ടെക്സ്റ്റ് ഫലം നൽകുന്നു; അതിനാൽ ഇന്റർഫേസ് റെൻഡർ ചെയ്യാനാകാത്ത
ഹോസ്റ്റിലും ഇത് പ്രവർത്തിക്കുന്നു. ഉദാഹരണത്തിലെ
[സെർവർ പരിശോധന](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ഒരു സാധാരണ SDK ക്ലയന്റ് ഉപയോഗിക്കുന്നു
UI എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്താത്തത്; അത് എല്ലാ ടൂളുകളും വിളിക്കുകയും ഓരോ ഫലത്തിലുമുള്ള ടെക്സ്റ്റ്
പരിശോധിക്കുകയും ചെയ്യുന്നു. നല്ല രീതിയായി, ഇന്റർഫേസിൽ മാത്രം വിവരങ്ങൾ ഇടരുത്; കൂടാതെ
പ്രോട്ടോക്കോളിനുള്ള പിന്തുണയെ `2026-07-28` MCP Apps-നുള്ള പിന്തുണയായി കണക്കാക്കരുത്; പകരം
പരസ്യപ്പെടുത്തിയ എക്സ്റ്റൻഷൻ പരിശോധിക്കുക.

## ഉപയോക്തൃ ഇൻപുട്ട് കൈകാര്യം ചെയ്യൽ

ഇതുവരെ, ക്ലിക്ക് ചെയ്യുമ്പോൾ ഒരു ടൂൾ വിളിക്കുന്ന ബട്ടണുള്ള ഒരു ഘടകം കണ്ടു. ഒരു ഇൻപുട്ട് ഫീൽഡ് പോലുള്ള കൂടുതൽ UI ഘടകങ്ങൾ ചേർത്ത്, ടൂളിലേക്ക് ആർഗ്യുമെന്റുകൾ അയയ്ക്കാനാകുമോ എന്ന് നോക്കാം. ഒരു FAQ സവിശേഷത നടപ്പാക്കാം. അത് ഇങ്ങനെ പ്രവർത്തിക്കണം:

- ഉപയോക്താവിന് തിരയാനുള്ള കീവേഡ്, ഉദാഹരണത്തിന് "Shipping", ടൈപ്പ് ചെയ്യാനായി ഒരു ബട്ടണും ഇൻപുട്ട് ഘടകവും വേണം. ഇത് FAQ ഡാറ്റയിൽ തിരയുന്ന ബാക്കെൻഡ് ടൂളിനെ വിളിക്കണം.
- പറഞ്ഞ FAQ തിരയലിനെ പിന്തുണയ്ക്കുന്ന ഒരു ടൂൾ.

ആദ്യം ബാക്കെൻഡിലേക്ക് ആവശ്യമായ പിന്തുണ ചേർക്കാം:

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

ഇവിടെ നമ്മൾ ചെയ്യുന്നത് `inputSchema` എങ്ങനെ പൂരിപ്പിക്കാമെന്നും അതിന് `zod` എങ്ങനെ ഒരു സ്കീമ നൽകാമെന്നുമാണ്:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

മുകളിലെ സ്കീമയിൽ, `query` എന്ന പേരിൽ ഒരു ഇൻപുട്ട് പാരാമീറ്റർ ഉണ്ടെന്നും "shipping" എന്ന ഡിഫോൾട്ട് മൂല്യത്തോടെ അത് ഐച്ഛികമാണെന്നും നിർവചിക്കുന്നു. 

ശരി, ഇനി *mcp-app.html* എന്നതിലേക്ക് നീങ്ങി സൃഷ്ടിക്കേണ്ട UI നോക്കാം:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

ദൃശ്യമാകുന്ന ലേബൽ ഇൻപുട്ടിനെ തിരിച്ചറിയിക്കുന്നു. അടുത്തതായി, ഇവന്റുകൾ ബന്ധിപ്പിക്കുക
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

മുകളിലെ കോഡിൽ നമ്മൾ:

- സംവേദനാത്മക UI ഘടകങ്ങളിലേക്കുള്ള റഫറൻസുകൾ സൃഷ്ടിക്കുന്നു.
- ബട്ടൺ ക്ലിക്ക് കൈകാര്യം ചെയ്ത് ഇൻപുട്ട് ഘടകത്തിലെ മൂല്യം വേർതിരിച്ചെടുക്കുന്നു; കൂടാതെ വിളിക്കുന്നു `app.callServerTool()` ഇതിനൊപ്പം `name` കൂടാതെ `arguments` ഇവിടെ അവസാനത്തേത് കൈമാറുന്നത് `query` മൂല്യമായി. 

നിങ്ങൾ വിളിക്കുമ്പോൾ യഥാർത്ഥത്തിൽ സംഭവിക്കുന്നത് `callServerTool` പാരന്റ് വിൻഡോയിലേക്ക് ഒരു സന്ദേശം അയയ്ക്കുകയും ആ വിൻഡോ അവസാനം MCP Server-നെ വിളിക്കുകയും ചെയ്യുന്നതാണ്.

### പരീക്ഷിച്ചുനോക്കൂ

ഇത് പരീക്ഷിച്ചാൽ, ഇപ്പോൾ താഴെ കാണുന്നതുപോലെ ലഭിക്കണം:
ഈ ചിത്രങ്ങൾ ഉദാഹരണം കാണിക്കുന്നു; ഹോസ്റ്റ് ഇന്റർഫേസുകൾ വ്യത്യസ്തമായിരിക്കാം.

![ലോഡിംഗ് പ്രതികരണവും Get FAQ Response ബട്ടണുമുള്ള FAQ അന്വേഷണ ഫീൽഡ്](../../../../translated_images/ml/faq.f78abe6b2cc68c83.webp)

ഇതാ "warranty" പോലുള്ള ഇൻപുട്ട് ഉപയോഗിച്ച് പരീക്ഷിക്കുന്നത്

![ഒരു വർഷത്തെ വാറന്റി പ്രതികരണവും സെർവർ സമയവും കാണിക്കുന്ന വാറന്റി അന്വേഷണം](../../../../translated_images/ml/faq-input.3e276f1c3d7e061e.webp)

ഈ കോഡ് പ്രവർത്തിപ്പിക്കാൻ, പോകുക [കോഡ് വിഭാഗത്തിലേക്ക്](./code/README.md)

## Visual Studio Code-ൽ പരിശോധന

ഉദാഹരണ സെർവർ പ്രവർത്തിക്കുമ്പോൾ, തിരഞ്ഞെടുക്കുക **Copilot** VS Code സെഷനായി
ലക്ഷ്യം. പ്രവർത്തിപ്പിക്കുക **MCP: Add Server**, തിരഞ്ഞെടുക്കുക **HTTP**, നൽകുക
`http://127.0.0.1:3001/mcp`. സെർവറിന് പേര് നൽകി, തുടർന്ന് തിരഞ്ഞെടുക്കുക **ആഗോള** >
**Copilot Global**. സ്വീകരിക്കുന്നതിന് മുമ്പ് വിശ്വാസവുമായി ബന്ധപ്പെട്ട ഏതെങ്കിലും നിർദ്ദേശങ്ങൾ അവലോകനം ചെയ്യുക. കാണുക
[കോൺഫിഗറേഷൻ റഫറൻസ്](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
മറ്റ് കോൺഫിഗറേഷൻ ലക്ഷ്യസ്ഥാനങ്ങൾക്കായി.

ഹോസ്റ്റിനോട് ഉപയോഗിക്കാൻ ആവശ്യപ്പെടുക `get-faq` ടൂൾ-കോൾ വിശദാംശങ്ങൾ പരിശോധിക്കുക. മോഡലിന്റെ
തിരഞ്ഞെടുപ്പും ഹോസ്റ്റ് ഇന്റർഫേസും വ്യത്യാസപ്പെടാം:

![Search FAQ ടൂൾ പ്രവർത്തിപ്പിക്കാൻ VS Code അനുമതി ചോദിക്കുന്നു.](../../../../translated_images/ml/vscode-run.16cbab9436499f32.webp)

ഉദാഹരണത്തിന്, ഹോസ്റ്റ് FAQ ഇന്റർഫേസ് റെൻഡർ ചെയ്തേക്കാം:

![വാറന്റി പ്രതികരണം കാണിക്കുന്ന VS Code-ലെ FAQ ഇന്റർഫേസ്.](../../../../translated_images/ml/vscode-ui.f2771dcfce25ca0f.webp)

## അസൈൻമെന്റ്

ഒരു റോക്ക് പേപ്പർ സിസേഴ്സ് ഗെയിം സൃഷ്ടിക്കുക. അതിൽ താഴെപ്പറയുന്നവ ഉണ്ടായിരിക്കണം:

UI:

- ഓപ്ഷനുകളുള്ള ഒരു ഡ്രോപ്പ്-ഡൗൺ ലിസ്റ്റ്
- തിരഞ്ഞെടുപ്പ് സമർപ്പിക്കാനുള്ള ഒരു ബട്ടൺ
- ആരാണ് എന്ത് തിരഞ്ഞെടുത്തതെന്നും ആരാണ് ജയിച്ചതെന്നും കാണിക്കുന്ന ഒരു ലേബൽ

സെർവർ:

- "choice" ഇൻപുട്ടായി സ്വീകരിക്കുന്ന rock paper scissor ടൂൾ ഉണ്ടായിരിക്കണം. കൂടാതെ കമ്പ്യൂട്ടറിന്റെ തിരഞ്ഞെടുപ്പ് കാണിക്കുകയും വിജയിയെ നിർണയിക്കുകയും വേണം

## പരിഹാരം

[പരിഹാരം](./assignment/README.md)

## സംഗ്രഹം

ഡാറ്റയ്‌ക്കൊപ്പം ഒരു ഇന്റർഫേസും നൽകാൻ MCP Apps ഒരു സെർവറിനെ അനുവദിക്കുന്നു. ഹോസ്റ്റിന്
ഒരു iframe-ൽ ഇന്റർഫേസ് പ്രദർശിപ്പിക്കുകയും അതിന്റെ സന്ദേശങ്ങൾ സെർവറിലേക്ക് കൈമാറുകയും ചെയ്യാം.
JavaScript, React എന്നിവയ്ക്കുള്ള ലൈബ്രറികൾ ആ ആശയവിനിമയം കൈകാര്യം ചെയ്യാൻ സഹായിക്കുന്നു.

## പ്രധാന കാര്യങ്ങൾ

നിങ്ങൾ പഠിച്ചത് ഇതാ:

- ഡാറ്റയും UI സവിശേഷതകളും ഒരുമിച്ച് നൽകാൻ ആഗ്രഹിക്കുമ്പോൾ പ്രയോജനപ്പെടുന്ന പുതിയൊരു സ്റ്റാൻഡേർഡാണ് MCP Apps.
- ഹോസ്റ്റുകൾക്ക് ആപ്പ് ഇന്റർഫേസുകളെ ഒരു iframe-ൽ വേർതിരിച്ചുനിർത്താനാകും. വേർതിരിച്ചുനിർത്തൽ മാത്രം
  ആപ്പ്, അതിന്റെ അനുമതികൾ, ഹോസ്റ്റിന്റെ സുരക്ഷാ നിയന്ത്രണങ്ങൾ എന്നിവ അവലോകനം ചെയ്യേണ്ടതിന്റെ ആവശ്യം ഇല്ലാതാക്കുന്നില്ല.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

ഒരു ആപ്പിനെ iframe-ൽ ഇടുന്നതുകൊണ്ട് മാത്രം അതിനെ വിശ്വസിക്കുന്നത് സുരക്ഷിതമാകുമോ? ഇല്ല. ആപ്പ്, അനുമതികൾ,
സന്ദേശ കൈകാര്യം ചെയ്യൽ, ഹോസ്റ്റിന്റെ സുരക്ഷാ നിയന്ത്രണങ്ങൾ എന്നിവയും അവലോകനം ചെയ്യുക.

## അടുത്തത്

തിരികെ പോകുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->