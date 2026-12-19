# MCP Inspector দিয়ে ডিবাগিং

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** শুরুর পর্যায়। **পরিকল্পিত সময়:** সেটআপ বাদে ৩০–৪৫ মিনিট।
**পূর্বশর্ত:** [আপনার প্রথম সার্ভার](../01-first-server/README.md) এবং
[Streamable HTTP](../06-http-streaming/README.md).

**পথচলা:** [আগের: Streamable HTTP](../06-http-streaming/README.md) |
[পরের: MCP নিরাপত্তা](../../02-Security/README.md).

> [!NOTE]
> এই নির্দেশিকার নেটওয়ার্ক উদাহরণগুলোতে **Streamable HTTP** ট্রান্সপোর্ট
> (`--transport http`) এবং সার্ভারের `/mcp` এন্ডপয়েন্ট ব্যবহার করা হয়েছে। পুরোনো HTTP+SSE
> ট্রান্সপোর্টের (`/sse` এন্ডপয়েন্ট) MCP specification-এ অবচিত ঘোষণা করা হয়েছে `2025-03-26`; ব্যবহার করুন
> `--transport sse` শুধু সেই লিগ্যাসি সার্ভার পরীক্ষা করতে, যেগুলো এখনো স্থানান্তরিত হয়নি।

টি **MCP Inspector** একটি অপরিহার্য ডিবাগিং টুল, যা পূর্ণাঙ্গ AI হোস্ট অ্যাপ্লিকেশন ছাড়াই আপনার MCP সার্ভারগুলোকে ইন্টার‌্যাক্টিভভাবে পরীক্ষা ও সমস্যা নির্ণয় করতে দেয়। একে “MCP-এর জন্য Postman” হিসেবে ভাবুন—এটি অনুরোধ পাঠানো, উত্তর দেখা এবং আপনার সার্ভার কীভাবে আচরণ করে তা বোঝার জন্য একটি ভিজ্যুয়াল ইন্টারফেস দেয়।

## আপনি যা শিখবেন

Inspector-কে সার্ভারের সঙ্গে সংযুক্ত করুন, এর টুল ও উত্তর পরীক্ষা করুন এবং ত্রুটির
বিস্তারিত ব্যবহার করে অনুরোধের সমস্যা নির্ণয় করুন।

## MCP Inspector কেন ব্যবহার করবেন?

MCP সার্ভার তৈরি করার সময় প্রায়ই এই সমস্যাগুলোর মুখোমুখি হবেন:

- **"আমার সার্ভার কি আদৌ চলছে?"** - Inspector সংযোগের অবস্থা দেখায়
- **"আমার টুলগুলো কি ঠিকভাবে নিবন্ধিত হয়েছে?"** - Inspector সব উপলভ্য টুলের তালিকা দেখায়
- **"উত্তরের ফরম্যাট কী?"** - Inspector সম্পূর্ণ JSON উত্তর দেখায়
- **"এই টুলটি কাজ করছে না কেন?"** - Inspector বিস্তারিত ত্রুটি বার্তা দেখায়

## পূর্বশর্ত

- Node.js 26.14.0 LTS (কমান্ড-লাইন যাচাইয়ের জন্য ব্যবহৃত)
- npm (Node.js-এর সঙ্গে অন্তর্ভুক্ত)
- পরীক্ষা করার জন্য একটি MCP সার্ভার (দেখুন [মডিউল 3.1 - প্রথম সার্ভার](../01-first-server/README.md))

## ইনস্টলেশন

