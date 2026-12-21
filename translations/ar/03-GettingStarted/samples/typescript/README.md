# مثال آلة حاسبة بـ TypeScript

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## ما ستتعلمه

تشغيل آلة حاسبة محلية واختبارها، وتوفّر أدوات حسابية عبر stdio.

## المتطلبات الأساسية

تستخدم هذه الآلة الحاسبة SDK المعياري 2.4.0 وstdio الحديث لكل طلب. تُرسل رسائل بدء التشغيل
إلى stderr؛ ويُخصَّص stdout لرسائل MCP JSON-RPC. استخدم
Node.js 26.14.0 LTS.

يرافق هذا النموذج الاختياري [خادمك الأول](../../01-first-server/README.md).
يوفّر أدوات حسابية لعميل MCP محلي من دون خدمة ذكاء اصطناعي أو مفتاح API.
تعني Stdio الإدخال والإخراج القياسيين؛ ويتلقى الخادم الطلبات من
عميل محلي عبر هذين التدفقين.

إليك تنفيذ الآلة الحاسبة في [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## التثبيت

من `03-GettingStarted/samples/typescript`، شغّل:

```bash
npm install
```

## شغّل

```bash
npm start
```

ينتظر الخادم رسائل MCP على الإدخال القياسي؛ فهو ليس خادم ويب.
اضغط Ctrl+C لإيقافه. يجب على مضيف MCP متوافق تشغيله كعملية فرعية.

## البناء والاختبار

أنشئ البناء من دون بدء تشغيل خادم يعمل لفترة طويلة:

```bash
npm run build
```

شغّل اختبار الدخان المحلي عبر stdio، الذي يبني النموذج، ويسرد كل أداة من أدوات الآلة الحاسبة ويستدعيها، ويتحقق من القسمة على صفر:
يتحقق الاختبار من اكتشاف الأدوات، والعمليات الحسابية الأربع، وحدوث خطأ عند القسمة على صفر. إذا كانت التبعيات مفقودة، فنفّذ خطوة التثبيت في هذا المجلد؛

```bash
npm test
```

إذا فشل البناء، فتحقق من تحديد Node.js 26.14.0.
يتحقق الاختبار من اكتشاف الأدوات والعمليات الحسابية الأربع وخطأ القسمة على صفر. إذا كانت التبعيات مفقودة، فنفّذ خطوة التثبيت في هذا المجلد؛
إذا فشل البناء، فتحقق من تحديد Node.js 26.14.0.

## تحقق من فهمك

لماذا لا `npm start` يفتح صفحة ويب؟ ينتظر هذا الخادم رسائل MCP
عبر stdio من عميل.

## الخلاصة

توفّر هذه الآلة الحاسبة الاختيارية أدوات حسابية لعميل محلي عبر stdio.

## ما الخطوة التالية

تابع مع [عميلك الأول](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->