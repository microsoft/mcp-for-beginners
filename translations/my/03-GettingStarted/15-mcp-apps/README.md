# MCP Apps

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အဆင့်မြင့်၊ ရွေးချယ်တက်ရောက်နိုင်သည်။ **ခန့်မှန်းကြာချိန်:** မပါဝင်ဘဲ မိနစ် ၆၀–၁၂၀၊
ပြင်ဆင်ချိန်။ **ကြိုတင်လိုအပ်ချက်:** သင်ယူမှုလမ်းကြောင်းအဓိကပိုင်းတွင် ဆာဗာတစ်ခုကို တည်ဆောက်ပြီး စမ်းသပ်ပါ
[သင်ယူမှုလမ်းကြောင်းအဓိကပိုင်း](../README.md#your-learning-path).

**ရွေးချယ်နိုင်သော လမ်းကြောင်း:** လေ့လာရန်
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) သို့မဟုတ်
သင်ယူမှုလမ်းကြောင်းသို့ [ပြန်သွားရန်](../README.md#your-learning-path).

MCP Apps သည် ကိရိယာရလဒ်နှင့်အတူ အပြန်အလှန်တုံ့ပြန်နိုင်သော အင်တာဖေ့စ်တစ်ခုကို ဆာဗာက ပံ့ပိုးပေးနိုင်စေသည်။
ထိုအင်တာဖေ့စ်ကို တွဲဖက်အသုံးပြုနိုင်သော host က ပြသနိုင်သောကြောင့် သင်ယူသူသည် သီးခြား frontend တစ်ခု တည်ဆောက်စရာမလိုဘဲ
ရလဒ်နှင့် အလုပ်လုပ်နိုင်သည်။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် MCP Apps extension ကို မိတ်ဆက်ပေးပြီး၊ တွဲဖက်အသုံးပြုနိုင်သော host တစ်ခုတွင် ရိုးရှင်းသည့် app တစ်ခုကို တည်ဆောက်ကာ
စမ်းသပ်အသုံးပြုနည်းကို ပြသထားသည်။

## သင်ယူမှုရည်မှန်းချက်များ

အပြည့်အစုံ TypeScript နမူနာအတွက် `code/typescript/my-app`ကို run ပါ
`npm ci` ပြီးနောက် `npm test` ထို directory မှ။ စမ်းသပ်မှုသည် UI ကို တည်ဆောက်ပြီး
stdio မှတစ်ဆင့် တရားဝင် SDK client ကို အသုံးပြုကာ tool တိုင်းကို ခေါ်ယူပြီး resource တိုင်းကို ဖတ်သည်။
နမူနာများတွင် modular SDK 2.4.0၊ MCP Apps extension 2.0.4၊
နှင့် protocol `2026-07-28`.

ဤသင်ခန်းစာပြီးဆုံးချိန်တွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- MCP Apps ဆိုသည်မှာ ဘာလဲဆိုသည်ကို ရှင်းပြနိုင်သည်။
- MCP Apps ကို မည်သည့်အချိန်တွင် အသုံးပြုသင့်သည်ကို သိရှိနိုင်သည်။
- ကိုယ်ပိုင် MCP Apps များကို တည်ဆောက်ပြီး ပေါင်းစည်းအသုံးပြုနိုင်သည်။

## MCP Apps - ဘယ်လိုအလုပ်လုပ်သလဲ

MCP Apps ၏ အယူအဆမှာ ပြသရန် component တစ်ခုနှင့်တူသော တုံ့ပြန်ချက်တစ်ခုကို ပံ့ပိုးပေးရန်ဖြစ်သည်။ ထို component တွင် မြင်သာသောအရာများသာမက ခလုတ်နှိပ်ခြင်း၊ အသုံးပြုသူထည့်သွင်းချက်များ စသည်တို့ကဲ့သို့ အပြန်အလှန်တုံ့ပြန်မှုများလည်း ပါဝင်နိုင်သည်။ ဆာဗာဘက်ခြမ်းနှင့် ကျွန်ုပ်တို့၏ MCP Server မှ စတင်ကြည့်ကြပါစို့။ MCP App component တစ်ခုဖန်တီးရန် tool တစ်ခုအပြင် application resource ကိုပါ ဖန်တီးရန် လိုအပ်သည်။ ဤအစိတ်အပိုင်းနှစ်ခုကို resourceUri က ချိတ်ဆက်ပေးသည်။ 
အောက်ပါအပိုင်းများတွင် ပါဝင်သည့်အစိတ်အပိုင်းများကို ဖော်ပြထားသည်။
[နမူနာအပြည့်အစုံ](./code/typescript/README.md) import အားလုံး၊ resource
မှတ်ပုံတင်ခြင်းများနှင့် စတင်လုပ်ဆောင်ရန် ညွှန်ကြားချက်များအတွက် အသုံးပြုပါ။

ဥပမာတစ်ခုကို ကြည့်ကြပါစို့။ ပါဝင်သည့်အရာများနှင့် အစိတ်အပိုင်းတစ်ခုစီ၏ လုပ်ဆောင်ပုံကို မြင်သာအောင် ဖော်ပြကြည့်ကြပါစို့။

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ဤပုံတွင် component တစ်ခုနှင့် ၎င်း၏ လုပ်ဆောင်ချက်များကို ဖန်တီးသည့် ဗိသုကာပုံစံကို ဖော်ပြထားသည်။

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

ယခု backend နှင့် frontend တို့၏ တာဝန်များကို အသီးသီး ဖော်ပြကြည့်ကြပါစို့။

### Backend

ဤနေရာတွင် လုပ်ဆောင်ရမည့်အရာ နှစ်ခုရှိသည်။

- အပြန်အလှန်အသုံးပြုလိုသော tools များကို မှတ်ပုံတင်ခြင်း။
- component ကို သတ်မှတ်ခြင်း။ 

**Tool ကို မှတ်ပုံတင်ခြင်း**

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

အထက်ပါကုဒ်တွင် လုပ်ဆောင်ပုံကို ဖော်ပြထားပြီး၊ ၎င်းက အမည်ရှိသော tool တစ်ခုကို ပေးထားသည် `get-time`။ ၎င်းသည် ထည့်သွင်းချက်မလိုအပ်သော်လည်း လက်ရှိအချိန်ကို ထုတ်ပေးသည်။ ထည့်သွင်းချက်များကို လက်ခံနိုင်ရန်လိုအပ်သော tools များအတွက် `inputSchema` ကို သတ်မှတ်နိုင်သည်။ 

**Component ကို မှတ်ပုံတင်ခြင်း**

ထိုဖိုင်ထဲတွင်ပင် component ကိုလည်း မှတ်ပုံတင်ရန် လိုအပ်သည်။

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

သတိပြုရန်မှာ `resourceUri` ကို အသုံးပြု၍ component ကို ၎င်း၏ tools များနှင့် ချိတ်ဆက်ထားခြင်းဖြစ်သည်။ UI ဖိုင်ကို ဖွင့်ပြီး component ကို ပြန်ပေးသည့် callback ကိုလည်း သတိပြုပါ။

### Component frontend

Backend ကဲ့သို့ပင် ဤနေရာတွင်လည်း အပိုင်းနှစ်ပိုင်းရှိသည်။

- HTML သက်သက်ဖြင့် ရေးသားထားသော frontend။
- ဖြစ်ရပ်များနှင့် လုပ်ဆောင်ရမည့်အရာများကို ကိုင်တွယ်သည့်ကုဒ်၊ ဥပမာ tools များကို ခေါ်ခြင်း သို့မဟုတ် parent window သို့ စာပို့ခြင်း။

**အသုံးပြုသူ အင်တာဖေ့စ်**

အသုံးပြုသူ အင်တာဖေ့စ်ကို ကြည့်ကြပါစို့။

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

**ဖြစ်ရပ်များကို ချိတ်ဆက်သတ်မှတ်ခြင်း**

နောက်ဆုံးအပိုင်းမှာ ဖြစ်ရပ်များကို ချိတ်ဆက်သတ်မှတ်ခြင်းဖြစ်သည်။ ဆိုလိုသည်မှာ ကျွန်ုပ်တို့၏ UI ထဲတွင် မည်သည့်အပိုင်းက event handler များ လိုအပ်သည်၊ event များ ဖြစ်ပေါ်လာလျှင် ဘာလုပ်ရမည်ကို သတ်မှတ်ခြင်းဖြစ်သည်။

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

အထက်တွင်မြင်ရသည့်အတိုင်း ဤသည်မှာ DOM element များကို event များနှင့် ချိတ်ဆက်ရန် အသုံးပြုသည့် ပုံမှန်ကုဒ်ဖြစ်သည်။ သတိပြုစရာမှာ `callServerTool` ဖြစ်ပြီး၊ ၎င်းက backend ပေါ်ရှိ tool တစ်ခုကို ခေါ်ယူသည်။

## MCP Apps ကို ပံ့ပိုးသော၊ မပံ့ပိုးသော Hosts များ

MCP Apps သည် `io.modelcontextprotocol/ui`.
ဟု အမည်ပေးထားသည့် တည်ငြိမ်သော ရွေးချယ်နိုင်သည့် extension တစ်ခုဖြစ်သည်။ ၎င်းကို ပံ့ပိုးသော host သည် extension ကို
`io.modelcontextprotocol/clientCapabilities` တောင်းဆိုမှုတစ်ခုစီတွင် ကြေညာထားသည်။
[Extensions အကြောင်း ခြုံငုံသုံးသပ်ချက်](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
တွင် မပါဝင်သော extension ကို မပံ့ပိုးဟု သတ်မှတ်ရန်၊ UI ဖြင့် မြှင့်တင်ထားသော tools များကို ပံ့ပိုးသည့် ဆာဗာသည်
UI ကို
မပံ့ပိုးသော client များအတွက်လည်း အဓိပ္ပာယ်ရှိသော စာသားအကြောင်းအရာကို ပြန်ပေးသင့်သည်ဟု ဖော်ပြထားသည်။

| အဆင့် | ကြေညာထားသော Host `io.modelcontextprotocol/ui` | Extension မရှိသော Host |
| --- | --- | --- |
| Tools များကို စာရင်းပြုစုခြင်း | ကို ဖတ်ရှုပြီး `_meta.ui.resourceUri` ကို ကြိုတင်တင်နိုင်သည် `ui://` resource။ | ပုံမှန် tool တစ်ခုအဖြစ် မြင်ပြီး UI metadata ကို အသုံးမပြုနိုင်ပါ။ |
| Tool တစ်ခုကို ခေါ်ယူခြင်း | UI resource ကို ပြသသည်။ ပုံမှန်အားဖြင့် `_meta.ui.csp`ကို အသုံးပြုထားသည့် sandboxed iframe ထဲတွင် ပြသပြီး ရလဒ်ကို ၎င်းထံ ပေးပို့သည်။ | tool ၏ `content`ကိုသာ ပြသသည်။ ဥပမာ `get-time`. |
| မှ ရရှိသော အချိန်စာသား။ | နောက်ဆက်တွဲ လုပ်ဆောင်ချက်များ `callServerTool()` App က | ကို host မှတစ်ဆင့် ခေါ်ယူသည်။ |
| Model သို့မဟုတ် အသုံးပြုသူက tools များကို တိုက်ရိုက်ခေါ်ယူသည်။ | ဆာဗာက ယူဆနိုင်သည်မှာ extension ကို ကြေညာထားခြင်းသာဖြစ်သည်။ Host သည် မပြသရန် ဆုံးဖြတ်နိုင်သေးသည်။ | ပြသခြင်းနှင့်ပတ်သက်၍ ဘာမျှမယူဆနိုင်ပါ။ စာသားရလဒ်သည် သီးခြားရပ်တည်နိုင်ရမည်။ |

ဤသင်ခန်းစာ၏ နမူနာထဲရှိ tool တိုင်းက စာသားရလဒ်တစ်ခုကို ပြန်ပေးသောကြောင့် အင်တာဖေ့စ်ကို မပြသနိုင်သော
host တွင်လည်း အလုပ်လုပ်သည်။ နမူနာရှိ
[ဆာဗာစမ်းသပ်မှု](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) တွင် UI extension ကို ကြေညာမထားသော
ပုံမှန် SDK client ကို အသုံးပြု၍ tool တိုင်းကို ခေါ်ယူကာ ရလဒ်တစ်ခုစီရှိ စာသားကို စစ်ဆေးသည်။ လက်တွေ့လုပ်ဆောင်ရာတွင် အချက်အလက်များကို အင်တာဖေ့စ်ထဲတွင်သာ မထည့်ပါနှင့်၊
protocol
ကို ပံ့ပိုးခြင်းကို MCP Apps `2026-07-28` ပံ့ပိုးခြင်းဟု မယူဆပါနှင့်။ ထိုအစား
ကြေညာထားသော extension ကို စစ်ဆေးပါ။

## အသုံးပြုသူထည့်သွင်းချက်များကို ကိုင်တွယ်ခြင်း

ယခုအထိ ခလုတ်တစ်ခုကို နှိပ်လိုက်သောအခါ tool တစ်ခုကို ခေါ်သည့် component ကို တွေ့ခဲ့ရသည်။ ထည့်သွင်းရန် နေရာကဲ့သို့ UI အစိတ်အပိုင်းများ ထပ်ထည့်ပြီး tool တစ်ခုထံ argument များ ပေးပို့နိုင်မလား ကြည့်ကြပါစို့။ FAQ လုပ်ဆောင်ချက်တစ်ခုကို အကောင်အထည်ဖော်ကြည့်ကြပါစို့။ ၎င်း၏ လုပ်ဆောင်ပုံမှာ အောက်ပါအတိုင်း ဖြစ်သင့်သည်။

- အသုံးပြုသူက ဥပမာ “Shipping” ကဲ့သို့ ရှာဖွေလိုသော စကားလုံးကို ရိုက်ထည့်နိုင်ရန် ခလုတ်တစ်ခုနှင့် ထည့်သွင်းရန် element တစ်ခု ရှိရမည်။ ၎င်းက FAQ ဒေတာထဲတွင် ရှာဖွေသည့် backend tool တစ်ခုကို ခေါ်ယူရမည်။
- ဖော်ပြခဲ့သော FAQ ရှာဖွေမှုကို ပံ့ပိုးသည့် tool တစ်ခု။

လိုအပ်သော ပံ့ပိုးမှုကို backend တွင် အရင်ထည့်ကြပါစို့။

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

ဤနေရာတွင် `inputSchema` ကို ဖြည့်သွင်းပြီး ၎င်းအား `zod` schema တစ်ခု ပေးပုံကို တွေ့ရသည်။

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

အထက်ပါ schema တွင် အမည်ရှိသော ထည့်သွင်းချက် parameter တစ်ခု ရှိကြောင်း ကြေညာထားသည် `query` ဖြစ်ပြီး၊ ၎င်းသည် ရွေးချယ်နိုင်သည့် parameter ဖြစ်ကာ မူရင်းတန်ဖိုးမှာ “shipping” ဖြစ်သည်။ 

ကောင်းပြီ၊ ဆက်ပြီး *mcp-app.html* သို့သွားကာ ဖန်တီးရမည့် UI ကို ကြည့်ကြပါစို့။

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

မြင်ရသော label က ထည့်သွင်းရန်နေရာကို ဖော်ပြသည်။ ထို့နောက် event များကို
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

အထက်ပါကုဒ်တွင် ကျွန်ုပ်တို့သည်

- အပြန်အလှန်တုံ့ပြန်နိုင်သော UI element များကို ရည်ညွှန်းရန် ရည်ညွှန်းချက်များ ဖန်တီးသည်။
- ခလုတ်နှိပ်မှုကို ကိုင်တွယ်ကာ ထည့်သွင်းရန် element ၏ တန်ဖိုးကို ထုတ်ယူပြီး၊ ထို့အပြင် `app.callServerTool()` ကို ခေါ်သည်။ `name` နှင့် `arguments` ကို အသုံးပြုကာ၊ နောက်ဆုံးတစ်ခုက `query` ကို တန်ဖိုးအဖြစ် ပေးပို့သည်။ 

ကို ခေါ်သောအခါ အမှန်တကယ် ဖြစ်ပျက်သည်မှာ `callServerTool` ၎င်းက parent window သို့ စာတစ်စောင် ပို့ပြီး ထို window က MCP Server ကို ခေါ်ယူခြင်းဖြစ်သည်။

### စမ်းသပ်ကြည့်ပါ

စမ်းသပ်လိုက်လျှင် ယခုအခါ အောက်ပါအတိုင်း မြင်ရမည်။
ဤပုံများတွင် ဥပမာကို ဖော်ပြထားသည်။ Host အင်တာဖေ့စ်များမှာ ကွဲပြားနိုင်သည်။

![FAQ မေးခွန်းထည့်ရန်နေရာ၊ တင်နေကြောင်းပြသချက်နှင့် Get FAQ Response ခလုတ်](../../../../translated_images/my/faq.f78abe6b2cc68c83.webp)

ဤနေရာတွင် “warranty” ကဲ့သို့ ထည့်သွင်းချက်ဖြင့် စမ်းသပ်ထားသည်။

![တစ်နှစ်အာမခံ တုံ့ပြန်ချက်နှင့် ဆာဗာအချိန်ကို ပြသထားသော Warranty မေးခွန်း](../../../../translated_images/my/faq-input.3e276f1c3d7e061e.webp)

ဤကုဒ်ကို လုပ်ဆောင်ရန် [ကုဒ်အပိုင်း](./code/README.md)

## Visual Studio Code တွင် စမ်းသပ်ခြင်း

နမူနာဆာဗာ အလုပ်လုပ်နေစဉ် **Copilot** ကို VS Code session
target အဖြစ် ရွေးပါ။ **MCP: Add Server**, ကို လုပ်ဆောင်ပြီး **HTTP**, ကို ရွေးကာ
`http://127.0.0.1:3001/mcp`ကို ထည့်ပါ။ ဆာဗာကို အမည်ပေးပြီးနောက် **Global** >
**ကို ရွေးပါ။**. ယုံကြည်မှုဆိုင်ရာ သတိပေးချက်များကို လက်ခံမီ စစ်ဆေးပါ။ အခြား configuration တည်နေရာများအတွက်
[configuration ရည်ညွှန်းချက်](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ကို ကြည့်ပါ။

အသုံးပြုရန် host ကို `get-faq` တောင်းဆိုပြီး tool ခေါ်ယူမှုအသေးစိတ်ကို စစ်ဆေးပါ။ Model ၏
ရွေးချယ်မှုနှင့် host အင်တာဖေ့စ်သည် ကွဲပြားနိုင်သည်။

![Search FAQ tool ကို လုပ်ဆောင်ရန် VS Code က ခွင့်ပြုချက်တောင်းနေသည်။](../../../../translated_images/my/vscode-run.16cbab9436499f32.webp)

ဥပမာအားဖြင့် host သည် FAQ အင်တာဖေ့စ်ကို ပြသနိုင်သည်။

![Warranty အဖြေကို ပြသနေသော VS Code ရှိ FAQ အင်တာဖေ့စ်။](../../../../translated_images/my/vscode-ui.f2771dcfce25ca0f.webp)

## တာဝန်ပေးချက်

ကျောက်၊ စက္ကူ၊ ကတ်ကြေး ဂိမ်းတစ်ခု ဖန်တီးပါ။ ၎င်းတွင် အောက်ပါတို့ ပါဝင်သင့်သည်။

UI:

- ရွေးချယ်စရာများပါသည့် drop-down စာရင်း
- ရွေးချယ်မှုကို တင်သွင်းရန် ခလုတ်တစ်ခု
- ဘယ်သူက ဘာကိုရွေးခဲ့ပြီး ဘယ်သူအနိုင်ရသည်ကို ပြသသည့် label တစ်ခု

ဆာဗာ:

- “choice” ကို ထည့်သွင်းချက်အဖြစ် လက်ခံသည့် rock paper scissor tool တစ်ခု ရှိရမည်။ ကွန်ပျူတာ၏ ရွေးချယ်မှုကိုလည်း ဖော်ပြပြီး အနိုင်ရသူကို သတ်မှတ်ရမည်။

## အဖြေ

[အဖြေ](./assignment/README.md)

## အနှစ်ချုပ်

MCP Apps သည် ဆာဗာတစ်ခုက ဒေတာနှင့်အတူ အင်တာဖေ့စ်တစ်ခုကို ပံ့ပိုးနိုင်စေသည်။ Host တစ်ခုက
အင်တာဖေ့စ်ကို iframe ထဲတွင် ပြသပြီး ၎င်း၏ မက်ဆေ့ချ်များကို ဆာဗာထံ လွှဲပို့နိုင်သည်။
JavaScript နှင့် React အတွက် library များက ထိုဆက်သွယ်မှုကို စီမံရာတွင် အထောက်အကူပြုသည်။

## အဓိက မှတ်သားစရာများ

သင်ယူခဲ့ရသည်များမှာ

- ဒေတာနှင့် UI အင်္ဂါရပ်များကို တစ်ပါတည်း ပေးပို့လိုသည့်အခါ အသုံးဝင်နိုင်သော စံနှုန်းအသစ်တစ်ခုမှာ MCP Apps ဖြစ်သည်။
- Host များသည် app အင်တာဖေ့စ်များကို iframe ထဲတွင် သီးခြားခွဲထားနိုင်သည်။ သီးခြားခွဲထားခြင်းတစ်ခုတည်းဖြင့်
  app၊ ၎င်း၏ ခွင့်ပြုချက်များနှင့် host ၏ လုံခြုံရေးထိန်းချုပ်မှုများကို ပြန်လည်သုံးသပ်ရန် မလိုတော့ဟု မဆိုလိုပါ။

## နားလည်မှုကို စစ်ဆေးပါ

App တစ်ခုကို iframe ထဲတွင် ထည့်ထားရုံဖြင့် ယုံကြည်စိတ်ချရသလား။ မဟုတ်ပါ။
app၊ ခွင့်ပြုချက်များ၊ မက်ဆေ့ချ်ကိုင်တွယ်ပုံနှင့် host ၏ လုံခြုံရေးထိန်းချုပ်မှုများကိုလည်း ပြန်လည်သုံးသပ်ပါ။

## နောက်တစ်ဆင့်

ပြန်သွားရန် [သင်ယူမှုလမ်းကြောင်း](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->