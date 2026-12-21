# MCP-এর মাধ্যমে রিয়েল-টাইম ডেটা প্রক্রিয়াকরণ

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

চালানো যায় এমন উদাহরণগুলোতে Python ব্যবহার করা হয়েছে **3.13.17** এবং `mcp` **2.3.0** থেকে
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ধাপ ৫ · উন্নত · আনুমানিক ৬০–১২০ মিনিট**, সেটআপ, ডাউনলোড,
এবং ক্লাউড প্রভিশনিং বাদে। সম্পন্ন করুন [Module 09](../../09-CaseStudy/README.md)
এবং প্রস্তুত করুন [স্থানীয় পরীক্ষার পরিবেশ](../README.md#run-and-validate).
একটি ব্রোকার হলো এমন একটি পরিষেবা, যা অ্যাপ্লিকেশনগুলোর মধ্যে ইভেন্ট গ্রহণ ও বিতরণ করে।
একটি Pulsar সাবস্ক্রিপশন নির্ধারণ করে কীভাবে কনজিউমাররা বার্তা ভাগ করে নেবে এবং সেগুলোর স্বীকৃতি দেবে।
সার্ভার-সেন্ট ইভেন্ট (SSE) হলো HTTP-এর মাধ্যমে সার্ভারের ইভেন্ট পাঠানোর একটি পদ্ধতি।

## শিক্ষার লক্ষ্য

- ব্রোকার ডেটা স্ট্রিমিং ও MCP প্রতিক্রিয়া স্ট্রিমিংয়ের পার্থক্য বোঝা।
- অনুরোধ-নির্দিষ্ট অগ্রগতি সহ নির্দিষ্ট সীমার ইভেন্ট ব্যাচ প্রক্রিয়া করা।
- ব্যাকপ্রেশার, বাতিলকরণ, ক্রমবিন্যাস ও পুনরায় চালানোর নীতি প্রয়োগ করা।
- টাস্ক হ্যান্ডেল, সাবস্ক্রিপশন এবং অনুরোধের অগ্রগতির মধ্যে বেছে নেওয়া, এবং
  প্রতিটির ব্যর্থতা থেকে পুনরুদ্ধার করা।
- Kafka/এর সঙ্গে ইন্টারঅপারেবল MCP এন্ডপয়েন্টের পেছনে Pulsar ইন্টিগ্রেশন নকশা করা।

## উদাহরণটি চালান

শুরু করুন `stream_observations` এ
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)। এটি ১–১০টি
সিন্থেটিক পর্যবেক্ষণ প্রক্রিয়া করে, প্রতিটির পরে অগ্রগতির প্রতিবেদন দেয় এবং চূড়ান্ত
কাঠামোবদ্ধ ফলাফল ফেরত দেয়। সিন্থেটিক মানগুলো স্পষ্ট ফিক্সচার, ব্রোকার ব্যর্থ হলে ব্যবহারের জন্য
প্রোডাকশন ফলব্যাক নয়।

