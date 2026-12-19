# TypeScript ক্যালকুলেটরের নমুনা

এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## আপনি যা শিখবেন

stdio-র মাধ্যমে গাণিতিক টুল সরবরাহকারী একটি স্থানীয় ক্যালকুলেটর চালান ও পরীক্ষা করুন।

## পূর্বশর্ত

এই ক্যালকুলেটরটি মডুলার SDK 2.4.0 এবং আধুনিক প্রতি-অনুরোধ stdio ব্যবহার করে। স্টার্টআপ
বার্তাগুলো stderr-এ যায়; stdout MCP JSON-RPC বার্তার জন্য সংরক্ষিত। ব্যবহার করুন
Node.js 26.14.0 LTS।

এই ঐচ্ছিক নমুনাটি সঙ্গে রয়েছে [আপনার প্রথম সার্ভার](../../01-first-server/README.md).
এটি কোনো AI পরিষেবা বা API কী ছাড়াই একটি স্থানীয় MCP ক্লায়েন্টের কাছে গাণিতিক টুল সরবরাহ করে।
Stdio বলতে স্ট্যান্ডার্ড ইনপুট ও আউটপুট বোঝায়; সার্ভার একটি
স্থানীয় ক্লায়েন্টের কাছ থেকে এই স্ট্রিমগুলোর মাধ্যমে অনুরোধ গ্রহণ করে।

এখানে ক্যালকুলেটরের ইমপ্লিমেন্টেশনটি রয়েছে [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## ইনস্টল করুন

থেকে `03-GettingStarted/samples/typescript`, চালান:

```bash
npm install
```

## চালান

```bash
npm start
```

সার্ভারটি স্ট্যান্ডার্ড ইনপুটে MCP বার্তার জন্য অপেক্ষা করে; এটি কোনো ওয়েব সার্ভার নয়।
থামাতে Ctrl+C চাপুন। একটি সামঞ্জস্যপূর্ণ MCP হোস্টকে এটিকে সাবপ্রসেস হিসেবে চালু করতে হবে।

## বিল্ড ও পরীক্ষা

দীর্ঘক্ষণ চলমান সার্ভার চালু না করেই বিল্ড করুন:

```bash
npm run build
```

স্থানীয় stdio স্মোক টেস্টটি চালান। এটি নমুনাটি বিল্ড করে, প্রতিটি ক্যালকুলেটর টুলের তালিকা তৈরি করে ও কল করে, এবং শূন্য দিয়ে ভাগ পরীক্ষা করে:
স্থানীয় stdio স্মোক টেস্টটি চালান। এটি নমুনাটি বিল্ড করে, প্রতিটি ক্যালকুলেটর টুলের তালিকা তৈরি করে ও কল করে, এবং শূন্য দিয়ে ভাগ পরীক্ষা করে:

```bash
npm test
```

পরীক্ষাটি আবিষ্কার প্রক্রিয়া, চারটি গাণিতিক অপারেশন এবং শূন্য দিয়ে ভাগের
ত্রুটি যাচাই করে। নির্ভরতা অনুপস্থিত থাকলে, এই ডিরেক্টরিতে ইনস্টল ধাপটি চালান;
বিল্ড ব্যর্থ হলে, Node.js 26.14.0 নির্বাচিত আছে কি না যাচাই করুন।

## আপনার বোধগম্যতা যাচাই করুন

কেন `npm start` একটি ওয়েব পৃষ্ঠা খোলে না? এই সার্ভার ক্লায়েন্টের কাছ থেকে stdio-র মাধ্যমে MCP বার্তার জন্য অপেক্ষা করে।
ক্লায়েন্টের কাছ থেকে stdio-র মাধ্যমে MCP বার্তার জন্য অপেক্ষা করে।

## সারসংক্ষেপ

এই ঐচ্ছিক ক্যালকুলেটরটি একটি স্থানীয় stdio ক্লায়েন্টের কাছে গাণিতিক টুল সরবরাহ করে।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্ট](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->