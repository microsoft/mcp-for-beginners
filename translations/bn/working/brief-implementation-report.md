# উৎপাদন-ফাঁক সংক্ষিপ্ত প্রতিবেদন: বাস্তবায়ন প্রতিবেদন

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**প্রতিবেদনের তারিখ:** 2026-12-05.
**সংক্ষিপ্ত প্রতিবেদন:** “MCP for Beginners: বর্তমান কোর্সে উৎপাদন-প্রস্তুতির ঘাটতি কোথায়”,
নিরীক্ষা করা হয়েছে `063e064` স্থিতিশীল সংশোধন 2026-07-28-এর বিপরীতে।
**শাখার ভিত্তি:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**পরিধি:** modules 00–12, মূল নথি ও CI-এর ইংরেজি উৎস। এর অধীনে কোনো ফাইল
`translations/` অথবা `translated_images/` সম্পাদনা করা হয়নি।

> [!NOTE]
> এই প্রতিবেদনটি এর মধ্যে থাকা খোলা-ফাঁকের বিবৃতিগুলোর স্থলাভিষিক্ত
> [2026-07-28-এর মাইগ্রেশন তালিকা](mcp-2026-07-28-migration.md) যেখানে দুটি
> একমত নয়। ওই তালিকাটি তারিখযুক্ত নিরীক্ষা-ইতিহাস হিসেবে অপরিবর্তিত রাখা হয়েছে।

## ফলাফল কীভাবে পড়বেন

**অনুপস্থিত client/server gate এখন বাস্তবায়িত.** পরিকল্পনার সঙ্গে সামঞ্জস্য
৫ ডিসেম্বরের পর্যালোচনায় দেখা গেছে, মূল gate-টি শুধু server পরীক্ষা করত। পরবর্তী কাজ
সব ৩২টি প্রয়োজনীয় upstream client পরিস্থিতি এবং একটি নেতিবাচক client যোগ করেছে,
এবং প্রমাণ সংরক্ষণ করেছে। শিক্ষণ-/fixture
নির্ণায়ক অনুযায়ী ৩৬টি ম্যাট্রিক্স সারিই OK; এটি উৎপাদন-প্রস্তুতির প্রত্যয়ন নয়। পাঁচটি আদর্শ
server ব্যর্থতা মেরামত করা হয়েছে; **২৯টি স্পষ্টভাবে
পাঠের পরিধিতে বাস্তবায়িত নয় বলে ভিত্তিমাত্রায় নথিভুক্ত**.

- **পরীক্ষিত** মানে, চেক-ইন করা একটি পরীক্ষা আচরণটি যাচাই করেছে এবং নিচের
  পরিবেশে উত্তীর্ণ হয়েছে।
- **শেখানো** মানে, পাঠে নিয়মটি ব্যাখ্যা করা হয়েছে, কিন্তু কোর্সের কোনো নমুনায় এর
  কার্যকর করার উপযোগী পৃষ্ঠতল নেই। কারণটি উল্লেখ করা হয়েছে।
- **যাচাই হয়নি** মানে, যে পরীক্ষা চালানো হয়নি, এবং তার কারণ।
- ফাঁক-ম্যাট্রিক্সে OK অবস্থা মানে সংক্ষিপ্ত প্রতিবেদনের সুপারিশকৃত পদক্ষেপটি
  সম্পন্ন হয়েছে এবং এর fixture বা পরীক্ষা উত্তীর্ণ হয়েছে। এটি কোর্সের প্রতিটি
  বাস্তবায়নকে প্রত্যয়িত করে না।

## পরিবেশ