থেকে `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

পরীক্ষাটি অফিসিয়াল SDK-এর মাধ্যমে কল করে, পর্যবেক্ষণের ক্রম ও
তিনটি অগ্রগতি আপডেট যাচাই করে এবং চূড়ান্ত `resultType: "complete"`.
ক্লায়েন্টের আউটপুটে তিনটি পর্যবেক্ষণসহ এমন একটি ফলাফল খুঁজুন, যার
ক্রমিক মান `0`, `1`এবং `2`। Python ইমপোর্ট ব্যর্থ হলে,
থেকে পরিবেশটি সক্রিয় করুন [মডিউল সেটআপ](../README.md#run-and-validate).
এই [কিউ অ্যাডাপ্টার](../../../../05-AdvancedTopics/samples/queue_transport.py) সীমাবদ্ধতা প্রদর্শন করে
এক-বার্তার কিউ এবং নির্ধারিত পরিবহন পরিষ্কারকরণ।

## তিন ধরনের স্ট্রিম

| স্ট্রিম | উদ্দেশ্য | স্থায়িত্ব |
| --- | --- | --- |
| ব্রোকার টপিক | টেকসই ইভেন্ট ও চেকপয়েন্ট | MCP থেকে স্বাধীন |
| টুলের প্রতিক্রিয়া/অগ্রগতি | একটি অপারেশনের কাজের প্রতিবেদন | সেই অনুরোধ |
| `subscriptions/listen` | ঐচ্ছিকভাবে সক্রিয় করা পরিবর্তনের বিজ্ঞপ্তি | একটি POST স্ট্রিম |

ইচ্ছামতো টেলিমেট্রিকে MCP রিসোর্স-পরিবর্তন বিজ্ঞপ্তি হিসেবে পাঠাবেন না, কিংবা
সাধারণ ব্রোকার সাবস্ক্রিপশন হিসেবে টুলের অনুরোধ অনির্দিষ্টকাল খোলা রাখবেন না। সীমাবদ্ধ
কুয়েরি, স্ন্যাপশট বা সার্ভার-তৈরি কার্সর হ্যান্ডেল প্রকাশ করুন, যা
অ্যাপ্লিকেশনের উপযোগী। হ্যান্ডেলের মেয়াদ শেষ হতে হবে, তা প্রত্যাহারযোগ্য হতে হবে এবং প্রতিবার ব্যবহারে অনুমোদন যাচাই করতে হবে।

MCP-তে সংযোগ-ব্যাপী কোনো ইনিশিয়ালাইজেশন বা প্রোটোকল সেশন নেই। একটি ভেঙে যাওয়া
প্রতিক্রিয়া স্ট্রিমে চলমান অনুরোধ হারিয়ে যায়; বর্তমান Streamable HTTP
SSE ইভেন্ট ID বা `Last-Event-ID`দিয়ে পুনরায় শুরু হয় না। একটি অ্যাপ্লিকেশন কার্সর
ইচ্ছাকৃতভাবে পুনরায় চালানো সমর্থন করতে পারে, কিন্তু এটি পরিবহন পুনরায় শুরু করার সুবিধা নয়।

## পরে আবার জিজ্ঞেস করুন, পরিবর্তন হলে আমাকে জানান, অথবা এর অগ্রগতি জানান

যখন কোনো ক্লায়েন্ট শুধু উত্তরের জন্য অপেক্ষা করতে পারে না, তখন সে তিনটির মধ্যে একটি
প্রশ্ন করছে। MCP 2026-07-28 প্রতিটি প্রশ্নের উত্তর দেয় আলাদা ব্যবস্থায়, এবং প্রতিটি
ব্যবস্থা আলাদাভাবে ব্যর্থ হয়। আপনি যে প্রশ্নটি করছেন, তার ভিত্তিতে বেছে নিন—
“স্ট্রিমিং” শব্দের ভিত্তিতে নয়:

| ধরন | MCP ব্যবস্থা | ব্যবহৃত স্ট্রিম | কে শুরু করে | ব্যর্থ হলে কী ঘটে | এরপর ক্লায়েন্ট কী করে | ল্যাব |
| --- | --- | --- | --- | --- | --- | --- |
| **পরে আবার জিজ্ঞেস করুন** | Tasks এক্সটেনশন, `io.modelcontextprotocol/tasks`। এটি একটি বেটা এক্সটেনশন, যা আপনি সক্রিয় করতে সম্মতি দেন; এটি মূল প্রোটোকলের অংশ নয়। একটি কল টাস্ক হ্যান্ডেল ফেরত দেয়; এরপর আপনি ব্যবহার করেন `tasks/get`, `tasks/update`, এবং `tasks/cancel`. | কোনো স্ট্রিম খোলা রাখা হয় না। প্রতিটি পোল হলো নিজস্ব প্রতিক্রিয়াসহ একটি সংক্ষিপ্ত অনুরোধ। | ক্লায়েন্ট এক্সটেনশনটি ঘোষণা করে। সার্ভার প্রতিটি অনুরোধের ক্ষেত্রে হ্যান্ডেল ফেরত দেবে কি না তা নির্ধারণ করে। | অন্য কোনো কলারের `tasks/get` হয়ে যায় `-32602`। একটি `tasks/cancel` টাস্ক চলমান থাকা অবস্থায় স্বীকৃত হয় `working`. | টাস্ক ID স্থায়ী স্টোরেজে রাখুন এবং `pollIntervalMs` চূড়ান্ত অবস্থায় না পৌঁছানো পর্যন্ত পোল করুন। | [Tasks ল্যাব](../mcp-tasks/README.md#run-the-lab) |
| **ক্যাটালগে পরিবর্তন হলে আমাকে জানান** | মূল `subscriptions/listen`—যেমন `toolsListChanged` অথবা `resourceSubscriptions`এর মতো ফিল্টার, একটি স্বীকৃতি এবং সাবস্ক্রিপশন ID-সহ ট্যাগ করা বিজ্ঞপ্তি। | লিসেন অনুরোধটির নিজস্ব দীর্ঘস্থায়ী প্রতিক্রিয়া স্ট্রিম। | ক্লায়েন্ট, তার চাওয়া বিজ্ঞপ্তির ধরনগুলোর নাম উল্লেখ করে। | স্ট্রিমটি কোনো `subscriptions/listen` ফলাফল ছাড়াই শেষ হয়। ক্লায়েন্ট সংযোগ বিচ্ছিন্ন থাকা অবস্থায় করা কোনো পরিবর্তন পুনরায় পাঠানো হয় না। | নতুন অনুরোধ ID দিয়ে আবার লিসেন করুন, নতুন স্বীকৃতির জন্য অপেক্ষা করুন, তারপর যেসব তথ্যের ওপর নির্ভর করেন সেগুলো আবার পড়ুন। | [সাবস্ক্রিপশন ল্যাব](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **এই অনুরোধের অগ্রগতি কেমন, তা আমাকে জানান** | মূল `notifications/progress`এর সঙ্গে মিলে যায়, `progressToken` যা অনুরোধটি পাঠিয়েছে `_meta`. | সেই একটি অনুরোধের প্রতিক্রিয়া স্ট্রিম। | ক্লায়েন্ট, একটি `progressToken`পাঠিয়ে। প্রতিবেদন দেবে কি না তা সার্ভার ঠিক করে। | ২-এর মধ্যে ২ অগ্রগতি পৌঁছানোর পর উত্তর হারিয়ে যায়। স্ট্রিম পুনরায় শুরু হয় না, উত্তরও আবার পাঠানো হয় না। | ফলাফল জানতে আবার পড়ুন, অথবা নতুন অনুরোধ ID-সহ নতুন অনুরোধ পাঠান। লেখার কাজের সঙ্গে একটি অপারেশন কী পাঠান। | [সাবস্ক্রিপশন ল্যাব, কল স্ট্রিম](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

আপনি এগুলো একসঙ্গেও ব্যবহার করতে পারেন। সাবস্ক্রিপশন ল্যাবে একটি লিসেন স্ট্রিম খোলা থাকে
এবং একই সময়ে অগ্রগতি জানানো একটি টুল কল করা হয়; ক্লায়েন্ট দুটিকে
আলাদা করে `subscriptionId` এবং `progressToken`.

### ট্রেস সংগ্রহ ও যাচাই করুন

নিচের প্রতিটি ব্যর্থতার ট্রেস ল্যাবগুলোর নিজস্ব সার্ভার কোড চালিয়ে পাওয়া,
হাতে লেখা উদাহরণ থেকে নয়। [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) চালায়
প্রতিটি পরিস্থিতি আলাদা Python প্রক্রিয়ায়, প্রতিটি বার্তা রেকর্ড করে এবং
একটি ব্যর্থতা ঘটায়। `05-AdvancedTopics/mcp-realtimestreaming/traces`থেকে

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` দুটি ল্যাব আবার চালায় এবং নতুন ক্যাপচারের সঙ্গে সংরক্ষিত
ফিক্সচারগুলোর তুলনা করে। এটি প্রিন্ট করে `Checked 3 fixtures: a fresh capture of each lab matches.`
স্ক্রিপ্টটি চালান, তবে `--check` ল্যাবে পরিবর্তন হলে ফিক্সচারগুলো নতুন করে লিখতে।
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) শুধু সংরক্ষিত ফিক্সচার পড়ে, তাই এর
নেটওয়ার্কের প্রয়োজন হয় না। এটি শেষ হয় `Ran 19 tests` এবং `OK`দিয়ে; প্রতিটি পরীক্ষা
যে দাবিটি যাচাই করে, তার নামে চিহ্নিত—যেমন
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

