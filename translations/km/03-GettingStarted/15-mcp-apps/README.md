# MCP Apps

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** កម្រិតខ្ពស់; ជាជម្រើស។ **ការប៉ាន់ស្មានរយៈពេល:** ៦០–១២០ នាទី ដោយមិនរាប់បញ្ចូល
ការរៀបចំ។ **លក្ខខណ្ឌជាមុន:** បង្កើត និងសាកល្បង server នៅក្នុង
[ផ្លូវសិក្សាស្នូល](../README.md#your-learning-path).

**ផ្លូវជាជម្រើស:** ស្វែងយល់អំពី
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) ឬ
ត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path).

MCP Apps អនុញ្ញាតឱ្យ server ផ្ដល់ចំណុចប្រទាក់អន្តរកម្មមួយនៅជាមួយលទ្ធផលរបស់
ឧបករណ៍។ Host ដែលឆបគ្នាអាចបង្ហាញចំណុចប្រទាក់នោះ ដូច្នេះអ្នកសិក្សាអាចធ្វើការ
ជាមួយលទ្ធផល ដោយមិនចាំបាច់បង្កើត frontend ដាច់ដោយឡែក។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះណែនាំអំពីផ្នែកបន្ថែម MCP Apps និងបង្ហាញពីរបៀបបង្កើត និង
សាកល្បង app សាមញ្ញមួយនៅក្នុង host ដែលឆបគ្នា។

## គោលបំណងនៃការសិក្សា

សម្រាប់គំរូ TypeScript ពេញលេញនៅក្នុង `code/typescript/my-app`សូមដំណើរការ
`npm ci` បន្ទាប់មក `npm test` ពីថតនោះ។ ការធ្វើតេស្តនេះបង្កើត UI
ហើយប្រើ client SDK ផ្លូវការតាមរយៈ stdio ដើម្បីហៅឧបករណ៍ទាំងអស់ និងអាន
ធនធានទាំងអស់។ គំរូទាំងនេះប្រើ modular SDK 2.4.0, MCP Apps extension 2.0.4,
និង protocol `2026-07-28`.

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់ថា MCP Apps ជាអ្វី។
- ដឹងថាពេលណាគួរប្រើ MCP Apps។
- បង្កើត និងរួមបញ្ចូល MCP Apps ផ្ទាល់ខ្លួន។

## MCP Apps - តើវាដំណើរការយ៉ាងដូចម្តេច

គំនិតរបស់ MCP Apps គឺផ្ដល់ការឆ្លើយតបដែលជាសមាសភាគសម្រាប់បង្ហាញ។ សមាសភាគបែបនេះអាចមានទាំងរូបភាព និងអន្តរកម្ម ដូចជា ការចុចប៊ូតុង ការបញ្ចូលដោយអ្នកប្រើ និងអ្វីៗផ្សេងទៀត។ ចូរចាប់ផ្ដើមពីផ្នែក server និង MCP Server របស់យើង។ ដើម្បីបង្កើតសមាសភាគ MCP App អ្នកត្រូវបង្កើត tool មួយ ហើយក៏ត្រូវបង្កើត application resource ផងដែរ។ ផ្នែកទាំងពីរនេះត្រូវបានភ្ជាប់គ្នាដោយ resourceUri។ 
ផ្នែកខាងក្រោមបង្ហាញពីធាតុផ្សំនីមួយៗ; សូមប្រើ
[គំរូពេញលេញ](./code/typescript/README.md) សម្រាប់ការនាំចូលទាំងអស់ ការចុះបញ្ជី resource
និងសេចក្ដីណែនាំអំពីការចាប់ផ្ដើម។

នេះជាឧទាហរណ៍មួយ។ ចូរមើលថាតើមានអ្វីខ្លះពាក់ព័ន្ធ និងផ្នែកនីមួយៗធ្វើអ្វី៖

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

រូបភាពនេះពិពណ៌នាអំពីស្ថាបត្យកម្មសម្រាប់បង្កើតសមាសភាគ និងតក្កវិជ្ជារបស់វា។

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

បន្ទាប់មក ចូររៀបរាប់អំពីតួនាទីរបស់ backend និង frontend រៀងៗខ្លួន។

### Backend

មានកិច្ចការពីរដែលយើងត្រូវធ្វើនៅទីនេះ៖

- ចុះបញ្ជីឧបករណ៍ដែលយើងចង់ធ្វើអន្តរកម្មជាមួយ។
- កំណត់សមាសភាគ។ 

**ការចុះបញ្ជី tool**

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

