# مثال آلة حاسبة بـ JavaScript

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تستخدم آلة الحاسبة هذه SDK المعياري بالإصدار 2.4.0 وstdio الحديث لكل طلب. تُرسل رسائل بدء التشغيل
إلى stderr؛ بينما يُخصّص stdout لرسائل MCP JSON-RPC. استخدم
Node.js 26.14.0 LTS.

يرافق هذا المثال الاختياري درس [الخادم الأول](../../01-first-server/README.md).
ويتيح أدوات حسابية لعميل MCP محلي من دون خدمة ذكاء اصطناعي أو مفتاح API.

## ما ستتعلمه

تشغيل آلة حاسبة محلية واختبارها، تتيح أدوات حسابية عبر stdio.

## المتطلبات الأساسية

راجع درس الخادم الأول أعلاه واستخدم Node.js 26.14.0 LTS.
يعني Stdio الإدخال والإخراج القياسيين؛ إذ يتلقى الخادم الطلبات من
عميل محلي عبر هذين المجرَيَين.

إليك تنفيذ الآلة الحاسبة في [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## التثبيت

من `03-GettingStarted/samples/javascript`، شغّل:

```bash
npm install
```

## التشغيل

```bash
npm start
```

ينتظر الخادم رسائل MCP على الإدخال القياسي؛ فهو ليس خادم ويب.
اضغط Ctrl+C لإيقافه. يجب على مضيف MCP متوافق تشغيله كعملية فرعية.

## الاختبار

شغّل اختبار التحقق المحلي عبر stdio، الذي يبدأ الخادم ويسرد كل أداة من أدوات
الآلة الحاسبة ويستدعيها، ويتحقق من القسمة على صفر:

```bash
npm test
```

يتحقق الاختبار من اكتشاف الأدوات والعمليات الحسابية الأربع وخطأ القسمة على
صفر. إذا كانت التبعيات مفقودة، فنفّذ خطوة التثبيت في هذا المجلد؛
وإذا لم يبدأ الخادم، فتحقق من تحديد Node.js 26.14.0.

## تحقق من فهمك

لماذا لا يقوم `npm start` بفتح صفحة ويب؟ ينتظر هذا الخادم رسائل MCP
عبر stdio من عميل.

## الملخص

تتيح الآلة الحاسبة أدوات حسابية لعميل محلي عبر stdio.

## ما الخطوة التالية

تابع مع [العميل الأول](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->