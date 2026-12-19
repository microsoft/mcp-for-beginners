# Tasks এক্সটেনশন: promise নয়, task ফেরত দিন

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

কিছু টুল কল সম্পন্ন হতে ক্লায়েন্টের অপেক্ষা করা উচিত তার চেয়েও বেশি সময় নেয়। Tasks
এক্সটেনশনের সাহায্যে, একটি সার্ভার `tools/call` এর বদলে একটি task handle-সহ উত্তর দিতে পারে
একটি ফলাফল। আপনার ক্লায়েন্ট সেই handle সংরক্ষণ করে, সংযোগ বিচ্ছিন্ন করে এবং পরে আবার জিজ্ঞাসা করে।
পুনরায় চালু হওয়ার পরেও এটি জিজ্ঞাসা করতে পারে।

একটি task-কে কোট রাখার টিকিটের মতো ভাবুন। আপনি আপনার কোট জমা দিয়ে অপেক্ষা না করে একটি
টিকিট নেন। আপনি চলে যেতে পারেন, শুধু
টিকিটটি নিয়ে ফিরে এসে জিজ্ঞাসা করতে পারেন আপনার কোট তৈরি হয়েছে কি না। তবে টিকিটটি প্রমাণ করে না যে
কোটটি আপনার, তাই কর্মচারীকে এখনও যাচাই করতে হয় আপনি কে।

> [!IMPORTANT]
> Tasks একটি আনুষ্ঠানিক MCP **এক্সটেনশন,**, এটি মূল প্রোটোকলের অংশ নয়।
> [এক্সটেনশনগুলোর সংক্ষিপ্ত বিবরণে](https://modelcontextprotocol.io/extensions/overview)
> এটিকে **Beta**, Core-এ অন্তর্ভুক্তির পথে (বলা হয়েছে (যাচাই করা হয়েছে 2026-12-04; পৃষ্ঠাটিতে
> এই পর্যায়ের কোনো তারিখ)দেওয়া নেই)। ক্লায়েন্ট ও সার্ভার এটি কেবল
> একে অপরের সঙ্গে সমঝোতার পর ব্যবহার করে। Python SDK 2.3.0-এ Tasks-এর কোনো অন্তর্নির্মিত বাস্তবায়ন নেই।
> এতে রয়েছে শুধু 2025-11-25-এর পুরোনো পরীক্ষামূলক task ধরনগুলো। এই ল্যাব
> SDK-এর extension
> hooks ব্যবহার করে এক্সটেনশনের wire contract নিজেই `Extension` এবং `MethodBinding` সার্ভারে, আর `ClientExtension`
> এবং `ResultClaim` ক্লায়েন্টে বাস্তবায়ন করে।

## শিক্ষণীয় লক্ষ্য

- প্রতি অনুরোধে `io.modelcontextprotocol/tasks` opt in করুন, এবং দেখান যে
  যে ক্লায়েন্ট opt in করেনি, সার্ভার কখনো তার জন্য Tasks ব্যবহার করে না।
- একটি টুল থেকে আসা উভয় ধরনের ফল সামলান: তাৎক্ষণিক `CallToolResult` ফলাফল
  এবং `CreateTaskResult` সহ একটি `resultType: "task"`.
- একটি task handle সংরক্ষণ করুন, ক্লায়েন্ট ও সার্ভার পুনরায় চালু করুন এবং একই
  handle-টি সম্পূর্ণ হওয়া পর্যন্ত `tasks/get`.
- সার্ভারের প্রস্তাবিত `pollIntervalMs`মান মেনে চলুন, আর সার্ভার কোনো মান প্রস্তাব না করলে jitter-সহ backoff
  ব্যবহার করুন।
- চলমান task-এর ইনপুট অনুরোধের উত্তর দিন `tasks/update`.
- চূড়ান্ত ফলাফল ও ত্রুটি পড়ুন, এবং `tasks/cancel` -কে অনুরোধ
  হিসেবে বিবেচনা করুন, নিশ্চয়তা হিসেবে নয়।
- ভিন্ন কোনো কলারকে task handle দেবেন না।
- শুধু Tasks নয়, যেকোনো
  এক্সটেনশনে SEP-2133-এর সাধারণ extension negotiation নিয়ম প্রয়োগ করুন।

## পূর্বশর্ত

সম্পন্ন করুন [stateless requests](../../03-GettingStarted/17-stateless-core/README.md),
[multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md),
এবং [advanced protocol features](../mcp-protocol-features/README.md)।
multi round-trip পাঠে ব্যাখ্যা করা হয়েছে `inputRequests` এবং `inputResponses`, যা
Tasks-ও পুনরায় ব্যবহার করে।

| ভাষা | রানটাইম | নির্দিষ্ট SDK সংস্করণ | নির্দেশনা |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python সমাধান](solution/python/README.md) |

কোনো ক্লাউড রিসোর্স বা মডেলের পরিচয়পত্র প্রয়োজন নেই। ডেমোতে
stdio ট্রান্সপোর্ট ব্যবহার করা হয়। পরীক্ষাগুলোও Streamable HTTP-এর মাধ্যমে, মেমরিতে,
দুজন ডেমো কলারসহ সার্ভার চালায়। প্রায় ৬০–৭৫ মিনিট সময় রাখুন।

## কখন task ব্যবহার করবেন

বেশ কয়েকটি MCP বৈশিষ্ট্য "এতে অনেক সময় লাগবে" ধরনের পরিস্থিতি সামলায়। এগুলো ভিন্ন ভিন্ন
প্রশ্নের উত্তর দেয়।