| টুল | ব্যবহৃত সংস্করণ | রিপোজিটরির লক্ষ্য |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (বিল্ড মেশিনে উপলভ্য নয়; নির্দিষ্ট প্যাচে যাচাই হয়নি) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream সামঞ্জস্য-পরীক্ষা | `@modelcontextprotocol/conformance@0.2.0-alpha.12` এ `c37eec8` | দেখুন [সামঞ্জস্য-পরীক্ষার পিন](#open-decisions-and-defaults) |

সব স্থানীয় রান Windows 11-এ করা হয়েছে। প্যাকেজ পুনরুদ্ধারে একটি অভ্যন্তরীণ মিরর ব্যবহার করা হয়েছে, তাই
সর্বজনীন npm বা PyPI পুনরুদ্ধার যাচাই হয়নি।

উপরের স্থানীয় পরিবেশটি আলাদা
[পর্যবেক্ষিত GitHub Actions রানগুলো থেকে](#observed-github-actions)।
[তারিখযুক্ত দূরবর্তী পর্যবেক্ষণগুলো](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
একই Python client ব্যবহার করেছে, কোনো পরিচয়পত্র বা tool call ছাড়াই।

## ধারা ১০ পুনরুৎপাদন

| কমান্ড | ফলাফল |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | ৫টি পরীক্ষা OK, এর মধ্যে localhost/127.0.0.1 Origin গ্রহণ এবং বাহ্যিক-Origin প্রত্যাখ্যান অন্তর্ভুক্ত |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | ৫টি পরীক্ষা OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | ৮টি উত্তীর্ণ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | ১৮টি উত্তীর্ণ |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | ৬টি উত্তীর্ণ |

দূরবর্তী পর্যবেক্ষণের পরিবর্তনের পর ৫ ডিসেম্বর পাঁচটি কমান্ডই আবার চালানো হয়েছিল।
loopback-Origin পরিবর্তনের পর 3.17 protocol পরীক্ষা এবং উভয় upstream
server রান আবার করা হয়েছিল: পাঠের server-এ ২৯টি পরিচিত, ০টি অপ্রত্যাশিত এবং ০টি পুরোনো
ভিত্তিমাত্রার পরীক্ষা আছে; reference fixture-টি ভিত্তিমাত্রা ছাড়াই প্রয়োজনীয় ৩৭টি পরিস্থিতিতেই উত্তীর্ণ
হয়েছে। বর্ধিত মাইগ্রেশন স্যুটটি আলাদাভাবে **২৫টি পরীক্ষা,
২১টি সাবটেস্ট**; উত্তীর্ণ হয়েছে; এর পাঁচটি পর্যবেক্ষণ পরীক্ষা শুধু loopback বা স্থির করা frame ব্যবহার করে।

3.18 HTTP readiness probe এখন প্রথমবার ঠান্ডা অবস্থায় চলার সময় আর timeout হয় না। সংশোধনটি
রয়েছে [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
কোনো assertion দুর্বল করা হয়নি।

### নমুনা CI এবং ভাষাভিত্তিক স্যুট

নমুনা runner হলো [`samples_ci.py`](../../../.github/scripts/samples_ci.py), যা চালিত হয়
দিয়ে [`samples.json`](../../../.github/samples.json). এর নিজস্ব unit পরীক্ষা উত্তীর্ণ (৫৫টি OK,
এর মধ্যে দূরবর্তী capture বদলালে offline migration suite বেছে নেওয়াও রয়েছে).
এগুলো প্রতিটি স্যুটের ফলাফল, পুরো কোর্সের উত্তীর্ণতার হার নয়।

| ইকোসিস্টেম | ফলাফল | চালানো হয়নি, কারণ |
| --- | --- | --- |
| npm (TypeScript) | উত্তীর্ণ | কোনোটিই নেই |
| pip (Python) | উত্তীর্ণ | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` যাচাই হয়নি (AI Toolkit host দরকার). Module 05-এর স্যুট কমান্ড উত্তীর্ণ (৩৩টি উত্তীর্ণ)হয়েছে, কিন্তু মিরর পিছিয়ে থাকায় এর CI ইনস্টল যাচাই হয়নি `openai==3.61.0`, এটি upstream Dependabot-এর একটি পিন |
| NuGet (.NET) | উত্তীর্ণ | কোনোটিই নেই |
| Maven (Java) | উত্তীর্ণ | কোনোটিই নেই |
| Cargo (Rust) | উত্তীর্ণ | `03-llm-client` এবং `06-http-streaming` HTTP server-এর জন্য একটি C compiler প্রয়োজন `ring`/`aws-lc-sys`; এই মেশিনে যাচাই হয়নি |
| Upstream সামঞ্জস্য-পরীক্ষা | পরবর্তী স্থানীয় রানে: ৩২টি প্রয়োজনীয় client পরিস্থিতি উত্তীর্ণ (৪০২টি পরীক্ষা); ৩৭টি প্রয়োজনীয় fixture-server পরিস্থিতি উত্তীর্ণ; উভয় নেতিবাচক নিয়ন্ত্রণ প্রত্যাশামতো ব্যর্থ; আদর্শ server-এ ২৯টি পরিচিত, ০টি অপ্রত্যাশিত, ০টি পুরোনো ব্যর্থতা | আগের GitHub Actions `def2bac38` শুধু server যাচাই করেছে এবং আদর্শ ব্যর্থতা ছিল ৩৪টি; এটি পরবর্তী কাজের প্রত্যয়ন নয় |

একটি খালি `pytest` ভেতরে `05-AdvancedTopics` ল্যাবের ফোল্ডারগুলো সংগ্রহ করত
পুনরাবৃত্তভাবে, যেখানে `client.py` এবং `server.py` নামের সংঘাত হয়।
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) এখন এর সীমা নির্ধারণ করে
module suite-এ, CI কমান্ডের সঙ্গে মিল রেখে। ল্যাবগুলোর নিজস্ব
`unittest` কমান্ড রয়েছে।

### পর্যবেক্ষিত GitHub Actions

সেই [সামঞ্জস্য-পরীক্ষার রান](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
সফলভাবে সম্পন্ন হয়েছে **2026-12-05 তারিখে 01:58:02 UTC-তে** এর জন্য
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. এর লগে দেখা যায়:

- আদর্শ server: ভিত্তিমাত্রায় নথিভুক্ত ৩৪টি পরিচিত ব্যর্থতা, ০টি অপ্রত্যাশিত, ০টি পুরোনো।
- Fixture server: কোনো প্রয়োজনীয় পরীক্ষা ব্যর্থ হয়নি।
- নেতিবাচক fixture: ঠিক প্রত্যাশিত তিনটি সংস্করণ-পরীক্ষায় exit 1।

একই [নমুনা CI রান](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
সেই একই সংশোধনের জন্য সফলভাবে সম্পন্ন হয়েছে **2026-12-05 তারিখে 02:08:12 UTC-তে**:
সব **৫৮টি job** সফল হয়েছে (নির্বাচনসহ ৫৭টি নমুনা job). এর মধ্যে রয়েছে
TypeScript auth পরীক্ষা, wire driver, Python/.NET contract এবং Java/Rust suite।
workflow-টি চলেছিল `ubuntu-24.04`; 3.20 পাঠের পাঁচটি ভাষাভিত্তিক job, যার মধ্যে রয়েছে
নতুন offline দূরবর্তী-পর্যবেক্ষণ পরীক্ষা, উত্তীর্ণ হয়েছে। এগুলো workflow-job-এর
ফলাফল, পুরো কোর্সের পরীক্ষার উত্তীর্ণতার হার নয়।

এই রানগুলো আগের প্রমাণের স্থলাভিষিক্ত `da9ffd081`, প্রতিবেদনের
পূর্ববর্তী Linux-যাচাই-মুলতুবি সতর্কতাসহ। এগুলো কেবল উল্লেখিত সংশোধনের প্রমাণ দেয়;
কিউতে থাকা কোনো job বা আগের সংশোধনের সাফল্য নতুন commit-কে প্রত্যয়িত করে না।

### সামঞ্জস্য-পরীক্ষার পরবর্তী কাজ, ৫ ডিসেম্বর

নতুন [client gate](../.github/conformance/README.md#sdk-client-and-negative-client)
এ কোনো ব্যর্থতার ভিত্তিমাত্রা নেই। প্রয়োজনীয় ৩২টি পরিস্থিতিই উত্তীর্ণ, যার মধ্যে রয়েছে
issuer-নেতিবাচক পরিস্থিতি, scope step-up, metadata, header mirroring এবং MRTR।
আরও সাতটি তথ্যভিত্তিক পরিস্থিতি এই
driver-এ স্পষ্টভাবে অসমর্থিত; upstream ব্যর্থতাগুলো আলাদাভাবে সংরক্ষিত।

metadata অনুপস্থিত থাকলে client ব্যর্থ হয় শুধু
`request-metadata:sep-2575-client-populates-meta`। সাতটি runner পরীক্ষা অনুপস্থিত ফলাফল, অপ্রত্যাশিত সাফল্য এবং ভুল ব্যর্থতা যাচাই করে। দুটি বাস্তব-gateway পরীক্ষা
মেরামত করা subscription stream এবং identity metadata যাচাই করে। §10-এর পাঁচটি
কমান্ডের সবকটিতে পরিবর্তনের পরও নথিভুক্ত উত্তীর্ণতার সংখ্যা অক্ষুণ্ণ রয়েছে।
বাফার করা listen

প্রতিক্রিয়া মেরামত, replica version metadata যোগ এবং 3.17 HTTP ভাষাভিত্তিক port-এ
শুধু loopback-Origin অনুমোদনের পর আদর্শ ভিত্তিমাত্রা ৩৪ থেকে কমে ২৯ হয়েছে।
প্রতিটি বাকি এন্ট্রিকে চিহ্নিত করা হয়েছে
; `not implemented in lesson scope`দুই-tool basket নমুনায় ওই upstream fixture সক্ষমতাগুলো নেই।
আলাদাভাবে, সম্পূর্ণ reference fixture ভিত্তিমাত্রা ছাড়াই প্রয়োজনীয় server-এর ৩৭টি পরিস্থিতিতেই উত্তীর্ণ।
এই fixture ফলাফল পাঠের নমুনাকে প্রত্যয়িত করে না।
পিন করা

client mock-এর জন্য স্পষ্টভাবে `json-schema-ref-no-deref` নির্বাচিত পুরোনো lifecycle প্রয়োজন। এর উত্তীর্ণতা প্রমাণ করে নিরাপদ
পরিচালনা, জুলাইয়ের wire `$ref` সমর্থন নয়। driver তার অন্যান্য wire প্রমাণের সঙ্গে এই ব্যতিক্রমটিও নথিভুক্ত করে।
হালনাগাদ ফাঁক-ম্যাট্রিক্স

## প্রতিটি সারিতে সংশ্লিষ্ট ক্ষেত্রের জন্য সংক্ষিপ্ত প্রতিবেদনের ভাষা অপরিবর্তিত রাখা হয়েছে। প্রতিবেদনের লাইন নম্বরগুলো

নিরীক্ষিত commit-কে নির্দেশ করে।
স্পেসিফিকেশনের ক্ষেত্র

| আগে | এখন | প্রমাণ | অবশিষ্ট ঘাটতি বা বাধা | আধুনিক request envelope এবং সংস্করণ-ত্রুটি |
| --- | --- | --- | --- | --- |
| OK | OK | এতে টীকা-সহ envelope | প্রথম server-এ [পরীক্ষা](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) রয়েছে `-32022` কোনোটিই নেই `supported`/`requested` | Client-কে কি আগে খুঁজে বের করতে হবে? |
| ভুল | OK | Inspector | [এখন বলে “এই client-ই আগে খুঁজে বের করে” এবং দুটি বৈধ প্রথম request দেখায়;](../03-GettingStarted/13-mcp-inspector/README.md) পাঁচটি ভাষায় প্রথম আধুনিক request হিসেবে পাঠায় [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) কোনোটিই নেই `tools/list` পরিচয়-ক্ষেত্র বনাম authentication | অসামঞ্জস্যপূর্ণ |
| OK | Security | এবং | [Core Concepts](../02-Security/README.md) একমত: পরিচয় একটি SHOULD এবং নমুনার রীতি। [কোনোটিই নেই](../01-CoreConcepts/README.md) Stdio সামঞ্জস্য এবং fallback [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | অগভীর |
| OK | পাঠ 3.20-এ স্থির করা peer | ২৫টি পরীক্ষা, দূরবর্তী-পর্যবেক্ষণ সুরক্ষাসহ | এবং TypeScript, C [, Rust ও Java port। অনুমতি-সংক্রান্ত ত্রুটিগুলো fallback থেকে আলাদা রাখা হয়েছে](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (দূরবর্তী পর্যবেক্ষণ hosted July সমর্থনের প্রত্যয়ন নয়) কোনো session নেই; server-প্রদত্ত handle#OK | OK |
| এর “Claim ticket” বর্ণনা | ; caller A-এর handle, caller B-কে প্রত্যাখ্যান করা হয় | কোনোটিই নেই | প্রয়োজনীয় HTTP header এবং অপ্রচলিত GET [3.17](../03-GettingStarted/17-stateless-core/README.md)OK [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | OK |
| নেতিবাচক header পরিস্থিতি পুনর্ব্যবহৃত হয়েছে | এতে | কোনোটিই নেই | কাস্টম parameter mirroring এবং gateway নীতি [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)অগভীর `test_tools_list_without_mcp_name_passes` | OK |
| Gateway lab | : টীকা-যুক্ত, গোপন নয় এমন | , বৈধ | [অবৈধ annotation, body-র অমিল; Python](../05-AdvancedTopics/mcp-gateway-policy/README.md)৪৪টি পরীক্ষা `region`এবং/TypeScript (ঐচ্ছিক APIM নীতিটি কোনো live gateway-তে প্রয়োগ করা হয়নি) যাচাই হয়নি; অর্থপ্রদত্ত কোনো resource নেই [SSE response বাদ পড়া, retry](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | অগভীর (OK) |
| Gateway-তে বাদ পড়া response-এর পরীক্ষা | নতুন request ID-তে একই write পুনরাবৃত্তি হয় না | realtime trace | realtime trace-এ in-memory transport ব্যবহৃত হয় (request notification-এর বদলে subscription); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [অগভীর](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | OK |
| পাঠ 3.19 | : ack, filter, subscription ID, সংযোগ বিচ্ছিন্ন করে আবার শুনতে শুরু করা, | wire recorder | [শুধু Python](../03-GettingStarted/19-subscriptions/README.md)Cache field এবং tools-এর স্থিতিশীল ক্রম `test_graceful_close_then_relisten_and_refetch`; [OK](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | OK |
| 3.17 পরীক্ষা; | কোনোটিই নেই | ব্যক্তিগত cache, pagination, prompt-cache-এর অর্থনীতি | অগভীর [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | OK |
| Caching lab | ১৩: cold | warm | [মেয়াদোত্তীর্ণ গণনা, স্বতন্ত্র cursor, caller পরিবর্তন, একটি](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (invalidation, MRTR কখনো cache করা হয় না, prompt-prefix-এর স্থিতিশীলতা আলাদাভাবে মাপা হয়/TypeScript port/prompt-prefix-এর স্থিতিশীলতা byte-এ মাপা হয়, provider cache hit-এ নয় `listChanged` কোনোটিই নেই); [অবশিষ্ট](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | প্রম্পট-prefix-এর স্থিতিশীলতা byte-এ মাপা হয়, provider cache hit-এ নয় |
| রিসোর্স ও সংরক্ষিত ত্রুটি | ঠিক আছে | ঠিক আছে | ত্রুটির দ্রুত রেফারেন্স [২০২৬-০৭-২৮ নির্দেশিকায়](../01-CoreConcepts/mcp-2026-07-28.md) আলোচনা করা হয়েছে `-32021`, পুরোনো-সার্ভার `-32002` এবং সংরক্ষিত পরিসর | কিছুই নেই |
| অপসারিত মেথড ও অবচিত Logging | ঠিক আছে | ঠিক আছে | রেফারেন্স কার্ডে লগ-স্তরের নোট; `ping` এবং `logging/setLevel` ফেরত `404` সহ `-32601` মধ্যে [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | কিছুই নেই |
| MCP হপে ট্রেস প্রচার | অগভীর | ঠিক আছে | W3C `traceparent`/`tracestate`/`baggage` গেটওয়ে পরীক্ষায় অ্যাসারশন; দুটি প্রক্রিয়া জুড়ে সম্পর্কিত ট্রেস [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | কোনো এক্সপোর্টার ব্যাকএন্ড চালানো হয় না |
| MRTR এবং `resultType` | ঠিক আছে | ঠিক আছে | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) অজানা মান প্রত্যাখ্যান করে এবং “অনুপস্থিত মানে সম্পূর্ণ” নিয়মটি আগের পিয়ারদের ক্ষেত্রে প্রযোজ্য করে | কিছুই নেই |
| URL-মোডে এলিসিটেশন | অগভীর | ঠিক আছে | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): নির্দিষ্ট গন্তব্য, সম্মতি, প্রিফেচ নয়, ফ্রেমে কোনো গোপন তথ্য নয়, ফলাফলের জন্য পুনঃচেষ্টা, কোনো `elicitation/complete`; Java-তে সমতুল্যতা [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | কোনো ব্রাউজার চালু করা হয় না; গন্তব্যটি একটি লুপব্যাক ফিক্সচার |
| রুট/স্যাম্পলিংকে সামঞ্জস্যতার ধারণা হিসেবে | ঠিক আছে | ঠিক আছে | [3.14](../03-GettingStarted/14-sampling/README.md) এর URL ও রিডাইরেক্ট বজায় রাখে; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) সুস্পষ্ট আর্গুমেন্টকে অগ্রাধিকার দেয়; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) হলো “সরাসরি একটি মডেল কল করুন” | কিছুই নেই |
| সাধারণ এক্সটেনশন নেগোশিয়েশন | অগভীর | ঠিক আছে | একই অনুরোধ, এক্সটেনশনসহ ও ছাড়া [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) এবং [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA-এর অসমর্থন বিকল্প ব্যবস্থা | কিছুই নেই |
| এক্সটেনশন প্রকাশ নীতি | পুরোনো | ঠিক আছে | Experimental, Beta ও Stable, এবং প্যাকেজ বনাম wire বনাম host সমর্থন, [২০২৬-০৭-২৮ নির্দেশিকায়](../01-CoreConcepts/mcp-2026-07-28.md) | কিছুই নেই |
| অ্যাসিঙ্ক টাস্ক | অগভীর | ঠিক আছে | [Tasks ল্যাব](../05-AdvancedTopics/mcp-tasks/README.md): ঐচ্ছিকভাবে চালু, তাৎক্ষণিক বনাম টাস্ক, পুনরারম্ভ, জিটারসহ পোলিং, `tasks/update`, চূড়ান্ত ফলাফল, বাতিলের অভিপ্রায়, ভুল কলার; Python (২১টি পরীক্ষা) এবং C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks স্পেক পিন করা আছে `ext-tasks@cc9aaac`; TypeScript বা Rust Tasks ল্যাব নেই |
| MCP Apps | ঠিক আছে | ঠিক আছে | হোস্টে UI না থাকার তুলনা [3.15](../03-GettingStarted/15-mcp-apps/README.md) | কিছুই নেই |
| এন্টারপ্রাইজ-পরিচালিত প্রমাণীকরণ ও M2M এক্সটেনশন | অনুপস্থিত | ঠিক আছে | [এন্টারপ্রাইজ ঐচ্ছিক অংশ](../05-AdvancedTopics/mcp-enterprise-auth/README.md): সাতটি HTTP ট্রান্সক্রিপ্ট, Python (৩৩টি পরীক্ষা) এবং TypeScript (13); তিনটি স্বতন্ত্র শ্রোতাগোষ্ঠী, ভুল শ্রোতাগোষ্ঠী প্রত্যাখ্যান এবং অসমর্থনের বিকল্প ব্যবস্থা | শুধু স্থানীয় ইস্যুকারী: প্রকৃত Entra ও Okta, SAML অ্যাসারশন এবং ফিক্সচারের `server/discover` যাচাই করা হয়নি |
| Skills, Server Cards, Events | অনুপস্থিত | ঠিক আছে | [তুলনামূলক পৃষ্ঠা](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) পর্যায় ও তারিখসহ; একটি সীমাবদ্ধ ঐচ্ছিক অংশ [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (১৭টি পরীক্ষা); কার্ড ও স্কিল যাচাই [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills শুধু হোস্ট-সাইডে পরীক্ষা করা হয় |
| OAuth, রিসোর্স মেটাডেটা, CIMD/DCR | ঠিক আছে | ঠিক আছে | নিবন্ধনের ক্রম উল্লেখ করা হয়েছে [নিরাপত্তা](../02-Security/README.md); DCR বিকল্প পরীক্ষাটি রাখা হয়েছে | কিছুই নেই |
| RFC 9207 মিক্স-আপ যাচাই | ঠিক আছে | ঠিক আছে | পাঠটি লিংক করে `flow.test.ts` কেসটি এবং তিনটি ইস্যুকারীর নাম উল্লেখ করে | কিছুই নেই |
| স্কোপ ও স্টেপ-আপ | অগভীর | ঠিক আছে | স্কোপের ইউনিয়ন, সীমাবদ্ধ পুনঃচেষ্টা, প্রত্যাখ্যান করলে বিদ্যমান অ্যাক্সেস বজায় থাকে: গেটওয়ে স্টেপ-আপ পরীক্ষা | কোনো PKCE ব্রাউজার ফ্লো নেই (যাচাই করা হয়নি) |
| রিফ্রেশ টোকেন ও পাথ-ভিত্তিক ইস্যুকারী শনাক্তকরণ | অগভীর | ঠিক আছে | এন্টারপ্রাইজ পরীক্ষায় পাথযুক্ত ইস্যুকারী শনাক্তকরণের ক্রম এবং প্রত্যাখ্যাত রিফ্রেশ টোকেন; কোনোটিই অ্যাক্সেস বাড়ায় না | কিছুই নেই |
| টোকেন পাসথ্রু, ডেপুটি, SSRF, হ্যান্ডেল চুরি | ঠিক আছে | ঠিক আছে | আধুনিক এন্ডপয়েন্টের জন্য “স্টেট-হ্যান্ডেল হাইজ্যাকিং” [নিরাপত্তা](../02-Security/README.md) | কিছুই নেই |
| টুল বিষপ্রয়োগ, ইনজেক্ট করা টুল আউটপুট, সাপ্লাই চেইন | অগভীর | ঠিক আছে | অফলাইন গেট [আবিষ্কার বনাম আস্থা](../06-CommunityContributions/discover-vs-trust/README.md): পরিবর্তিত বিবরণের জন্য নতুন করে অনুমোদন প্রয়োজন, আউটপুট ডেটা হিসেবেই থাকে; টুল-ডিজাইন যাচাই | কিছুই নেই |
| রেজিস্ট্রি/আবিষ্কার/প্রকাশনা | অগভীর | ঠিক আছে | স্থানীয় `server.json` পিন করা স্কিমার সঙ্গে যাচাই করা হয়েছে; প্যাকেজ পরিচয় ও নেমস্পেসের সামঞ্জস্য মিলিয়ে দেখা হয়েছে; কোনো সর্বজনীন জমাদান নেই | কিছুই নেই |
| Inspector, চুক্তি ও রিগ্রেশন | অগভীর | ঠিক আছে | [`conformance.yml`](../../../.github/workflows/conformance.yml) এখন এতে ৩২টি আবশ্যিক SDK ক্লায়েন্ট পরিস্থিতি এবং ৩৭টি আবশ্যিক ফিক্সচার-সার্ভার পরিস্থিতি, সংরক্ষিত wire রেকর্ড এবং উভয় ভূমিকায় নির্দিষ্ট-ব্যর্থতার নেগেটিভ কন্ট্রোল অন্তর্ভুক্ত রয়েছে; [পরবর্তী ফলাফল](#conformance-follow-up-december-5) | ক্যানোনিকাল সার্ভারে ২৯টি যাচাই এখনো এই লেবেলযুক্ত `not implemented in lesson scope`; ফিক্সচারের পরিচ্ছন্ন ফলাফল এটি প্রত্যয়িত করে না। একটি আপস্ট্রিম ক্লায়েন্ট মককে স্পষ্টভাবে পুরোনো হিসেবে চিহ্নিত করা হয়েছে; সাতটি তথ্যভিত্তিক পরিস্থিতি এই ড্রাইভার সমর্থন করে না। Inspector 2.17.0 এখনো যাচাই করা হয়নি |
| স্কেল-আউট, সার্ভারলেস ও খরচ/লেটেন্সি | অগভীর | ঠিক আছে | [দুটি-রেপ্লিকার ল্যাব](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): পৃথক প্রক্রিয়া, শেয়ার করা স্টোর, পুনর্ব্যবহৃত রেপ্লিকা, লেটেন্সি ও সম্পর্কিত ট্রেস (৭টি পরীক্ষা) | ACA ডিপ্লয়মেন্ট ঐচ্ছিক অংশ, চালানো হয়নি (যাচাই করা হয়নি; অর্থপ্রদত্ত) |
| টুল ডিজাইন ও কাঠামোবদ্ধ ফলাফল | অগভীর | ঠিক আছে | [টুল ডিজাইন](../08-BestPractices/tool-design/README.md) (৩৭টি পরীক্ষা): অ্যারে ও স্কেলার আউটপুট, স্কিমা ব্যর্থতা, সীমাবদ্ধ কম্পোজিশন, শুধু স্থানীয় `$ref` | মডেলের টুল নির্বাচন লাইভ মডেলের বদলে একটি ডিটারমিনিস্টিক স্টাব ব্যবহার করে |
| খালি পেজিনেশন কার্সর | ঠিক আছে | ঠিক আছে | খালি ও অনুল্লিখিত কার্সর আলাদাভাবে পরীক্ষা করা হয়েছে [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | কিছুই নেই |
| ভাষাগুলোর মধ্যে মাইগ্রেশন | অসংগত | ঠিক আছে | একটি [অভিন্ন wire ট্রান্সক্রিপ্ট](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [কার্ড](../../../03-GettingStarted/20-migrate-legacy-peer/cards) প্রতি ভাষায়; [সক্ষমতা ম্যাট্রিক্স](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) সহ [তারিখ-চিহ্নিত Learn ক্যাপচার](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) এবং প্রত্যাশিত অসমর্থিত আধুনিক প্রোব | Go ও Ruby শুধু রেফারেন্স নোট; Foundry-তে হোস্ট করা রিভিশনগুলো এখনো যাচাই করা হয়নি |
| অবদানকারীদের নির্দেশিকা ও প্রমাণের সাম্প্রতিকতা | পুরোনো | ঠিক আছে | [AGENTS.md](../AGENTS.md) 00–12 ব্যবহার করে, C-এর# 2.4.1 সারি এবং সুস্পষ্ট প্রতিস্থাপন-নিয়ম | কিছুই নেই |

## আদর্শ চেকলিস্টের আওতা

| চেকলিস্টের বিষয় | পাঠ | পরীক্ষা | ফলাফল |
| --- | --- | --- | --- |
| M1 কোনো সেশন নেই; হ্যান্ডেল অনুমোদন নয় | [3.17](../03-GettingStarted/17-stateless-core/README.md), [নিরাপত্তা](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (কলার B-কে কলার A-এর হ্যান্ডেল ব্যবহারে বাধা দেওয়া হয়েছে); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | পরীক্ষিত |
| M2 কোনো initialize নয়; প্রতি-অনুরোধে `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [প্রথম সার্ভার](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | পরীক্ষিত |
| M3 `server/discover`; stdio প্রোবের নিয়ম | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ও পোর্ট | পরীক্ষিত |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | পরীক্ষিত (Python) |
| M5 কোনো `ping`/`logging/setLevel`; প্রতি-অনুরোধে `logLevel` | [২০২৬-০৭-২৮ নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | পরীক্ষিত |
| M6 Tasks ঐচ্ছিকভাবে চালু; get/আপডেট/বাতিল | [Tasks ল্যাব](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | পরীক্ষিত |
| M7 MRTR `input_required`, নতুন ID, অস্বচ্ছ সীমাবদ্ধ অবস্থা | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | পরীক্ষিত |
| M8 `resultType`; অজানা মান প্রত্যাখ্যাত; অনুপস্থিতি শুধু পুরোনো পিয়ারদের জন্য | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | পরীক্ষিত |
| M9 কোনো SSE পুনরারম্ভ নয়; নতুন ID; অ্যাপ-স্তরের রিপ্লে নিরাপত্তা | [গেটওয়ে ল্যাব](../05-AdvancedTopics/mcp-gateway-policy/README.md), [সাইডকার](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | পরীক্ষিত |
| m1 এক্সটেনশন নেগোশিয়েশন | [Tasks ল্যাব](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ঐচ্ছিক অংশ](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | পরীক্ষিত |
| m2-এ W3C ট্রেস কী `_meta` | [গেটওয়ে ল্যাব](../05-AdvancedTopics/mcp-gateway-policy/README.md), [দুটি রেপ্লিকা](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | পরীক্ষিত |
| m3 ডিটারমিনিস্টিক `tools/list` ক্রম | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | পরীক্ষিত |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; শংসাপত্র নয় | [গেটওয়ে ল্যাব](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | পরীক্ষিত |
| m5 `ttlMs`/`cacheScope`; ব্যক্তিগত ক্যাশে; TTL পোলিং নয় | [ক্যাশিং ল্যাব](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | পরীক্ষিত |
| m6 অনুপস্থিত রিসোর্স `-32602`; পুরোনোটি গ্রহণ করুন `-32002` | [২০২৬-০৭-২৮ নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` পরীক্ষিত; গ্রহণ করা `-32002` শেখানো হয়েছে (পুরোনো রিসোর্স সার্ভারের কোনো ফিক্সচার নেই) |
| m7 RFC 9207 `iss` | [নিরাপত্তা](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; এন্টারপ্রাইজ পরীক্ষা | পরীক্ষিত |
| m8 DCR `application_type` | [নিরাপত্তা](../02-Security/README.md), [এন্টারপ্রাইজ ট্রান্সক্রিপ্ট 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR পরীক্ষা; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | পরীক্ষিত |
| m9 ইস্যুকারী অনুসারে কী করা শংসাপত্র | [নিরাপত্তা](../02-Security/README.md) | `flow.test.ts`; এন্টারপ্রাইজের Python ও TypeScript পরীক্ষা | পরীক্ষিত |
| m10 JSON Schema 2020-12; যেকোনো JSON মান; নেটওয়ার্ক নেই `$ref`; সীমাবদ্ধ সংযোজন | [টুল নকশা](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 আউটপুট-স্কিমা পরীক্ষা | পরীক্ষিত |
| m11 নেই `elicitation/complete`; সংবেদনশীল ইনপুটের জন্য URL মোড | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | পরীক্ষিত |
| m12 ত্রুটি বণ্টন | [2026-07-28 নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` গেটওয়ে, `-32021` Tasks, `-32022` 3.17 | পরীক্ষিত; শেখানো হয় “কখনো নির্গত করবে না `-32002` অথবা `-32042`” কথাটি শেখানো হয় |
| D1 Roots, Sampling, প্রোটোকল লগিং | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | পরীক্ষিত প্রতিস্থাপন: স্পষ্টভাবে হ্যান্ডেল প্রত্যাখ্যান `test_advanced.py`; প্রতি-অনুরোধ `logLevel` মধ্যে [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | প্রতিস্থাপন পরীক্ষিত; 2027-07-28 যোগ্যতার তারিখটি শেখানো হয়, অপসারণের প্রতিশ্রুতি হিসেবে নয় |
| D2 পুরোনো HTTP+SSE | [2026-07-28 নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | পুরোনো খালি `404` মধ্যে `05-AdvancedTopics/tests/conftest.py` | পরীক্ষিত |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | কোনোটিই নয় | শেখানো হয়েছে: বর্তমান কোনো নমুনাই Sampling পাঠায় না |
| D4 শুধু DCR সামঞ্জস্যতা | [নিরাপত্তা](../02-Security/README.md) | DCR ফলব্যাক পরীক্ষা রাখা হয়েছে | পরীক্ষিত |
| PR 2710 সংখ্যাগত সীমা | [2026-07-28 নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | কোনোটিই নয় | শেখানো হয়েছে: রানটাইমে কোনো প্রভাব নেই, এমন একটি স্কিমা জেনারেটর সংশোধন |
| SEP-2596 জীবনচক্র, SEP-1850 প্রক্রিয়া | [2026-07-28 নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md) | কোনোটিই নয় | RPC হিসেবে নয়, প্রক্রিয়া হিসেবে শেখানো হয়েছে |
| SEP-2207 রিফ্রেশ টোকেন | [এন্টারপ্রাইজ ঐচ্ছিক](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | রিফ্রেশ টোকেন পরীক্ষা প্রত্যাখ্যাত | পরীক্ষিত |
| SEP-2350 স্কোপ সঞ্চয় | [গেটওয়ে ল্যাব](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ধাপে-উন্নীতকরণ পরীক্ষা | পরীক্ষিত |
| SEP-2351 AS মেটাডেটার ক্রম | [এন্টারপ্রাইজ ঐচ্ছিক](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | পাথসহ ইস্যুকারী পরীক্ষা | পরীক্ষিত |
| PR 2463 তালিকা = অনুমোদিত সেট, খালি হতে পারে | [2026-07-28 নির্দেশিকা](../01-CoreConcepts/mcp-2026-07-28.md), [ক্যাশিং ল্যাব](../04-PracticalImplementation/caching/README.md) | কলার পরিবর্তন `test_caching.py` | শেখানো হয়েছে; প্রতি-কলারের তালিকা পরীক্ষা করা হয়, তবে খালি অনুমোদিত তালিকা নয় |
| পেজিনেশন: খালি কার্সর, একটি স্কোপ, জিটার/ব্যাকঅফ | [পেজিনেশন](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | পরীক্ষিত |
| বাতিলকরণ ও HTTP ফ্রেমিং | [প্রোটোকল বৈশিষ্ট্য](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` খালি) | পরীক্ষিত |
| SSE কিপ-অ্যালাইভ, `X-Accel-Buffering: no` | [প্রোটোকল বৈশিষ্ট্য](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | পরীক্ষিত |
| stdio-এর স্থায়িত্বকাল, শাটডাউন, অনুরোধ-ID-এর অনন্যতা | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [রিয়েলটাইম](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin বন্ধের পরীক্ষা; অনুরোধ-ID পরীক্ষা [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | পরীক্ষিত |
| ফর্মে কোনো গোপন তথ্য নেই; Roots কোনো কিছু কার্যকর করে না; completions সর্বোচ্চ 100-এ সীমিত | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ফ্রেমে গোপন তথ্য পরীক্ষিত `test_url_mode.py` | ফর্ম পরীক্ষা করা হয়েছে; 100-এর সীমা শেখানো হয় (কোনো কোর্স নমুনায় completion বাস্তবায়ন করা হয়নি) |
| SEP-2484 হলো একটি SEP গেট | [সামঞ্জস্যতা README](../.github/conformance/README.md) | কোনোটিই নয় | শেখানো হয়েছে |
| এক্সটেনশন: Apps (স্থিতিশীল) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | বিদ্যমান Apps হোস্ট প্রকল্প | UI-বিহীন হোস্টের তুলনা দিয়ে শেখানো হয়েছে |
| এক্সটেনশন: EMA, Client Credentials (স্থিতিশীল) | [এন্টারপ্রাইজ ঐচ্ছিক](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | পরীক্ষিত (স্থানীয় ইস্যুকারী) |
| এক্সটেনশন: Tasks (বিটা) | [Tasks ল্যাব](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` হলো টাস্ক ID; বাতিল করা মানে সম্পন্ন হওয়া নয় | পরীক্ষিত |
| এক্সটেনশন: Skills, Server Cards, Events (বিটা) | [তুলনা পৃষ্ঠা](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | পরীক্ষিত (ঐচ্ছিক) |
| এক্সটেনশন: পরীক্ষামূলক | [তুলনা পৃষ্ঠা](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | কোনোটিই নয় | শেখানো হয়েছে: রিভিশন নির্দিষ্ট করুন, কেবল ঐচ্ছিক বিষয় |

## পরিবর্তনের সারাংশ

| সংক্ষিপ্ত বিভাগ | আইটেম | কী পরিবর্তন হয়েছে | ফাইল | পরীক্ষা | ফলাফল |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ঘাটতি 1: ব্যক্তিগত ক্যাশিং | দুই-প্রিন্সিপাল ক্যাশ ক্লায়েন্ট; একটি `listChanged` অবৈধকরণ; MRTR কখনো ক্যাশ করা হয় না | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | পাস |
| §1, §6.2 | ঘাটতি 2: শুনুন এবং পুনরুদ্ধার করুন | দুটি ধারণ করা স্ট্রিম, পুনরায় শোনা এবং একটি অপারেশন কী-সহ পাঠ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | পাস |
| §1, §6.3 | ঘাটতি 3: স্থায়ী Tasks | Python ও C-তে Tasks ল্যাব# (2.4.1 Tasks প্যাকেজ) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | পাস |
| §1, §6.5 | ঘাটতি 4: গেটওয়ে | `x-mcp-header` মিররিং, প্রমাণীকৃত নীতি, ধাপে-উন্নীতকরণ এবং W3C ট্রেস | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | পাস |
| §1, §6.7 | ঘাটতি 5: মাইগ্রেশন গেট | পাঁচটি ভাষায় স্থির করা পিয়ারসহ পাঠ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | পাস |
| §2 | SDK মাইগ্রেশন কার্ড | TypeScript, Python, C#, Rust এবং Java কার্ড; Go/Ruby রেফারেন্স নোট; স্তর ও টুলিং-সংক্রান্ত নোট | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | পাঠ 3.20 স্যুট | পাস |
| §2, §4 | C# 2.4.1 | রিগ্রেশন চালানোর পর পিন 2.4.0 থেকে সরানো হয়েছে; Tasks প্যাকেজ যোগ করা হয়েছে | `.csproj` মডিউল 03–05-এর ফাইল | NuGet স্যুট | পাস |
| §3 | ঘাটতি ম্যাট্রিক্সের সারি | অবশিষ্ট নোটসহ এখন সব 36টি সারি OK | দেখুন [ঘাটতি ম্যাট্রিক্স](#updated-gap-matrix) | তালিকা অনুযায়ী | পাস |
| §4 | 3.18 প্রস্তুতি যাচাই | যাচাইটি প্রকৃত প্রতিক্রিয়ার জন্য অপেক্ষা করে; কোনো assertion শিথিল করা হয়নি | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 রান | পাস |
| §4 | Java ও Rust সমতা | শুধু-কোর Java 3.17/3.18 ফিক্সচার এবং Java 3.20 পুরোনো-পিয়ার পোর্ট; Discover নির্বাচনসহ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ও Cargo স্যুট | পাস |
| §4 | হোস্ট করা পরিষেবা-সংক্রান্ত সতর্কতা | Foundry পৃষ্ঠাগুলিতে বলা হয়েছে যে হোস্ট করা এন্ডপয়েন্টের রিভিশন প্রত্যয়িত নয় | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | কোনোটিই নয় (গদ্য) | সম্পন্ন |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | পুরোনো নেভিগেশন লেবেল বাদ দেওয়া হয়েছে, URL রাখা হয়েছে; জীবনচক্র-সংক্রান্ত বাক্যগুলো নতুন করে লেখা হয়েছে | পাঠের README | কোনোটিই নয় (গদ্য) | সম্পন্ন |
| §5 | রিয়েলটাইম ও সাইডকার | “পরে আবার জিজ্ঞাসা করো”, “পরিবর্তন হলে আমাকে জানাও”, “কেমন চলছে তা আমাকে জানাও”—পাশাপাশি, প্রতিটির জন্য একটি করে ব্যর্থতার ট্রেস | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | পাস |
| §6.4 | URL মোডে সম্মতি | ফর্ম বনাম URL মোড, সুনির্দিষ্ট গন্তব্য, সম্মতি, প্রিফেচ নয়, ফলাফলের জন্য পুনরায় চেষ্টা | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | পাস |
| §6.6 | Discover মানেই বিশ্বাস নয় | Registry, Server Cards, `server/discover` এবং `tools/list` তুলনা করা হয়েছে; স্থানীয় `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | পাস |
| §6.8 | এন্টারপ্রাইজ ঐচ্ছিক | ব্যবহারকারীর প্রতিনিধি-অনুমোদন, M2M, EMA ID-JAG, তিনটি অডিয়েন্স, ফলব্যাক | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | পাস |
| §6.9 | দুটি রেপ্লিকা | আলাদা প্রক্রিয়া, শেয়ার করা স্টোর, পুনর্ব্যবহৃত রেপ্লিকা, লেটেন্সি ও ট্রেস | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | পাস; ACA UNVERIFIED |
| §3 | টুল নকশা | কাঠামোবদ্ধ ফলাফল ও স্কিমা নিরাপত্তা | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | পাস |
| §3 | বিটা এক্সটেনশন | পর্যায়-লেবেলযুক্ত তুলনা এবং একটি Events ঐচ্ছিক বিষয় | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | পাস |
| §3, §7 | সামঞ্জস্যতা গেট | পিন করা ক্লায়েন্ট ও সার্ভার স্যুট; নেগেটিভ কন্ট্রোল; স্ট্রিমিং/পরিচয়/ক্যানোনিক্যাল সার্ভারে উৎস মেরামত | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [গেটওয়ে](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32টি ক্লায়েন্ট পরিস্থিতি, 37টি ফিক্সচার-সার্ভার পরিস্থিতি, উভয় নেগেটিভ কন্ট্রোল এবং গেটওয়ে রিগ্রেশন পরীক্ষা | ফিক্সচার নির্ভুলভাবে পাস করে; পাঠের নমুনায় স্পষ্টভাবে সীমাবদ্ধ 29টি বেসলাইন যাচাই রাখা হয়েছে |
| §7 পরবর্তী | তারিখসহ দূরবর্তী পর্যবেক্ষণ | জুলাইয়ের একটি প্রত্যাখ্যাত discovery probe এবং স্বাধীনভাবে বেছে নেওয়া একটি পুরোনো সংযোগ ধারণ করা হয়েছে, যেখানে 2025-06-18-এ সমঝোতা হয়েছিল; কোনো শংসাপত্র বা টুল কল নেই | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | পাঁচটি `RemoteObservationTests` 25-পরীক্ষার মাইগ্রেশন স্যুটে; শুধু স্থানীয় পিয়ার ও সংরক্ষিত ফ্রেম | পাস; জুলাই মাসে দূরবর্তী সমর্থন আছে—এমন কোনো দাবি নয় |
| §8 | কভারেজ | চেকলিস্টের প্রতিটি আইটেম ম্যাপ করা হয়েছে | দেখুন [কভারেজ](#coverage-of-the-normative-checklist) | তালিকা অনুযায়ী | সম্পন্ন |
| §0.7 | অবদানকারীদের নির্দেশিকা | 00–12 পরিধি, তারিখযুক্ত SDK টেবিল, প্রতিস্থাপন-সংক্রান্ত নিয়ম | [AGENTS.md](../AGENTS.md), [পরিবর্তন-লগ](../changelog.md) | কোনোটিই নয় (গদ্য) | সম্পন্ন |
| §10 | কালেকশন সংশোধন | খালি `pytest` মডিউল 05-এ শুধু মডিউল স্যুট চালায় | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33টি পাস করেছে | পাস |

## সম্পন্নতার রোডম্যাপ সংজ্ঞা

| পর্যায় | সম্পন্নতার সংজ্ঞা | অবস্থা |
| --- | --- | --- |
| এখন | শিক্ষার্থীর পথটিতে কোনো সর্বজনীন হ্যান্ডশেক বা প্রথম-কলের দাবি নেই | পূরণ হয়েছে: Inspector ও ক্লায়েন্টের পাঠ নতুন করে লেখা হয়েছে; শেয়ার করা ট্রান্সক্রিপ্ট পাঠায় `tools/list` প্রথম |
| এখন | প্রিন্সিপালগুলোর মধ্যে কী অদলবদল হলে ক্যাশ পরীক্ষা ব্যর্থ হয় | পূরণ হয়েছে: `test_caching.py` পার্টিশন ও কলার-পরিবর্তন পরীক্ষা |
| এখন | CI-তে সুনির্দিষ্ট আপস্ট্রিম সংস্করণ, রিভিশন ও পরিস্থিতির নাম দেওয়া হয়েছে; একটি নেগেটিভ ফিক্সচার জবটিকে ব্যর্থ করায় | পূরণ হয়েছে: `conformance.yml` সংস্করণ, রিভিশন ও প্রয়োজনীয়তার সেট পিন করে; `broken_server.py` ব্যর্থ হয় `sep-2575`. [GitHub Actions প্রমাণ](#observed-github-actions) উল্লিখিত রিভিশনে |
| এখন | .NET প্যাচ মূল্যায়িত | সম্পন্ন: 2.4.1 পর্যালোচনা করা হয়েছে এবং পিন আপডেট করা হয়েছে |
| পরবর্তী | দুটি পৃথক স্ট্রিম ধারণ করা হয়েছে | সম্পন্ন: 3.19 ওয়্যার রেকর্ডার |
| পরবর্তী | ক্লায়েন্ট পুনরায় চালু হলেও একটি টাস্ক টিকে থাকে; অপ্ট-ইন না করলে Tasks ব্যবহার করা হয় না | সম্পন্ন: `test_tasks.py` |
| পরবর্তী | হেডার/বডির সামঞ্জস্য ও পরিচয় যাচাই করা হয়েছে | সম্পন্ন: গেটওয়ে পরীক্ষা |
| পরবর্তী | কোনো পরীক্ষার জন্য প্রোডাকশন ক্রেডেনশিয়াল প্রয়োজন নেই | সম্পন্ন: শুধু স্থানীয় ইস্যুকারী, লুপব্যাক পিয়ার এবং অপরিবর্তনীয় ডেটা |
| পরে | প্রতিটি ঘরের জন্য প্রমাণসহ সক্ষমতা ম্যাট্রিক্স অথবা UNVERIFIED হওয়ার কারণ | সম্পন্ন: [সক্ষমতা ম্যাট্রিক্স](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| পরে | তারিখ-চিহ্নিত দূরবর্তী পর্যবেক্ষণ | পাবলিক Learn এন্ডপয়েন্টের ক্ষেত্রে সম্পন্ন: [UTC-তারিখযুক্ত ফ্রেম ও পুনরুৎপাদন](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) প্রত্যাশিত অসমর্থিত জুলাই প্রোবকে 2025-06-18-এর ক্যাটালগ থেকে আলাদা করে দেখুন। Foundry এবং ইন্টারেক্টিভ হোস্টগুলো UNVERIFIED রয়ে গেছে |
| পরে | প্রকাশের পর Beta এক্সটেনশন এবং March 2027-এর লক্ষ্য পুনরায় যাচাই করুন | ব্রিফের শর্ত অনুযায়ী ট্যাগযুক্ত স্থিতিশীল রিভিশন না আসা পর্যন্ত স্থগিত |

### সমন্বিত বাস্তবায়ন গ্রহণযোগ্যতা

Now-পর্যায়ের সার্ভার স্মোক গেটই §3 সুপারিশের সম্পূর্ণ বিষয় ছিল না।
পরবর্তী কাজগুলোতে পরিস্থিতি-সচেতন SDK ক্লায়েন্ট, প্রয়োজনীয় 32টি ক্লায়েন্ট
পরিস্থিতি, পৃথক ক্লায়েন্ট CI জব এবং সংরক্ষিত ফলাফল অন্তর্ভুক্ত রয়েছে।
[কনফরম্যান্সের সীমাবদ্ধতাগুলো](../.github/conformance/README.md#read-the-results-with-care)
এখনও পূর্ণ ফিক্সচার কভারেজকে ক্যানোনিকাল বাস্কেট সার্ভার থেকে এবং
অসমর্থিত তথ্যমূলক পরিস্থিতিকে প্রয়োজনীয় ব্যর্থতা থেকে পৃথক রাখে।

আগে খোলা থাকা বাস্তবায়ন-সংক্রান্ত বিষয়গুলো সংশ্লিষ্ট কমিট
এবং কার্যসম্পাদনের প্রমাণের সঙ্গে মিলিয়ে দেখা হয়েছে। ব্যবহারকারীর অনুরোধে
অনুবাদ ট্র্যাকিং বাদ দেওয়া হয়েছে, কারণ অনুবাদ স্বয়ংক্রিয়ভাবে তৈরি হয়।

## অমীমাংসিত সিদ্ধান্ত ও ডিফল্ট

রক্ষণাবেক্ষণকারীদের এই ডিফল্টগুলো নিশ্চিত করা উচিত।

1. **প্রয়োজনীয় আন্তঃকার্যক্ষমতা গেট:** Python এবং TypeScript। ক্যানোনিকাল
   কনফরম্যান্স লক্ষ্য হলো lesson 3.17 Python সার্ভার।
2. **নিশ্চিত এক্সটেনশন:** Apps (স্থিতিশীল) এবং Tasks (Beta)। বাকি সবকিছু
   ঐচ্ছিক।
3. **অর্থপ্রদত্ত ক্লাউড স্থাপন:** ঐচ্ছিক বিষয়, মূল্যায়িত ফলাফল নয়।
4. **প্রতিটি ঘরের জন্য কোনো নিশ্চয়তা নেই:** Java-র এক্সটেনশন সীমা, হোস্ট করা দুইটি
   সতর্কতা এবং অনুপস্থিত Go মডিউল সক্ষমতা ম্যাট্রিক্সে উল্লেখ করা হয়েছে।
5. **কনফরম্যান্স পিন:** ব্রিফে v0.1.16 উল্লেখ ছিল, যা জুলাইয়ের
   প্রয়োজনীয়তার সেটের আগের। গেটটি পিন করে `0.2.0-alpha.12` এ `c37eec8` প্রথম স্থিতিশীল রিলিজের সঙ্গে, যাতে
   `--requirements 2026-07-28`জুলাইয়ের সেটটি রয়েছে। এটিকে প্রথম স্থিতিশীল রিলিজ দিয়ে প্রতিস্থাপন করুন, যা
   জুলাইয়ের সেটটি বহন করে।

### রক্ষণাবেক্ষণকারীদের নোট

- TypeScript, C# এবং Rust `Auto` ফিরে যায় `initialize` stdio-এর পরে
  `-32010`। ল্যাবগুলো এই অবনমন ঠেকায়; এই সুরক্ষাটি অনুশীলন,
  স্পেসিফিকেশনের নিয়ম নয়। এখনো কোনো আপস্ট্রিম ইস্যু দাখিল করা হয়নি।
- কিছু লকফাইলে অভ্যন্তরীণ npm প্রক্সি `resolved` URL হিসেবে দেখা যায়।
- Aspire এবং Foundry নমুনাগুলো এখনও ট্রানজিটিভ নির্ভরতায় পুরোনো MCP প্যাকেজ আনে।
- `openai==3.61.0` (একটি আপস্ট্রিম Dependabot পিন) বিল্ড মেশিনের
  মিররে ছিল না; module 05-এর CI ইনস্টল স্থানীয়ভাবে পুনরুৎপাদন করা যায়নি।
- markdownlint (ডিফল্ট নিয়মে) বেস
  কমিটের তুলনায় লাইনের দৈর্ঘ্য ছাড়া নতুন কোনো নিয়মভঙ্গ দেখায় না (MD013, যা বিদ্যমান বেসলাইন) এবং
  `08-BestPractices/tool-design/README.md`-এ একটি MD034। ওই একক ইমেইল ঠিকানাটি ইচ্ছাকৃতভাবে রাখা হয়েছে:
  `test_lesson_readme_lists_every_fixture_request` যাচাই করে যে README-তে
  প্রতিটি ফিক্সচার অনুরোধ হুবহু রয়েছে।

## UNVERIFIED বিষয়সমূহ

| বিষয় | কারণ |
| --- | --- |
| Python 3.13.17-এ স্থানীয় Windows রান | স্থানীয়ভাবে শুধু 3.13.14 উপলভ্য ছিল; পর্যবেক্ষিত Linux ওয়ার্কফ্লো 3.13.17-এর জন্য কনফিগার করা |
| পাবলিক npm এবং PyPI পুনরুদ্ধার | পুনরুদ্ধারে অভ্যন্তরীণ মিরর ব্যবহার করা হয়েছে |
| ক্লায়েন্ট গেটের তথ্যগত পরিস্থিতি | বাস্তবায়িত নয় এমন সাতটি এক্সটেনশনের/রিলিজ-পরবর্তী কেস জুলাইয়ের জন্য স্কোর না করে অসমর্থিত হিসেবে রাখা হয়েছে। প্রয়োজনীয় পরিস্থিতিগুলো পরীক্ষা করা হয় |
| Inspector 2.17.0 | একটি ইন্টারেক্টিভ ব্রাউজার সেশন প্রয়োজন |
| APIM নীতি | প্রয়োগ করা হয়নি; এর জন্য অর্থপ্রদত্ত গেটওয়ে লাগত |
| ACA-তে দুই-রেপ্লিকা স্থাপন | ঐচ্ছিক অর্থপ্রদত্ত বিষয় |
| প্রকৃত Entra বা Okta, SAML, PKCE ব্রাউজার ফ্লো | নকশা অনুযায়ী শুধু স্থানীয় ইস্যুকারী |
| C কম্পাইলার প্রয়োজন এমন স্থানীয় Windows Rust নমুনা | স্থানীয় মেশিনে কম্পাইলার নেই; নির্দিষ্ট রিভিশনে Linux-এ নমুনাগুলোর CI জব সফল হয়েছে |
| Module 10 AI Toolkit হোস্ট ইন্টিগ্রেশন | এর অফলাইন নমুনা CI জব সফল হয়েছে; তবে তাতে প্রকৃত AI Toolkit হোস্ট পরীক্ষা হয় না |
| Foundry-তে হোস্ট করা রিভিশন এবং ইন্টারেক্টিভ-হোস্ট আন্তঃকার্যক্ষমতা | তারিখ-চিহ্নিত দূরবর্তী পর্যবেক্ষণে শুধু পাবলিক Learn এন্ডপয়েন্ট এবং Python SDK ক্লায়েন্ট অন্তর্ভুক্ত; কোনো টেন্যান্ট এন্ডপয়েন্ট, প্রকৃত ক্রেডেনশিয়াল, Inspector বা VS Code ব্যবহার করা হয়নি |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` একটি প্রকৃত পিয়ার থেকে | স্যুটটি সরাসরি SDK ব্যবহার করে; কোনো স্থির পিয়ার এই ত্রুটিগুলো পাঠায় না, তাই সেগুলোর জন্য একটি স্টাব ট্রান্সপোর্ট ব্যবহার করা হয় |
| এর বাইরের Tasks স্পেসিফিকেশন `ext-tasks@cc9aaac` | Beta এক্সটেনশন পরিবর্তিত হতে পারে |
| TypeScript বা Rust Tasks; Rust 3.18; Python-বহির্ভূত সাবস্ক্রিপশন | ব্রিফের প্রয়োজনীয় ভাষাগুলোর অন্তর্ভুক্ত নয় |

## অনুবাদ-সংক্রান্ত পরবর্তী কাজ

ব্যবহারকারীর অনুরোধে বাদ: অনুবাদ স্বয়ংক্রিয়ভাবে তৈরি হয়।
কোনো অনূদিত ফাইল বা অনুবাদ কনফিগারেশন পরিবর্তন করা হয়নি।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->