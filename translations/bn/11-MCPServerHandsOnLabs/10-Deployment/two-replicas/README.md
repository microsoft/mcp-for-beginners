# দুটি বাস্তব রিপ্লিকায় একই কল চালান

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই ঐচ্ছিক পাঠে বিস্তৃত করা হয়েছে [ল্যাব ১০, ডিপ্লয়মেন্ট কৌশল](../README.md). আপনি শুরু করবেন
দুটি MCP সার্ভারকে আলাদা অপারেটিং-সিস্টেম প্রসেস হিসেবে চালিয়ে, তাদের সামনে একটি রাউন্ড-রবিন প্রক্সি
বসিয়ে এবং তাদের একটি শেয়ার করা স্টোর দেবেন। তারপর ইচ্ছাকৃতভাবে একটিকে
অচল করে দেখবেন, আপনার কলার তা টের পায় কি না।

এটিকে দুইজন কর্মচারী ও একটি র‍্যাকসহ কোট চেকের মতো ভাবুন। আপনার টিকিট নম্বরটি
কর্মচারীর স্মৃতিতে নয়, র‍্যাকে থাকে, তাই যেকোনো কর্মচারী আপনার
কোটটি এনে দিতে পারে। তবু কর্মচারী পরীক্ষা করে দেখেন টিকিটটি আপনারই কি না। একজন কর্মচারী
বিরতিতে গেলে অন্যজন একই র‍্যাক থেকে কাজ চালিয়ে যান।

স্থানীয় অংশের জন্য ৪৫–৬০ মিনিট রাখুন। Azure অংশটি ঐচ্ছিক।

## আপনি যা শিখবেন

- কেন 2026-07-28 সার্ভারের সেশন অ্যাফিনিটির প্রয়োজন নেই, এবং এর বদলে কী ব্যবহৃত হয়।
- সার্ভার-প্রদত্ত হ্যান্ডেল কীভাবে সেটি তৈরি করা কলারের সঙ্গে আবদ্ধ থাকে,
  প্রতিটি রিপ্লিকায়।
- রিপ্লিকা কমিট করার পর মারা গেলে কীভাবে নিরাপদে পুনরায় চেষ্টা করবেন: নতুন JSON-RPC
  `id`রিকোয়েস্ট আইডি, একই অ্যাপ্লিকেশন অপারেশন কী, এবং কোনো ডুপ্লিকেট পার্শ্বপ্রতিক্রিয়া নয়।
- কীভাবে একটি W3C `traceparent` ট্রেস `_meta` ভিন্ন
  রিপ্লিকার স্প্যানগুলোকে একত্রে যুক্ত করতে দেয়।
- কোল্ড ও ওয়ার্ম ল্যাটেন্সি, প্রতি রিপ্লিকায় কল এবং স্টোরের
  অপারেশন মাপার পর, সেই সংখ্যা দিয়ে একটি খরচের *আনুমানিক হিসাব*.
- কেন দীর্ঘ `subscriptions/listen` স্ট্রিম এবং সার্ভারলেসের সময়সীমা
  পরস্পরবিরোধী দিকে টানে।

## পূর্বশর্ত

- সম্পন্ন করুন [স্টেটলেস রিকোয়েস্ট এবং স্পষ্ট হ্যান্ডেল](../../../03-GettingStarted/17-stateless-core/README.md).
  এই ল্যাবে ইন-প্রসেস রিপ্লিকাগুলোকে বাস্তব প্রসেসে স্থানান্তর করা হবে।
- পড়ুন [সাবস্ক্রিপশন ও পরিবর্তন ইভেন্ট](../../../03-GettingStarted/19-subscriptions/README.md)
  এই ল্যাবের পরের তুলনামূলক সারণির জন্য।
- CPython 3.13.17 (কোর্সের লক্ষ্য সংস্করণ) এবং `mcp==2.3.0`। রেকর্ড করা রানগুলোতে
  Windows-এ CPython 3.13.14 ব্যবহার করা হয়েছে।
- স্থানীয় অংশের জন্য Docker, ক্লাউড অ্যাকাউন্ট, মডেল API বা কোনো পরিচয়পত্রের প্রয়োজন নেই।