প্রতিটি উদ্ধৃত অংশ সংক্ষেপ করে প্রতি বার্তাকে এক লাইনে দেখানো হয়েছে:

- `->` ক্লায়েন্ট থেকে সার্ভার, `<-` সার্ভার থেকে ক্লায়েন্ট, এবং `XX` হলো সার্ভারের এমন একটি
  বার্তা, যা পরীক্ষার রিলে বাদ দিয়েছে।
- `#` লাইনগুলো দেখায় ক্লায়েন্ট অ্যাপ কী দেখেছে, অথবা ল্যাবের নেওয়া কোনো পদক্ষেপ।
- উদ্ধৃত অংশগুলোতে বাদ রয়েছে `jsonrpc`, প্রতি-অনুরোধের `_meta` (প্রোটোকল সংস্করণ,
  ক্লায়েন্টের তথ্য ও সক্ষমতা), ক্যাশের নির্দেশনা, TTL, টাস্কের টাইমস্ট্যাম্প,
  `isError: false`, বিষয়বস্তু `type`এবং কোনো রিসোর্সের `uri` ও `mimeType` পড়ার ফলাফলে। আরও বাদ রয়েছে
  এবং `server/discover` লেনদেনগুলো। এতে রাখা হয়েছে `tools/list`
  ও সাবস্ক্রিপশন ID। ফিক্সচারগুলোতে `progressToken` প্রতিটি বার্তা রয়েছে, আর
  প্রতিটি উদ্ধৃত অংশের লাইন সেগুলোর সঙ্গে মিলিয়ে যাচাই করে। `test_readme_excerpts_come_from_the_fixtures`
  এবং

