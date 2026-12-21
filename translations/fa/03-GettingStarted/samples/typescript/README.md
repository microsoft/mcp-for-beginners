# نمونهٔ ماشین‌حساب TypeScript

این درس با مشخصات [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## آنچه یاد می‌گیرید

یک ماشین‌حساب محلی را اجرا و آزمایش کنید که ابزارهای حسابی را از طریق stdio ارائه می‌دهد.

## پیش‌نیازها

این ماشین‌حساب از SDK ماژولار نسخهٔ 2.4.0 و stdio مدرنِ مختص هر درخواست استفاده می‌کند. پیام‌های راه‌اندازی
به stderr فرستاده می‌شوند؛ stdout برای پیام‌های MCP JSON-RPC رزرو شده است. از
Node.js 26.14.0 LTS استفاده کنید.

این نمونهٔ اختیاری، [اولین سرور شما را همراهی می‌کند](../../01-first-server/README.md).
این نمونه ابزارهای حسابی را بدون نیاز به سرویس هوش مصنوعی یا کلید API در اختیار یک کلاینت محلی MCP قرار می‌دهد.
Stdio به معنی ورودی و خروجی استاندارد است؛ سرور درخواست‌ها را از یک کلاینت محلی
از طریق این جریان‌ها دریافت می‌کند.

پیاده‌سازی ماشین‌حساب در اینجا آمده است: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

از `03-GettingStarted/samples/typescript`، این دستور را اجرا کنید:

```bash
npm install
```

## اجرا

```bash
npm start
```

سرور منتظر پیام‌های MCP از ورودی استاندارد می‌ماند؛ این یک وب‌سرور نیست.
برای متوقف‌کردن آن Ctrl+C را فشار دهید. یک میزبان سازگار با MCP باید آن را به‌عنوان یک زیرفرایند اجرا کند.

## ساخت و آزمایش

بدون راه‌اندازی یک سرور طولانی‌مدت، آن را بسازید:

```bash
npm run build
```

آزمون سریع محلی stdio را اجرا کنید؛ این آزمون نمونه را می‌سازد، همهٔ ابزارهای
ماشین‌حساب را فهرست می‌کند و فراخوانی می‌کند و تقسیم بر صفر را بررسی می‌کند:

```bash
npm test
```

این آزمون شناسایی ابزارها، چهار عمل حسابی و خطای تقسیم بر صفر را بررسی می‌کند.
اگر وابستگی‌ها موجود نیستند، مرحلهٔ نصب را در این پوشه اجرا کنید؛
اگر ساخت ناموفق بود، بررسی کنید که Node.js 26.14.0 انتخاب شده باشد.

## دانسته‌های خود را بررسی کنید

چرا دستور `npm start` یک صفحهٔ وب باز نمی‌کند؟ این سرور منتظر پیام‌های MCP است
که از طریق stdio از یک کلاینت می‌رسند.

## خلاصه

این ماشین‌حساب اختیاری ابزارهای حسابی را در اختیار یک کلاینت محلی stdio قرار می‌دهد.

## گام بعدی

با [اولین کلاینت خود ادامه دهید](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->