## ফিক্সচারটি কীভাবে একসঙ্গে কাজ করে

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| ফাইল | ভূমিকা |
| --- | --- |
| `server.py` | একটি রিপ্লিকা। JSON রেসপন্সসহ স্টেটলেস Streamable HTTP `MCPServer` এবং টুল `create_basket`, `add_item`ও `view_basket`। বেয়ারার টোকেনকে একটি প্রিন্সিপালের সঙ্গে ম্যাপ করে, যোগ করে `x-replica` এবং `x-replica-pid` রেসপন্স হেডার, এবং প্রকাশ করে `/healthz`. |
| `balancer.py` | একটি ছোট রাউন্ড-রবিন রিভার্স প্রক্সি। এটি কখনো কোনো কলারকে একটি রিপ্লিকায় আটকে রাখে না। সংযোগ করতে না পারলে পরের রিপ্লিকায় চেষ্টা করে। রিকোয়েস্ট পাঠানোর পর কোনো রিপ্লিকা মারা গেলে এটি ফেরত দেয় `502` সহ `x-upstream-error: after-send`কারণ টুলটি কমিট হয়েছে কি না তা এটি জানতে পারে না। |
| `fleet.py` | এফেমেরাল লুপব্যাক পোর্টে দুই রিপ্লিকা ও ব্যালান্সার চালু করে, অপেক্ষা করে `/healthz` একটি ডেডলাইনের মধ্যে, এবং একটি রিপ্লিকাকে বন্ধ বা পুনরায় চালু করে। |
| `client.py` | দৃশ্যপট চালায়, প্রতিটি রিকোয়েস্ট কোন রিপ্লিকা পরিবেশন করেছে তা রেকর্ড করে, নিরাপদে পুনরায় চেষ্টা করে এবং পরিমাপগুলো দেখায়। |
| `cost_estimate.py` | পরিমাপ করা সংখ্যাগুলোকে লেবেলযুক্ত খরচের আনুমানিক হিসাবে রূপান্তর করে। |
| `test_two_replicas.py` | ইনভ্যারিয়েন্ট প্রমাণ করার জন্য সাতটি টেস্ট। |
| `Dockerfile`, `../infra/` | ঐচ্ছিক Azure Container Apps ডিপ্লয়মেন্ট। কোর্সের লেখকেরা এটি চালাননি। |

ব্যালান্সারটি ক্লায়েন্ট-সাইড রাউন্ড-রবিনের বদলে আলাদা প্রসেস। ক্লায়েন্ট-সাইড
লুপ নিজেই রিপ্লিকা বেছে নিতে পারত, কিন্তু তাতে আপনার ক্লায়েন্ট রিপ্লিকা সম্পর্কে জানত,
অথচ বাস্তব লোড ব্যালান্সার ঠিক এই তথ্যই আড়াল করে। প্রক্সি থাকলে
ক্লায়েন্ট একটি URL-ই দেখে, Azure-এ যেমন দেখত।

## চালান

রিপোজিটরির রুট থেকে:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS বা Linux-এ ব্যবহার করুন `python3` যদি `python` আপনার পাথে না থাকে।

### প্রত্যাশিত আউটপুট

প্রসেস আইডি, পোর্ট, ট্রেস আইডি এবং সময় প্রতিবার চালানোর সময় ভিন্ন হয়। রিপ্লিকার
শুরু হওয়ার ক্রমে প্রথমে `B`থাকতে পারে। এটি একটি রেকর্ড করা রান থেকে নেওয়া:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

প্রতিটি `[A#9:502 -> B#10:200]` ট্রেইলে প্রতিটি প্রচেষ্টার রিপ্লিকা, JSON-RPC `id`এবং
HTTP স্ট্যাটাস থাকে। বন্ধ করা প্রসেসের Windows এক্সিট কোড হলো
`1`। এক্সিট কোড `70` টেস্ট হুক থেকে আসে, যা রিপ্লিকা
কমিট করার পর ক্র্যাশ করায়।

## কেন সেশন অ্যাফিনিটির প্রয়োজন নেই

