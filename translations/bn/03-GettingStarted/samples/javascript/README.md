# JavaScript ক্যালকুলেটরের নমুনা

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই ক্যালকুলেটরটি মডিউলার SDK 2.4.0 এবং প্রতিটি অনুরোধের জন্য আধুনিক stdio ব্যবহার করে। স্টার্টআপ
বার্তাগুলো stderr-এ যায়; stdout MCP JSON-RPC বার্তার জন্য সংরক্ষিত। ব্যবহার করুন
Node.js 26.14.0 LTS।

এই ঐচ্ছিক নমুনাটি সহায়ক হিসেবে দেওয়া হয়েছে [আপনার প্রথম সার্ভার](../../01-first-server/README.md).
এটি কোনো AI পরিষেবা বা API key ছাড়াই স্থানীয় MCP ক্লায়েন্টের জন্য গাণিতিক টুল উপলভ্য করে।

## আপনি যা শিখবেন

stdio-র মাধ্যমে গাণিতিক টুল উপলভ্য করে এমন একটি স্থানীয় ক্যালকুলেটর চালান ও পরীক্ষা করুন।

## পূর্বশর্ত

উপরের প্রথম-সার্ভার পাঠটি পর্যালোচনা করুন এবং Node.js 26.14.0 LTS ব্যবহার করুন।
stdio বলতে standard input এবং output বোঝায়; সার্ভার অনুরোধ গ্রহণ করে একটি
স্থানীয় ক্লায়েন্টের কাছ থেকে ওই স্ট্রিমগুলোর মাধ্যমে।

এখানে ক্যালকুলেটরের বাস্তবায়নটি রয়েছে [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## ইনস্টল করুন

এই ডিরেক্টরি থেকে `03-GettingStarted/samples/javascript`চালান:

```bash
npm install
```

## চালান

```bash
npm start
```

সার্ভারটি standard input-এ MCP বার্তার জন্য অপেক্ষা করে; এটি কোনো ওয়েব সার্ভার নয়।
এটি থামাতে Ctrl+C চাপুন। একটি সামঞ্জস্যপূর্ণ MCP হোস্টকে এটিকে subprocess হিসেবে চালু করতে হবে।

## পরীক্ষা করুন

স্থানীয় stdio smoke test চালান; এটি সার্ভার চালু করে, প্রতিটি ক্যালকুলেটর টুলের তালিকা করে ও সেগুলো কল করে
এবং শূন্য দিয়ে ভাগ পরীক্ষা করে:

```bash
npm test
```

পরীক্ষাটি টুল আবিষ্কার, চারটি গাণিতিক ক্রিয়া এবং শূন্য দিয়ে ভাগের ত্রুটি যাচাই করে।
নির্ভরতাগুলো না থাকলে, এই ডিরেক্টরিতে ইনস্টল ধাপটি চালান;
সার্ভার চালু না হলে, Node.js 26.14.0 নির্বাচিত আছে কি না দেখুন।

## আপনার বোধগম্যতা যাচাই করুন

কেন `npm start` একটি ওয়েব পৃষ্ঠা খোলে না? এই সার্ভার stdio-র মাধ্যমে ক্লায়েন্টের কাছ থেকে MCP বার্তার জন্য অপেক্ষা করে।
stdio-র মাধ্যমে।

## সারসংক্ষেপ

ক্যালকুলেটরটি স্থানীয় stdio ক্লায়েন্টের জন্য গাণিতিক টুল উপলভ্য করে।

## এরপর কী

এগিয়ে যান [আপনার প্রথম ক্লায়েন্ট](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->