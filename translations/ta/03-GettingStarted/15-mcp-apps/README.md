# MCP Apps

இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** மேம்பட்டது; விருப்பத்தேர்வு. **திட்டமிடப்பட்ட நேரம்:** 60–120 நிமிடங்கள்;
அமைப்பதற்கான நேரம் இதில் சேராது. **முன்தேவை:** இதில் ஒரு சேவையகத்தை உருவாக்கி சோதிக்கவும்:
[முக்கியக் கற்றல் பாதை](../README.md#your-learning-path).

**விருப்பப் பாதை:** ஆராயவும்
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) அல்லது
திரும்பிச் செல்லவும் [கற்றல் பாதைக்கு](../README.md#your-learning-path).

MCP Apps மூலம், ஒரு கருவியின்
முடிவுடன் சேர்த்து, சேவையகம் ஓர் ஊடாடும் இடைமுகத்தை வழங்கலாம். அதைப்
பொருந்தக்கூடிய ஹோஸ்ட் காட்டக்கூடும்; இதனால், கற்றவர் தனியான frontend ஒன்றை உருவாக்காமல் முடிவுடன் செயல்படலாம்.

## மேலோட்டம்

இந்தப் பாடம் MCP Apps நீட்டிப்பை அறிமுகப்படுத்தி, அதற்குப் பொருந்தக்கூடிய ஹோஸ்டில்
எளிய பயன்பாட்டை உருவாக்கி முயற்சிப்பது எப்படி என்பதைக் காட்டுகிறது.

## கற்றல் நோக்கங்கள்

முழுமையான TypeScript எடுத்துக்காட்டிற்கு, `code/typescript/my-app`இயக்கவும்
`npm ci` தொடர்ந்து `npm test` அந்தக் கோப்பகத்திலிருந்து. சோதனை UI-ஐ உருவாக்கி,
stdio வழியாக அதிகாரப்பூர்வ SDK கிளையண்டைப் பயன்படுத்தி ஒவ்வொரு கருவியையும் அழைத்து ஒவ்வொரு வளத்தையும் படிக்கிறது.
எடுத்துக்காட்டுகள் modular SDK 2.4.0, MCP Apps extension 2.0.4,
மற்றும் protocol-ஐப் பயன்படுத்துகின்றன `2026-07-28`.

இந்தப் பாடத்தின் முடிவில், உங்களால் பின்வருவனவற்றைச் செய்ய முடியும்:

- MCP Apps என்றால் என்ன என்பதை விளக்குதல்.
- MCP Apps-ஐ எப்போது பயன்படுத்துவது என்பதை அறிதல்.
- உங்கள் சொந்த MCP Apps-ஐ உருவாக்கி ஒருங்கிணைத்தல்.

## MCP Apps - இது எவ்வாறு செயல்படுகிறது

MCP Apps-இன் நோக்கம், அடிப்படையில் காட்சிப்படுத்த வேண்டிய ஒரு கூறாக இருக்கும் பதிலை வழங்குவதாகும். அத்தகைய கூறில் காட்சிகளும் ஊடாடும் செயல்பாடுகளும் இருக்கலாம்; உதாரணமாக, பொத்தானைக் கிளிக் செய்தல், பயனர் உள்ளீடு உள்ளிட்டவை. சேவையகப் பக்கத்தையும் நமது MCP Server-ஐயும் முதலில் பார்ப்போம். MCP App கூறை உருவாக்க, ஒரு கருவியையும் பயன்பாட்டு வளத்தையும் உருவாக்க வேண்டும். resourceUri மூலம் இந்த இரண்டு பகுதிகளும் ஒன்றோடொன்று இணைக்கப்படுகின்றன. 
கீழுள்ள துண்டுகள் இந்தப் பகுதிகளை விளக்குகின்றன;
[முழுமையான எடுத்துக்காட்டைப்](./code/typescript/README.md) பயன்படுத்தி அனைத்து இறக்குமதிகள், வள
பதிவுகள் மற்றும் தொடக்க வழிமுறைகளையும் காண்க.

இதோ ஒரு எடுத்துக்காட்டு. இதில் என்னென்ன ஈடுபட்டுள்ளன, ஒவ்வொரு பகுதியும் என்ன செய்கிறது என்பதைப் பார்ப்போம்:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ஒரு கூறையும் அதன் தர்க்கத்தையும் உருவாக்குவதற்கான கட்டமைப்பை இந்த வரைபடம் விளக்குகிறது.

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

அடுத்து, backend மற்றும் frontend ஆகியவற்றின் பொறுப்புகளை விவரிப்போம்.

### Backend

இங்கே நாம் செய்ய வேண்டியவை இரண்டு:

- நாம் தொடர்புகொள்ள விரும்பும் கருவிகளைப் பதிவு செய்தல்.
- கூறை வரையறுத்தல். 

**கருவியைப் பதிவு செய்தல்**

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

முந்தைய குறியீடு அதன் நடத்தையை விவரிக்கிறது; அதில் `get-time`எனும் கருவி வெளிப்படுத்தப்படுகிறது. இதற்கு உள்ளீடுகள் எதுவும் தேவையில்லை; ஆனால் தற்போதைய நேரத்தை உருவாக்குகிறது. பயனர் உள்ளீட்டை ஏற்க வேண்டிய கருவிகளுக்கு `inputSchema` ஒன்றை வரையறுக்கும் வசதியும் உள்ளது. 

**கூறைப் பதிவு செய்தல்**

அதே கோப்பில், கூறையும் பதிவு செய்ய வேண்டும்:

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

இங்கே `resourceUri` எனக் குறிப்பிடுவதன் மூலம் கூறை அதன் கருவிகளுடன் இணைக்கிறோம். UI கோப்பை ஏற்றி கூறைத் திருப்பியளிக்கும் callback-உம் கவனிக்கத்தக்கது.

### கூறின் frontend

Backend-ஐப் போலவே, இங்கும் இரண்டு பகுதிகள் உள்ளன:

- தூய HTML-இல் எழுதப்பட்ட frontend.
- நிகழ்வுகளையும் செய்ய வேண்டிய செயல்களையும் கையாளும் குறியீடு; உதாரணமாக, கருவிகளை அழைத்தல் அல்லது பெற்றோர் சாளரத்துடன் செய்திகளைப் பரிமாறுதல்.

**பயனர் இடைமுகம்**

பயனர் இடைமுகத்தைப் பார்ப்போம்.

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

**நிகழ்வு இணைப்பு**

கடைசிப் பகுதி நிகழ்வு இணைப்பாகும். அதாவது, நமது UI-யில் எந்தப் பகுதிக்கு நிகழ்வு கையாளிகள் தேவை, நிகழ்வுகள் எழுப்பப்பட்டால் என்ன செய்ய வேண்டும் என்பவற்றை அடையாளம் காண்கிறோம்:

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

மேலே காண்பதுபோல், DOM கூறுகளை நிகழ்வுகளுடன் இணைப்பதற்கான வழக்கமான குறியீடுதான் இது. இதில் கவனிக்க வேண்டியது `callServerTool` என்ற அழைப்பாகும்; இது இறுதியில் backend-இல் ஒரு கருவியை அழைக்கிறது.

## MCP Apps ஆதரவு உள்ள மற்றும் இல்லாத ஹோஸ்ட்கள்

MCP Apps என்பது நிலையான, விருப்பத்தேர்வான நீட்டிப்பு; அதன் பெயர் `io.modelcontextprotocol/ui`.
அதை ஆதரிக்கும் ஹோஸ்ட், ஒவ்வொரு கோரிக்கையிலும்
`io.modelcontextprotocol/clientCapabilities` இல் இந்த நீட்டிப்பு இருப்பதாக அறிவிக்கும். இதற்கான
[நீட்டிப்புகள் பற்றிய மேலோட்டம்](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
நீட்டிப்பு குறிப்பிடப்படாமல் விடப்பட்டால் அதை ஆதரிக்கப்படாததாகக் கருத வேண்டும் என்றும், UI மேம்படுத்தப்பட்ட கருவிகளை வழங்கும் சேவையகம்
UI-ஐ ஆதரிக்காத கிளையண்டுகளுக்கும் அர்த்தமுள்ள உரை உள்ளடக்கத்தைத் தொடர்ந்து திருப்பியளிக்க வேண்டும் என்றும் கூறுகிறது.
UI நீட்டிப்பை ஆதரிக்காத கிளையண்டுகளுக்கும் அர்த்தமுள்ள உரை உள்ளடக்கத்தைத் திருப்பியளிக்க வேண்டும்.

| படி | நீட்டிப்பை அறிவிக்கும் ஹோஸ்ட் `io.modelcontextprotocol/ui` | நீட்டிப்பு இல்லாத ஹோஸ்ட் |
| --- | --- | --- |
| கருவிகளைப் பட்டியலிடுதல் | இதைப் படித்து, `_meta.ui.resourceUri` ஐ முன்கூட்டியே ஏற்றக்கூடும் `ui://` வளத்தை. | சாதாரணக் கருவியைக் காணும்; UI மெட்டாதரவைப் பயன்படுத்தாது. |
| கருவியை அழைத்தல் | UI வளத்தை, பொதுவாக `_meta.ui.csp`ஐப் பயன்படுத்தும் sandbox செய்யப்பட்ட iframe-இல் காட்சிப்படுத்தி, முடிவை அதற்கு வழங்கும். | கருவியின் `content`ஐ மட்டுமே காட்டும்; உதாரணமாக, இதிலிருந்து வரும் நேரச் சரம்: `get-time`. |
| தொடர்ச் செயல்கள் | பயன்பாடு இதன் வழியாக `callServerTool()` அழைக்கிறது. | மாதிரி அல்லது பயனர் நேரடியாகக் கருவிகளை அழைக்கின்றனர். |
| சேவையகம் எதை ஊகிக்கலாம் | நீட்டிப்பு அறிவிக்கப்பட்டது என்பதை மட்டுமே. ஹோஸ்ட் அதை காட்சிப்படுத்தாமல் இருக்கவும் முடிவு செய்யலாம். | காட்சிப்படுத்தல் குறித்து எதையும் ஊகிக்க முடியாது. உரை முடிவு தனித்தே முழுமையாகப் புரிய வேண்டும். |

இந்தப் பாடத்தின் எடுத்துக்காட்டிலுள்ள ஒவ்வொரு கருவியும் உரை முடிவைத் திருப்பியளிக்கிறது; எனவே இடைமுகத்தைக் காட்சிப்படுத்த முடியாத
ஹோஸ்டிலும் இது தொடர்ந்து செயல்படும். எடுத்துக்காட்டின்
[சேவையகச் சோதனை](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) சாதாரண SDK கிளையண்டைப்
பயன்படுத்துகிறது; அது UI நீட்டிப்பை அறிவிக்காது, ஒவ்வொரு கருவியையும் அழைத்து, ஒவ்வொரு முடிவிலும் உள்ள உரையைச் சரிபார்க்கிறது. நடைமுறையில், இடைமுகத்தில் மட்டுமே தகவலை வைக்காதீர்கள்; மேலும், protocol
க்கான ஆதரவை MCP Apps-க்கான ஆதரவாகக் கருதாதீர்கள்; அதற்குப் பதிலாக
ஆதரவை `2026-07-28` அறிவிக்கப்பட்ட நீட்டிப்பில் சரிபார்க்கவும்.
அறிவிக்கப்பட்ட நீட்டிப்பைச் சரிபார்க்கவும்.

## பயனர் உள்ளீட்டைக் கையாளுதல்

இதுவரை, கிளிக் செய்தால் ஒரு கருவியை அழைக்கும் பொத்தானைக் கொண்ட கூறைப் பார்த்தோம். உள்ளீட்டுப் புலம் போன்ற மேலும் சில UI கூறுகளைச் சேர்த்து, கருவிக்கு வாதங்களை அனுப்ப முடியுமா என்று பார்ப்போம். FAQ செயல்பாட்டை உருவாக்குவோம். அது இவ்வாறு செயல்பட வேண்டும்:

- பயனர், எடுத்துக்காட்டாக "Shipping" போன்ற தேடல் சொல்லை உள்ளிடுவதற்குப் பொத்தானும் உள்ளீட்டுக் கூறும் இருக்க வேண்டும். இது FAQ தரவில் தேடும் backend கருவியை அழைக்க வேண்டும்.
- குறிப்பிட்ட FAQ தேடலை ஆதரிக்கும் கருவி.

முதலில் backend-இல் தேவையான ஆதரவைச் சேர்ப்போம்:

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

இங்கே நாம் காண்பது, எவ்வாறு `inputSchema` ஐ நிரப்பி அதற்கு `zod` திட்டவடிவத்தை வழங்குகிறோம் என்பதாகும்:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

மேலுள்ள திட்டவடிவத்தில், `query` என்ற உள்ளீட்டு அளவுரு இருப்பதாகவும், அது விருப்பத்தேர்வானது என்றும், அதன் இயல்புநிலை மதிப்பு "shipping" என்றும் குறிப்பிடுகிறோம். 

சரி, இப்போது *mcp-app.html* இல் நாம் உருவாக்க வேண்டிய UI-ஐப் பார்ப்போம்:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

காணக்கூடிய லேபிள் உள்ளீட்டைக் குறிக்கிறது. அடுத்து, நிகழ்வுகளை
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

இல் இணைக்கவும். மேலுள்ள குறியீட்டில் நாம்:

- ஊடாடும் UI கூறுகளுக்கான குறிப்புகளை உருவாக்குகிறோம்.
- உள்ளீட்டுக் கூறின் மதிப்பைப் பிரித்தெடுக்க பொத்தான் கிளிக்கைக் கையாளுகிறோம்; மேலும் `app.callServerTool()` ஐ `name` மற்றும் `arguments` உடன் அழைக்கிறோம்; இதில் பிந்தையது `query` ஐ மதிப்பாக அனுப்புகிறது. 

நீங்கள் `callServerTool` ஐ அழைக்கும்போது, அது உண்மையில் பெற்றோர் சாளரத்திற்குச் செய்தி அனுப்புகிறது; அந்தச் சாளரம் MCP Server-ஐ அழைக்கிறது.

### முயற்சித்துப் பார்க்கவும்

இதை முயற்சித்துப் பார்த்தால், இப்போது பின்வருவனவற்றைக் காண வேண்டும்:
இந்தப் படங்கள் எடுத்துக்காட்டை விளக்குகின்றன; ஹோஸ்டின் இடைமுகங்கள் மாறுபடலாம்.

![ஏற்றப்படுகிறது என்ற பதிலும் Get FAQ Response பொத்தானும் உள்ள FAQ வினவல் புலம்](../../../../translated_images/ta/faq.f78abe6b2cc68c83.webp)

மேலும், "warranty" போன்ற உள்ளீட்டுடன் இதை முயற்சித்துப் பார்க்கும் காட்சி இதோ

![ஒரு வருட உத்தரவாதப் பதிலும் சேவையக நேரமும் காட்டப்படும் Warranty வினவல்](../../../../translated_images/ta/faq-input.3e276f1c3d7e061e.webp)

இந்தக் குறியீட்டை இயக்க, [குறியீட்டுப் பகுதிக்குச் செல்லவும்](./code/README.md)

## Visual Studio Code-இல் சோதித்தல்

எடுத்துக்காட்டு சேவையகம் இயங்கும்போது, **Copilot** ஐ VS Code அமர்வு
இலக்காகத் தேர்ந்தெடுக்கவும். பின்னர் **MCP: Add Server**, ஐ இயக்கி, **HTTP**, ஐத் தேர்ந்தெடுத்து இதை உள்ளிடவும்:
`http://127.0.0.1:3001/mcp`. சேவையகத்திற்குப் பெயரிட்டு, பின்னர் **Global** >
**ஐத் தேர்ந்தெடுக்கவும்.**. ஏற்கும் முன் நம்பிக்கை தொடர்பான அறிவுறுத்தல்களைப் பரிசீலிக்கவும். பிற உள்ளமைவு இலக்குகளுக்கு
[உள்ளமைவு குறிப்பைப்](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
பார்க்கவும்.

ஹோஸ்டிடம் `get-faq` ஐப் பயன்படுத்துமாறு கேட்டு, கருவி அழைப்பு விவரங்களைப் பாருங்கள். மாதிரியின்
தேர்வும் ஹோஸ்ட் இடைமுகமும் மாறுபடலாம்:

![Search FAQ கருவியை இயக்க VS Code அனுமதி கேட்கிறது.](../../../../translated_images/ta/vscode-run.16cbab9436499f32.webp)

உதாரணமாக, ஹோஸ்ட் FAQ இடைமுகத்தைக் காட்சிப்படுத்தலாம்:

![உத்தரவாதப் பதிலைக் காட்டும் VS Code-இல் உள்ள FAQ இடைமுகம்.](../../../../translated_images/ta/vscode-ui.f2771dcfce25ca0f.webp)

## பணி

கல், காகிதம், கத்தரிக்கோல் விளையாட்டை உருவாக்கவும். அதில் பின்வருவன இருக்க வேண்டும்:

UI:

- விருப்பங்களைக் கொண்ட கீழிறங்கு பட்டியல்
- தேர்வைச் சமர்ப்பிக்கும் பொத்தான்
- யார் எதைத் தேர்ந்தெடுத்தார்கள், யார் வென்றார்கள் என்பதைக் காட்டும் லேபிள்

சேவையகம்:

- உள்ளீடாக "choice"-ஐ ஏற்கும் கல், காகிதம், கத்தரிக்கோல் கருவி இருக்க வேண்டும். அது கணினியின் தேர்வையும் காட்டி வெற்றியாளரைத் தீர்மானிக்க வேண்டும்

## தீர்வு

[தீர்வு](./assignment/README.md)

## சுருக்கம்

MCP Apps மூலம், சேவையகம் தனது தரவுடன் ஓர் இடைமுகத்தையும் வழங்கலாம். ஹோஸ்ட்
அந்த இடைமுகத்தை iframe-இல் காட்டி, அதன் செய்திகளைச் சேவையகத்துக்கு அனுப்பலாம்.
JavaScript மற்றும் React நூலகங்கள் இந்தத் தகவல் பரிமாற்றத்தை நிர்வகிக்க உதவுகின்றன.

## முக்கியக் கருத்துகள்

நீங்கள் கற்றவை:

- தரவு மற்றும் UI அம்சங்கள் இரண்டையும் வழங்க விரும்பும்போது பயனுள்ளதாக இருக்கும் புதிய தரநிலை MCP Apps.
- ஹோஸ்ட்கள் பயன்பாட்டு இடைமுகங்களை iframe-இல் தனிமைப்படுத்தலாம். தனிமைப்படுத்துவது மட்டும்
  பயன்பாடு, அதன் அனுமதிகள், ஹோஸ்டின் பாதுகாப்புக் கட்டுப்பாடுகள் ஆகியவற்றை மதிப்பாய்வு செய்வதற்குப் பதிலாகாது.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

பயன்பாட்டை iframe-இல் வைப்பது மட்டுமே அதை நம்புவதற்குப் பாதுகாப்பானதாக்குமா? இல்லை. அதோடு
பயன்பாடு, அனுமதிகள், செய்தி கையாளுதல் மற்றும் ஹோஸ்டின் பாதுகாப்புக் கட்டுப்பாடுகளையும் மதிப்பாய்வு செய்யவும்.

## அடுத்து என்ன

திரும்பிச் செல்லவும் [கற்றல் பாதைக்கு](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->