| পদ্ধতি | যে প্রশ্নের উত্তর দেয় | কতক্ষণ স্থায়ী হয় |
| --- | --- | --- |
| অগ্রগতি বিজ্ঞপ্তি | "এই অনুরোধের অগ্রগতি কেমন?" | শুধু অনুরোধের response stream খোলা থাকা পর্যন্ত। দেখুন [advanced protocol features](../mcp-protocol-features/README.md#progress-and-cancellation). |
| সাবস্ক্রিপশন | "ক্যাটালগে পরিবর্তন হলে আমাকে জানাবেন।" | শুধু একটি `subscriptions/listen` stream খোলা থাকা পর্যন্ত। দেখুন [subscriptions](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "আমি পরে আবার জিজ্ঞাসা করব।" | সার্ভার task-এর অবস্থা ধরে রাখে, তাই সংযোগ বিচ্ছিন্ন হলেও TTL শেষ না হওয়া পর্যন্ত এটি টিকে থাকে। |
| Idempotency key বা operation key | "আপনি কি এটি আগেই করেছেন?" | আপনার অ্যাপ্লিকেশন এটি যতক্ষণ সংরক্ষণ করে। এটি অ্যাপ্লিকেশনের নকশাগত সিদ্ধান্ত, MCP বৈশিষ্ট্য নয়। |

একটি idempotency key পুনরায় চেষ্টা করা কলের কারণে কোনো পার্শ্বপ্রতিক্রিয়া আবার ঘটতে বাধা দেয়। কোনো টুলের ফেরত দেওয়া
টেক্সট হিসেবে থাকা job ID সাধারণ ফলাফলের কেবল বিষয়বস্তু। উভয়
ক্ষেত্রেই, সাধারণ MCP ক্লায়েন্ট ফলাফলের জন্য polling করতে পারে না, আর সার্ভার কখনো
ফেরত দেয় না `resultType: "task"`। Tasks-এর ক্ষেত্রে, প্রোটোকল নিজেই নির্ধারণ করে
handle, polling পদ্ধতি, ইনপুট বিনিময় এবং চূড়ান্ত অবস্থা—তাই
এক্সটেনশন সমর্থনকারী যেকোনো ক্লায়েন্ট task-টি অনুসরণ করতে পারে।

## একটি এক্সটেনশনের সঙ্গে সমঝোতা করুন

আপনি যে এক্সটেনশনই ব্যবহার করুন না কেন, সব এক্সটেনশনের নিয়ম একই।
[সংস্করণ নিয়ন্ত্রণের পৃষ্ঠা](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
বলছে:

- এক্সটেনশন শনাক্তকারী **অবশ্যই** নামকরণের `_meta` নিয়ম মানবে, যার মধ্যে থাকবে একটি
  বাধ্যতামূলক prefix। যেমন `tasks` একা বৈধ নয়।
- এক পক্ষ কোনো এক্সটেনশন সমর্থন করলেও অন্য পক্ষ না করলে, সমর্থনকারী
  পক্ষকে **অবশ্যই** মূল প্রোটোকলের আচরণে ফিরে যেতে হবে, অথবা
  উপযুক্ত ত্রুটিসহ অনুরোধটি প্রত্যাখ্যান করতে হবে।
- এক্সটেনশনগুলোর **উচিত** প্রত্যাশিত fallback আচরণ নথিভুক্ত করা।

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) আরও বলে যে
vendor prefix **উচিত** উল্টো ক্রমে লেখা domain name হওয়া, যেমন
`io.modelcontextprotocol` অথবা `com.example`। আনুষ্ঠানিক এক্সটেনশনগুলো
`io.modelcontextprotocol` prefix ব্যবহার করে।

2026-07-28 সংস্করণে কোনো handshake নেই, তাই প্রতি অনুরোধেই negotiation হয়।
ক্লায়েন্ট অনুরোধের `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

অধীনে সার্ভার একই শনাক্তকারী ঘোষণা করে `capabilities.extensions` এর
মধ্যে `server/discover` ফলাফলে। মানটি `{}` বোঝায় "সমর্থিত, কোনো সেটিংস নেই।"

এই ল্যাবে fallback এভাবে নথিভুক্ত করা হয়েছে:

| ক্লায়েন্ট Tasks ঘোষণা না করে কল করে... | সার্ভার... | কারণ |
| --- | --- | --- |
| `generate_report` | প্রতিবেদনটি সমলয়ভাবে চালায় এবং সাধারণ সম্পূর্ণ ফলাফল ফেরত দেয়। | মূল আচরণে ফিরে যাওয়া সম্ভব, তাই সার্ভারটি সুন্দরভাবে সীমিত সক্ষমতায় চলে। |
| `generate_report` সহ `require_approval: true` | ত্রুটি ফেরত দেয় `-32021` সহ `data.requiredCapabilities.extensions`. | চলমান অবস্থায় অনুমোদনের জন্য task প্রয়োজন, তাই সার্ভারকে অনুরোধটি প্রত্যাখ্যান করতে হবে। |
| `tasks/get`, `tasks/update`অথবা `tasks/cancel` | ত্রুটি ফেরত দেয় `-32021`. | Tasks স্পেসিফিকেশন অনুযায়ী, এক্সটেনশন ঘোষণা না করা ক্লায়েন্টদের জন্য এটি প্রয়োজন। |

SDK-ও prefix-এর নিয়ম কার্যকর করে। একটি `Extension` subclass সংজ্ঞায়িত করলে
prefix-বিহীন শনাক্তকারীসহ একটি `TypeError` ত্রুটি ঘটে, Python
ক্লাসটি পড়ার সঙ্গে সঙ্গেই।

## একটি task কীভাবে কাজ করে

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

একটি task সবসময় পাঁচটি অবস্থার একটিতে থাকে।

| অবস্থা | চূড়ান্ত | যা `tasks/get` অন্তর্ভুক্ত |
| --- | --- | --- |
| `working` | না | `pollIntervalMs` সার্ভার একটি মান প্রস্তাব করলে |
| `input_required` | না | `inputRequests`—সব অনিষ্পন্ন অনুরোধ ধরে রেখে |
| `completed` | হ্যাঁ | `result`—মূল অনুরোধের ফলাফল, এমনকি যদি তাতে `isError: true` |
| `failed` | হ্যাঁ | `error`—task শেষ করা JSON-RPC ত্রুটি |
| `cancelled` | হ্যাঁ | অতিরিক্ত কিছুই নয় |

## ল্যাবটি চালান

সেট আপ করুন [Python সমাধান](solution/python/README.md), তারপর এটি চালান
`solution/python`:

```powershell
python -W error client.py
```

ক্লায়েন্টটি stdio-র মাধ্যমে তিনটি পৃথক সার্ভার প্রক্রিয়া চালু করে। তিনটিই
একই SQLite ফাইল ব্যবহার করে। আপনি এ রকম আউটপুট দেখতে পাবেন:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| আউটপুট | এতে যা বোঝায় |
| --- | --- |
| `protocolVersion` | ক্লায়েন্ট ও সার্ভার 2026-07-28 ব্যবহার করেছে। |
| `withoutExtension` | opt in না করায় একই টুল সাধারণ ফলাফল দিয়েছে। কোনো task তৈরি হয়নি। |
| `approvalWithoutExtension` | task ছাড়া সম্পন্ন করা সম্ভব নয়—এমন একটি কল `-32021`. |
| `handle` | দিয়ে প্রত্যাখ্যাত হয়েছে। opt in করার পর সার্ভার একটি task handle ফেরত দিয়েছে। ক্লায়েন্ট সেটি সংরক্ষণ করে সংযোগ বিচ্ছিন্ন করেছে। |
| `input requested` | একটি নতুন ক্লায়েন্ট, নতুন সার্ভার প্রক্রিয়ার সঙ্গে যোগাযোগ করে, সংরক্ষিত handle-টি poll করে দেখেছে যে task-টির অনুমোদন প্রয়োজন। |
| `resumed` | অনুমোদনের পর task-টি একই প্রতিবেদন-লেখাসহ সম্পন্ন হয়েছে। |

### wire trace পড়ুন

Streamable HTTP-র মাধ্যমে চালানো একটি run সংরক্ষিত আছে
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
এতে আটটি বিনিময় দেখা যায়: `server/discover`, যে `tools/call` একটি
task ফেরত দেয়, চারটি `tasks/get` poll, একটি `tasks/update`, এবং চূড়ান্ত `tasks/get`.
প্রতিটি অনুরোধে থাকে `io.modelcontextprotocol/protocolVersion: 2026-07-28`
-এর `_meta`। Task ID-গুলোকে বদলে `<taskId>`দেওয়া হয়েছে। এখানে সেই poll-টি রয়েছে, যা খুঁজে পায়
ইনপুটের অপেক্ষায় থাকা task-টিকে:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

এই অংশে কয়েকটি ক্ষেত্র বাদ দেওয়া হয়েছে, যেমন `createdAt`, `ttlMs`,
elicitation-এর `requestedSchema`, এবং সার্ভারের `_meta`। লক্ষ করুন,
`tasks/get` result-এ ব্যবহার করা হয়েছে `resultType: "complete"`। শুধু `CreateTaskResult`
থেকে আসা `tools/call` ব্যবহার করে `"task"`.

কমিট করা trace যাচাই করতে চালান `python -W error wire_trace.py --check`
থেকে `solution/python`.

## নিয়মগুলো জানুন

এই নিয়মগুলো এসেছে
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
থেকে, যদি না সারণিতে অন্য কিছু বলা থাকে। কীওয়ার্ডগুলো স্পেসিফিকেশনের সঙ্গে হুবহু মেলে।

| নিয়ম | কীওয়ার্ড | ল্যাবে কোথায় দেখা যায় | উৎস |
| --- | --- | --- | --- |
| একটি সার্ভার ফেরত দেয় `CreateTaskResult` এমন ক্লায়েন্টকে, যে ওই অনুরোধে এক্সটেনশনটি অন্তর্ভুক্ত করেনি | **করতেই পারবে না** | `intercept_tool_call` আগে অনুরোধের ঘোষিত এক্সটেনশনগুলো যাচাই করে। | [সক্ষমতা আলোচনা][spec-negotiation] |
| একটি সার্ভার ফেরত দেয় `CreateTaskResult` প্রতি অনুরোধে নিজের বিবেচনায় | **পারতে পারে** | `word_count` সবসময় তাৎক্ষণিকভাবে উত্তর দেয়। `generate_report` একটি task ফেরত দেয়। | [সক্ষমতা আলোচনা][spec-negotiation] |
| ঘোষণা করা ক্লায়েন্ট উভয় ধরনের ফল সামলাতে প্রস্তুত থাকে: `CallToolResult` অথবা `CreateTaskResult` | **অবশ্যই** | `TasksClientExtension` দাবি করে `resultType: "task"`. | [সক্ষমতা আলোচনা][spec-negotiation] |
| task ছাড়া কোনো অনঘোষণাকারী ক্লায়েন্টকে সেবা দিতে অক্ষম সার্ভার ফেরত দেয় `-32021` এবং এক্সটেনশনটির নাম উল্লেখ করে | **অবশ্যই** | `require_approval` opt in না করলে | [সক্ষমতা আলোচনা][spec-negotiation] |
| `resultType` রয়েছে `"task"` -এর মধ্যে `CreateTaskResult` এবং অন্য কোনো ফলাফলে কখনোই নয় | **অবশ্যই**, **কখনোই করা যাবে না** | handle-এ ব্যবহার করা হয় `"task"`. `tasks/*` ফলাফলে ব্যবহার করা হয় `"complete"`. | [বহুরূপী ফলাফল][spec-polymorphic] |
| একটি সার্ভার ফেরত দেয় `CreateTaskResult` শুধু task স্থায়ীভাবে তৈরি হওয়ার পর | **কখনোই করা যাবে না** | handle ফেরত দেওয়ার আগে SQLite insert কমিট হয়। | [Task তৈরি][spec-creation] |
| ক্লায়েন্টরা মেনে চলে `pollIntervalMs`, যা task চলাকালে পরিবর্তিত হতে পারে | **উচিত**, **পারতে পারে** | `TaskClient.wait` সর্বশেষ ব্যবধান ব্যবহার করে: কাজ চলার সময় 250 ms, ইনপুটের অপেক্ষায় 1000 ms। | [Task polling][spec-polling] |
| ক্লায়েন্টরা task ID সংরক্ষণ করে, যাতে পুনরায় চালুর পর polling চালিয়ে যাওয়া যায় | **উচিত** | `save_handle` এবং `load_handle` | [Task polling][spec-polling] |
| এর জন্য `input_required`, `inputRequests` সব অনিষ্পন্ন অনুরোধ ধারণ করে | **অবশ্যই** | `tasks/get` ফেরত দেয় `approval-1` যতক্ষণ না এর উত্তর দেওয়া হয়। | [Task polling][spec-polling] |
| ক্লায়েন্টরা প্রতিটি `inputRequests` entry-কে সংশ্লিষ্ট স্বতন্ত্র অনুরোধের সমতুল্য হিসেবে বিবেচনা করে | **অবশ্যই** | ডিফল্ট উত্তর নীতি, `decline_all`, এমন কিছু প্রত্যাখ্যান করে যা কোনো ব্যক্তি পর্যালোচনা করেননি। | [Task update অনুরোধ][spec-update] |
| প্রতিটি `inputRequests` key task-এর পুরো জীবনকাল জুড়ে অনন্য | **অবশ্যই** | `approval-1` একবার পাঠানো হয়। ক্লায়েন্ট প্রতিটি key-এর উত্তর একবারই দেয়। | [Task update অনুরোধ][spec-update] |
| একটি সার্ভার স্বীকার করে `tasks/update` খালি ফলাফল দিয়ে, এবং যেসব কী-এর জন্য অপেক্ষা করা হচ্ছে না সেগুলো উপেক্ষা করে | **অবশ্যই**, **উচিত** | অজানা ও পুনরাবৃত্ত কী স্বীকার করা হয়, তবে এগুলোর কোনো প্রভাব নেই। | [টাস্ক আপডেটের অনুরোধ][spec-update] |
| বাতিলকরণে ব্যবহার করা হয় `tasks/cancel`কখনো নয় `notifications/cancelled` | **অবশ্যই করা যাবে না** | `TaskClient.cancel` | [টাস্ক বাতিলকরণ][spec-cancel] |
| বাতিলকরণের স্বীকৃতির পরে, স্ট্যাটাস `working` এ থাকতে পারে এবং এর শেষ অবস্থা হতে পারে `cancelled` | **পারে** | চলমান টাস্কটি পরবর্তী ধাপে থামে। সম্পন্ন টাস্কটি `completed`. | [টাস্ক বাতিলকরণ][spec-cancel] |
| `failed` কখনোই এমন টুল ফলাফলের জন্য ব্যবহার করা হয় না যার `isError: true`। ব্যর্থ টাস্কে থাকে `error`এবং থাকা উচিত `statusMessage` | **অবশ্যই করা যাবে না**, **অবশ্যই**, **উচিত** | প্রত্যাখ্যাত অনুমোদনের অবস্থা হলো `completed` সহ `isError`। রেন্ডারারের ত্রুটির অবস্থা হলো `failed` সহ `-32603`. | [টাস্ক সম্পাদনের ত্রুটি][spec-exec-errors] |
| Streamable HTTP-তে, ক্লায়েন্ট সেট করে `Mcp-Name` তে `params.taskId` এর জন্য `tasks/get`, `tasks/update`-এ, এবং `tasks/cancel` | **অবশ্যই** | অনুরোধের মডেলগুলো সেট করে `name_param = "taskId"`, তাই SDK হেডারটি পূরণ করে দেয়। | [রাউটিং হেডার][spec-routing] |
| অবৈধ বা অজানা `taskId` ফেরত দেয় `-32602` | **অবশ্যই** এর জন্য `tasks/get`, **উচিত** আপডেট ও বাতিলকরণের জন্য | তিনটি পদ্ধতিই ফেরত দেয় `-32602` "Failed to retrieve task: Task not found"। | [প্রোটোকল ত্রুটি][spec-protocol-errors] |
| যে ক্লায়েন্ট এক্সটেনশন ঘোষণা করেনি, সে যদি পাঠায় `tasks/get`, `tasks/update`, অথবা `tasks/cancel` পায় `-32021` | **অবশ্যই** | `_load` SDK-এর `require_client_extension`. | [প্রোটোকল ত্রুটি][spec-protocol-errors] |
| টাস্ক ID-তে যথেষ্ট এনট্রপি থাকে, তাই তৃতীয় পক্ষের পক্ষে সেগুলো অনুমান করা যায় না | **অবশ্যই** | `secrets.token_urlsafe(32)` | [নিরাপত্তা বিবেচনা][spec-security] |
| সার্ভার প্রতিটি টাস্ক অনুরোধের সত্যতা যাচাই করে এবং অনুমোদন দেয় | **অবশ্যই** | প্রতিটি টাস্ক তার মালিকের সঙ্গে সংরক্ষণ করা হয় এবং শুধু সেই মালিকের জন্যই লোড করা হয়। | [নিরাপত্তা বিবেচনা][spec-security] |
| TTL শেষ হওয়ার পরে, সার্ভার একটি টাস্ককে চিহ্নিত করতে পারে `failed` এবং সেটি মুছে দিতে পারে | **পারে** | ল্যাব মেয়াদোত্তীর্ণ টাস্কটি মুছে দিয়ে ফেরত দেয় `-32602` "Task has expired"। | [টাস্ক পোলিং][spec-polling] |
| HTTP-তে, সার্ভার এমন একটি `Mcp-Name` হেডার প্রত্যাখ্যান করে যা বডির সঙ্গে মেলে না; এর ফলে HTTP 400 ফেরত দেয় এবং `-32020` | **অবশ্যই** (কোর) | `check_routing_header` | [Streamable HTTP সার্ভার যাচাইকরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### এই ল্যাবের অনুশীলন

এই পছন্দগুলো স্পেকের বাধ্যতামূলক শর্ত নয়। এগুলো প্রকৌশলগত অনুশীলন, যা
ল্যাবটিকে আরও নিরাপদ বা অনুসরণ করা সহজ করে।

- **অন্য কোনো কলারের টাস্কের জন্য একই ত্রুটি.** স্পেক অনুযায়ী
  প্রতিটি টাস্ক অনুরোধে অনুমোদন যাচাই করতে হয়, তবে
  ভুল কলারের জন্য কোনো ত্রুটি নির্ধারণ করা নেই। ল্যাব একই `-32602` "Task not found" ত্রুটি ফেরত দেয়, যেমন
  অনুপস্থিত টাস্কের ক্ষেত্রে, যাতে কোনো কলার জানতে না পারে অন্য কারও টাস্ক
  আছে কি না।
- **জিটারসহ ব্যাকঅফ.** সার্ভার যখন একটি বিরতির সময় প্রস্তাব করে, ক্লায়েন্ট
  সেই সময়ের সঙ্গে সর্বোচ্চ ১০% এলোমেলো জিটার যোগ করে অপেক্ষা করে, যা অনেক
  ক্লায়েন্টের অনুরোধ ছড়িয়ে দেয়। কোনো প্রস্তাব না থাকলে, বিরতি ১ সেকেন্ড থেকে বাড়তে বাড়তে সর্বোচ্চ ৩০
  সেকেন্ড হয়।
- **`Mcp-Name` যাচাইকরণ `tasks/*`.** কোর হেডার টেবিলে তালিকাভুক্ত আছে
  `Mcp-Name` শুধু `tools/call`, `resources/read`এর জন্য, এবং `prompts/get`এর জন্য, এবং
  SDK শুধু সেই পদ্ধতিগুলোই যাচাই করে। Tasks স্পেক অনুযায়ী ক্লায়েন্টদের
  রাউটিংয়ের জন্য `Mcp-Name` পাঠাতে হয়, তাই ল্যাবে কোর সার্ভার যাচাইকরণের
  নিয়ম `tasks/*` এর ক্ষেত্রেও প্রয়োগ করা হয়, যাতে রাউটার ও সার্ভার কখনো মতবিরোধে না পড়ে
  কোন টাস্কের জন্য অনুরোধটি করা হয়েছে তা নিয়ে।
- **লেজি ওয়ার্কার.** সিমুলেট করা প্রতিবেদনটি প্রতিবার
  টাস্ক লোড হওয়ার সময় ঘড়ির ওপর ভিত্তি করে এক ধাপ এগোয়। এতে পরীক্ষাগুলো নির্ধারিত থাকে।
  বাস্তব সার্ভার ব্যাকগ্রাউন্ডে বা কোনো কিউতে কাজ চালায়।
- **SQLite স্টোরেজ.** টাস্কটি পুনরায় চালু হওয়ার পরও টিকে থাকে তা প্রমাণ করার জন্য SQLite যথেষ্ট।
  একাধিক সার্ভার ইনস্ট্যান্সসহ ডেপ্লয়মেন্টে শেয়ার করা স্টোরেজ দরকার,
  অথবা `Mcp-Name` টাস্কটি যে ইনস্ট্যান্সে আছে সেখানে রাউটিং করা দরকার।
- **stdio-তে স্থানীয় প্রিন্সিপাল.** stdio-তে কোনো প্রমাণীকরণ নেই, তাই প্রতিটি
  stdio টাস্ক স্থানীয় ব্যবহারকারীর অন্তর্ভুক্ত। HTTP-তে, টাস্কগুলো
  প্রমাণীকৃত কলারের অন্তর্ভুক্ত।
- **স্থির ডেমো টোকেন.** HTTP পরীক্ষায় গ্রহণ করা হয় `alice-token` এবং
  `bob-token`। বাস্তব সার্ভার অনুমোদন সার্ভার যে টোকেন
  দেয়, সেগুলো যাচাই করে।

> [!WARNING]
> টাস্ক ID থাকা মানেই কলার টাস্কটি দেখার অনুমতি পেয়েছে—এমন নয়। স্পেক
> সার্ভারকে তার সংরক্ষিত অবস্থার জন্য টাস্ক ID-কে বেয়ারার টোকেন হিসেবে বিবেচনা করতে দেয়, তবে
> তারপরও প্রতিটি টাস্ক অনুরোধে প্রমাণীকরণ ও অনুমোদন যাচাই
> করতে হয়। প্রতিটি টাস্ক সেটি তৈরি করা কলারের সঙ্গে যুক্ত করুন।

## সার্ভারটি বুঝে নিন

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) একটি এক্সটেনশন শ্রেণি নির্ধারণ করে।
`intercept_tool_call` SDK-এর স্বাভাবিক টুল হ্যান্ডলিংয়ের আগে চলে, তাই এটি
ফলাফলের ধরন বেছে নিতে পারে:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` নিবন্ধন করে `tasks/get`, `tasks/update`এবং `tasks/cancel` হিসেবে
`MethodBinding` অবজেক্ট, যা SDK শুধু প্রোটোকল সংস্করণ
2026-07-28-এ পরিবেশন করে। প্রতিটি টাস্ক পদ্ধতি একই ক্রমে টাস্ক লোড করে:

1. যাচাই করুন যে `Mcp-Name` মেলে `params.taskId` HTTP-তে।
2. এই অনুরোধে এক্সটেনশনটি ঘোষণা করা হয়েছে কি না যাচাই করুন।
3. শুধু মালিক কলারের জন্য টাস্কটি লোড করুন।
4. TTL শেষ হয়ে গেলে টাস্কটি মুছে দিয়ে একটি ত্রুটি ফেরত দিন।
5. বর্তমান সময় পর্যন্ত সিমুলেট করা কাজ এগিয়ে নিন।

`tasks/cancel` শুধু অভিপ্রায়টি নথিভুক্ত করে। চলমান টাস্কটি তার পরবর্তী
ধাপের সীমানায় থামে। ইনপুটের অপেক্ষায় থাকা টাস্কের কোনো কাজ চলমান থাকে না, তাই সেটি
তাৎক্ষণিকভাবে বাতিল হয়। ইতিমধ্যে শেষ হওয়া টাস্ক তার চূড়ান্ত অবস্থা বজায় রাখে।

ল্যাবটি `tasks/result` বা `tasks/list`বাস্তবায়ন করে না। এগুলো
পুরোনো পরীক্ষামূলক Tasks API-এর অংশ এবং এই এক্সটেনশনে নেই।

## ক্লায়েন্টটি বুঝে নিন

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) টাস্ক ব্যবহারের দুটি উপায় দেয়।

- **স্বচ্ছ.** `TasksClientExtension` এক্সটেনশন ঘোষণা করে এবং দাবি করে
  ফলাফল `resultType: "task"`. `Client.call_tool` তারপর আপনার জন্য টাস্কটি পোল করে
  এবং চূড়ান্ত `CallToolResult`ফেরত দেয়, তাই আপনার কোড দেখতে একই রকম
  থাকে, যেন টাস্ক ব্যবহার না করেই কল করা হয়েছে।
- **স্পষ্ট.** `session.call_tool(..., allow_claimed=True)` কাঁচা
  হ্যান্ডেল ফেরত দেয়। এটি সংরক্ষণ করুন, পরে এটি পাস করুন `TaskClient.wait`এতে, যা পোল করে, উত্তর দেয়
  প্রতিটি ইনপুট অনুরোধের একবার করে, এবং চূড়ান্ত অবস্থা ফেরত দেয়।

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` চূড়ান্ত টাস্ককে সেই ফলাফলে রূপান্তর করে যা `tools/call` ফেরত
দিত। এটি `MCPError` এর জন্য `failed` এবং `TaskCancelledError` এর জন্য
`cancelled`.

> [!NOTE]
> ডেমোটি ইনপুট অনুরোধ স্বয়ংক্রিয়ভাবে অনুমোদন করে, যাতে এটি
> আপনাকে ছাড়াই চলতে পারে। বাস্তব হোস্টে, সরাসরি
> অনুরোধের মতোই `elicitation/create` ব্যক্তিকে এলিসিটেশনটি দেখান। টাস্ক উচ্চতর আস্থার কোনো চ্যানেল নয়।

## আচরণ যাচাই করুন

থেকে [`solution/python`](solution/python/README.md)চালান, এতে ২১টি পরীক্ষা আছে
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

বেশির ভাগ পরীক্ষায় একটি নেতিবাচক ক্ষেত্রও যাচাই করা হয়, তাই
আচরণে ত্রুটি হলে সঠিক কারণেই সেগুলো ব্যর্থ হয়।

| পরীক্ষা | যা প্রমাণ করে |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | অপ্ট-ইন না থাকলে কলটি সম্পূর্ণ ফলাফল ফেরত দেয় এবং টাস্ক স্টোর খালি থাকে। একই কল অপ্ট-ইনসহ করলে একটি টাস্ক তৈরি হয়। |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`এবং `tasks/cancel` যে ক্লায়েন্ট এক্সটেনশন ঘোষণা করেনি, তাদের ক্ষেত্রে `-32021` ফেরত দেয় এবং এক্সটেনশনের নাম উল্লেখ করে। প্রত্যাখ্যাত বাতিলের কোনো প্রভাব নেই। |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | যে কল টাস্ক ছাড়া চালানো যায় না, তা প্রত্যাখ্যাত হয় এবং কোনো টাস্ক তৈরি হয় না। |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28-এ এক্সটেনশনটির ঘোষণা দেয়। উপসর্গবিহীন শনাক্তকারী প্রত্যাখ্যান করা হয়। |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | অপ্ট-ইন করা ক্লায়েন্ট তাৎক্ষণিক ফলাফল পায় `word_count` এবং একটি টাস্ক পায় `generate_report`। অবৈধ আর্গুমেন্টে টুল ত্রুটি ফেরত আসে, টাস্ক নয়। |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` একটি টাস্কের চূড়ান্ত ফলাফল ফেরত দেয়। |
| `test_task_survives_client_and_server_restart` | একই SQLite ফাইলে নতুন সার্ভার ও নতুন ক্লায়েন্ট সংরক্ষিত হ্যান্ডেল থেকে কাজ চালিয়ে সম্পন্ন করে। সংরক্ষিত হ্যান্ডেলে কোনো মালিক থাকে না। খালি স্টোরে "Task not found" ফেরত আসে। |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | জিটার বন্ধ রেখে এবং নকল ঘড়ি ব্যবহার করে, ক্লায়েন্ট প্রস্তাবিত বিরতিগুলো ঠিক ততক্ষণই অপেক্ষা করে (ইনপুটের অপেক্ষায় প্রথমে ২৫০ ms, তারপর ১০০০ ms)। প্রতিটি `tasks/*` অনুরোধে তার টাস্ক ID থাকে `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | অনুশীলন: জিটার শুধু সময় বাড়ায় এবং ১০%-এর নিচে থাকে। কোনো প্রস্তাব না থাকলে, বিরতি দ্বিগুণ হয়ে সর্বোচ্চ ৩০ সেকেন্ড হয়। |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ভুল বা অনুপস্থিত `Mcp-Name` HTTP 400 ফেরত দেয় এবং `-32020`। সঠিকটি টাস্ক ফেরত দেয়। |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` উত্তর দেয় `approval-1`এবং টাস্কটি আবার শুরু হয়ে সম্পন্ন হয়। অজানা ও পুনরাবৃত্ত কী উপেক্ষা করা হয়। |
| `test_declined_input_completes_with_tool_error_not_failed` | প্রত্যাখ্যাত অনুমোদনের শেষ অবস্থা হয় `completed` সহ `isError: true`, `failed`. |
| `test_completed_task_carries_the_tool_result` | নয়। |
| `test_failed_task_carries_the_json_rpc_error` | সম্পন্ন টাস্কে টুলের ফলাফল থাকে। চলমান টাস্কে এখনো কোনো ফলাফল থাকে না। `-32603` ব্যর্থ টাস্কে থাকে `final_result` এবং একটি স্ট্যাটাস বার্তা। |
| `test_cancel_is_intent_and_task_stops_at_next_step` | এটি সেই ত্রুটি উত্থাপন করে। `working`বাতিলকরণের স্বীকৃতির পরও টাস্কটি `cancelled` থাকে। এটি কেবল পরবর্তী ধাপের পরেই |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | হয়। `completed`সম্পন্ন টাস্ক বাতিল করলে সেটি |
| `test_different_principal_is_denied_the_handle` | থেকে যায়। ইনপুটের অপেক্ষায় থাকা টাস্ক তাৎক্ষণিকভাবে বাতিল হয়। |
| `test_unknown_and_expired_task_ids_are_invalid_params` | সঠিক টাস্ক ID থাকা অন্য কলার তিনটি টাস্ক পদ্ধতি থেকেই "Task not found" পায়। মালিকের টাস্কটি তবুও সম্পন্ন হয়। `-32602`অজানা ও মেয়াদোত্তীর্ণ টাস্ক ID ফেরত দেয় |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | , এবং মেয়াদোত্তীর্ণ টাস্ক মুছে ফেলা হয়। `Mcp-Name` কমিট করা ট্রেসে প্রতিটি অনুরোধে 2026-07-28 পাঠানো হয়েছে। ডাউনগ্রেড করা সংস্করণ বা অনুপস্থিত |
| `test_fresh_capture_matches_the_committed_trace` | শনাক্ত করা হয়। |
| `test_documented_client_resumes_in_new_processes` | `client.py` নতুন ক্যাপচারটি কমিট করা ট্রেসের সঙ্গে মেলে। |

## বাস্তব সাবপ্রসেসে চলে, আগে দেখানো প্রতিবেদনটি প্রিন্ট করে এবং এর স্টেট ডিরেক্টরি সরিয়ে দেয়।

| সমস্যা সমাধান | লক্ষণ |
| --- | --- |
| `-32021` কারণ ও সমাধান | "Client did not declare required extension" `io.modelcontextprotocol/tasks`অনুরোধে ঘোষণা করা হয়নি `extensions=[TasksClientExtension()]` । পাস করুন `Client`এতে |
| `-32602` । ঘোষণা প্রতিটি অনুরোধের জন্য আলাদা, তাই প্রতিটি টাস্ক অনুরোধে এটি অন্তর্ভুক্ত করতে হবে। | "Failed to retrieve task: Task not found" `--db` ID ভুল, টাস্কটি অন্য কলারের, অথবা সার্ভারটি অন্য |
| `-32602` ফাইল দিয়ে শুরু করা হয়েছে। | "Failed to retrieve task: Task has expired" |
| টাস্কের ১৫ মিনিটের TTL শেষ হয়েছে। নতুন টাস্ক শুরু করুন। `-32020` | `Mcp-Name` HTTP 400, যেখানে `params.taskId`মেলে না `client.py`. |
| `UnexpectedClaimedResult` | এবং `session.call_tool` থেকে টাস্ক অনুরোধের মডেল পাঠান, যা আপনার জন্য হেডার সেট করে। `allow_claimed=True`আপনি কল করেছেন `Client.call_tool`এমন টাস্ক ফলাফলে যার `allow_claimed=True` নেই। ব্যবহার করুন |
| `test_fresh_capture_matches_the_committed_trace` SDK আপগ্রেডের পর ব্যর্থ হয় | ট্রেসে SDK-এর ক্লায়েন্টের নাম ও সংস্করণ নথিভুক্ত থাকে। এটি দিয়ে পুনরায় তৈরি করুন `python -W error wire_trace.py` এবং পার্থক্য পর্যালোচনা করুন। |

## এটি কী প্রতিস্থাপন করে

2025-11-25-এর specification-এ একটি পরীক্ষামূলক
[টাস্কস ইউটিলিটি](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
মূল প্রোটোকলে ছিল। এতে ব্যবহার করা হতো একটি `task` অনুরোধের প্যারামিটার, একটি ব্লকিং
`tasks/result` মেথড, এবং `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) স্থানান্তরিত করেছে
টাস্কগুলোকে এই extension-এ নিয়ে এসে নকশাটিও পরিবর্তন করেছে:

- সার্ভার প্রতিটি অনুরোধের ক্ষেত্রে সিদ্ধান্ত নেয়, টাস্ক ফেরত দেবে কি না। ক্লায়েন্ট শুধু
  একটি সামলাতে পারবে বলে জানায়।
- `tasks/get` চূড়ান্ত ফলাফল সরাসরি ফেরত দেয়, তাই কোনো `tasks/result`.
- কোনো `tasks/list`নেই, তাই একজন কলকারী অন্য কারও
  টাস্ক খুঁজে পেতে পারে না।
- চলমান অবস্থায় ইনপুটের জন্য ব্যবহৃত হয় `inputRequests` এবং `tasks/update`—একই কাঠামো
  একাধিক রাউন্ড-ট্রিপের অনুরোধের মতো।

এই extension পরীক্ষামূলক সংস্করণের সঙ্গে wire-compatible নয়। পুরোনো
কপি করবেন না `tasks/result` বা `tasks/list` কোনো বর্তমান
বাস্তবায়নে। এই ল্যাবের সার্ভার দুটি মেথডেরই উত্তর দেয় `-32601` Method
not found দিয়ে।

এই ল্যাবটি
[উন্নত প্রোটোকল বৈশিষ্ট্যসমূহ](../mcp-protocol-features/README.md#logging-and-extensions),
-এর Tasks অনুচ্ছেদের হাতে-কলমে পরবর্তী ধাপ, যেখানে ইচ্ছাকৃতভাবে Tasks-এর কথা বলা হয়নি। অন্য Beta extension-এর জন্য দেখুন
[Beta extensionসমূহ](../mcp-beta-extensions/README.md).

## সীমাবদ্ধতা

এই অংশগুলো পরীক্ষা করা হয়নি। এগুলোকে **যাচাই না করা**.

- অন্যান্য ভাষা। এখানে শুধু Python সমাধানের নথিভুক্তি রয়েছে।
- বাস্তব OAuth, TLS এবং নেটওয়ার্ক লিসেনার। HTTP পরীক্ষায় ইন-মেমোরি
  ASGI ট্রান্সপোর্ট এবং নির্দিষ্ট ডেমো টোকেন ব্যবহার করা হয়েছে।
- `notifications/tasks` এর মাধ্যমে `subscriptions/listen`. একটি সার্ভার **MAY** পাঠাতে
  এভাবে টাস্কের অবস্থা, তবে এই ল্যাবে শুধু পোল করা হয়।
- এর চেয়ে দ্রুত পোল করা ক্লায়েন্টদের সার্ভার-সাইড রেট লিমিটিং
  `pollIntervalMs`.
- এর ভিত্তিতে রাউটিং `Mcp-Name` একাধিক সার্ভার ইনস্ট্যান্স জুড়ে।
- উক্ত `-32601` এর প্রতিক্রিয়াগুলো `tasks/result` এবং `tasks/list` যাচাই করা হয়েছে
  একটি ম্যানুয়াল অনুরোধ দিয়ে, কোনো পরীক্ষার মাধ্যমে নয়।

## উৎসের প্রামাণ্যতা

- [Tasks extension-এর সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/tasks/overview)
  এবং [extensionসমূহের সারসংক্ষেপ](https://modelcontextprotocol.io/extensions/overview),
  যেখানে Beta পর্যায়টি উল্লেখ করা হয়েছে। পর্যায়গুলো সংজ্ঞায়িত হয়েছে
  [SEP-3392-এ](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks specification এবং schema, যা নির্দিষ্ট করা আছে `modelcontextprotocol/ext-tasks`
  কমিটে `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  এবং
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  এবং [SEP-2133: Extensionসমূহ](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28-এর পৃষ্ঠাগুলো:
  [extension আলোচনা](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [ত্রুটি কোড](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  এবং [Streamable HTTP সার্ভার যাচাইকরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ইনস্টল করা wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` পরিচালনা),
  `mcp/server/request_state.py` (`authenticated_principal`)এবং
  `mcp_types/_types.py` (শুধু 2025-11-25-এর টাস্কের ধরনগুলো).

ফিরে যান [মডিউল শেখার পথে](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->