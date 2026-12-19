# MCP Apps

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** উন্নত; ঐচ্ছিক। **পরিকল্পিত সময়:** ৬০–১২০ মিনিট, বাদে
সেটআপ। **পূর্বশর্ত:** মূল শিক্ষাপথে একটি সার্ভার তৈরি ও পরীক্ষা করুন
[মূল শিক্ষাপথ](../README.md#your-learning-path).

**ঐচ্ছিক পথ:** অন্বেষণ করুন
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) অথবা
ফিরে যান [শিক্ষাপথে](../README.md#your-learning-path).

MCP Apps একটি সার্ভারকে কোনো টুলের
ফলাফলের পাশাপাশি একটি ইন্টারেক্টিভ ইন্টারফেস দিতে দেয়। সামঞ্জস্যপূর্ণ হোস্ট
সেই ইন্টারফেসটি দেখাতে পারে, ফলে আলাদা ফ্রন্টএন্ড তৈরি না করেই ব্যবহারকারী ফলাফল নিয়ে কাজ করতে পারেন।

## সংক্ষিপ্ত বিবরণ

এই পাঠে MCP Apps এক্সটেনশনের পরিচয় দেওয়া হয়েছে এবং কীভাবে একটি সামঞ্জস্যপূর্ণ হোস্টে একটি সাধারণ অ্যাপ তৈরি করে
পরীক্ষা করতে হয়, তা দেখানো হয়েছে।

## শিক্ষণীয় লক্ষ্য

সম্পূর্ণ TypeScript নমুনাটি পেতে `code/typescript/my-app`চালান
`npm ci` এরপর `npm test` সেই ডিরেক্টরি থেকে। পরীক্ষাটি UI তৈরি করে
এবং stdio-র মাধ্যমে একটি অফিসিয়াল SDK ক্লায়েন্ট ব্যবহার করে প্রতিটি টুল কল ও প্রতিটি রিসোর্স পড়ে।
নমুনাগুলোতে modular SDK 2.4.0, MCP Apps extension 2.0.4,
এবং প্রোটোকল ব্যবহার করা হয়েছে `2026-07-28`.

এই পাঠ শেষে আপনি যা করতে পারবেন:

- MCP Apps কী, তা ব্যাখ্যা করতে পারবেন।
- কখন MCP Apps ব্যবহার করবেন, তা বুঝতে পারবেন।
- নিজস্ব MCP Apps তৈরি ও সমন্বিত করতে পারবেন।

## MCP Apps—এটি কীভাবে কাজ করে

MCP Apps-এর ধারণাটি হলো এমন একটি প্রতিক্রিয়া দেওয়া, যা মূলত রেন্ডার করার জন্য একটি কম্পোনেন্ট। এই কম্পোনেন্টে দৃশ্যমান উপাদান ও ইন্টারঅ্যাক্টিভিটি—যেমন বোতামে ক্লিক, ব্যবহারকারীর ইনপুট এবং আরও অনেক কিছু—থাকতে পারে। সার্ভার-সাইড ও আমাদের MCP Server দিয়ে শুরু করা যাক। MCP App কম্পোনেন্ট তৈরি করতে একটি টুল এবং অ্যাপ্লিকেশন রিসোর্স—দুটিই তৈরি করতে হবে। এই দুই অংশ resourceUri দিয়ে সংযুক্ত। 
নিচের অংশগুলোতে বিভিন্ন উপাদান দেখানো হয়েছে; সব ইমপোর্ট, রিসোর্স
[সম্পূর্ণ নমুনা](./code/typescript/README.md) নিবন্ধন এবং চালুর নির্দেশাবলির জন্য ব্যবহার করুন
।

এখানে একটি উদাহরণ রয়েছে। এতে কী কী জড়িত এবং কোন অংশের কাজ কী, তা কল্পনা করে দেখি:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

এই চিত্রে একটি কম্পোনেন্ট ও তার লজিক তৈরির আর্কিটেকচার দেখানো হয়েছে।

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

এবার ব্যাকএন্ড ও ফ্রন্টএন্ডের দায়িত্বগুলো আলাদা করে বর্ণনা করা যাক।

### ব্যাকএন্ড

এখানে আমাদের দুটি কাজ সম্পন্ন করতে হবে:

- যে টুলগুলোর সঙ্গে কাজ করতে চাই, সেগুলো নিবন্ধন করা।
- কম্পোনেন্টটি সংজ্ঞায়িত করা। 

**টুল নিবন্ধন**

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

আগের কোডে আচরণটি নির্ধারণ করা হয়েছে, যেখানে `get-time`নামে একটি টুল প্রকাশ করা হয়। এতে কোনো ইনপুট লাগে না, তবে এটি বর্তমান সময় দেয়। আমরা `inputSchema` এমন টুলের জন্য সংজ্ঞায়িত করতে পারি, যেগুলোতে ব্যবহারকারীর ইনপুট গ্রহণ করার প্রয়োজন হয়। 

**কম্পোনেন্ট নিবন্ধন**

একই ফাইলে আমাদের কম্পোনেন্টটিও নিবন্ধন করতে হবে:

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

লক্ষ করুন, এখানে আমরা উল্লেখ করেছি `resourceUri` কম্পোনেন্টটিকে এর টুলগুলোর সঙ্গে যুক্ত করতে। এখানে UI ফাইল লোড করে কম্পোনেন্ট ফেরত দেওয়া কলব্যাকটিও গুরুত্বপূর্ণ।

### কম্পোনেন্টের ফ্রন্টএন্ড

ব্যাকএন্ডের মতো এখানেও দুটি অংশ রয়েছে:

- বিশুদ্ধ HTML-এ লেখা একটি ফ্রন্টএন্ড।
- ইভেন্ট সামলায় এবং কী করতে হবে—যেমন টুল কল করা বা প্যারেন্ট উইন্ডোতে বার্তা পাঠানো—তা নির্ধারণ করে এমন কোড।

**ব্যবহারকারী ইন্টারফেস**

ব্যবহারকারী ইন্টারফেসটি দেখে নেওয়া যাক।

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

**ইভেন্ট সংযোগ**

শেষ অংশটি হলো ইভেন্ট সংযোগ। অর্থাৎ, আমাদের UI-এর কোন অংশে ইভেন্ট হ্যান্ডলার দরকার এবং ইভেন্ট ঘটলে কী করতে হবে, তা নির্ধারণ করা:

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

ওপরের উদাহরণ থেকে বোঝা যায়, DOM উপাদানগুলোকে ইভেন্টের সঙ্গে যুক্ত করার এটি সাধারণ কোড। বিশেষভাবে উল্লেখযোগ্য হলো `callServerTool` কলটি, যা শেষ পর্যন্ত ব্যাকএন্ডে একটি টুল কল করে।

## MCP Apps সমর্থনসহ ও সমর্থনহীন হোস্ট

MCP Apps হলো একটি ঐচ্ছিক, স্থিতিশীল এক্সটেনশন, যার নাম `io.modelcontextprotocol/ui`.
এটি সমর্থনকারী কোনো হোস্ট এক্সটেনশনটি ঘোষণা করে
`io.modelcontextprotocol/clientCapabilities` প্রতিটি অনুরোধে।
[এক্সটেনশনগুলোর সারসংক্ষেপে](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
বলা হয়েছে, এক্সটেনশনটির উল্লেখ না থাকলে সেটিকে অসমর্থিত হিসেবে ধরতে হবে। আরও বলা হয়েছে, UI-সমৃদ্ধ টুল দেওয়া সার্ভারেরও এমন ক্লায়েন্টের জন্য অর্থবহ পাঠ্য বিষয়বস্তু ফেরত দেওয়া উচিত, যারা
UI এক্সটেনশনটি সমর্থন করে না।
।

| ধাপ | যে হোস্ট ঘোষণা করে `io.modelcontextprotocol/ui` | এক্সটেনশনবিহীন হোস্ট |
| --- | --- | --- |
| টুলের তালিকা দেখানো | পড়ে `_meta.ui.resourceUri` এবং আগে থেকেই লোড করতে পারে `ui://` রিসোর্সটি। | একটি সাধারণ টুল দেখে; UI মেটাডেটা তার কাজে লাগে না। |
| টুল কল করা | UI রিসোর্স রেন্ডার করে—সাধারণত একটি স্যান্ডবক্স করা iframe-এ, যা `_meta.ui.csp`প্রয়োগ করে এবং ফলাফলটি UI-তে পাঠায়। | শুধু টুলের `content`বিষয়বস্তু দেখায়, যেমন `get-time`. |
| থেকে পাওয়া সময়ের স্ট্রিং। | পরবর্তী পদক্ষেপ `callServerTool()` অ্যাপটি কল করে | হোস্টের মাধ্যমে। |
| মডেল বা ব্যবহারকারী সরাসরি টুল কল করে। | সার্ভার কী ধরে নিতে পারে | শুধু এটুকুই যে এক্সটেনশনটি ঘোষণা করা হয়েছে। তবু হোস্ট ইন্টারফেসটি রেন্ডার না করার সিদ্ধান্ত নিতে পারে। |

রেন্ডার করার বিষয়ে কিছুই ধরে নেওয়া যায় না। পাঠ্য ফলাফলটি নিজেই সম্পূর্ণ হওয়া দরকার।
এই পাঠের নমুনার প্রতিটি টুল একটি পাঠ্য ফলাফল দেয়, তাই ইন্টারফেস রেন্ডার করতে পারে না এমন
[সার্ভার পরীক্ষা](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) একটি সাধারণ SDK ক্লায়েন্ট ব্যবহার করে
যা UI এক্সটেনশন ঘোষণা করে না; এটি প্রতিটি টুল কল করে এবং প্রতিটি ফলাফলের
পাঠ্য যাচাই করে। অনুশীলন হিসেবে, শুধু ইন্টারফেসে তথ্য রাখবেন না এবং
protocol `2026-07-28` সমর্থনকে MCP Apps সমর্থন হিসেবে ধরবেন না; বরং ঘোষিত
এক্সটেনশনটি যাচাই করুন।

## ব্যবহারকারীর ইনপুট সামলানো

এ পর্যন্ত আমরা এমন একটি কম্পোনেন্ট দেখেছি, যার বোতামে ক্লিক করলে একটি টুল কল হয়। এবার একটি ইনপুট ক্ষেত্রের মতো আরও UI উপাদান যোগ করে দেখা যাক, টুলে আর্গুমেন্ট পাঠানো যায় কি না। একটি FAQ কার্যকারিতা তৈরি করি। এটি এভাবে কাজ করবে:

- একটি বোতাম ও একটি ইনপুট উপাদান থাকবে, যেখানে ব্যবহারকারী অনুসন্ধানের জন্য একটি কীওয়ার্ড লিখবেন—যেমন "Shipping"। এটি ব্যাকএন্ডে একটি টুল কল করবে, যা FAQ ডেটায় অনুসন্ধান করবে।
- উল্লেখিত FAQ অনুসন্ধান সমর্থন করে এমন একটি টুল।

প্রথমে ব্যাকএন্ডে প্রয়োজনীয় সমর্থন যোগ করা যাক:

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

এখানে দেখা যাচ্ছে, কীভাবে আমরা পূরণ করি `inputSchema` এবং এতে দিই একটি `zod` স্কিমা:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

ওপরের স্কিমায় আমরা ঘোষণা করেছি যে `query` নামে একটি ইনপুট প্যারামিটার আছে, যা ঐচ্ছিক এবং যার ডিফল্ট মান "shipping"। 

ঠিক আছে, এবার এগিয়ে যাই *mcp-app.html* এবং দেখি এর জন্য কী UI তৈরি করতে হবে:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

দৃশ্যমান লেবেলটি ইনপুটটি শনাক্ত করে। এরপর ইভেন্টগুলো যুক্ত করুন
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

ওপরের কোডে আমরা:

- ইন্টারঅ্যাক্টিভ UI উপাদানগুলোর রেফারেন্স তৈরি করি।
- বোতামে ক্লিক সামলে ইনপুট উপাদানের মান বের করি এবং কল করি `app.callServerTool()` এর সঙ্গে `name` এবং `arguments` যেখানে শেষেরটি পাস করে `query` মান হিসেবে। 

আপনি যখন কল করেন, তখন আসলে যা ঘটে `callServerTool` তা হলো, এটি প্যারেন্ট উইন্ডোতে একটি বার্তা পাঠায়, আর সেই উইন্ডো শেষ পর্যন্ত MCP Server-কে কল করে।

### নিজে চেষ্টা করে দেখুন

এটি চেষ্টা করলে এখন আমাদের নিচের মতো দেখা উচিত:
এই ছবিগুলো উদাহরণটি দেখায়; হোস্টের ইন্টারফেস ভিন্ন হতে পারে।

![লোড হওয়ার প্রতিক্রিয়া এবং Get FAQ Response বোতামসহ FAQ অনুসন্ধানের ইনপুট ক্ষেত্র](../../../../translated_images/bn/faq.f78abe6b2cc68c83.webp)

আর এখানে "warranty"-এর মতো ইনপুট দিয়ে চেষ্টা করা হয়েছে

![এক বছরের ওয়ারেন্টির উত্তর ও সার্ভারের সময় দেখানো warranty অনুসন্ধান](../../../../translated_images/bn/faq-input.3e276f1c3d7e061e.webp)

এই কোড চালাতে যান [কোড বিভাগে](./code/README.md)

## Visual Studio Code-এ পরীক্ষা

নমুনা সার্ভার চালু থাকা অবস্থায় নির্বাচন করুন **Copilot** VS Code সেশন
লক্ষ্য হিসেবে। চালান **MCP: Add Server**, নির্বাচন করুন **HTTP**, এবং লিখুন
`http://127.0.0.1:3001/mcp`। সার্ভারের নাম দিন, তারপর নির্বাচন করুন **Global** >
**Copilot Global**. গ্রহণ করার আগে বিশ্বাস-সংক্রান্ত যেকোনো অনুরোধ পর্যালোচনা করুন। দেখুন
[কনফিগারেশন নির্দেশিকা](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
অন্যান্য কনফিগারেশন গন্তব্যের জন্য।

হোস্টকে ব্যবহার করতে বলুন `get-faq` এবং টুল-কলের বিবরণ দেখুন। মডেলের
পছন্দ ও হোস্টের ইন্টারফেস ভিন্ন হতে পারে:

![Search FAQ টুল চালানোর অনুমতি চায় VS Code।](../../../../translated_images/bn/vscode-run.16cbab9436499f32.webp)

উদাহরণস্বরূপ, হোস্ট FAQ ইন্টারফেসটি রেন্ডার করতে পারে:

![ওয়ারেন্টির উত্তর দেখানো VS Code-এর FAQ ইন্টারফেস।](../../../../translated_images/bn/vscode-ui.f2771dcfce25ca0f.webp)

## অ্যাসাইনমেন্ট

পাথর-কাগজ-কাঁচি খেলা তৈরি করুন। এতে নিচের বিষয়গুলো থাকতে হবে:

UI:

- বিকল্পসহ একটি ড্রপ-ডাউন তালিকা
- পছন্দ জমা দেওয়ার একটি বোতাম
- কে কী বেছে নিয়েছে এবং কে জিতেছে তা দেখানো একটি লেবেল

সার্ভার:

- ইনপুট হিসেবে "choice" নেওয়া rock paper scissor টুল থাকতে হবে। কম্পিউটারের পছন্দও দেখাতে হবে এবং বিজয়ী নির্ধারণ করতে হবে

## সমাধান

[সমাধান](./assignment/README.md)

## সারসংক্ষেপ

MCP Apps একটি সার্ভারকে তার ডেটার পাশাপাশি একটি ইন্টারফেসও দিতে দেয়। কোনো হোস্ট
ইন্টারফেসটি iframe-এ দেখাতে পারে এবং এর বার্তাগুলো সার্ভারে পাঠাতে পারে।
JavaScript ও React-এর লাইব্রেরিগুলো এই যোগাযোগ পরিচালনা করতে সাহায্য করে।

## মূল শিক্ষা

আপনি যা শিখেছেন:

- MCP Apps একটি নতুন মান, যা ডেটা ও UI—দুই ধরনের বৈশিষ্ট্যই সরবরাহ করতে চাইলে কাজে লাগতে পারে।
- হোস্টগুলো অ্যাপের ইন্টারফেসকে iframe-এ বিচ্ছিন্ন রাখতে পারে। শুধু বিচ্ছিন্ন রাখলেই
  অ্যাপ, এর অনুমতি এবং হোস্টের নিরাপত্তা নিয়ন্ত্রণ পর্যালোচনা করার প্রয়োজন শেষ হয় না।

## আপনার বোঝাপড়া যাচাই করুন

শুধু iframe-এ রাখলেই কি কোনো অ্যাপকে নিরাপদ বলে বিশ্বাস করা যায়? না। পাশাপাশি
অ্যাপ, অনুমতি, বার্তা পরিচালনা এবং হোস্টের নিরাপত্তা নিয়ন্ত্রণও পর্যালোচনা করুন।

## এরপর কী

ফিরে যান [শিক্ষাপথে](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->