កូដខាងលើពិពណ៌នាអំពីឥរិយាបថ ដែលបង្ហាញ tool មួយឈ្មោះ `get-time`។ វាមិនទទួលធាតុបញ្ចូលទេ ប៉ុន្តែបង្កើតម៉ោងបច្ចុប្បន្ន។ យើងអាចកំណត់ `inputSchema` សម្រាប់ tools ដែលត្រូវការទទួលធាតុបញ្ចូលពីអ្នកប្រើ។ 

**ការចុះបញ្ជីសមាសភាគ**

នៅក្នុងឯកសារដូចគ្នា យើងក៏ត្រូវចុះបញ្ជីសមាសភាគផងដែរ៖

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

សូមកត់សម្គាល់ថាយើងបានបញ្ជាក់ `resourceUri` ដើម្បីភ្ជាប់សមាសភាគជាមួយ tools របស់វា។ ចំណុចគួរឱ្យចាប់អារម្មណ៍មួយទៀតគឺ callback ដែលយើងផ្ទុកឯកសារ UI ហើយត្រឡប់សមាសភាគមកវិញ។

### Frontend របស់សមាសភាគ

ដូច backend ដែរ នៅទីនេះក៏មានពីរផ្នែក៖

- Frontend ដែលសរសេរដោយប្រើ HTML សុទ្ធ។
- កូដដែលគ្រប់គ្រងព្រឹត្តិការណ៍ និងសកម្មភាពដែលត្រូវធ្វើ ដូចជា ការហៅ tools ឬផ្ញើសារទៅបង្អួចមេ។

**ចំណុចប្រទាក់អ្នកប្រើ**

ចូរមើលចំណុចប្រទាក់អ្នកប្រើ។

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

**ការភ្ជាប់ព្រឹត្តិការណ៍**

ផ្នែកចុងក្រោយគឺការភ្ជាប់ព្រឹត្តិការណ៍។ មានន័យថា យើងកំណត់ថាផ្នែកណានៅក្នុង UI ត្រូវការកម្មវិធីដោះស្រាយព្រឹត្តិការណ៍ និងត្រូវធ្វើអ្វីនៅពេលមានព្រឹត្តិការណ៍កើតឡើង៖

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

ដូចដែលអ្នកឃើញខាងលើ នេះគឺជាកូដធម្មតាសម្រាប់ភ្ជាប់ធាតុ DOM ទៅនឹងព្រឹត្តិការណ៍។ ចំណុចគួរឱ្យកត់សម្គាល់គឺការហៅ `callServerTool` ដែលនឹងហៅ tool នៅលើ backend។

## Host ដែលគាំទ្រ និងមិនគាំទ្រ MCP Apps