### ব্যর্থতার ট্রেস: পরে আবার জিজ্ঞেস করুন

উৎস: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
থেকে ক্যাপচার করা [Python Tasks ল্যাব](../mcp-tasks/solution/python/README.md)
মেমরির মধ্যে Streamable HTTP-তে। প্রতিটি `->` ও `<-` জোড়ায় একটি POST এবং তার
HTTP প্রতিক্রিয়া রয়েছে। Alice ও Bob আলাদা ক্লায়েন্ট, তাদের নিজস্ব বেয়ারার
টোকেন আছে; তাই প্রত্যেকের অনুরোধ ID 1 থেকে শুরু হয়, আর `server/discover`. `<taskId>`
এলোমেলো টাস্ক ID-কে বদলে দেয়; ফিক্সচারে কখনো `Authorization`
হেডারটি রেকর্ড করা হয় না।

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**এতে যা দেখা যায়:** টাস্ক হ্যান্ডেল কোনো পরিচয়পত্র নয়, আর বাতিলের
স্বীকৃতিই কাজের সমাপ্তি নয়। Bob-কে প্রত্যাখ্যান করা হয়, আর Alice-এর টাস্ক
থাকে `working` পরবর্তী পোল পর্যন্ত, যেখানে দেখা যায় `cancelled`.

একটি `tasks/get` উত্তরে, `resultType: "complete"` উত্তরটিকেই বর্ণনা করে,
আর `status` টাস্কটিকে বর্ণনা করে। এই নিয়মগুলো এসেছে
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [টাস্ক বাতিলকরণ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “সফল হলে সার্ভার **অবশ্যই** একটি খালি
  ফলাফল দিয়ে অনুরোধটির স্বীকৃতি দিতে হবে।” টাস্কের পর্যবেক্ষণযোগ্য অবস্থা "**পারে** থেকে যেতে `working` (অথবা অন্য কোনো
  চূড়ান্ত নয় এমন অবস্থায়) স্বীকৃতির পরও।” “বাতিলকরণ
  **সহযোগিতামূলক**: অনুরোধটি অভিপ্রায় জানায়, আর সেটি
  কখন ও কীভাবে মানা হবে তা সার্ভার নির্ধারণ করে।”
