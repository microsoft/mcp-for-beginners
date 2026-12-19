# TypeScript کیلکولیٹر کی مثال

اس سبق کا ہدف [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## آپ کیا سیکھیں گے

stdio کے ذریعے حسابی ٹولز فراہم کرنے والے مقامی کیلکولیٹر کو چلائیں اور آزمائیں۔

## ضروریات

یہ کیلکولیٹر modular SDK 2.4.0 اور جدید فی درخواست stdio استعمال کرتا ہے۔ آغاز کے
پیغامات stderr پر جاتے ہیں؛ stdout صرف MCP JSON-RPC پیغامات کے لیے مخصوص ہے۔ استعمال کریں
Node.js 26.14.0 LTS۔

یہ اختیاری مثال ساتھ دی گئی ہے [آپ کے پہلے سرور کے](../../01-first-server/README.md).
یہ کسی AI سروس یا API key کے بغیر مقامی MCP کلائنٹ کو حسابی ٹولز فراہم کرتی ہے۔
Stdio سے مراد معیاری اِن پٹ اور آؤٹ پٹ ہے؛ سرور درخواستیں ایک
مقامی کلائنٹ سے ان اسٹریمز کے ذریعے وصول کرتا ہے۔

یہاں کیلکولیٹر کی implementation موجود ہے [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## انسٹال کریں

سے `03-GettingStarted/samples/typescript`چلائیں:

```bash
npm install
```

## چلائیں

```bash
npm start
```

سرور معیاری اِن پٹ پر MCP پیغامات کا انتظار کرتا ہے؛ یہ ویب سرور نہیں ہے۔
اسے روکنے کے لیے Ctrl+C دبائیں۔ ایک مطابقت پذیر MCP ہوسٹ کو اسے ذیلی عمل کے طور پر لانچ کرنا ہوگا۔

## بنائیں اور آزمائیں

طویل وقت تک چلنے والا سرور شروع کیے بغیر بنائیں:

```bash
npm run build
```

مقامی stdio اسموک ٹیسٹ چلائیں، جو مثال کو بناتا ہے، کیلکولیٹر کے ہر ٹول کی فہرست بناتا اور اسے چلاتا ہے، اور صفر سے تقسیم ہونے کی جانچ کرتا ہے:
کیلکولیٹر ٹول کی فہرست بناتا اور چلاتا ہے، اور صفر سے تقسیم ہونے کی جانچ کرتا ہے:

```bash
npm test
```

ٹیسٹ دریافت، حساب کے چار عمل، اور صفر سے تقسیم کی
خرابی کی جانچ کرتا ہے۔ اگر dependencies موجود نہ ہوں تو اس ڈائریکٹری میں انسٹال کرنے کا مرحلہ چلائیں؛
اگر build ناکام ہو تو تصدیق کریں کہ Node.js 26.14.0 منتخب ہے۔

## اپنی سمجھ جانچیں

کیوں نہیں `npm start` ویب صفحہ کھولتا؟ یہ سرور کلائنٹ سے stdio کے ذریعے
MCP پیغامات کا انتظار کرتا ہے۔

## خلاصہ

یہ اختیاری کیلکولیٹر مقامی stdio کلائنٹ کو حسابی ٹولز فراہم کرتا ہے۔

## اگلا مرحلہ

آگے جاری رکھیں [آپ کے پہلے کلائنٹ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->