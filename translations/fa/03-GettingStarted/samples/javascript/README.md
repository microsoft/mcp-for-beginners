# نمونهٔ ماشین‌حساب JavaScript

این درس برای [مشخصات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این ماشین‌حساب از SDK ماژولار 2.4.0 و stdio مدرنِ مخصوص هر درخواست استفاده می‌کند. پیام‌های آغاز به کار
به stderr فرستاده می‌شوند؛ stdout برای پیام‌های MCP JSON-RPC رزرو شده است. از
Node.js 26.14.0 LTS استفاده کنید.

این نمونهٔ اختیاری همراه با [اولین سرور شما](../../01-first-server/README.md).
ابزارهای محاسباتی را بدون نیاز به سرویس هوش مصنوعی یا کلید API در اختیار یک کلاینت MCP محلی قرار می‌دهد.

## آنچه یاد می‌گیرید

اجرای یک ماشین‌حساب محلی که ابزارهای محاسباتی را از طریق stdio در اختیار می‌گذارد و آزمایش آن.

## پیش‌نیازها

درس اولین سرور را که در بالا آمده مرور کنید و از Node.js 26.14.0 LTS استفاده کنید.
Stdio به ورودی و خروجی استاندارد گفته می‌شود؛ سرور درخواست‌ها را از یک
کلاینت محلی و از طریق این جریان‌ها دریافت می‌کند.

پیاده‌سازی ماشین‌حساب در [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## نصب

از `03-GettingStarted/samples/javascript`، این دستور را اجرا کنید:

```bash
npm install
```

## اجرا

```bash
npm start
```

سرور منتظر پیام‌های MCP در ورودی استاندارد می‌ماند؛ این یک وب‌سرور نیست.
برای متوقف کردن آن، Ctrl+C را فشار دهید. یک میزبان سازگار با MCP باید آن را به‌عنوان یک فرایند فرزند اجرا کند.

## آزمایش

آزمون سریع محلی stdio را اجرا کنید؛ این آزمون سرور را راه‌اندازی می‌کند، همهٔ ابزارهای ماشین‌حساب را فهرست می‌کند و فراخوانی می‌کند، و تقسیم بر صفر را بررسی می‌کند:
این دستور را اجرا کنید:

```bash
npm test
```

آزمون، شناسایی ابزارها، چهار عملیات محاسباتی و خطای تقسیم بر صفر را بررسی می‌کند.
اگر وابستگی‌ها موجود نیستند، مرحلهٔ نصب را در این پوشه اجرا کنید؛
اگر سرور راه‌اندازی نمی‌شود، بررسی کنید که Node.js 26.14.0 انتخاب شده باشد.

## درک خود را بررسی کنید

چرا `npm start` یک صفحهٔ وب باز نمی‌کند؟ این سرور منتظر پیام‌های MCP
از یک کلاینت و از طریق stdio می‌ماند.

## خلاصه

ماشین‌حساب ابزارهای محاسباتی را در اختیار یک کلاینت محلی stdio قرار می‌دهد.

## گام بعدی

ادامه دهید و [اولین کلاینت خود را بسازید](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->