- [নিরাপত্তা বিবেচনা](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “সার্ভারগুলোকে **অবশ্যই** প্রতিটি টাস্ক-সম্পর্কিত অনুরোধে প্রমাণীকরণ ও অনুমোদন যাচাই
  করতে হবে, যাতে ক্লায়েন্টের কোনো
  টাস্কে প্রবেশের অনুমতি আছে কি না নিশ্চিত করা যায়।”
- [টাস্ক পোলিং](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ক্লায়েন্টদের **উচিত** টাস্ক ID স্থায়ী স্টোরেজে সংরক্ষণ করা, যাতে পোলিং
  ক্র্যাশ বা পুনরায় চালুর পর আবার শুরু করা যায়।”

“অবৈধ বা অনস্তিত্বশীল `taskId`”-এর ক্ষেত্রে specification-এর
[প্রোটোকল ত্রুটি](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
বলে, “সার্ভারগুলোকে **অবশ্যই** এই ত্রুটিটি ফেরত দিতে হবে `tasks/get`”, অর্থাৎ `-32602`।
অন্য কোনো কলারের টাস্কের জন্য specification কোনো ত্রুটি নির্ধারণ করে না। একই
`-32602` ত্রুটি ফেরত দেওয়া
[ল্যাবের](../mcp-tasks/README.md#practice-in-this-lab)পদ্ধতি
; এতে কোনো কলার জানতে পারে না অন্য কারও টাস্ক আছে কি না। specification ক্লায়েন্টকে
কল করার পর পোলিং বন্ধ করারও সুযোগ দেয়। `tasks/cancel`ফলাফলটি গুরুত্বপূর্ণ হলে,
পোল করতে থাকুন: কাজটি তখনও শেষ হতে পারে `completed`.

### ব্যর্থতার ট্রেস: ক্যাটালগে পরিবর্তন হলে আমাকে জানান

উৎস:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
থেকে ক্যাপচার করা [সাবস্ক্রিপশন ল্যাব](../../03-GettingStarted/19-subscriptions/README.md)
অফিসিয়াল SDK-এর মেমরির ভেতরের স্ট্রিমে, যেগুলোতে
stdio-এর মতোই বার্তা থাকে। `A`, `writer`, এবং `B` একই সার্ভার ও
একই বোর্ডে তিনটি ক্লায়েন্ট সংযোগ। অনুরোধ ID-গুলো SDK-এর নিজস্ব, কিছুই আড়াল করা হয়নি।

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**এতে যা দেখা যায়:** নতুন লিসেন স্ট্রিম নতুন ID ও নতুন
স্বীকৃতি পায়, কিন্তু যে পরিবর্তনটি বাদ পড়েছিল তা পায় না। ক্লায়েন্ট জানতে পারে
`Missed during disconnect` বোর্ডটি আবার পড়েই; বোর্ডটি তখন
সংশোধন ০ থেকে সংশোধন ১-এ গিয়েছে।

এই নিয়মগুলো এসেছে
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
পাতা থেকে:

- [স্বীকৃতি](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “সার্ভারকে **অবশ্যই** পাঠাতে হবে `notifications/subscriptions/acknowledged` সাবস্ক্রিপশনের ID বহনকারী প্রথম বার্তা হিসেবে
  এর অধীনে `_meta` ধীরে বন্ধ হওয়া
  `io.modelcontextprotocol/subscriptionId`".
- [“যে পরিবহন সমাপ্তির ফলাফল ছাড়াই বন্ধ হয়, তা](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  অপ্রত্যাশিত সংযোগ বিচ্ছিন্ন হওয়ার ইঙ্গিত দেয়; ক্লায়েন্ট
  পারে এটিকে **উদ্দীপক হিসেবে** পুনঃসংযোগের
  বিবেচনা করতে।” stdio-তে, “ক্লায়েন্টকে **অবশ্যই** আবার পাঠাতে হবে `subscriptions/listen` সাবস্ক্রিপশনগুলো
  পুনঃপ্রতিষ্ঠা করতে—পুনঃসংযোগের পর সার্ভার কোনো সাবস্ক্রিপশন অবস্থা ধরে রাখে না।”
  নতুন স্ট্রিমে বাদ পড়া পরিবর্তনটি আবার পাঠানো হয় না, তাই

নতুন স্বীকৃতির পর আবার পড়লেই ক্লায়েন্ট হালনাগাদ অবস্থা পায়। ল্যাবটি একটি
রিসোর্সের আপডেটে সাবস্ক্রাইব করে।
আর `toolsListChanged`, `promptsListChanged`ফিল্টারগুলো একই লিসেন স্ট্রিম, স্বীকৃতি এবং
`resourcesListChanged` পুনরুদ্ধার প্রক্রিয়া ব্যবহার করে, তবে এই ট্রেসে সেগুলো পরীক্ষা করা হয়নি।
ব্যর্থতার ট্রেস: এই অনুরোধের অগ্রগতি কেমন, তা আমাকে জানান

### উৎস:

progress-request-status.json [থেকে ক্যাপচার করা](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
সাবস্ক্রিপশন ল্যাবের `import_tasks` এবং `add_task` টুলগুলো থেকে
একই মেমরির ভেতরের স্ট্রিমে। সংযোগ `C` এতে ইতিমধ্যে একটি লিসেন স্ট্রিম খোলা
`listen-1` রয়েছে। রিলে দুটি উত্তর বাদ দেয়: `import_tasks` এর পরের ফলাফল,
উভয় অগ্রগতি বিজ্ঞপ্তির পর, এবং একটি কী-যুক্ত `add_task`এর উত্তর। SDK-এর
এক-সেকেন্ডের টাইমআউট এরপর জানায় `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**এতে যা দেখা যায়:** অগ্রগতি ২-এর মধ্যে ২-এ পৌঁছেছিল, কিন্তু উত্তর আসেনি, তাই
প্রগতি ক্লায়েন্টকে জানিয়েছিল যে কাজ চলছিল, কিন্তু কীভাবে শেষ হয়েছে তা জানায়নি। ক্লায়েন্ট
ফলাফল জানতে ইমপোর্টের অবস্থা পড়ে দেখে, এবং একই অপারেশন কী দিয়ে লেখার অনুরোধটি নতুন অনুরোধ হিসেবে আবার পাঠায়
(৩ নয়, ID 4) যেটি সার্ভার দ্বিতীয়বার প্রয়োগ করে না
।

এই নিয়মগুলো স্পেসিফিকেশন থেকে এসেছে:

- [পরিবর্তন-তালিকা, বড় পরিবর্তন ৪](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "অনুরোধ-নির্ভর বিজ্ঞপ্তি, যেমন `notifications/progress` এবং
  `notifications/message` অনুরোধের রেসপন্স স্ট্রিমেই চলতে থাকে, যে
  অনুরোধের সঙ্গে সেগুলোর সম্পর্ক, সেই অনুরোধের `subscriptions/listen` স্ট্রিমে নয়"।
- [পরিবর্তন-তালিকা, বড় পরিবর্তন ৯](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "রেসপন্স স্ট্রিম ভেঙে গেলে চলমান অনুরোধটি হারিয়ে যায়; ক্লায়েন্টদের **অবশ্যই**
  নতুন request ID দিয়ে নতুন অনুরোধ হিসেবে সেটি আবার পাঠাতে হবে"।
- [প্রগতি](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "প্রগতির বিজ্ঞপ্তি **অবশ্যই** কাজ সম্পন্ন হওয়ার পর বন্ধ হতে হবে"।
- [বাতিলকরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio-তে, "ক্লায়েন্টকে **অবশ্যই** অনুরোধ ID উল্লেখ করে একটি `notifications/cancelled`
  বিজ্ঞপ্তি পাঠাতে হবে"। Streamable HTTP-তে, "
  SSE রেসপন্স স্ট্রিম বন্ধ করাই বাতিলকরণের সংকেত"।

stdio-র মতোই এই ইন-মেমরি স্ট্রিমগুলোতে, listen আপডেট ও প্রগতির
জন্য একই চ্যানেল ব্যবহৃত হয়; `subscriptionId` এবং `progressToken` এগুলো আলাদা রাখুন।
Streamable HTTP-তে, প্রগতি `tools/call` POST-এর নিজস্ব SSE
রেসপন্স স্ট্রিমে যেত। `-32001` এটি Python SDK-এর টাইমআউট কোড, স্পেসিফিকেশনের ত্রুটি নয়:
পরিবর্তন-তালিকা অনুযায়ী `-32000` এর মান `-32019` ইমপ্লিমেন্টেশনের ওপর নির্ভরশীল।
`operation_key` আর্গুমেন্টটি ল্যাবের প্রকৌশলগত চর্চা, প্রোটোকলের কোনো
বৈশিষ্ট্য নয়; দেখুন [নির্ভরযোগ্যতা সাইডকার](../../08-BestPractices/reliability-sidecars/README.md).

## কোনো টুলের পেছনে Kafka বা Pulsar সংযুক্ত করুন

সাধারণ MCP সার্ভারটিকে পাবলিক ইন্টারফেস হিসেবে রাখুন এবং অভ্যন্তরীণভাবে একটি broker
consumer ব্যবহার করুন। Kafka-র ক্ষেত্রে, topic/partition-এর অনুমোদন,
consumer-group-এর মালিকানা, offset commit এবং duplicate সামলানোর পদ্ধতি নির্ধারণ করুন। Pulsar-এর ক্ষেত্রে,
subscription type, acknowledgement, negative acknowledgement এবং
redelivery policy নির্ধারণ করুন। allowlist এড়াতে মডেল-প্রদত্ত topic বা subscription ব্যবহার করবেন না।
কোনো allowlist থেকে বেরিয়ে যেতে

অভ্যন্তরীণ queue-গুলোর আকার সীমিত রাখুন এবং সীমাহীন মেমরির বদলে backpressure ব্যবহার করুন।
deadline ও cancellation এগিয়ে দিন, এবং lifecycle
পরিষ্কারের সময় consumer বন্ধ করুন। প্রাপ্তির acknowledgement-কে সফল প্রক্রিয়াকরণের acknowledgement থেকে আলাদা রাখুন।
আপনার অ্যাপ্লিকেশনের invariant পূরণ হলেই কেবল নিরাপদ checkpoint নথিভুক্ত করুন।
MCP বা কোনো broker-ই স্বয়ংক্রিয়ভাবে side effect-কে exactly-once করে না।

IoT-এর ক্ষেত্রে event time ব্যবহার করুন এবং দেরিতে আসা reading মেনে নিন। আর্থিক বা কার্যক্রম-সংক্রান্ত
সিদ্ধান্তে কম latency-কে নির্ভুলতার সমতুল্য ভাববেন না; পুরোনো ডেটা ও
ক্রমের বাইরে আসা ডেটার জন্য নীতি নির্ধারণ করুন। অ্যানালিটিক্সের ক্ষেত্রে, replay/backfill workload-গুলোকে
interactive request থেকে আলাদা রাখুন এবং শেয়ার করা quota সুরক্ষিত রাখুন।

## পরীক্ষা ও প্রমাণের সীমাবদ্ধতা

সীমাবদ্ধ tool ইন্টারফেসটি রেখে, কৃত্রিম observation producer-এর বদলে আপনার নিয়ন্ত্রণাধীন broker ব্যবহার করুন।
duplicate ও ক্রমের বাইরে আসা event, consumer
ব্যর্থতা, মেয়াদোত্তীর্ণ cursor, cancellation এবং পূর্ণ অভ্যন্তরীণ queue পরীক্ষা করুন।
request latency-এর পাশাপাশি শুরু থেকে শেষ পর্যন্ত event-এর বয়সও পরিমাপ করুন।

স্থানীয় উদাহরণটি MCP boundary পরীক্ষা করে; এটি কার্যকর
Kafka/বা Pulsar সংযোগ, স্থায়ী replay, cloud deployment, throughput কিংবা একটি
সম্পূর্ণ event-processing platform প্রতিষ্ঠা করে না। provision করা broker দিয়ে সেগুলো পরীক্ষা করুন।

ব্যর্থতার trace-গুলোতে ইন-মেমরি transport ও একটি fake clock ব্যবহার করা হয়েছে। এগুলোতে দেখানো হয় না
বাস্তব নেটওয়ার্ক বিচ্ছিন্নতা, Streamable HTTP রেসপন্স স্ট্রিমে মাঝপথে ভেঙে যাওয়া
প্রগতির সময়, কিংবা C# Tasks ল্যাব।

## যাচাই ও পুনরালোচনা

একটি tool call-এর প্রগতি স্ট্রিম কি স্থায়ী broker subscription?
না। এটি ওই অনুরোধেরই অংশ; স্থায়ী replay ও checkpoint আলাদা
অ্যাপ্লিকেশন এবং broker-এর বিষয়। স্থানীয় উদাহরণটি সীমাবদ্ধ
কৃত্রিম batch প্রক্রিয়া করে, সরাসরি event নয়।

একটি সার্ভার আপনার `tasks/cancel`acknowledge করেছে। কাজ কি থেমে গেছে?
অবশ্যই নয়। Cancellation সহযোগিতামূলক, তাই ফলাফল গুরুত্বপূর্ণ হলে polling চালিয়ে যান। আর আপনার listen
স্ট্রিম বিচ্ছিন্ন হলে আবার listen করুন এবং নতুন করে পড়ুন: নতুন
স্ট্রিমে আপনি যা মিস করেছেন, তা আবার পাঠানো হবে না।

## এরপর কী

**পূর্ববর্তী:** [ওয়েব অনুসন্ধান](../web-search-mcp/README.md) ·
**পরবর্তী:** [রিয়েল-টাইম ওয়েব অনুসন্ধান](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->