# MCP Apps

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** اعلیٰ؛ اختیاری۔ **منصوبہ بندی کا تخمینہ:** 60–120 منٹ، اس کے علاوہ
سیٹ اپ۔ **ضروری پیشگی علم:** میں سرور بنائیں اور اس کی جانچ کریں
[بنیادی تعلیمی راستہ](../README.md#your-learning-path).

**اختیاری راستہ:** دریافت کریں
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) یا
واپس جائیں [تعلیمی راستے پر](../README.md#your-learning-path).

MCP Apps سرور کو ایک انٹرایکٹو انٹرفیس فراہم کرنے دیتا ہے جو ٹول کے
نتیجے کے ساتھ دکھایا جا سکتا ہے۔ مطابقت رکھنے والا ہوسٹ یہ انٹرفیس دکھا سکتا ہے، تاکہ سیکھنے والا ایک الگ فرنٹ اینڈ بنائے بغیر
نتیجے کے ساتھ کام کر سکے۔

## جائزہ

اس سبق میں MCP Apps ایکسٹینشن متعارف کرائی گئی ہے اور دکھایا گیا ہے کہ مطابقت رکھنے والے ہوسٹ میں ایک سادہ ایپ کیسے بنائی اور
آزمائی جا سکتی ہے۔

## سیکھنے کے مقاصد

مکمل TypeScript نمونے کے لیے `code/typescript/my-app`، چلائیں
`npm ci` اور پھر `npm test` اس ڈائریکٹری سے۔ ٹیسٹ UI بناتا ہے
اور ہر ٹول کو کال کرنے اور ہر ریسورس کو پڑھنے کے لیے stdio پر سرکاری SDK کلائنٹ استعمال کرتا ہے۔ نمونوں میں ماڈیولر SDK 2.4.0، MCP Apps extension 2.0.4،
اور پروٹوکول
استعمال ہوتے ہیں `2026-07-28`.

اس سبق کے اختتام تک آپ یہ کر سکیں گے:

- وضاحت کریں کہ MCP Apps کیا ہیں۔
- بتائیں کہ MCP Apps کب استعمال کرنی چاہییں۔
- اپنی MCP Apps بنائیں اور انضمام کریں۔

## MCP Apps — یہ کیسے کام کرتا ہے

MCP Apps کا خیال ایسا جواب فراہم کرنا ہے جو بنیادی طور پر دکھائے جانے والے ایک جزو کی صورت میں ہو۔ ایسے جزو میں بصری عناصر اور انٹرایکٹیویٹی دونوں شامل ہو سکتے ہیں، مثلاً بٹن پر کلک کرنا، صارف کا اِن پٹ اور بہت کچھ۔ آئیے سرور کی جانب اور اپنے MCP سرور سے آغاز کرتے ہیں۔ MCP App جزو بنانے کے لیے آپ کو ایک ٹول اور ایپلیکیشن ریسورس، دونوں بنانے ہوں گے۔ یہ دونوں حصے resourceUri کے ذریعے منسلک ہوتے ہیں۔ 
ذیل کے ٹکڑے ان اجزا کی وضاحت کرتے ہیں؛ تمام امپورٹس، ریسورس
[مکمل نمونہ](./code/typescript/README.md) رجسٹریشنز اور آغاز کی ہدایات کے لیے استعمال کریں۔
۔

یہ ایک مثال ہے۔ آئیے دیکھتے ہیں کہ اس میں کیا کچھ شامل ہے اور ہر حصے کا کام کیا ہے:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

یہ خاکہ جزو اور اس کی منطق بنانے کے طرزِ تعمیر کی وضاحت کرتا ہے۔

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

اب بالترتیب بیک اینڈ اور فرنٹ اینڈ کی ذمہ داریوں کی وضاحت کرتے ہیں۔

### بیک اینڈ

ہمیں دو کام کرنے ہیں:

- ان ٹولز کو رجسٹر کرنا جن کے ساتھ ہم تعامل کرنا چاہتے ہیں۔
- جزو کی تعریف کرنا۔ 

**ٹول رجسٹر کرنا**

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

پچھلا کوڈ اس رویے کی وضاحت کرتا ہے، جس میں یہ نام کا ایک ٹول فراہم کرتا ہے `get-time`۔ یہ کوئی اِن پٹ نہیں لیتا، لیکن موجودہ وقت فراہم کرتا ہے۔ ہم ٹولز کے لیے ایک `inputSchema` کی وضاحت بھی کر سکتے ہیں، جہاں صارف سے اِن پٹ لینا ضروری ہو۔ 

**جزو رجسٹر کرنا**

اسی فائل میں ہمیں جزو بھی رجسٹر کرنا ہوگا:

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

غور کریں کہ ہم `resourceUri` کا ذکر کرتے ہیں تاکہ جزو کو اس کے ٹولز سے منسلک کیا جا سکے۔ کال بیک بھی قابلِ توجہ ہے، جہاں ہم UI فائل لوڈ کرکے جزو واپس کرتے ہیں۔

### جزو کا فرنٹ اینڈ

بیک اینڈ کی طرح یہاں بھی دو حصے ہیں:

- خالص HTML میں لکھا ہوا فرنٹ اینڈ۔
- ایونٹس سنبھالنے اور ان پر عمل طے کرنے والا کوڈ، مثلاً ٹولز کو کال کرنا یا پیرنٹ ونڈو کو پیغام بھیجنا۔

**صارف کا انٹرفیس**

آئیے صارف کا انٹرفیس دیکھتے ہیں۔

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

**ایونٹس کی وائرنگ**

آخری حصہ ایونٹس کی وائرنگ ہے۔ یعنی ہم شناخت کرتے ہیں کہ ہمارے UI کے کن حصوں کو ایونٹ ہینڈلرز درکار ہیں اور ایونٹس جاری ہونے پر کیا کرنا ہے:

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

جیسا کہ آپ اوپر دیکھ سکتے ہیں، یہ DOM عناصر کو ایونٹس سے منسلک کرنے کا معمول کا کوڈ ہے۔ خاص طور پر یہ کال قابلِ ذکر ہے `callServerTool` جو آخرکار بیک اینڈ پر ایک ٹول کو کال کرتی ہے۔

## MCP Apps کی معاونت رکھنے والے اور نہ رکھنے والے ہوسٹس

MCP Apps ایک اختیاری، مستحکم ایکسٹینشن ہے جس کا نام ہے `io.modelcontextprotocol/ui`.
اس کی معاونت کرنے والا ہوسٹ اس ایکسٹینشن کا اعلان
`io.modelcontextprotocol/clientCapabilities` ہر درخواست پر کرتا ہے۔
[ایکسٹینشنز کا جائزہ](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
کہتا ہے کہ اگر ایکسٹینشن موجود نہ ہو تو اسے غیر معاون سمجھا جائے، اور UI سے بہتر بنائے گئے ٹولز فراہم کرنے والے سرور کو اب بھی
ان کلائنٹس کے لیے بامعنی متنی مواد واپس کرنا چاہیے جو UI ایکسٹینشن کی
معاونت نہیں کرتے۔

| مرحلہ | ایکسٹینشن کا اعلان کرنے والا ہوسٹ `io.modelcontextprotocol/ui` | ایکسٹینشن کے بغیر ہوسٹ |
| --- | --- | --- |
| ٹولز کی فہرست دیکھنا | پڑھتا ہے `_meta.ui.resourceUri` اور ممکن ہے کہ `ui://` ریسورس کو پہلے سے لوڈ کرے۔ | عام ٹول دیکھتا ہے اور UI میٹا ڈیٹا اس کے کام نہیں آتا۔ |
| ٹول کو کال کرنا | UI ریسورس دکھاتا ہے، عموماً ایک سینڈ باکس کردہ iframe میں جو `_meta.ui.csp`لاگو کرتا ہے، اور نتیجہ اسے فراہم کرتا ہے۔ | صرف ٹول کا `content`دکھاتا ہے، مثلاً `get-time`. |
| کی جانب سے وقت کی سٹرنگ | بعد کے اقدامات `callServerTool()` ایپ کے ذریعے کال کرتا ہے | ماڈل یا صارف براہِ راست ٹولز کو کال کرتا ہے۔ |
| سرور کیا فرض کر سکتا ہے | صرف یہ کہ ایکسٹینشن کا اعلان کیا گیا تھا۔ ہوسٹ پھر بھی اسے نہ دکھانے کا فیصلہ کر سکتا ہے۔ | دکھائے جانے کے بارے میں کچھ نہیں۔ متنی نتیجہ خود کفیل ہونا چاہیے۔ |

اس سبق کے نمونے میں ہر ٹول متنی نتیجہ واپس کرتا ہے، اس لیے یہ ایسے ہوسٹ میں بھی کام کرتا ہے
جو انٹرفیس نہیں دکھا سکتا۔ نمونے کا
[سرور ٹیسٹ](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ایک سادہ SDK کلائنٹ استعمال کرتا ہے
جو UI ایکسٹینشن کا اعلان نہیں کرتا، ہر ٹول کو کال کرتا ہے، اور ہر نتیجے میں موجود متن کو جانچتا ہے۔ اصول کے طور پر، معلومات صرف انٹرفیس میں نہ رکھیں، اور
پروٹوکول کی معاونت کو
MCP Apps کی معاونت نہ سمجھیں؛ اس کے بجائے `2026-07-28` اعلان کردہ ایکسٹینشن
کو دیکھیں۔

## صارف کا اِن پٹ سنبھالنا

اب تک ہم نے ایک ایسا جزو دیکھا ہے جس میں ایک بٹن ہے، جس پر کلک کرنے سے ایک ٹول کال ہوتا ہے۔ آئیے مزید UI عناصر، مثلاً اِن پٹ فیلڈ، شامل کرکے دیکھتے ہیں اور ٹول کو آرگیومنٹس بھیجتے ہیں۔ آئیے FAQ کی فعالیت بناتے ہیں۔ اسے اس طرح کام کرنا چاہیے:

- ایک بٹن اور اِن پٹ عنصر ہونا چاہیے جہاں صارف تلاش کے لیے کوئی کلیدی لفظ لکھے، مثلاً "Shipping"۔ اس سے بیک اینڈ پر ایک ٹول کال ہونا چاہیے جو FAQ ڈیٹا میں تلاش کرے۔
- ایک ایسا ٹول جو مذکورہ FAQ تلاش کی معاونت کرتا ہو۔

پہلے بیک اینڈ میں مطلوبہ معاونت شامل کرتے ہیں:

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

یہاں ہم دیکھتے ہیں کہ کس طرح ہم `inputSchema` کو بھرتے ہیں اور اسے ایک `zod` اسکیما دیتے ہیں:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

اوپر کے اسکیما میں ہم اعلان کرتے ہیں کہ ہمارے پاس ایک اِن پٹ پیرامیٹر ہے جس کا نام `query` ہے، اور یہ اختیاری ہے جس کی طے شدہ قدر "shipping" ہے۔ 

ٹھیک ہے، اب آگے بڑھتے ہیں *mcp-app.html* یہ دیکھنے کے لیے کہ ہمیں کون سا UI بنانا ہے:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

نظر آنے والا لیبل اِن پٹ کی شناخت کرتا ہے۔ اب ایونٹس کو منسلک کریں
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

اوپر کے کوڈ میں ہم:

- انٹرایکٹو UI عناصر کے حوالے بناتے ہیں۔
- بٹن کے کلک کو سنبھال کر اِن پٹ عنصر کی قدر حاصل کرتے ہیں، اور یہ بھی کال کرتے ہیں `app.callServerTool()` کے ساتھ `name` اور `arguments` جہاں آخری قدر کو بطور `query` پاس کرتا ہے۔ 

جب آپ `callServerTool` کو کال کرتے ہیں تو دراصل یہ پیرنٹ ونڈو کو پیغام بھیجتا ہے، اور وہ ونڈو آخرکار MCP سرور کو کال کرتی ہے۔

### آزما کر دیکھیں

اسے آزمانے پر اب ہمیں یہ نظر آنا چاہیے:
یہ تصاویر مثال دکھاتی ہیں؛ ہوسٹ کے انٹرفیس مختلف ہو سکتے ہیں۔

![لوڈنگ کے جواب اور Get FAQ Response بٹن کے ساتھ FAQ استفسار کا فیلڈ](../../../../translated_images/ur/faq.f78abe6b2cc68c83.webp)

اور یہاں ہم اسے "warranty" جیسے اِن پٹ کے ساتھ آزماتے ہیں

![Warranty کا استفسار، جس میں ایک سال کی وارنٹی کا جواب اور سرور کا وقت دکھایا گیا ہے](../../../../translated_images/ur/faq-input.3e276f1c3d7e061e.webp)

یہ کوڈ چلانے کے لیے یہاں جائیں [کوڈ کا سیکشن](./code/README.md)

## Visual Studio Code میں جانچ

نمونہ سرور چلنے کے بعد، منتخب کریں **Copilot** کو VS Code سیشن کے
ہدف کے طور پر۔ چلائیں **MCP: Add Server**, منتخب کریں **HTTP**, اور درج کریں
`http://127.0.0.1:3001/mcp`۔ سرور کا نام رکھیں، پھر منتخب کریں **Global** >
**Copilot Global**. قبول کرنے سے پہلے اعتماد سے متعلق کسی بھی پیغام کا جائزہ لیں۔ مزید معلومات کے لیے دیکھیں
[کنفیگریشن کا حوالہ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
دوسری کنفیگریشن منزلوں کے لیے۔

ہوسٹ سے کہیں کہ وہ استعمال کرے `get-faq` اور ٹول کال کی تفصیلات دیکھیں۔ ماڈل کا
انتخاب اور ہوسٹ کا انٹرفیس مختلف ہو سکتے ہیں:

![VS Code، Search FAQ ٹول چلانے کی اجازت مانگتا ہے۔](../../../../translated_images/ur/vscode-run.16cbab9436499f32.webp)

مثال کے طور پر، ہوسٹ FAQ انٹرفیس دکھا سکتا ہے:

![VS Code میں FAQ انٹرفیس، جس میں وارنٹی کا جواب دکھایا گیا ہے۔](../../../../translated_images/ur/vscode-ui.f2771dcfce25ca0f.webp)

## اسائنمنٹ

راک پیپر سیزر گیم بنائیں۔ اس میں درج ذیل چیزیں ہونی چاہییں:

UI:

- انتخابی فہرست، جس میں یہ اختیارات ہوں
- انتخاب جمع کرانے کے لیے ایک بٹن
- ایک لیبل جو دکھائے کہ کس نے کیا چنا اور کون جیتا

سرور:

- اس میں rock paper scissor ٹول ہونا چاہیے جو "choice" کو اِن پٹ کے طور پر لیتا ہو۔ اسے کمپیوٹر کا انتخاب بھی دکھانا اور فاتح کا تعین بھی کرنا چاہیے

## حل

[حل](./assignment/README.md)

## خلاصہ

MCP Apps سرور کو اپنے ڈیٹا کے ساتھ ایک انٹرفیس پیش کرنے دیتی ہے۔ ہوسٹ
انٹرفیس کو iframe میں دکھا کر اس کے پیغامات سرور تک پہنچا سکتا ہے۔
JavaScript اور React کی لائبریریاں اس مواصلت کو سنبھالنے میں مدد دیتی ہیں۔

## اہم نکات

آپ نے یہ سیکھا:

- MCP Apps ایک نیا معیار ہے جو اس وقت کارآمد ہو سکتا ہے جب آپ ڈیٹا اور UI دونوں خصوصیات فراہم کرنا چاہیں۔
- ہوسٹس ایپ کے انٹرفیس کو iframe میں الگ تھلگ رکھ سکتے ہیں۔ صرف الگ تھلگ رکھنا
  ایپ، اس کی اجازتوں اور ہوسٹ کے سیکیورٹی کنٹرولز کا جائزہ لینے کا متبادل نہیں۔

## اپنی سمجھ جانچیں

کیا کسی ایپ کو صرف iframe میں رکھنے سے وہ قابلِ اعتماد ہو جاتی ہے؟ نہیں۔ جائزہ لیں
ایپ، اجازتوں، پیغام رسانی کے طریقے اور ہوسٹ کے سیکیورٹی کنٹرولز کا بھی۔

## آگے کیا ہے

واپس جائیں [تعلیمی راستے پر](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->