MCP Apps គឺជាផ្នែកបន្ថែមស្ថិរភាពដែលជាជម្រើស មានឈ្មោះថា `io.modelcontextprotocol/ui`.
Host ដែលគាំទ្រវា ប្រកាសផ្នែកបន្ថែមនេះនៅក្នុង
`io.modelcontextprotocol/clientCapabilities` រាល់សំណើ។
[ទិដ្ឋភាពទូទៅនៃផ្នែកបន្ថែម](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ណែនាំឱ្យចាត់ទុកផ្នែកបន្ថែមដែលមិនបានបញ្ជាក់ថាមិនត្រូវបានគាំទ្រ ហើយថា server ដែលផ្ដល់
tools ដែលបន្ថែម UI គួរតែបន្តផ្ដល់មាតិកាអត្ថបទដែលមានន័យសម្រាប់ client ដែល
មិនគាំទ្រផ្នែកបន្ថែម UI។

| ជំហាន | Host ដែលប្រកាស `io.modelcontextprotocol/ui` | Host ដែលគ្មានផ្នែកបន្ថែម |
| --- | --- | --- |
| រាយបញ្ជី tools | អាន `_meta.ui.resourceUri` ហើយអាចផ្ទុកជាមុននូវ `ui://` resource។ | ឃើញ tool ធម្មតា ហើយមិនអាចប្រើ metadata របស់ UI បានទេ។ |
| ហៅ tool | បង្ហាញ UI resource ជាទូទៅក្នុង iframe ដែលមាន sandbox និងអនុវត្ត `_meta.ui.csp`រួចបញ្ជូនលទ្ធផលទៅវា។ | បង្ហាញតែ `content`របស់ tool ប៉ុណ្ណោះ ដូចជាខ្សែអក្សរម៉ោងពី `get-time`. |
| សកម្មភាពបន្តបន្ទាប់ | App ហៅ `callServerTool()` តាមរយៈ host។ | Model ឬអ្នកប្រើហៅ tools ដោយផ្ទាល់។ |
| អ្វីដែល server អាចសន្មតបាន | មានតែផ្នែកបន្ថែមត្រូវបានប្រកាសប៉ុណ្ណោះ។ Host នៅតែអាចសម្រេចចិត្តមិនបង្ហាញវា។ | គ្មានអ្វីទាក់ទងនឹងការបង្ហាញទេ។ លទ្ធផលអត្ថបទត្រូវតែមានន័យដោយខ្លួនឯង។ |

រាល់ tool នៅក្នុងគំរូមេរៀននេះត្រឡប់លទ្ធផលជាអត្ថបទ ដូច្នេះវានៅតែដំណើរការបាននៅក្នុង
host ដែលមិនអាចបង្ហាញចំណុចប្រទាក់បាន។
[ការធ្វើតេស្ត server](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) របស់គំរូនេះប្រើ client SDK ធម្មតា
ដែលមិនប្រកាសផ្នែកបន្ថែម UI ហៅគ្រប់ tool និងពិនិត្យអត្ថបទ
នៅក្នុងលទ្ធផលនីមួយៗ។ ជាការអនុវត្តល្អ កុំដាក់ព័ត៌មានតែនៅក្នុងចំណុចប្រទាក់ ហើយ
កុំចាត់ទុកការគាំទ្រ protocol `2026-07-28` ថាជាការគាំទ្រ MCP Apps; សូមពិនិត្យមើលផ្នែកបន្ថែមដែល
បានប្រកាសជំនួសវិញ។

## ការដោះស្រាយធាតុបញ្ចូលពីអ្នកប្រើ

រហូតមកដល់ពេលនេះ យើងបានឃើញសមាសភាគមួយដែលមានប៊ូតុង ហើយនៅពេលចុច វាហៅ tool មួយ។ ចូរមើលថាតើយើងអាចបន្ថែមធាតុ UI ផ្សេងទៀត ដូចជាប្រអប់បញ្ចូល ហើយផ្ញើអាគុយម៉ង់ទៅ tool បានដែរឬទេ។ ចូរអនុវត្តមុខងារ FAQ។ នេះជារបៀបដែលវាគួរដំណើរការ៖

- គួរតែមានប៊ូតុង និងធាតុបញ្ចូលមួយ ដែលអ្នកប្រើវាយពាក្យគន្លឹះសម្រាប់ស្វែងរក ដូចជា "Shipping"។ វាគួរហៅ tool នៅលើ backend ដើម្បីស្វែងរកក្នុងទិន្នន័យ FAQ។
- Tool មួយដែលគាំទ្រការស្វែងរក FAQ ដែលបានរៀបរាប់។

ចូរបន្ថែមការគាំទ្រចាំបាច់ទៅ backend ជាមុន៖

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

អ្វីដែលយើងឃើញនៅទីនេះគឺរបៀបបំពេញ `inputSchema` ហើយផ្ដល់ឱ្យវានូវ `zod` schema ដូចខាងក្រោម៖

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

នៅក្នុង schema ខាងលើ យើងកំណត់ថាមានប៉ារ៉ាម៉ែត្រធាតុបញ្ចូលមួយឈ្មោះ `query` ហើយវាជាជម្រើស ដោយមានតម្លៃលំនាំដើមជា "shipping"។ 

ល្អហើយ ឥឡូវបន្តទៅ *mcp-app.html* ដើម្បីមើលថាតើយើងត្រូវបង្កើត UI បែបណា៖

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

ស្លាកដែលមើលឃើញបញ្ជាក់ពីធាតុបញ្ចូល។ បន្ទាប់មក ភ្ជាប់ព្រឹត្តិការណ៍នៅក្នុង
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

នៅក្នុងកូដខាងលើ យើង៖

- បង្កើតឯកសារយោងទៅកាន់ធាតុ UI អន្តរកម្ម។
- ដោះស្រាយការចុចប៊ូតុង ដើម្បីយកតម្លៃធាតុបញ្ចូល ហើយក៏ហៅ `app.callServerTool()` ជាមួយ `name` និង `arguments` ដែលចុងក្រោយបញ្ជូន `query` ជាតម្លៃ។ 

អ្វីដែលកើតឡើងពិតប្រាកដនៅពេលអ្នកហៅ `callServerTool` គឺវាផ្ញើសារទៅបង្អួចមេ ហើយបង្អួចនោះនឹងហៅ MCP Server។

### សាកល្បងប្រើ

នៅពេលសាកល្បង វាគួរបង្ហាញដូចខាងក្រោម៖
រូបភាពទាំងនេះបង្ហាញឧទាហរណ៍; ចំណុចប្រទាក់របស់ host អាចខុសគ្នា។

![វាលសំណួរ FAQ ដែលបង្ហាញការឆ្លើយតបកំពុងផ្ទុក និងប៊ូតុង Get FAQ Response](../../../../translated_images/km/faq.f78abe6b2cc68c83.webp)

ហើយនេះជាកន្លែងដែលយើងសាកល្បងជាមួយធាតុបញ្ចូលដូចជា "warranty"

![សំណួរ Warranty ដែលបង្ហាញការឆ្លើយតបអំពីការធានារយៈពេលមួយឆ្នាំ និងម៉ោងរបស់ server](../../../../translated_images/km/faq-input.3e276f1c3d7e061e.webp)

ដើម្បីដំណើរការកូដនេះ សូមចូលទៅកាន់ [ផ្នែកកូដ](./code/README.md)

## ការធ្វើតេស្តនៅក្នុង Visual Studio Code

នៅពេល server គំរូកំពុងដំណើរការ សូមជ្រើសរើស **Copilot** ជាសម័យ VS Code
គោលដៅ។ ដំណើរការ **MCP: Add Server**, ជ្រើសរើស **HTTP**, ហើយបញ្ចូល
`http://127.0.0.1:3001/mcp`។ ដាក់ឈ្មោះ server បន្ទាប់មកជ្រើសរើស **Global** >
**Copilot Global**. ពិនិត្យសំណើបញ្ជាក់ការជឿទុកចិត្ត មុនពេលទទួលយក។ សូមមើល
[ឯកសារយោងអំពីការកំណត់រចនាសម្ព័ន្ធ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
សម្រាប់ទីតាំងកំណត់រចនាសម្ព័ន្ធផ្សេងទៀត។

ស្នើឱ្យ host ប្រើ `get-faq` ហើយពិនិត្យព័ត៌មានលម្អិតនៃការហៅ tool។ ការ
ជ្រើសរើសរបស់ model និងចំណុចប្រទាក់ host អាចខុសគ្នា៖

![VS Code ស្នើសុំការអនុញ្ញាតដើម្បីដំណើរការ tool Search FAQ។](../../../../translated_images/km/vscode-run.16cbab9436499f32.webp)

ឧទាហរណ៍ host អាចបង្ហាញចំណុចប្រទាក់ FAQ៖

![ចំណុចប្រទាក់ FAQ នៅក្នុង VS Code ដែលបង្ហាញការឆ្លើយតបអំពីការធានា។](../../../../translated_images/km/vscode-ui.f2771dcfce25ca0f.webp)

## កិច្ចការ

បង្កើតហ្គេមថ្ម ក្រដាស កន្ត្រៃ។ វាគួរមានធាតុដូចខាងក្រោម៖

UI៖

- បញ្ជីទម្លាក់ចុះដែលមានជម្រើស
- ប៊ូតុងសម្រាប់បញ្ជូនជម្រើស
- ស្លាកបង្ហាញថានរណាជ្រើសរើសអ្វី និងនរណាឈ្នះ

Server៖

- គួរមាន tool ថ្ម ក្រដាស កន្ត្រៃ ដែលទទួល "choice" ជាធាតុបញ្ចូល។ វាក៏គួរជ្រើសរើសជម្រើសរបស់កុំព្យូទ័រ និងកំណត់អ្នកឈ្នះផងដែរ

## ដំណោះស្រាយ

[ដំណោះស្រាយ](./assignment/README.md)

## សេចក្ដីសង្ខេប

MCP Apps អនុញ្ញាតឱ្យ server ផ្ដល់ចំណុចប្រទាក់មួយរួមជាមួយទិន្នន័យរបស់វា។ Host អាច
បង្ហាញចំណុចប្រទាក់ក្នុង iframe ហើយបញ្ជូនសាររបស់វាទៅ server។
បណ្ណាល័យសម្រាប់ JavaScript និង React ជួយគ្រប់គ្រងការទំនាក់ទំនងនោះ។

## ចំណុចសំខាន់ៗដែលត្រូវចងចាំ

នេះជាអ្វីដែលអ្នកបានរៀន៖

- MCP Apps គឺជាស្តង់ដារថ្មីមួយដែលមានប្រយោជន៍ នៅពេលអ្នកចង់ផ្ដល់ទាំងទិន្នន័យ និងមុខងារ UI។
- Host អាចញែកចំណុចប្រទាក់ app ដាច់ដោយឡែកក្នុង iframe។ ការញែកដាច់ដោយឡែកតែមួយមុខមិន
  អាចជំនួសការពិនិត្យ app សិទ្ធិរបស់វា និងការគ្រប់គ្រងសុវត្ថិភាពរបស់ host បានទេ។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើការដាក់ app ក្នុង iframe ដោយខ្លួនវាធ្វើឱ្យវាមានសុវត្ថិភាពគ្រប់គ្រាន់ឱ្យទុកចិត្តឬទេ? មិនទេ។ សូមពិនិត្យ
app សិទ្ធិ ការគ្រប់គ្រងសារ និងការគ្រប់គ្រងសុវត្ថិភាពរបស់ host ផងដែរ។

## បន្ទាប់ពីនេះ

ត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->