Inspector 2.17.0 একটি [আপস্ট্রিম নিরাপত্তা পরামর্শ দ্বারা প্রভাবিত](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
এর পরিবর্তে প্যাচ করা 2.18.0 রিলিজটি ব্যবহার করুন।

এই কমান্ডগুলোর জন্য আপনার npm রেজিস্ট্রি থেকে Inspector 2.18.0 পাওয়া আবশ্যক।
রেজিস্ট্রি থেকে ওই সংস্করণটি না পেলে
[সোর্স-বিল্ডের নির্দেশনা](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ব্যবহার করুন; পুরোনো সংস্করণ বসানোর পরিবর্তে শুধু CLI-ভিত্তিক বিকল্প হিসেবে।

### বিকল্প ১: npx দিয়ে চালান (দ্রুত পরীক্ষার জন্য সুপারিশকৃত)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### বিকল্প ২: বিশ্বব্যাপী ইনস্টল করুন

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### বিকল্প ৩: আপনার প্রজেক্টে যোগ করুন

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

যোগ করুন `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## আপনার সার্ভারের সঙ্গে সংযোগ

প্রোটোকলের যুগ নির্বাচন করুন **আধুনিক** UI-তে। CLI কমান্ডে অবশ্যই থাকতে হবে
`--protocol-era modern`; তাৎক্ষণিকভাবে নির্দিষ্ট করা লক্ষ্যের জন্য ডিফল্টটি লিগ্যাসি হতে পারে।
ওপরের সোর্স-বিল্ড বিকল্পটি CLI-র জন্য, ওয়েব UI-র জন্য নয়।

সম্পূর্ণ স্থানীয় উদাহরণের জন্য অনুসরণ করুন
[TypeScript-এর প্রথম-সার্ভার নির্দেশিকা](../01-first-server/solution/typescript/README.md):
এটি ইনস্টল ও বিল্ড করুন, তারপর এর Inspector CLI কমান্ড ব্যবহার করে `add`
টুলটি তালিকাভুক্ত করুন। নিচের কমান্ডগুলোতে সার্ভারের পথের নমুনা দেওয়া আছে; সেগুলো নিজের সার্ভারের
পথ দিয়ে প্রতিস্থাপন করুন।

### stdio সার্ভার (স্থানীয় প্রসেস)

যেসব সার্ভার স্ট্যান্ডার্ড ইনপুট/আউটপুটের মাধ্যমে যোগাযোগ করে:

Inspector সার্ভারকে ন্যূনতম পরিবেশে চালু করে, তাই শেল ভেরিয়েবলগুলো
স্বয়ংক্রিয়ভাবে ফরওয়ার্ড হয় না। ব্যবহার করুন `-e` শুধু সংবেদনশীল নয় এমন মানের জন্য।
যেসব সার্ভারে পরিচয়পত্র লাগে, সেগুলোর জন্য আর্গুমেন্টে গোপন তথ্য না দিয়ে
আপনার পরিবেশের উপযোগী নিরাপদ পরিচয়পত্র ব্যবস্থাপনা ব্যবহার করুন।

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

কমান্ডের আর্গুমেন্ট প্রসেস তালিকা ও শেলের ইতিহাসে দেখা যেতে পারে।
কমান্ড-লাইনে আসল পরিচয়পত্র দেবেন না।

### Streamable HTTP সার্ভার (নেটওয়ার্ক)

HTTP পরিষেবা হিসেবে চলা সার্ভারগুলোর জন্য:

1. প্রথমে আপনার সার্ভার চালু করুন:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector চালু করে সংযোগ করুন:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector ইন্টারফেস পরিচিতি

নিচের ধারণামূলক চিত্রে একটি Inspector সেশন দেখানো হয়েছে; এটি
বর্তমান UI-এর হুবহু স্ক্রিনশট নয়:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## টুল পরীক্ষা

### উপলভ্য টুলের তালিকা দেখা

ইনপুট স্কিমায় একটি টুল যে প্যারামিটার গ্রহণ করে তা বর্ণনা করা হয়।

1. ক্লিক করুন **Tools** ট্যাবে
2. Inspector স্বয়ংক্রিয়ভাবে কল করে `tools/list`
3. নিবন্ধিত সব টুলের সঙ্গে আপনি দেখতে পাবেন:
   - টুলের নাম
   - বিবরণ
   - ইনপুট স্কিমা (প্যারামিটার)

### একটি টুল চালানো

1. তালিকা থেকে একটি টুল নির্বাচন করুন
2. ফর্মে প্রয়োজনীয় প্যারামিটার পূরণ করুন
3. ক্লিক করুন **Run Tool**
4. ফলাফল প্যানেলে উত্তর দেখুন

**উদাহরণ: ক্যালকুলেটর টুল পরীক্ষা**

এটি একটি উদাহরণমূলক ফলাফল; সঠিক লেখাটি সার্ভারের ওপর নির্ভর করে।

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### টুলের ত্রুটি ডিবাগ করা

কোনো টুল ব্যর্থ হলে Inspector দেখায়:

নিচেরটি একটি উদাহরণমূলক প্রোটোকল ত্রুটি। কিছু টুল ব্যর্থ হলে এর বদলে
একটি টুল ফলাফল ফেরত আসে, যাতে থাকে `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

সাধারণ ত্রুটি কোড:
| কোড | অর্থ |
|------|---------|
| -32700 | পার্স ত্রুটি (অবৈধ JSON) |
| -32600 | অবৈধ অনুরোধ |
| -32601 | মেথড পাওয়া যায়নি |
| -32602 | অবৈধ প্যারামিটার |
| -32603 | অভ্যন্তরীণ ত্রুটি |

---

## রিসোর্স পরীক্ষা

### রিসোর্সের তালিকা দেখা

একটি URI রিসোর্স শনাক্ত করে; এর MIME টাইপ বিষয়বস্তুর ধরন বর্ণনা করে, যা
ফেরত আসে, যেমন `application/json`.

1. ক্লিক করুন **Resources** ট্যাবে
2. Inspector কল করে `resources/list`
3. আপনি দেখতে পাবেন:
   - রিসোর্স URI
   - নাম ও বিবরণ
   - MIME টাইপ

### একটি রিসোর্স পড়া

1. একটি রিসোর্স নির্বাচন করুন
2. ক্লিক করুন **Read Resource**
3. ফেরত আসা বিষয়বস্তু দেখুন

**উদাহরণমূলক আউটপুট:** আপনার সার্ভারের রিসোর্স ও বিষয়বস্তু ভিন্ন হবে।

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## প্রম্পট পরীক্ষা

### প্রম্পটের তালিকা দেখা

1. ক্লিক করুন **Prompts** ট্যাবে
2. Inspector কল করে `prompts/list`
3. উপলভ্য প্রম্পট টেমপ্লেট দেখুন

### একটি প্রম্পট পাওয়া

1. একটি প্রম্পট নির্বাচন করুন
2. প্রয়োজনীয় আর্গুমেন্ট থাকলে সেগুলো পূরণ করুন
3. ক্লিক করুন **Get Prompt**
4. রেন্ডার করা প্রম্পট বার্তাগুলো দেখুন

---

## বার্তা লগ বিশ্লেষণ

বার্তা লগে MCP প্রোটোকলের বার্তা দেখা যায়। `2026-07-28` এতে কোনো
`initialize` হ্যান্ডশেক নেই এবং আগে কোনো অনুরোধ পাঠানোর বাধ্যবাধকতাও নেই। প্রতিটি সার্ভারকে অবশ্যই
বাস্তবায়ন করতে হবে `server/discover`; ক্লায়েন্ট এটি কল করতে পারে, অথবা সাধারণ
অনুরোধ আগে পাঠাতে পারে, কারণ প্রতিটি অনুরোধে নিজস্ব সংস্করণ ও সক্ষমতার তথ্য থাকে
এতে `_meta`.

নিচের দুটি ট্রান্সক্রিপ্ট হলো **দুটি বৈধ ক্রমের উদাহরণ**, কোনো নিয়ম নয়
যা Inspector বা অন্য কোনো ক্লায়েন্ট অনুসরণ করে। এগুলো সংক্ষিপ্ত করা হয়েছে: সহজে পড়ার জন্য
বাধ্যতামূলক অনুরোধের মেটাডেটা ও বিষয়বস্তু বাদ দেওয়া হয়েছে। সম্পূর্ণ কাঁচা অনুরোধের জন্য
[ম্যানুয়াল HTTP উদাহরণ](../08-testing/README.md#manual-testing) দেখুন।

**উদাহরণ A: এই ক্লায়েন্ট আগে অনুসন্ধান করে.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**উদাহরণ B: এই ক্লায়েন্ট অনুসন্ধান বাদ দেয়.** `tools/list` এটিই প্রথম আধুনিক
অনুরোধ, এবং এটি সফল হয়:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

এর `first-request-without-discovery` ধাপটি যৌথ
[3.17 ওয়্যার ট্রান্সক্রিপ্টে](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) যাচাই করে
একটি আসল সার্ভারের বিপরীতে উদাহরণ B। এটি চালান
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### যা খেয়াল করবেন

- **অনুরোধ/উত্তরের জোড়া**: প্রতিটি `→` এর সঙ্গে একটি মিলে যাওয়া উত্তর থাকা উচিত `←`
- **ত্রুটি বার্তা**: খুঁজুন `"error"` উত্তরের মধ্যে
- **সময়কাল**: বড় ব্যবধান কর্মক্ষমতার সমস্যার ইঙ্গিত দিতে পারে
- **প্রোটোকল সংস্করণ**: প্রতিটি অনুরোধের `_meta` সার্ভারের একটি সংস্করণ ঘোষণা করে `supportedVersions`; অসমর্থিত সংস্করণে ত্রুটি ফেরত আসে `-32022`

---

## VS Code ইন্টিগ্রেশন

আপনি সরাসরি VS Code থেকে Inspector চালাতে পারেন:

### launch.json ব্যবহার

বিল্ড করা [TypeScript-এর প্রথম-সার্ভার নমুনা](../01-first-server/solution/typescript/README.md)
VS Code ওয়ার্কস্পেস হিসেবে খুলুন। নিচের কনফিগারেশনগুলো এর
`build/index.js`ব্যবহার করে; আগে নমুনাটি বিল্ড করুন।

প্রথমে একটি নতুন এলোমেলো `MCP_INSPECTOR_API_TOKEN` পরিবেশে তৈরি করুন
যেটি VS Code চালু করতে ব্যবহৃত হবে। উদাহরণস্বরূপ, Node.js উপলভ্য এমন শেলে:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

সেই পরিবেশ থেকে VS Code চালু করুন, যাতে এর টাস্ক ও লঞ্চ কনফিগারেশন
একই মান পায়। টোকেনটি কারও সঙ্গে শেয়ার করবেন না।

যোগ করুন `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Tasks ব্যবহার

যোগ করুন `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

টাস্ক ও ব্রাউজার একই পরিবেশ-প্রদত্ত টোকেন ব্যবহার করে। টাস্কটি
Inspector-এর নিজস্ব ব্রাউজার উইন্ডো বন্ধ করে দেয়; এর `endsPattern` ওয়েবের জন্য অপেক্ষা করে
পরিষেবার প্রস্তুত বার্তা। টোকেন ও স্থানীয় URL গোপন রাখুন।

---

## সাধারণ ডিবাগিং পরিস্থিতি

### পরিস্থিতি ১: সার্ভারে সংযোগ হচ্ছে না

**লক্ষণ:** Inspector-এ “সংযোগ বিচ্ছিন্ন” দেখা যায় অথবা “সংযোগ করা হচ্ছে...” অবস্থায় আটকে থাকে

**যাচাইতালিকা:**
1. ✅ সার্ভার কমান্ডটি কি সঠিক?
2. ✅ সব নির্ভরতা কি ইনস্টল করা আছে?
3. ✅ সার্ভারের পথটি কি পরম, নাকি বর্তমান ডিরেক্টরির সাপেক্ষে?
4. ✅ প্রয়োজনীয় পরিবেশ ভেরিয়েবলগুলো কি সেট করা আছে?

**ডিবাগ করার ধাপ:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### পরিস্থিতি ২: টুল দেখা যাচ্ছে না

**লক্ষণ:** Tools ট্যাবে ফাঁকা তালিকা দেখা যায়

**সম্ভাব্য কারণ:**
1. সার্ভার চালু হওয়ার সময় টুল নিবন্ধিত হয়নি
2. চালু হওয়ার পর সার্ভার ক্র্যাশ করেছে
3. `tools/list` হ্যান্ডলার খালি অ্যারে ফেরত দিচ্ছে

**ডিবাগ করার ধাপ:**
1. বার্তা লগে দেখুন `tools/list` উত্তর
2. আপনার টুল নিবন্ধন কোডে লগিং যোগ করুন
3. যাচাই করুন `@mcp.tool()` ডেকোরেটরগুলো উপস্থিত আছে (Python)

### পরিস্থিতি ৩: টুল ত্রুটি ফেরত দেয়

**লক্ষণ:** টুল কল ত্রুটির উত্তর ফেরত দেয়

**ডিবাগ করার পদ্ধতি:**
1. ত্রুটি বার্তাটি মনোযোগ দিয়ে পড়ুন
2. প্যারামিটারের ধরন স্কিমার সঙ্গে মেলে কি না দেখুন
3. যোগ করুন try/catch এবং বিস্তারিত ত্রুটি বার্তা
4. স্ট্যাক ট্রেসের জন্য সার্ভার লগ দেখুন

**উন্নত ত্রুটি ব্যবস্থাপনার উদাহরণ:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### পরিস্থিতি ৪: রিসোর্সের বিষয়বস্তু ফাঁকা

**লক্ষণ:** রিসোর্স ফেরত আসে, কিন্তু বিষয়বস্তু ফাঁকা বা null

**যাচাইতালিকা:**
1. ✅ ফাইলের পথ বা URI সঠিক
2. ✅ রিসোর্স পড়ার অনুমতি সার্ভারের আছে
3. ✅ রিসোর্সের বিষয়বস্তু সঠিকভাবে ফেরত আসছে

---

## Inspector-এর উন্নত বৈশিষ্ট্য

### কাস্টম হেডার (HTTP ও SSE)

এই কমান্ডগুলোতে একটি নমুনা টোকেন ব্যবহার করা হয়েছে। আসল পরিচয়পত্র কমান্ড
লাইনে দেওয়া এড়িয়ে চলুন—অন্য প্রসেস বা শেলের ইতিহাসে তা প্রকাশ পেতে পারে।

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector-এর ত্রুটির স্ট্যাক ট্রেস

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (অথবা `DEBUG`) ব্যর্থ হলে Inspector-কে সম্পূর্ণ স্ট্যাক ট্রেস দেখাতে বাধ্য করে। আপনার সার্ভার কী করছে তা দেখতে এর stderr আউটপুট দেখুন—Inspector এটি ওয়েব UI-তে দেখায়—এবং ইতিহাস প্যানেলের বার্তাগুলোও দেখুন।

### সেশন রেকর্ড করা

পরে বিশ্লেষণের জন্য Inspector বার্তা লগ রপ্তানি করতে পারে:
1. ক্লিক করুন **Export Log** বার্তা প্যানেলে
2. JSON ফাইলটি সংরক্ষণ করুন
3. শেয়ার করার আগে পরিচয়পত্র, টোকেন, ব্যক্তিগত তথ্য এবং অন্যান্য
   সংবেদনশীল তথ্য লগ থেকে সরিয়ে ফেলুন।

---

## সেরা অনুশীলন

1. **শুরু থেকেই ঘন ঘন পরীক্ষা করুন** - কিছু ভেঙে গেলে শুধু তখন নয়, ডেভেলপমেন্টের সময়ও Inspector ব্যবহার করুন
2. **সহজভাবে শুরু করুন** - জটিল টুল কলের আগে প্রাথমিক সংযোগ পরীক্ষা করুন
3. **স্কিমা পরীক্ষা করুন** - প্যারামিটারের ধরনের অমিল থেকে অনেক ত্রুটি হয়
4. **ত্রুটি বার্তা পড়ুন** - MCP ত্রুটির বার্তাগুলো সাধারণত বর্ণনামূলক হয়
5. **Inspector খোলা রাখুন** - ডেভেলপ করার সময় এটি সমস্যা ধরতে সাহায্য করে

---

## সারসংক্ষেপ

Inspector সার্ভারের বৈশিষ্ট্য খুঁজে বের করতে ও কল করতে এবং
উত্তর পরীক্ষা করতে সাহায্য করে। এই পাঠের উদাহরণগুলোর জন্য আধুনিক প্রোটোকল মোড ব্যবহার করুন।

## আপনার বোঝাপড়া যাচাই করুন

1. টুলের তালিকা দেখালে Inspector কী দেখায়?
2. স্থানীয় টুল কল সফল হলেই কি প্রমাণ হয় যে দূরবর্তী ডেপ্লয়মেন্ট নিরাপদ?

টুলের তালিকায় সার্ভারের উপলভ্য টুলগুলো বর্ণনা করা হয়। সফল কলের মাধ্যমে আচরণ
যাচাই করা যায়, কিন্তু এতে দূরবর্তী ডেপ্লয়মেন্টের নিরাপত্তা প্রতিষ্ঠিত হয় না।

## এরপর কী

এগিয়ে যান [MCP নিরাপত্তা](../../02-Security/README.md)। এরপর অনুশীলন করুন
[সাধারণ প্রমাণীকরণ](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), এবং
[Microsoft Entra নিরাপত্তা](../../05-AdvancedTopics/mcp-security-entra/README.md).
এরপর ফিরে যান [পরীক্ষা](../08-testing/README.md) এবং
[ডেপ্লয়মেন্টে](../09-deployment/README.md).

---

## অতিরিক্ত রিসোর্স

- [MCP Inspector GitHub রিপোজিটরি](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - প্রোটোকল বার্তা](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->