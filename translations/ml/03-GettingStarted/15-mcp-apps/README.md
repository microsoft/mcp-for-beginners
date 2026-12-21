# MCP Apps

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** ഉയർന്നത്; ഐച്ഛികം. **ആസൂത്രിത സമയം:** 60–120 മിനിറ്റ്, ഒഴിവാക്കി
സജ്ജീകരണം. **മുൻവ്യവസ്ഥ:** ഇതിലെ
[പ്രധാന പഠനപാതയിൽ](../README.md#your-learning-path).

**ഐച്ഛിക പാത:** പര്യവേക്ഷണം ചെയ്യുക
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) അല്ലെങ്കിൽ
പഠനപാതയിലേക്ക് [മടങ്ങുക](../README.md#your-learning-path).

MCP Apps ഉപയോഗിച്ച് ഒരു സെർവറിന് ഒരു ടൂളിന്റെ
ഫലത്തോടൊപ്പം ഒരു ഇന്ററാക്ടീവ് ഇന്റർഫേസും നൽകാനാകും. അനുയോജ്യമായ ഒരു ഹോസ്റ്റിന് ആ ഇന്റർഫേസ് പ്രദർശിപ്പിക്കാനാകും; അതിനാൽ പഠിതാവിന് പ്രത്യേക ഫ്രണ്ട്എൻഡ് നിർമ്മിക്കാതെ തന്നെ
ഫലവുമായി പ്രവർത്തിക്കാം.

## അവലോകനം

ഈ പാഠം MCP Apps എക്സ്റ്റൻഷൻ പരിചയപ്പെടുത്തുകയും അനുയോജ്യമായ ഒരു ഹോസ്റ്റിൽ ലളിതമായ ഒരു ആപ്പ് നിർമ്മിച്ച്
പരീക്ഷിക്കുന്ന വിധം കാണിക്കുകയും ചെയ്യുന്നു.

## പഠനലക്ഷ്യങ്ങൾ

ഇതിലെ പൂർണ്ണ TypeScript ഉദാഹരണത്തിന് `code/typescript/my-app`, പ്രവർത്തിപ്പിക്കുക
`npm ci` തുടർന്ന് `npm test` ആ ഡയറക്ടറിയിൽ നിന്ന്. ടെസ്റ്റ് UI നിർമ്മിക്കുകയും
stdio വഴി ഔദ്യോഗിക SDK ക്ലയന്റ് ഉപയോഗിച്ച് എല്ലാ ടൂളുകളും വിളിക്കുകയും എല്ലാ റിസോഴ്‌സുകളും വായിക്കുകയും ചെയ്യുന്നു. ഉദാഹരണങ്ങളിൽ modular SDK 2.4.0, MCP Apps extension 2.0.4,
പ്രോട്ടോക്കോൾ
എന്നിവ ഉപയോഗിക്കുന്നു. `2026-07-28`.

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- MCP Apps എന്താണെന്ന് വിശദീകരിക്കുക.
- MCP Apps എപ്പോൾ ഉപയോഗിക്കണമെന്ന് മനസ്സിലാക്കുക.
- നിങ്ങളുടെ സ്വന്തം MCP Apps നിർമ്മിച്ച് സംയോജിപ്പിക്കുക.

## MCP Apps - ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

MCP Apps എന്ന ആശയം, അടിസ്ഥാനപരമായി റെൻഡർ ചെയ്യേണ്ട ഒരു ഘടകമായ പ്രതികരണം നൽകുക എന്നതാണ്. അത്തരമൊരു ഘടകത്തിന് ദൃശ്യങ്ങളും ബട്ടൺ ക്ലിക്കുകൾ, ഉപയോക്തൃ ഇൻപുട്ട് തുടങ്ങിയ ഇന്ററാക്ടിവിറ്റിയും ഉണ്ടായിരിക്കാം. ആദ്യം സെർവർ ഭാഗവും നമ്മുടെ MCP Server-ഉം നോക്കാം. ഒരു MCP App ഘടകം സൃഷ്ടിക്കാൻ, നിങ്ങൾ ഒരു ടൂൾ മാത്രമല്ല, ആപ്ലിക്കേഷൻ റിസോഴ്‌സും സൃഷ്ടിക്കണം. ഈ രണ്ട് ഭാഗങ്ങളെയും ഒരു resourceUri ബന്ധിപ്പിക്കുന്നു. 
താഴെയുള്ള ഭാഗങ്ങൾ ഘടകങ്ങൾ വ്യക്തമാക്കുന്നു;
[പൂർണ്ണമായ ഉദാഹരണം](./code/typescript/README.md) എല്ലാ ഇംപോർട്ടുകൾക്കും, റിസോഴ്‌സ്
രജിസ്ട്രേഷനുകൾക്കും സ്റ്റാർട്ടപ്പ് നിർദ്ദേശങ്ങൾക്കുമായി ഉപയോഗിക്കുക.

ഇതാ ഒരു ഉദാഹരണം. ഇതിൽ എന്തൊക്കെ ഉൾപ്പെട്ടിട്ടുണ്ടെന്നും ഓരോ ഭാഗവും എന്താണ് ചെയ്യുന്നതെന്നും ദൃശ്യവൽക്കരിക്കാം:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ഒരു ഘടകവും അതിന്റെ ലോജിക്കും സൃഷ്ടിക്കുന്ന ആർക്കിടെക്ചർ ഈ ദൃശ്യാവിഷ്കാരം വിശദീകരിക്കുന്നു.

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

ഇനി ബാക്ക്എൻഡിന്റെയും ഫ്രണ്ട്എൻഡിന്റെയും ചുമതലകൾ യഥാക്രമം വിശദീകരിക്കാം.

### ബാക്ക്എൻഡ്

ഇവിടെ നമുക്ക് ചെയ്യേണ്ടത് രണ്ട് കാര്യങ്ങളാണ്:

- നമുക്ക് ഇടപഴകേണ്ട ടൂളുകൾ രജിസ്റ്റർ ചെയ്യുക.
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

മുമ്പത്തെ കോഡ്, `get-time`എന്ന പേരിലുള്ള ഒരു ടൂൾ ലഭ്യമാക്കുന്ന അതിന്റെ പെരുമാറ്റം നിർവചിക്കുന്നു. ഇതിന് ഇൻപുട്ടുകളൊന്നും വേണ്ട, എന്നാൽ നിലവിലെ സമയം നൽകുന്നു. ഉപയോക്തൃ ഇൻപുട്ട് സ്വീകരിക്കേണ്ട ടൂളുകൾക്കായി ഒരു `inputSchema` നിർവചിക്കാനും നമുക്ക് കഴിയും. 

**ഘടകം രജിസ്റ്റർ ചെയ്യൽ**

അതേ ഫയലിൽ, ഘടകവും രജിസ്റ്റർ ചെയ്യേണ്ടതുണ്ട്:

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

നാം `resourceUri` ഉപയോഗിച്ച് ഘടകത്തെ അതിന്റെ ടൂളുകളുമായി ബന്ധിപ്പിക്കുന്നത് ശ്രദ്ധിക്കുക. UI ഫയൽ ലോഡ് ചെയ്ത് ഘടകം തിരികെ നൽകുന്ന callback-ും ശ്രദ്ധേയമാണ്.

### ഘടകത്തിന്റെ ഫ്രണ്ട്എൻഡ്

ബാക്ക്എൻഡിനെപ്പോലെ, ഇവിടെയും രണ്ട് ഭാഗങ്ങളുണ്ട്:

- ശുദ്ധമായ HTML-ൽ എഴുതിയ ഫ്രണ്ട്എൻഡ്.
- ഇവന്റുകൾ കൈകാര്യം ചെയ്യുകയും എന്ത് ചെയ്യണമെന്ന് നിർണ്ണയിക്കുകയും ചെയ്യുന്ന കോഡ്; ഉദാഹരണത്തിന് ടൂളുകൾ വിളിക്കുകയോ പാരന്റ് വിൻഡോയിലേക്ക് സന്ദേശമയയ്ക്കുകയോ ചെയ്യുക.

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

അവസാന ഭാഗം ഇവന്റ് ബന്ധിപ്പിക്കലാണ്. അതായത്, നമ്മുടെ UI-യിലെ ഏത് ഭാഗത്തിനാണ് ഇവന്റ് ഹാൻഡ്‌ലറുകൾ വേണ്ടതെന്നും ഇവന്റുകൾ ഉണ്ടായാൽ എന്ത് ചെയ്യണമെന്നും നാം നിർണ്ണയിക്കുന്നു:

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

മുകളിൽ കാണുന്നതുപോലെ, DOM ഘടകങ്ങളെ ഇവന്റുകളുമായി ബന്ധിപ്പിക്കുന്ന സാധാരണ കോഡാണിത്. പ്രത്യേകമായി പറയേണ്ടത് `callServerTool` എന്നുള്ള വിളിയാണ്; ഇത് ബാക്ക്എൻഡിലെ ഒരു ടൂൾ വിളിക്കുന്നു.

## MCP Apps പിന്തുണയുള്ളതും ഇല്ലാത്തതുമായ ഹോസ്റ്റുകൾ

MCP Apps എന്നത് `io.modelcontextprotocol/ui`.
എന്ന പേരിലുള്ള ഐച്ഛികവും സ്ഥിരതയുള്ളതുമായ ഒരു എക്സ്റ്റൻഷനാണ്. അതിനെ പിന്തുണയ്ക്കുന്ന ഒരു ഹോസ്റ്റ് എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നത്
`io.modelcontextprotocol/clientCapabilities` ഓരോ അഭ്യർത്ഥനയിലും ആണ്.
[എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ഒഴിവാക്കിയ എക്സ്റ്റൻഷനെ പിന്തുണയ്ക്കാത്തതായി കണക്കാക്കണമെന്ന് പറയുന്നു. UI മെച്ചപ്പെടുത്തിയ ടൂളുകൾ നൽകുന്ന സെർവർ, UI
എക്സ്റ്റൻഷനെ പിന്തുണയ്ക്കാത്ത ക്ലയന്റുകൾക്കായി അർത്ഥവത്തായ ടെക്സ്റ്റ് ഉള്ളടക്കം തുടർന്നും തിരികെ നൽകണം എന്നും
അതിൽ പറയുന്നു.

| ഘട്ടം | പരസ്യപ്പെടുത്തുന്ന ഹോസ്റ്റ് `io.modelcontextprotocol/ui` | എക്സ്റ്റൻഷനില്ലാത്ത ഹോസ്റ്റ് |
| --- | --- | --- |
| ടൂളുകൾ പട്ടികപ്പെടുത്തൽ | വായിക്കുന്നു `_meta.ui.resourceUri` കൂടാതെ `ui://` റിസോഴ്‌സ് മുൻകൂട്ടി ലോഡ് ചെയ്തേക്കാം. | സാധാരണ ടൂൾ കാണുന്നു; UI മെറ്റാഡാറ്റ കൊണ്ട് പ്രയോജനമില്ല. |
| ഒരു ടൂൾ വിളിക്കൽ | സാധാരണയായി, `_meta.ui.csp`പ്രയോഗിക്കുന്ന സാൻഡ്‌ബോക്‌സിലുള്ള iframe-ൽ UI റിസോഴ്‌സ് റെൻഡർ ചെയ്ത് ഫലം അതിലേക്ക് കൈമാറുന്നു. | ടൂളിന്റെ `content`ഫലം മാത്രം കാണിക്കുന്നു; ഉദാഹരണത്തിന്, `get-time`. |
| തുടർനടപടികൾ | ആപ്പ് `callServerTool()` ഹോസ്റ്റിലൂടെ വിളിക്കുന്നു. | മോഡലോ ഉപയോക്താവോ നേരിട്ട് ടൂളുകൾ വിളിക്കുന്നു. |
| സെർവറിന് അനുമാനിക്കാവുന്നത് | എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തിയിട്ടുണ്ട് എന്നത് മാത്രം. ഹോസ്റ്റ് അത് റെൻഡർ ചെയ്യാതിരിക്കാൻ തീരുമാനിച്ചേക്കാം. | റെൻഡറിങ്ങിനെക്കുറിച്ച് ഒന്നും ഉറപ്പിക്കാനാവില്ല. ടെക്സ്റ്റ് ഫലം സ്വയം പര്യാപ്തമായിരിക്കണം. |

ഈ പാഠത്തിലെ ഉദാഹരണത്തിലെ എല്ലാ ടൂളുകളും ഒരു ടെക്സ്റ്റ് ഫലം നൽകുന്നതിനാൽ, ഇന്റർഫേസ് റെൻഡർ ചെയ്യാനാകാത്ത
ഹോസ്റ്റിലും അത് പ്രവർത്തിക്കും. ഉദാഹരണത്തിലെ
[സെർവർ ടെസ്റ്റ്](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ഒരു സാധാരണ SDK ക്ലയന്റ് ഉപയോഗിക്കുന്നു;
അത് UI എക്സ്റ്റൻഷൻ പരസ്യപ്പെടുത്തുന്നില്ല, എല്ലാ ടൂളുകളും വിളിക്കുന്നു, ഓരോ ഫലത്തിലെയും ടെക്സ്റ്റ് പരിശോധിക്കുന്നു. പ്രായോഗികമായി, വിവരങ്ങൾ ഇന്റർഫേസിൽ മാത്രം നൽകരുത്;
പ്രോട്ടോക്കോളിനുള്ള പിന്തുണയെ
MCP Apps-നുള്ള പിന്തുണയായി കണക്കാക്കുകയും ചെയ്യരുത്; `2026-07-28` പകരം പരസ്യപ്പെടുത്തിയ എക്സ്റ്റൻഷൻ
പരിശോധിക്കുക.

## ഉപയോക്തൃ ഇൻപുട്ട് കൈകാര്യം ചെയ്യൽ

ഇതുവരെ, ക്ലിക്ക് ചെയ്യുമ്പോൾ ഒരു ടൂൾ വിളിക്കുന്ന ബട്ടണുള്ള ഘടകം കണ്ടു. ഒരു ഇൻപുട്ട് ഫീൽഡ് പോലുള്ള കൂടുതൽ UI ഘടകങ്ങൾ ചേർത്ത്, ഒരു ടൂളിലേക്ക് ആർഗ്യുമെന്റുകൾ അയയ്ക്കാനാകുമോ എന്ന് നോക്കാം. ഒരു FAQ സൗകര്യം നടപ്പിലാക്കാം. അത് ഇങ്ങനെ പ്രവർത്തിക്കണം:

- ഉദാഹരണത്തിന് "Shipping" പോലുള്ള ഒരു കീവേഡ് തിരയാൻ ഉപയോക്താവ് ടൈപ്പ് ചെയ്യുന്ന ഇൻപുട്ട് ഘടകവും ഒരു ബട്ടണും ഉണ്ടായിരിക്കണം. ഇത് ബാക്ക്എൻഡിലെ FAQ ഡാറ്റയിൽ തിരയുന്ന ഒരു ടൂളിനെ വിളിക്കണം.
- പറഞ്ഞിരിക്കുന്ന FAQ തിരയലിനെ പിന്തുണയ്ക്കുന്ന ഒരു ടൂൾ.

ആവശ്യമായ പിന്തുണ ആദ്യം ബാക്ക്എൻഡിൽ ചേർക്കാം:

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

ഇവിടെ നാം കാണുന്നത് `inputSchema` എങ്ങനെ പൂരിപ്പിച്ച് അതിന് `zod` ഒരു സ്കീമ നൽകുന്നു എന്നതാണ്:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

മുകളിലെ സ്കീമയിൽ, `query` എന്ന പേരിലുള്ള ഒരു ഇൻപുട്ട് പരാമീറ്റർ ഉണ്ടെന്നും "shipping" എന്ന സ്ഥിരമൂല്യത്തോടെ അത് ഐച്ഛികമാണെന്നും പ്രഖ്യാപിക്കുന്നു. 

ശരി, ഇനി *mcp-app.html* നമുക്ക് സൃഷ്ടിക്കേണ്ട UI കാണാൻ നോക്കാം:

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

മുകളിലെ കോഡിൽ നാം:

- ഇന്ററാക്ടീവ് UI ഘടകങ്ങളിലേക്കുള്ള റഫറൻസുകൾ സൃഷ്ടിക്കുന്നു.
- ബട്ടൺ ക്ലിക്ക് കൈകാര്യം ചെയ്ത് ഇൻപുട്ട് ഘടകത്തിലെ മൂല്യം വേർതിരിച്ചെടുക്കുന്നു; കൂടാതെ `app.callServerTool()` നെ `name` ഉം `arguments` ഉം ഉപയോഗിച്ച് വിളിക്കുന്നു; രണ്ടാമത്തേത് `query` മൂല്യമായി കൈമാറുന്നു. 

നിങ്ങൾ `callServerTool` വിളിക്കുമ്പോൾ യഥാർത്ഥത്തിൽ സംഭവിക്കുന്നത്, അത് പാരന്റ് വിൻഡോയിലേക്ക് ഒരു സന്ദേശം അയയ്ക്കുകയും ആ വിൻഡോ MCP Server-നെ വിളിക്കുകയും ചെയ്യുന്നു എന്നതാണ്.

### പരീക്ഷിച്ചുനോക്കുക

ഇത് പരീക്ഷിച്ചാൽ ഇപ്പോൾ താഴെപ്പറയുന്ന കാഴ്ച കാണാം:
ഈ ചിത്രങ്ങൾ ഉദാഹരണം വ്യക്തമാക്കുന്നു; ഹോസ്റ്റ് ഇന്റർഫേസുകൾ വ്യത്യസ്തമായിരിക്കാം.

![ലോഡിങ് പ്രതികരണവും Get FAQ Response ബട്ടണുമുള്ള FAQ അന്വേഷണ ഫീൽഡ്](../../../../translated_images/ml/faq.f78abe6b2cc68c83.webp)

"warranty" പോലുള്ള ഇൻപുട്ട് ഉപയോഗിച്ച് പരീക്ഷിക്കുന്നത് ഇവിടെ കാണാം

![ഒരു വർഷത്തെ വാറന്റി പ്രതികരണവും സെർവർ സമയവും കാണിക്കുന്ന Warranty അന്വേഷണം](../../../../translated_images/ml/faq-input.3e276f1c3d7e061e.webp)

ഈ കോഡ് പ്രവർത്തിപ്പിക്കാൻ, പോകുക [കോഡ് വിഭാഗത്തിലേക്ക്](./code/README.md)

## Visual Studio Code-ൽ പരിശോധന

ഉദാഹരണ സെർവർ പ്രവർത്തിക്കുമ്പോൾ, തിരഞ്ഞെടുക്കുക **Copilot** VS Code സെഷന്റെ
ലക്ഷ്യമായി. പ്രവർത്തിപ്പിക്കുക **MCP: Add Server**, തിരഞ്ഞെടുക്കുക **HTTP**, നൽകുക
`http://127.0.0.1:3001/mcp`. സെർവറിന് പേര് നൽകി, തുടർന്ന് തിരഞ്ഞെടുക്കുക **Global** >
**Copilot Global**. സ്വീകരിക്കുന്നതിന് മുമ്പ് വിശ്വാസത്തെക്കുറിച്ചുള്ള ഏതെങ്കിലും നിർദ്ദേശങ്ങൾ പരിശോധിക്കുക. കാണുക
[കോൺഫിഗറേഷൻ റഫറൻസ്](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
മറ്റ് കോൺഫിഗറേഷൻ ലക്ഷ്യങ്ങൾക്കായി.

ഉപയോഗിക്കാൻ ഹോസ്റ്റിനോട് ആവശ്യപ്പെടുക `get-faq` ടൂൾ-കോൾ വിശദാംശങ്ങൾ പരിശോധിക്കുക. മോഡലിന്റെ
തിരഞ്ഞെടുപ്പും ഹോസ്റ്റ് ഇന്റർഫേസും വ്യത്യാസപ്പെട്ടേക്കാം:

![Search FAQ ടൂൾ പ്രവർത്തിപ്പിക്കാൻ VS Code അനുമതി ചോദിക്കുന്നു.](../../../../translated_images/ml/vscode-run.16cbab9436499f32.webp)

ഉദാഹരണത്തിന്, ഹോസ്റ്റ് FAQ ഇന്റർഫേസ് റെൻഡർ ചെയ്തേക്കാം:

![വാറന്റി പ്രതികരണം കാണിക്കുന്ന VS Code-ലെ FAQ ഇന്റർഫേസ്.](../../../../translated_images/ml/vscode-ui.f2771dcfce25ca0f.webp)

## അസൈൻമെന്റ്

ഒരു കല്ല്-കടലാസ്-കത്രിക കളി സൃഷ്ടിക്കുക. അതിൽ താഴെപ്പറയുന്നവ ഉണ്ടായിരിക്കണം:

UI:

- ഓപ്ഷനുകളുള്ള ഒരു ഡ്രോപ്പ്ഡൗൺ ലിസ്റ്റ്
- തിരഞ്ഞെടുത്തത് സമർപ്പിക്കാനുള്ള ഒരു ബട്ടൺ
- ആരാണ് എന്ത് തിരഞ്ഞെടുത്തതെന്നും ആരാണ് ജയിച്ചതെന്നും കാണിക്കുന്ന ഒരു ലേബൽ

സെർവർ:

- ഇൻപുട്ടായി "choice" സ്വീകരിക്കുന്ന rock paper scissor ടൂൾ ഉണ്ടായിരിക്കണം. കൂടാതെ കമ്പ്യൂട്ടറിന്റെ തിരഞ്ഞെടുപ്പ് കാണിക്കുകയും വിജയിയെ നിർണ്ണയിക്കുകയും വേണം

## പരിഹാരം

[പരിഹാരം](./assignment/README.md)

## സംഗ്രഹം

MCP Apps ഉപയോഗിച്ച് ഒരു സെർവറിന് അതിന്റെ ഡാറ്റയ്‌ക്കൊപ്പം ഒരു ഇന്റർഫേസും നൽകാനാകും. ഒരു ഹോസ്റ്റിന്
ആ ഇന്റർഫേസ് iframe-ൽ പ്രദർശിപ്പിച്ച് അതിന്റെ സന്ദേശങ്ങൾ സെർവറിലേക്ക് കൈമാറാം.
JavaScript, React എന്നിവയ്ക്കുള്ള ലൈബ്രറികൾ ഈ ആശയവിനിമയം കൈകാര്യം ചെയ്യാൻ സഹായിക്കുന്നു.

## പ്രധാന പഠനങ്ങൾ

നിങ്ങൾ പഠിച്ചത് ഇതാ:

- ഡാറ്റയും UI സവിശേഷതകളും ഒരുമിച്ച് നൽകാൻ ആഗ്രഹിക്കുമ്പോൾ ഉപകാരപ്പെടുന്ന ഒരു പുതിയ സ്റ്റാൻഡേർഡാണ് MCP Apps.
- ഹോസ്റ്റുകൾക്ക് ആപ്പ് ഇന്റർഫേസുകൾ iframe-ൽ വേർതിരിച്ചുവയ്ക്കാം. ഈ വേർതിരിക്കൽ മാത്രം
  ആപ്പും അതിന്റെ അനുമതികളും ഹോസ്റ്റിന്റെ സുരക്ഷാ നിയന്ത്രണങ്ങളും പരിശോധിക്കുന്നതിന് പകരമാകില്ല.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

ഒരു ആപ്പ് iframe-ൽ ഇടുന്നതുകൊണ്ടുമാത്രം അത് വിശ്വസിക്കാൻ സുരക്ഷിതമാകുമോ? ഇല്ല. ആപ്പ്, അനുമതികൾ,
സന്ദേശ കൈകാര്യം ചെയ്യൽ, ഹോസ്റ്റിന്റെ സുരക്ഷാ നിയന്ത്രണങ്ങൾ എന്നിവയും പരിശോധിക്കുക.

## അടുത്തത്

മടങ്ങുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->