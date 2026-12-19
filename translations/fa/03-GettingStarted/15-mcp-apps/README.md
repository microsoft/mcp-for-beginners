# MCP Apps

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** پیشرفته؛ اختیاری. **برآورد زمان:** ۶۰ تا ۱۲۰ دقیقه، بدون احتساب
راه‌اندازی. **پیش‌نیاز:** ساخت و آزمایش یک سرور در
[مسیر یادگیری اصلی](../README.md#your-learning-path).

**مسیر اختیاری:** کاوش در
[برانگیزش MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) یا
بازگشت به [مسیر یادگیری](../README.md#your-learning-path).

MCP Apps به سرور امکان می‌دهد در کنار نتیجهٔ یک ابزار، رابطی تعاملی ارائه کند
را. میزبان سازگار می‌تواند آن رابط را نمایش دهد تا یادگیرنده بتواند
بدون ساخت یک فرانت‌اند جداگانه، با نتیجه کار کند.

## مرور کلی

این درس افزونهٔ MCP Apps را معرفی می‌کند و نشان می‌دهد چگونه می‌توان
در یک میزبان سازگار، برنامه‌ای ساده ساخت و آزمایش کرد.

## اهداف یادگیری

برای نمونهٔ کامل TypeScript در `code/typescript/my-app`، اجرا کنید
`npm ci` و سپس `npm test` را از آن پوشه اجرا کنید. این آزمون رابط کاربری را می‌سازد
و با استفاده از یک کلاینت رسمی SDK از طریق stdio، همهٔ ابزارها را فراخوانی می‌کند و همهٔ
منابع را می‌خواند. نمونه‌ها از SDK ماژولار نسخهٔ 2.4.0، افزونهٔ MCP Apps نسخهٔ 2.0.4،
و پروتکل `2026-07-28`.

در پایان این درس، می‌توانید:

- توضیح دهید MCP Apps چیست.
- بگویید چه زمانی از MCP Apps استفاده کنید.
- MCP Apps خود را بسازید و یکپارچه کنید.

## MCP Apps — چگونه کار می‌کند؟

ایدهٔ MCP Apps این است که پاسخی ارائه کند که در واقع مؤلفه‌ای برای نمایش باشد. چنین مؤلفه‌ای می‌تواند هم عناصر بصری و هم تعامل‌پذیری داشته باشد؛ برای مثال، کلیک روی دکمه‌ها، ورودی کاربر و موارد دیگر. بیایید از سمت سرور و MCP Server خودمان شروع کنیم. برای ایجاد یک مؤلفهٔ MCP App باید یک ابزار و همچنین منبع برنامه را ایجاد کنید. این دو بخش از طریق resourceUri به هم متصل می‌شوند. 
قطعه‌های زیر اجزا را نشان می‌دهند؛ برای مشاهدهٔ
[نمونهٔ کامل](./code/typescript/README.md) شامل همهٔ importها، ثبت منابع
و دستورالعمل‌های راه‌اندازی، از آن استفاده کنید.

این هم یک نمونه. بیایید اجزای دخیل و کار هر بخش را به‌صورت تصویری بررسی کنیم:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

این تصویر معماری ایجاد یک مؤلفه و منطق آن را نشان می‌دهد.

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

حالا مسئولیت‌های بخش‌های بک‌اند و فرانت‌اند را به‌ترتیب شرح می‌دهیم.

### بک‌اند

در اینجا باید دو کار انجام دهیم:

- ابزارهایی را که می‌خواهیم با آن‌ها تعامل داشته باشیم ثبت کنیم.
- مؤلفه را تعریف کنیم. 

**ثبت ابزار**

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

کد بالا رفتار را شرح می‌دهد و ابزاری با نام `get-time`را ارائه می‌کند. این ابزار ورودی نمی‌گیرد، اما در نهایت زمان فعلی را تولید می‌کند. همچنین می‌توانیم برای ابزارهایی که باید ورودی کاربر بگیرند، یک `inputSchema` تعریف کنیم. 

**ثبت مؤلفه**

در همان فایل باید مؤلفه را هم ثبت کنیم:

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

توجه کنید که چگونه به `resourceUri` اشاره می‌کنیم تا مؤلفه به ابزارهایش متصل شود. همچنین callbackای که فایل رابط کاربری را بارگیری و مؤلفه را برمی‌گرداند، قابل توجه است.

### فرانت‌اند مؤلفه

درست مانند بک‌اند، اینجا هم دو بخش داریم:

- یک فرانت‌اند که با HTML خالص نوشته شده است.
- کدی که رویدادها و کارهایی را که باید انجام شوند مدیریت می‌کند؛ مثلاً فراخوانی ابزارها یا ارسال پیام به پنجرهٔ والد.

**رابط کاربری**

بیایید نگاهی به رابط کاربری بیندازیم.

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

**اتصال رویدادها**

بخش آخر، اتصال رویدادهاست. یعنی مشخص می‌کنیم کدام بخش رابط کاربری‌مان به گرداننده‌های رویداد نیاز دارد و در صورت وقوع رویداد چه کاری انجام شود:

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

همان‌طور که در بالا می‌بینید، این کد معمولی برای متصل کردن عناصر DOM به رویدادهاست. شایان ذکر است فراخوانی `callServerTool` که در نهایت ابزاری را در بک‌اند فراخوانی می‌کند.

## میزبان‌های پشتیبان و غیرپشتیبان MCP Apps

MCP Apps افزونه‌ای پایدار و اختیاری است به نام `io.modelcontextprotocol/ui`.
میزبانی که از آن پشتیبانی کند، افزونه را در
`io.modelcontextprotocol/clientCapabilities` در هر درخواست اعلام می‌کند. مرور کلی
[افزونه‌ها](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
می‌گوید افزونه‌ای که اعلام نشده را باید پشتیبانی‌نشده در نظر گرفت و سروری که
ابزارهای دارای رابط کاربری پیشرفته ارائه می‌دهد، همچنان باید برای کلاینت‌هایی که
از افزونهٔ رابط کاربری پشتیبانی نمی‌کنند، محتوای متنی معناداری برگرداند.

| مرحله | میزبانی که افزونه را اعلام می‌کند `io.modelcontextprotocol/ui` | میزبان بدون افزونه |
| --- | --- | --- |
| فهرست کردن ابزارها | می‌خواند `_meta.ui.resourceUri` و ممکن است منبع `ui://` را پیش‌بارگذاری کند. | یک ابزار معمولی می‌بیند و فرادادهٔ رابط کاربری برایش کاربردی ندارد. |
| فراخوانی ابزار | منبع رابط کاربری را نمایش می‌دهد، معمولاً در یک iframe ایزوله که `_meta.ui.csp`را اعمال می‌کند و نتیجه را به آن می‌دهد. | فقط `content`ابزار را نشان می‌دهد؛ مثلاً رشتهٔ زمان برگشتی از `get-time`. |
| اقدام‌های بعدی | برنامه از طریق میزبان، `callServerTool()` را فراخوانی می‌کند. | مدل یا کاربر ابزارها را مستقیماً فراخوانی می‌کند. |
| فرضی که سرور می‌تواند داشته باشد | فقط این است که افزونه اعلام شده است. میزبان همچنان می‌تواند تصمیم بگیرد آن را نمایش ندهد. | هیچ فرضی دربارهٔ نمایش‌دادن نمی‌توان داشت. نتیجهٔ متنی باید به‌تنهایی کافی باشد. |

هر ابزاری در نمونهٔ این درس یک نتیجهٔ متنی برمی‌گرداند؛ بنابراین در
میزبانی که نمی‌تواند رابط را نمایش دهد نیز کار می‌کند. آزمون سرور
[نمونه](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) از یک کلاینت سادهٔ SDK استفاده می‌کند
که افزونهٔ رابط کاربری را اعلام نمی‌کند، همهٔ ابزارها را فراخوانی می‌کند و متن
هر نتیجه را بررسی می‌کند. به‌عنوان یک روش خوب، اطلاعات را فقط در رابط قرار ندهید و
پشتیبانی از پروتکل `2026-07-28` را معادل پشتیبانی از MCP Apps ندانید؛ افزونهٔ
اعلام‌شده را بررسی کنید.

## کار با ورودی کاربر

تا اینجا مؤلفه‌ای را دیدیم که دکمه‌ای دارد و با کلیک روی آن ابزاری فراخوانی می‌شود. بیایید ببینیم آیا می‌توانیم عناصر رابط کاربری بیشتری، مانند یک فیلد ورودی، اضافه کنیم و آرگومان‌هایی به ابزار بفرستیم. قابلیت پرسش‌های متداول را پیاده‌سازی می‌کنیم. روش کار به این صورت است:

- باید یک دکمه و یک عنصر ورودی وجود داشته باشد تا کاربر واژه‌ای کلیدی، مثلاً «ارسال»، را برای جست‌وجو وارد کند. این کار باید ابزاری را در بک‌اند فراخوانی کند که در داده‌های پرسش‌های متداول جست‌وجو انجام می‌دهد.
- ابزاری که از جست‌وجوی پرسش‌های متداول یادشده پشتیبانی کند.

ابتدا پشتیبانی لازم را به بک‌اند اضافه کنیم:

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

در اینجا می‌بینیم که چگونه `inputSchema` را مقداردهی می‌کنیم و به آن `zod` یک schema می‌دهیم:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

در schema بالا اعلام می‌کنیم که پارامتر ورودی‌ای به نام `query` داریم و این پارامتر اختیاری است و مقدار پیش‌فرض آن «shipping» است. 

خب، برویم سراغ *mcp-app.html* تا ببینیم برای این کار باید چه رابط کاربری‌ای بسازیم:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

برچسب قابل‌مشاهده، ورودی را مشخص می‌کند. سپس رویدادها را در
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

در کد بالا:

- به عناصر تعاملی رابط کاربری ارجاع می‌دهیم.
- کلیک دکمه را مدیریت می‌کنیم تا مقدار عنصر ورودی را استخراج کنیم، و همچنین `app.callServerTool()` را با `name` و `arguments` فراخوانی می‌کنیم که در آن مقدار دومی به‌عنوان `query` ارسال می‌شود. 

وقتی `callServerTool` را فراخوانی می‌کنید، در واقع پیامی به پنجرهٔ والد فرستاده می‌شود و آن پنجره در نهایت MCP Server را فراخوانی می‌کند.

### آن را امتحان کنید

پس از امتحان کردن، باید نتیجهٔ زیر را ببینیم:
این تصاویر نمونه را نشان می‌دهند؛ رابط‌های میزبان ممکن است متفاوت باشند.

![فیلد جست‌وجوی پرسش‌های متداول با پاسخ در حال بارگیری و دکمهٔ دریافت پاسخ پرسش‌های متداول](../../../../translated_images/fa/faq.f78abe6b2cc68c83.webp)

و اینجا آن را با ورودی‌ای مانند «warranty» امتحان می‌کنیم

![جست‌وجوی «warranty» که پاسخ ضمانت یک‌ساله و زمان سرور را نشان می‌دهد](../../../../translated_images/fa/faq-input.3e276f1c3d7e061e.webp)

برای اجرای این کد، به بخش [کد](./code/README.md)

## آزمایش در Visual Studio Code

وقتی سرور نمونه در حال اجراست، **Copilot** را به‌عنوان نشست VS Code
انتخاب کنید. دستور **MCP: Add Server**, را اجرا کنید، **HTTP**, را انتخاب کنید و
`http://127.0.0.1:3001/mcp`را وارد کنید. نامی برای سرور انتخاب کنید و سپس **Global** >
**Copilot Global**. را انتخاب کنید. پیش از پذیرفتن درخواست‌های اعتماد، آن‌ها را بررسی کنید. برای آشنایی با مقصدهای پیکربندی دیگر، به
[مرجع پیکربندی](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
مراجعه کنید.

از میزبان بخواهید از `get-faq` استفاده کند و جزئیات فراخوانی ابزار را بررسی کنید. انتخاب
مدل و رابط میزبان ممکن است متفاوت باشد:

![VS Code برای اجرای ابزار Search FAQ اجازه می‌خواهد.](../../../../translated_images/fa/vscode-run.16cbab9436499f32.webp)

برای نمونه، ممکن است میزبان رابط پرسش‌های متداول را نمایش دهد:

![رابط پرسش‌های متداول در VS Code که پاسخ مربوط به ضمانت را نشان می‌دهد.](../../../../translated_images/fa/vscode-ui.f2771dcfce25ca0f.webp)

## تکلیف

یک بازی سنگ، کاغذ، قیچی بسازید. بازی باید شامل موارد زیر باشد:

رابط کاربری:

- یک فهرست کشویی با گزینه‌ها
- یک دکمه برای ثبت انتخاب
- یک برچسب که نشان دهد چه کسی چه چیزی را انتخاب کرده و چه کسی برنده شده است

سرور:

- باید ابزاری با نام rock paper scissor داشته باشد که «choice» را به‌عنوان ورودی بگیرد. همچنین باید انتخاب رایانه را نمایش دهد و برنده را تعیین کند.

## راه‌حل

[راه‌حل](./assignment/README.md)

## خلاصه

MCP Apps به سرور امکان می‌دهد در کنار داده‌هایش، رابطی ارائه کند. میزبان می‌تواند
رابط را در یک iframe نمایش دهد و پیام‌های آن را به سرور منتقل کند.
کتابخانه‌های JavaScript و React به مدیریت این ارتباط کمک می‌کنند.

## نکته‌های کلیدی

آنچه آموختید:

- MCP Apps استانداردی جدید است که هنگام ارائهٔ هم‌زمان داده و قابلیت‌های رابط کاربری می‌تواند مفید باشد.
- میزبان‌ها می‌توانند رابط‌های برنامه را در iframe ایزوله کنند. ایزوله‌سازی به‌تنهایی
  جایگزین بررسی برنامه، مجوزهای آن و کنترل‌های امنیتی میزبان نمی‌شود.

## دانسته‌های خود را بسنجید

آیا قرار دادن برنامه در iframe به‌تنهایی باعث می‌شود بتوان به آن اعتماد کرد؟ خیر. برنامه، مجوزها،
مدیریت پیام‌ها و کنترل‌های امنیتی میزبان را نیز بررسی کنید.

## گام بعدی

بازگردید به [مسیر یادگیری](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->