স্পেসিফিকেশন MCP-কে একটি স্টেটলেস প্রোটোকল হিসেবে নির্ধারণ করে।
[স্টেটলেসনেস](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
সার্ভারগুলো **করা উচিত নয়** যে ক্লায়েন্টকে একই সংযোগ বা
প্রসেস পুনর্ব্যবহার করতে হবে, এবং একাধিক রিকোয়েস্টজুড়ে থাকা অবস্থা **অবশ্যই** একটি সুস্পষ্ট
শনাক্তকারী দিয়ে উল্লেখ করতে হবে, যা ক্লায়েন্ট প্রতিটি রিকোয়েস্টে পাঠায়।
[Streamable HTTP ট্রান্সপোর্ট](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
প্রোটোকল-স্তরের সেশন সরিয়ে দিয়েছে, তাই রাউট করার জন্য কোনো `Mcp-Session-Id` সেশন আইডি নেই।

এতে আপনার কোডের জন্য দুটি কাজ থাকে:

1. **প্রসেসের বাইরে অবস্থা রাখুন.** দুটি রিপ্লিকাই একই SQLite ফাইল খোলে।
   প্রতিটি টুল কল নিজস্ব স্বল্পস্থায়ী ট্রানজ্যাকশন খোলে, এবং লেখার কাজে ব্যবহার করে
   `BEGIN IMMEDIATE`, যাতে দুটি প্রসেস কখনো অর্ধেক লেখা অদলবদল করে না।
2. **হ্যান্ডেলের প্রতিটি ব্যবহার অনুমোদন করুন.** `create_basket` একটি
   অনুমান করা কঠিন `basket_id`হ্যান্ডেল ফেরত দেয়, এবং স্টোরে সেটির মালিক প্রিন্সিপাল
   রেকর্ড করা থাকে। `view_basket` এবং `add_item` বাস্কেটটি খুঁজে দেখে *এবং* মালিককে। অন্য কারও বাস্কেটের ক্ষেত্রে bob
   একই `Basket unavailable` উত্তর পায়, যা কোনো অস্তিত্বহীন
   বাস্কেটের ক্ষেত্রেও পায়; ফলে ত্রুটির বার্তা নিশ্চিত করে না যে হ্যান্ডেলটি
   আসল।

যেহেতু দুটি কাজই কোড ও ডেটায় থাকে, Azure Container Apps-এ
[সেশন অ্যাফিনিটি](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ডিফল্ট অবস্থাতেই থাকে, `none`.

## রিপ্লিকাকে পুনরায় চালু করেও অবস্থা বজায় রাখুন

`fleet.kill("A")` রিপ্লিকা A-এর প্রসেস বন্ধ করে। ব্যালান্সারের সংযোগের চেষ্টা
ব্যর্থ হয়, তাই এটি রিকোয়েস্টটি B-তে পাঠায়, যা স্টোর থেকে বাস্কেটটি পড়ে।
`fleet.restart("A")` একটি নতুন প্রসেস, নতুন প্রসেস আইডি এবং নতুন
পোর্ট চালু করে, এবং ব্যালান্সারকে নতুন ঠিকানা জানানো হয়। এরপর পুনরায় চালু হওয়া A এমন একটি
বাস্কেট পরিবেশন করে, যার তৈরি হওয়া সে দেখেনি। এটাই স্কেল-আউটের বৈশিষ্ট্য: কোনো রিপ্লিকার
মালিকানায় কিছু থাকে না।

## ডুপ্লিকেট পার্শ্বপ্রতিক্রিয়া ছাড়া পুনরায় চেষ্টা করুন

বিপজ্জনক ব্যর্থতাটি হলো, কোনো রিপ্লিকা কমিট করার পর
উত্তর দেওয়ার আগেই মারা যায়। টেস্ট হুকটি ঠিক এমনটাই করে `cheese` কলের ক্ষেত্রে:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

দুটি নিয়মে পুনরায় চেষ্টা নিরাপদ হয়:

- **প্রতিটি প্রচেষ্টার জন্য নতুন JSON-RPC `id` রিকোয়েস্ট আইডি.** রিকোয়েস্ট আইডি `id` শুধু একটি রেসপন্সকে
  তার রিকোয়েস্টের সঙ্গে মেলায়। স্পেসিফিকেশনে বলা হয়েছে, প্রেরক যে রিকোয়েস্টগুলোর
  উত্তরের জন্য তখনও অপেক্ষা করছে, সেগুলোর যেকোনোটি থেকে এটি আলাদা হতে হবে; কাজটি
  ইতিমধ্যে সম্পন্ন হয়েছে কি না, সে বিষয়ে কিছু বলা নেই। SDK প্রতিটি প্রচেষ্টার জন্য `id` নতুন রিকোয়েস্ট আইডি বরাদ্দ করে, তাই ডুপ্লিকেট শনাক্ত করতে
  রিকোয়েস্ট আইডিটি `id` ব্যবহার করবেন না।
- **একই অভিপ্রায়ের জন্য একই অপারেশন কী.** `add_item` আবশ্যক করুন
  `create_basket` এবং `operation_key`একটি অপারেশন কী। স্টোরে প্রতিটি কী, প্রতি
  প্রিন্সিপাল অনুযায়ী, আর্গুমেন্টের ফিঙ্গারপ্রিন্ট ও ফলসহ, পরিবর্তনের একই
  ট্রানজ্যাকশনে সংরক্ষিত হয়। একই আর্গুমেন্ট দিয়ে পুনরায় চেষ্টা করলে
  সংরক্ষিত ফল `replayed: true`সহ ফেরত আসে। ভিন্ন *আর্গুমেন্ট* দিয়ে আবার চেষ্টা করলে তা
  প্রত্যাখ্যান করা হয় `Operation key already used for a different request`.

`client.py` পুনরায় চেষ্টা কেবল রিড-অনলি টুলে বা অপারেশন কীযুক্ত কলে করা হয়।
কী এবং বাস্কেটের মেয়াদ শেষ হয়, তাই স্টোরের আকার সীমাবদ্ধ থাকে।

## রিপ্লিকাগুলোর মধ্যে ট্রেস সমন্বয় করুন

স্পেসিফিকেশনটি সংরক্ষিত রেখেছে `traceparent`, `tracestate`হেডার, এবং `baggage` কী
W3C Trace Context-এর [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
জন্য। `client.py` পুরো `cheese`
অপারেশনের জন্য একটি ট্রেস আইডি এবং প্রতিটি প্রচেষ্টার জন্য একটি নতুন স্প্যান আইডি পাঠায়:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ব্যালান্সার পাঠানো ট্রেস আইডি লগ করে, এবং প্রতিটি রিপ্লিকা একটি JSON
`tool_call` লগ লাইন লেখে, যাতে থাকে `trace_id`, `parent_span_id`, `jsonrpc_id`এবং
`operation_key`। প্রত্যাশিত আউটপুটে, রিপ্লিকা A কমিট করা
প্রচেষ্টাটি লগ করেছে, আর রিপ্লিকা B একই ট্রেসের অধীনে রিপ্লে লগ করেছে
`ba68082fee58d280957fa593d06a6a0d`। ওই আইডি খুঁজলে দুটি স্প্যানই পাওয়া যাবে।
একটি ত্রুটিপূর্ণ `traceparent` উপেক্ষা করা হয়, এবং রিপ্লিকা একটি নতুন ট্রেস শুরু করে।

এই ল্যাবে OpenTelemetry স্প্যান এক্সপোর্ট না করে লগ লাইন লেখা হয়, তাই
কালেক্টর ছাড়াই সেগুলো পড়তে পারবেন। ফিল্ডের নামগুলো সেই নামের সঙ্গে মেলে, যা
একটি এক্সপোর্টার পাঠাত।

## ল্যাটেন্সি, কল এবং স্টোর অপারেশন মাপুন

ল্যাটেন্সি সারণিতে প্রতিটি রিপ্লিকা *প্রসেসের জন্য একটি করে সারি রয়েছে*, তাই পুনরায় চালু হওয়া একটি রিপ্লিকা
নতুন সারি পায়:

- **স্টার্টআপের সময়, মিলিসেকেন্ডে**: প্রসেস চালু করা থেকে স্বাস্থ্যকর অবস্থা পাওয়া পর্যন্ত `/healthz`.
- **কোল্ড সময়, মিলিসেকেন্ডে**: সেই প্রসেস পরিবেশন করা প্রথম MCP রিকোয়েস্ট।
- **ওয়ার্ম p50, মিলিসেকেন্ডে**: বাকি সময়গুলোর মধ্যমা।
- **রিকোয়েস্ট** এবং **স্টোর অপারেশন**: ক্লায়েন্ট ও প্রতিটি রিপ্লিকার মাধ্যমে গণনা করা
  রুট, এবং লগ লাইন। টেস্টগুলো যাচাই করে যে `/stats` তিনটির হিসাব
  মিলে যায়।

এগুলো একটি মেশিনে লুপব্যাক পরিমাপ। এগুলো দেখায় সময় কোথায় ব্যয় হয়,
যেমন ইন্টারপ্রেটার চালু হতে কত সময় লাগে; তবে এগুলো ক্লাউড ল্যাটেন্সি নয়। টেস্টগুলো
সময়ের সীমা নয়, ইনভ্যারিয়েন্ট যাচাই করে: দুটি রিপ্লিকাই সেবা দিয়েছে, এবং অবস্থা টিকে ছিল।

## পরিমাপ করা তথ্য থেকে খরচের হিসাব করুন

`cost_estimate.py` এটি একটি **আনুমানিক হিসাব**, যা প্রকৌশল-চর্চা হিসেবে চিহ্নিত। এটি
বিল, মূল্যতালিকা বা প্রোটোকলের আবশ্যকতা নয়:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

কোর্সে মূল্য দেওয়া নেই, কারণ সেগুলো বদলায় এবং অঞ্চল ও
মুদ্রাভেদে ভিন্ন হয়। কপি করুন `prices.example.json` কে `prices.json`এ, যুক্ত Azure মূল্যতালিকা থেকে একক
মূল্য পূরণ করুন, তারপর চালান:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

এই আনুমানিক হিসাবে vCPU ও মেমরির এমন মাপ ব্যবহার করা হয়েছে, যা মেলে `infra/main.bicep`এর সঙ্গে। এটি
মাসিক বিনামূল্যের বরাদ্দ বিয়োগ করে না, কারণ সেই বরাদ্দ আপনার সাবস্ক্রিপশনের প্রতিটি
অ্যাপের সঙ্গে ভাগ করা হয়। ব্যস্ত অ্যাপের ক্ষেত্রে সরলরৈখিক স্কেলিং কম্পিউটের খরচ বেশি দেখায়, আর
যখন `minReplicas` নিষ্ক্রিয় রিপ্লিকাগুলো চালু রাখে, তখন কম দেখায়; তাই ডিপ্লয় করলে বাস্তব সংখ্যার
সঙ্গে তুলনা করুন।

## দীর্ঘস্থায়ী স্ট্রিম বনাম হোস্টিং সীমা

সংক্ষিপ্ত টুল কল প্রায় যেকোনো হোস্টে চলে। একটি `subscriptions/listen` স্ট্রিম
আলাদা: এটি এমন একটিমাত্র রিকোয়েস্ট, যার রেসপন্স খোলা থাকে।

| প্রশ্ন | `subscriptions/listen` (প্রোটোকল) | Azure Container Apps | Azure Functions, HTTP ট্রিগার |
| --- | --- | --- | --- |
| একটি রিকোয়েস্ট কতক্ষণ চলতে পারে? | প্রোটোকলে কোনো সর্বোচ্চ সীমা নেই। ক্লায়েন্ট বাতিল না করা পর্যন্ত, সার্ভার শেষ না করা পর্যন্ত, অথবা ট্রান্সপোর্ট বন্ধ না হওয়া পর্যন্ত স্ট্রিম খোলা থাকে। | ইনগ্রেসের [রিকোয়েস্ট টাইমআউট ২৪০ সেকেন্ড](https://learn.microsoft.com/azure/container-apps/ingress-overview)। বিলযোগ্য ডেডিকেটেড ওয়ার্কলোড প্রোফাইলে চলা প্রিমিয়াম ইনগ্রেসে আরও রয়েছে [৪–৩০ মিনিটের নিষ্ক্রিয় রিকোয়েস্ট টাইমআউট](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ডিফল্ট ৪). | একটি HTTP-ট্রিগারযুক্ত ফাংশনকে অবশ্যই এর মধ্যে রেসপন্স দিতে হবে [২৩০ সেকেন্ডের](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) মধ্যে `502` ; এরপর কলার এই রেসপন্স পায়, যদিও ফাংশন চলতে থাকে। |
| পৃথক এক্সিকিউশন সীমা | কোনোটিই নেই। | প্রতি রিকোয়েস্টে ইনগ্রেস ছাড়া অন্য কোনো সীমা নেই। স্কেল-ইন হওয়া পর্যন্ত রিপ্লিকাগুলো চলে। | ফাংশনের টাইমআউট: Consumption-এ ডিফল্ট ৫ মিনিট, সর্বোচ্চ ১০ মিনিট। Flex Consumption, Premium এবং Dedicated-এ ডিফল্ট ৩০ মিনিট। |
| অপ্রত্যাশিতভাবে স্ট্রিম শেষ হলে কী হয়? | ট্রান্সপোর্ট [সম্পন্ন হওয়ার ফল ছাড়াই বন্ধ হয়ে যায়](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)। ক্লায়েন্ট পুনরায় সংযোগ করতে পারে, আবার পাঠাতে হবে `subscriptions/listen` এবং বর্তমান অবস্থা আনতে হবে, কারণ বাদ পড়া বিজ্ঞপ্তিগুলো পুনরায় পাঠানো হয় না। | একই প্রোটোকল নিয়ম। স্কেল-ইন বা নতুন রিভিশনেও খোলা স্ট্রিম শেষ হতে পারে। | একই প্রোটোকল নিয়ম, তবে এটি অনেক বেশি ঘটে। |
| এই ল্যাবের জন্য উপযোগিতা | ব্যবহৃত হয়নি। এই ল্যাবের টুলগুলো সংক্ষিপ্ত কল। | সংক্ষিপ্ত কলের জন্য উপযুক্ত। দীর্ঘ স্ট্রিমের জন্য পুনঃসংযোগ ও পুনরায় তথ্য আনার ক্লায়েন্ট দরকার। | সংক্ষিপ্ত কল চলে। দীর্ঘস্থায়ী লিসেন স্ট্রিম HTTP সীমার সঙ্গে মানানসই নয়। |

হোস্টিং সীমা প্ল্যাটফর্ম-নির্ধারিত তথ্য। ঘন ঘন পুনঃসংযোগ মেনে নেওয়া হবে কি না, তা
প্রকৌশল-চর্চার বিষয়, প্রোটোকলের আবশ্যকতা নয়। ২৪০-সেকেন্ডের
Container Apps সীমা ক্রমাগত ইভেন্ট পাঠানো স্ট্রিমকে কেটে দেয় কি না, তা এখানে
যাচাই করা হয়নি। নির্ভর করার আগে নিজের ডিপ্লয়মেন্টে পরীক্ষা করুন।

## ঐচ্ছিক: সীমিত বাজেটে Azure Container Apps-এ ডিপ্লয় করুন

> [!IMPORTANT]
> **যাচাই না-করা ডিপ্লয়মেন্ট.** কোর্সের লেখকেরা কম্পাইল ও লিন্ট করেছেন
> `infra/main.bicep` Bicep CLI 0.49.2 দিয়ে, কিন্তু ইমেজ বিল্ড করেননি বা
> এটি ডিপ্লয় করুন। ধাপগুলোতে বিলযোগ্য রিসোর্স তৈরি হয়: একটি Basic
> কনটেইনার রেজিস্ট্রি, একটি স্টোরেজ অ্যাকাউন্ট, একটি Log Analytics ওয়ার্কস্পেস এবং একটি
> কনটেইনার অ্যাপ। বাজেট সতর্কবার্তা পাঠায়, কিন্তু খরচ থামায় না, আর খরচের
> ডেটা আসতে 8–24 ঘণ্টা দেরি হতে পারে। কাজ শেষ হলে সবকিছু মুছে ফেলুন।

`infra/main.bicep` ডিপ্লয়মেন্টটি ছোট রাখে:

- `minReplicas: 0` ডিফল্টভাবে, তাই অ্যাপটি [শূন্যে স্কেল হয়](https://learn.microsoft.com/azure/container-apps/scale-app)
  এবং নিষ্ক্রিয় অবস্থায় ব্যবহারের জন্য কোনো চার্জ হয় না।
- `maxReplicas: 2`, টেমপ্লেটের অনুমোদিত সর্বোচ্চ সীমা।
- সেশন অ্যাফিনিটি `none`, একক রিভিশন মোড এবং প্রতি
  রেপ্লিকায় 0.25 vCPU ও 0.5 GiB।
- Log Analytics-এ দৈনিক ইনজেশন সীমা এবং 30 দিনের ডেটা ধরে রাখা।
- প্রকৃত খরচের 50% ও 90% এবং পূর্বাভাসকৃত খরচের 100%-এ সতর্কবার্তাসহ
  মাসিক বাজেট।
- ম্যানেজড আইডেন্টিটি ব্যবহার করে ইমেজটি টেনে আনা হয়, আর এলোমেলো বেয়ারার টোকেন পাস করা হয়
  সিক্রেট হিসেবে। সার্ভারটি লুপব্যাকের বাইরে থেকে চালু হতে অস্বীকার করে, যদি সেখানে সর্বজনীন ফিক্সচারের
  টোকেন থাকে।

> [!WARNING]
> টেমপ্লেটটি Azure Files শেয়ার থেকে SQLite ফাইল মাউন্ট করে। এতে
> এই অনুশীলনে পরিবর্তনশীল উপাদান থাকে মাত্র একটি, কিন্তু নেটওয়ার্ক ফাইল সিস্টেমে SQLite ব্যবহার
> শুধু কম কনকারেন্সির ক্ষেত্রেই নিরাপদ, প্রতি
> [SQLite-এর নিজস্ব নির্দেশনা](https://www.sqlite.org/useovernet.html)অনুযায়ী। বাস্তব
> ট্র্যাফিকের জন্য একই স্টোর কন্ট্র্যাক্ট একটি ম্যানেজড ডেটাবেসে রাখুন।

PowerShell 7 এবং Azure CLI দিয়ে ডিপ্লয় করুন। `az acr build` ইমেজটি তৈরি করে
Azure-এ, তাই আপনার Docker লাগবে না:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

স্ক্রিপ্টটি MCP URL প্রিন্ট করে এবং সেট করে `TWO_REPLICAS_TOKEN` এবং
`TWO_REPLICAS_BOB_TOKEN` আপনার PowerShell সেশনে, সেগুলো প্রিন্ট না করেই।

দুটি প্রস্তুত রেপ্লিকা পরিমাপ করতে, শুধু পরিমাপের সময় সর্বনিম্ন সীমা বাড়ান:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

কোল্ড স্টার্ট পরিমাপ করতে, অ্যাপটি শূন্যে স্কেল হওয়া পর্যন্ত অপেক্ষা করুন। স্কেল-ইন
কুলডাউনের পরে ঘটে, তাই যাচাই করুন
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
তারপর ক্লায়েন্টটি আবার চালান। এর প্রথম অনুরোধে রেপ্লিকা চালু হওয়ার সময়ও অন্তর্ভুক্ত থাকে।

রেপ্লিকার নাম আসে `CONTAINER_APP_REPLICA_NAME` এনভায়রনমেন্ট ভেরিয়েবল থেকে।
স্টোর অপারেশন ও ট্রেসের পারস্পরিক সম্পর্ক আসে
[Log Analytics-এর কনসোল লগ থেকে](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Azure পোর্টালে প্রকৃত খরচ পরিমাপ করুন: খুলুন **Cost Management** > **Cost
analysis**, স্কোপ হিসেবে আপনার রিসোর্স গ্রুপ নির্বাচন করুন, গ্রুপ করুন **Meter**, এবং ব্যবহার করুন
দৈনিক গ্র্যানুলারিটি। এর সঙ্গে আপনার `cost_estimate.py` আউটপুট তুলনা করুন এবং
আপনার অনুমান সমন্বয় করুন। ডেটা আসার জন্য এক দিন সময় দিন।

সবকিছু মুছে ফেলুন:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

দ্বিতীয় কমান্ডটি প্রিন্ট করে `false` মুছে ফেলার কাজ শেষ হলে।

## যাচাই করুন

থেকে টেস্টগুলো চালান `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

প্রত্যাশিত ফলাফল: `7 passed`. প্রতিটি টেস্ট নিজের জন্য এক জোড়া রেপ্লিকা চালু করে, তাই
টেস্ট স্যুট চালাতে এক-দুই মিনিট লাগে। যোগ করুন `-s` ল্যাটেন্সির টেবিল দেখতে।

| মানদণ্ড | পরীক্ষা |
| --- | --- |
| কলগুলো পালাক্রমে দুটি প্রসেসে যায়, এবং এক রেপ্লিকা থেকে নেওয়া হ্যান্ডেল অন্যটিতেও সেশন হেডার ছাড়া কাজ করে | `test_calls_alternate_and_handle_works_on_both_replicas` |
| অন্য একটি প্রিন্সিপালকে উভয় রেপ্লিকাতেই প্রত্যাখ্যান করা হয়, আর টোকেন ছাড়া অনুরোধ করলে `401` | `test_other_principal_is_denied_on_either_replica` |
| একটি হ্যান্ডেল তৈরি করা রেপ্লিকাটি বন্ধ করুন, অন্যটিতে কাজ চালিয়ে যান, সেটি পুনরায় চালু করুন এবং উভয়টিতে একই অবস্থা পড়ুন; bob-কে এখনও প্রত্যাখ্যান করা হয় | `test_recycling_a_replica_preserves_authorized_state` |
| কমিটের পরে ক্র্যাশ হলে নতুন JSON-RPC দিয়ে পুনরায় চেষ্টা করা হয় `id` এবং একই অপারেশন কী ব্যবহার করে, ফলে কোনো আইটেম নকল হয় না; ভিন্ন আর্গুমেন্টের জন্য কীটি পুনরায় ব্যবহার করলে তা প্রত্যাখ্যান করা হয় | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| একটি ট্রেস ID ব্যালান্সার ও উভয় রেপ্লিকাকে সংযুক্ত করে; একটি ত্রুটিপূর্ণ `traceparent` নতুন ট্রেস শুরু করে | `test_traceparent_correlates_spans_across_replicas` |
| কোল্ড ও ওয়ার্ম ল্যাটেন্সি, প্রতি রেপ্লিকায় অনুরোধ এবং স্টোর অপারেশন পরিমাপ করা হয়, তিনভাবে গণনা করা হয় এবং লেবেলযুক্ত অনুমানে ব্যবহার করা হয় | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| লুপব্যাকের বাইরে আবদ্ধ একটি রেপ্লিকা সর্বজনীন ফিক্সচার টোকেন প্রত্যাখ্যান করে | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

নিজেকে যাচাই করুন:

- কেন ব্যালান্সার সংযোগ ত্রুটির ক্ষেত্রে ফেইলওভার করতে পারে, কিন্তু অনুরোধটি পাঠানোর
  পরে পারে না?
- পুনরায় চেষ্টায় অপারেশন কী একই রেখে
  আইটেমটি বদলালে কী সমস্যা হবে?
- টেবিলের কোন সংখ্যাগুলো Azure-এ বদলাবে, আর কোনগুলো
  একই থাকবে?

## উৎস-সংক্রান্ত তথ্য

স্পেসিফিকেশন (2026-07-28):

- [স্টেটলেসনেস](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  এবং [`_meta` ট্রেস কনটেক্সট](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP ট্রান্সপোর্ট](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [সাবস্ক্রিপশন ও বাতিলকরণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([রিলিজ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, এবং `streamable_http_app()` সহ
  `stateless_http=True` এবং `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ক্লায়েন্টের `_meta`বহন করে, যার মধ্যে রয়েছে
  `traceparent`: `src/mcp/server/mcpserver/context.py` এবং
  `src/mcp/server/context.py`.
- প্রতি অনুরোধে একটি নতুন JSON-RPC `id` এরর `src/mcp/shared/jsonrpc_dispatcher.py`.
- একটি `502` ব্যালান্সার থেকে আসা `MCPError` কোডসহ `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure-এ, Microsoft Learn-এ:

- [ইনগ্রেস ওভারভিউ](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [সেশন অ্যাফিনিটি](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  এবং [এনভায়রনমেন্টের ইনগ্রেস সেটিংস](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [স্কেলিং নিয়ম ও রেপ্লিকার সীমা](https://learn.microsoft.com/azure/container-apps/scale-app),
  [হেলথ প্রোব](https://learn.microsoft.com/azure/container-apps/health-probes),
  এবং [Azure Files স্টোরেজ মাউন্ট](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [বিলিং ও বিনামূল্যের ক্রেডিট](https://learn.microsoft.com/azure/container-apps/billing)
  এবং [অন্তর্নির্মিত এনভায়রনমেন্ট ভেরিয়েবল](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions-এর টাইমআউট](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  এবং [HTTP ট্রিগারের সীমা](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [বাজেট তৈরি](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  এবং [Log Analytics-এর দৈনিক সীমা](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- মূল্য: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), এবং
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

কোর্সের লেখকেরা কম্পাইল ও লিন্ট করেছেন `infra/main.bicep` (Bicep CLI 0.49.2,
কোনো সতর্কবার্তা ছাড়াই) এবং পার্স করেছেন `infra/deploy.ps1` কোনো ত্রুটি ছাড়াই। যা যাচাই করা হয়নি: একটি
টেমপ্লেটের ডিপ্লয়মেন্ট, ইমেজ বিল্ড, ডিপ্লয়মেন্ট স্ক্রিপ্ট চালানো,
Azure Files-এ SQLite লকিং, বাজেট মুছে ফেলা, KQL কোয়েরি, প্রকৃত খরচ,
এবং Container Apps বা Functions দীর্ঘ `subscriptions/listen`
স্ট্রিমকে কীভাবে সামলায়।

## এরপর কী

ফিরে যান [ল্যাব 10, ডিপ্লয়মেন্ট কৌশল](../README.md), অথবা পড়ুন
[একটি স্টেটলেস MCP অ্যাপ্লিকেশন স্কেল করুন](../../../05-AdvancedTopics/mcp-scaling/README.md)
প্রোডাকশনের প্যাটার্ন সম্পর্কে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->