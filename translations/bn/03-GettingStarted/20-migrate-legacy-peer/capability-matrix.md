# সক্ষমতা ম্যাট্রিক্স: প্রতিটি ভাষা কী প্রমাণ করে

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই পৃষ্ঠায় দেখানো হয়েছে কোন MCP `2026-07-28` আচরণগুলো এই কোর্সে প্রতিটি
ভাষায় প্রমাণ করা হয়েছে এবং কীভাবে। প্রতিটি ঘর নিচের একটির অন্তর্ভুক্ত:

- **পরীক্ষিত**: নমুনা CI-তে একটি পরীক্ষা আচরণটি যাচাই করে এবং
  সঠিক কারণে ব্যর্থ হয়। ঘরে পরীক্ষাটির নাম দেওয়া আছে।
- **অসমর্থিত বলে প্রত্যাশিত**: নির্দিষ্ট SDK-তে ফিচারটি নেই। এটি একটি
  জ্ঞাত সীমাবদ্ধতা, ব্যর্থতা নয়।
- **তৈরি করা হয়নি**: কোর্সে এই জুটির জন্য কোনো নমুনা নেই। ঘরে
  কারণটি দেওয়া আছে।
- **যাচাই করা হয়নি**: একটি নমুনা বা স্নিপেট আছে, কিন্তু এই রিপোজিটরিতে কোনো পরীক্ষা
  আচরণটি চালায় না। ঘরে কারণটি দেওয়া আছে।

Go কেবল একটি রেফারেন্স কলাম। কোর্সে Go ট্র্যাক নেই, তাই Go-এর কোনো ঘর
মূল্যায়ন করা হয়নি। দেখুন [Go এবং Ruby-এর রেফারেন্স নোট](cards/reference-go-ruby.md).

2026-12-05 তারিখে যাচাই করা হয়েছে, যেসব নির্দিষ্ট সংস্করণে [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2-সহ TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, এবং Rust `rmcp` 3.12.1। স্থানীয় নমুনা CI
রানে 2026-12-04 এবং 2026-12-05 তারিখে সব “পরীক্ষিত” ঘর উত্তীর্ণ হয়েছে।

> [!IMPORTANT]
> এই ম্যাট্রিক্সে প্রতিটি ঘরের নিশ্চয়তা দেওয়া হয় না। Java 2.2.0-এর আধুনিক API-তে Tasks
> সমর্থন নেই, দুটি hosted Foundry endpoint তারবিহীন রিভিশনের সত্যায়ন দেয় না, এবং
> কোর্সে Go মডিউল নেই। এই পৃষ্ঠার ভিত্তি পুনরায় নির্ধারণ করুন কেবল একটি ট্যাগ করা স্থিতিশীল
> MCP রিভিশনের বিপরীতে।

## মূল প্রোটোকল

| আচরণ | Python | TypeScript | C# | Java | Rust | Go (রেফারেন্স) |
| --- | --- | --- | --- | --- | --- | --- |
| শেয়ার করা নয়-ধাপের তারবিহীন ট্রান্সক্রিপ্ট: আবিষ্কার, `_meta`, `-32022`, `tools/list` প্রথম আধুনিক অনুরোধ হিসেবে, পরিচয় ঐচ্ছিক | পরীক্ষিত: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) এর বিপরীতে `solution/python` | পরীক্ষিত: `npm test` চলে `test_transcript.py` এর বিপরীতে `solution/typescript` | পরীক্ষিত: `test_transcript.py` এর বিপরীতে `solution/dotnet` | পরীক্ষিত: `test_transcript.py` এর বিপরীতে `solution/java` | পরীক্ষিত: `test_transcript.py` এর বিপরীতে `solution/rust` | শুধু রেফারেন্স |
| রেপ্লিকাজুড়ে কলারের সঙ্গে আবদ্ধ স্টেটলেস হ্যান্ডেল (M1) | পরীক্ষিত: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | একই স্ক্রিপ্ট চালিয়ে পরীক্ষিত `npm test` | একই স্ক্রিপ্টের বিপরীতে পরীক্ষিত `solution/dotnet` | পরীক্ষিত: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | পরীক্ষিত: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | শুধু রেফারেন্স |
| stdio-তে প্রতিটি অনুরোধের সংস্করণ যাচাই (M2) | পরীক্ষিত: `17 test_protocol.py` | লেবেলযুক্ত বিকল্প পদ্ধতিসহ পরীক্ষিত: SDK 2.4.0 `serveStdio` শুধু প্রথম অনুরোধটি যাচাই করে। দেখুন [TypeScript কার্ড](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | পরীক্ষিত: `17 test_protocol.py` | পরীক্ষিত: `17 test_protocol.py` | পরীক্ষিত: `17 test_protocol.py` | শুধু রেফারেন্স |
| SDK ক্লায়েন্ট রিভিশনটি পিন করে (`ProtocolVersion`, nullable structured output, টীকা-যুক্ত কনটেন্ট) | পরীক্ষিত: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | পরীক্ষিত: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | পরীক্ষিত: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | যাচাই করা হয়নি: Java কার্ডে আধুনিক ক্লায়েন্ট দেখানো হয়েছে, কিন্তু পরীক্ষা আছে শুধু সার্ভার এবং URL ক্লায়েন্টের জন্য | পরীক্ষিত: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | শুধু রেফারেন্স |
| পুরোনো-পিয়ার ফ্যালব্যাক, নীরব ডাউনগ্রেড প্রতিরোধ, অসমর্থিত বনাম ব্যর্থ (পাঠ 3.20) | পরীক্ষিত: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), তারিখযুক্ত দূরবর্তী প্রমাণ যাচাইসহ 25টি পরীক্ষা | পরীক্ষিত: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` কেস, যার মধ্যে রয়েছে এমন একটি অনুমতি ত্রুটি যা কখনো ডাউনগ্রেড করে না এবং একটি ভুল `structuredContent` | পরীক্ষিত: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7টি যাচাই; SDK stdio-তে `-32010` প্রোব ত্রুটিতে ফ্যালব্যাক করে, তাই ল্যাব র‍্যাপার এটি প্রত্যাখ্যান করে | পরীক্ষিত: [`solution/java`](solution/java/README.md), SDK 2.2.0-এর আধুনিক API-তে 19টি JUnit পরীক্ষা; স্বয়ংক্রিয় ফ্যালব্যাক নেই, তাই ডাউনগ্রেডের জন্য স্পষ্ট সম্মতি লাগে এবং কঠোর ক্লায়েন্ট জোরে ব্যর্থ হয় | পরীক্ষিত: [`solution/rust`](solution/rust/README.md), 13 `cargo test` কেস; `Discover` প্রত্যাখ্যান করে `-32010`, `Auto` ফ্যালব্যাক করে | শুধু রেফারেন্স |
| আপস্ট্রিম কনফরম্যান্স, `0.2.0-alpha.12` এ `c37eec8` | উভয় ভূমিকায় SDK ক্লায়েন্টের 32টি আবশ্যিক পরিস্থিতি এবং নেগেটিভ কন্ট্রোল পরীক্ষিত [`conformance.yml`](../../../../.github/workflows/conformance.yml)। রেফারেন্স ফিক্সচার 37টি/বেসলাইন ছাড়াই আবশ্যিক 37টি সার্ভার পরিস্থিতিতে উত্তীর্ণ হয়; এর দ্বারা ক্যানোনিক্যাল বাস্কেট সার্ভারের প্রত্যয়ন হয় না, যেখানে 29টি যাচাই এখনো লেবেলযুক্ত `not implemented in lesson scope`. [একটি ক্লায়েন্ট হারনেস মককে স্পষ্টভাবে লেগ্যাসি হিসেবে চিহ্নিত করা হয়েছে](../../.github/conformance/README.md#sdk-client-and-negative-client) | তৈরি করা হয়নি: নকশা অনুযায়ী একটি ক্যানোনিক্যাল ভাষা | তৈরি করা হয়নি: নকশা অনুযায়ী একটি ক্যানোনিক্যাল ভাষা | তৈরি করা হয়নি: নকশা অনুযায়ী একটি ক্যানোনিক্যাল ভাষা | তৈরি করা হয়নি: নকশা অনুযায়ী একটি ক্যানোনিক্যাল ভাষা | শুধু রেফারেন্স |

## ইন্টারঅ্যাকশন প্যাটার্ন

| আচরণ | Python | TypeScript | C# | Java | Rust | Go (রেফারেন্স) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, নতুন অনুরোধ ID, অস্বচ্ছ আবদ্ধ স্টেট (M7) | পরীক্ষিত: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | পরীক্ষিত: `npm test` চলে `18 test_protocol.py` | পরীক্ষিত: `18 test_protocol.py` এর বিপরীতে `solution/dotnet` | তৈরি করা হয়নি: Java 3.18 নমুনাটি কেবল URL-mode ক্লায়েন্ট | তৈরি করা হয়নি: Rust 3.18-এর কোনো নমুনা নেই; [Rust কার্ডে](cards/rust.md) MRTR-সচেতন প্রতিক্রিয়া টাইপের নাম দেওয়া আছে | শুধু রেফারেন্স |
| অজানা `resultType` প্রত্যাখ্যাত; অনুপস্থিত থাকলে কেবল আগের পিয়ারদের জন্য সম্পূর্ণ বোঝায় (M8) | পরীক্ষিত: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | তৈরি করা হয়নি | তৈরি করা হয়নি | পরীক্ষিত: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) একটি পুনর্লিখন করে `resultType` | তৈরি করা হয়নি | শুধু রেফারেন্স |
| URL-mode elicitation: সুনির্দিষ্ট গন্তব্য, সম্মতি, আগাম ফেচ নয়, ফলাফলের জন্য পুনরায় চেষ্টা (m11) | পরীক্ষিত: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | তৈরি করা হয়নি | তৈরি করা হয়নি | পরীক্ষিত (ক্লায়েন্টের সমতা): `UrlClientTest` এবং `parity_check.py` | তৈরি করা হয়নি | শুধু রেফারেন্স |
| `subscriptions/listen`: ack, filter, পুনরায় শুনুন, পুনরায় চালাবেন না; কল স্ট্রিমে অগ্রগতি (M4, M9) | পরীক্ষিত: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | তৈরি করা হয়নি: সংক্ষিপ্ত বিবরণে TS বা Python চাওয়া হয়েছে | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| অনুমোদন-প্রসঙ্গজুড়ে ব্যক্তিগত ক্যাশ; `listChanged` একবার অবৈধ করে (m5) | পরীক্ষিত: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | পরীক্ষিত: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |

## এক্সটেনশন

| আচরণ | Python | TypeScript | C# | Java | Rust | Go (রেফারেন্স) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (স্থিতিশীল) টেক্সট ফ্যালব্যাকসহ | তৈরি করা হয়নি | পরীক্ষিত: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| Tasks (বেটা): ঐচ্ছিকভাবে চালু, পোল, `tasks/update`, বাতিল, কলার বাইন্ডিং, পুনরারম্ভ (M6) | পরীক্ষিত: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | তৈরি করা হয়নি | পরীক্ষিত: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) সহ `ModelContextProtocol.Extensions.Tasks` | অসমর্থিত বলে প্রত্যাশিত: Java SDK 2.2.0-এর আধুনিক API-তে Tasks নেই | তৈরি করা হয়নি | শুধু রেফারেন্স |
| এক্সটেনশনসহ ও এক্সটেনশন ছাড়া সমঝোতা (m1) | পরীক্ষিত: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | তৈরি করা হয়নি | পরীক্ষিত: `SelfTest.cs` | অসমর্থিত বলে প্রত্যাশিত: কোনো Java এক্সটেনশন পরীক্ষা করে না | তৈরি করা হয়নি | শুধু রেফারেন্স |
| ইভেন্ট (বেটা) ঐচ্ছিক | পরীক্ষিত: `test_events.py` | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| Enterprise-Managed Authorization এবং ক্লায়েন্ট ক্রেডেনশিয়াল (স্থিতিশীল) | পরীক্ষিত: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | পরীক্ষিত: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), শুধু মূল চুক্তি | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |

## ট্রান্সপোর্ট, গেটওয়ে এবং অনুমোদন

| আচরণ | Python | TypeScript | C# | Java | Rust | Go (রেফারেন্স) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` বডির সঙ্গে মেলে; `400` সহ `-32020` (m4) | পরীক্ষিত: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | পরীক্ষিত: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| প্রজেক্ট করা হেডার কখনো অনুমোদন দেয় না; স্কোপ প্রত্যাখ্যান এবং অতিরিক্ত যাচাই | পরীক্ষিত: `test_gateway.py` | পরীক্ষিত: `gateway.test.ts` | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| হপজুড়ে W3C trace context (m2) | পরীক্ষিত: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | পরীক্ষিত: `gateway.test.ts` | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| RFC 9207 `iss` টোকেন অনুরোধের আগে যাচাই (m7) | পরীক্ষিত: `test_gateway.py` অতিরিক্ত যাচাইয়ের পরীক্ষা; `test_enterprise_auth.py` | পরীক্ষিত: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |
| প্রথমে CIMD, সামঞ্জস্যের জন্য বিকল্প হিসেবে DCR (D4, m8) | পরীক্ষিত: `test_enterprise_auth.py` নিবন্ধন পরীক্ষা | পরীক্ষিত: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | তৈরি করা হয়নি | তৈরি করা হয়নি | তৈরি করা হয়নি | শুধু রেফারেন্স |

## দূরবর্তী পর্যবেক্ষণ

তারিখে **2026-12-05 01:47 UTC**, Python `mcp==2.3.0` Microsoft-এর সর্বসাধারণের জন্য উন্মুক্ত
Learn endpoint পর্যবেক্ষণ করেছে। [তারিখযুক্ত ক্যাপচার এবং পুনরুৎপাদন](remote-observations/README.md)
আধুনিক প্রোবের ব্যর্থতাকে স্পষ্টভাবে নির্বাচিত লেগ্যাসি সংযোগ থেকে আলাদা করে।

| দূরবর্তী আচরণ | প্রমাণ এবং অবস্থা |
| --- | --- |
| জুলাই `server/discover` | অসমর্থিত বলে পর্যবেক্ষিত: HTTP 200-এ ছিল `-32601`। কঠোর ক্লায়েন্ট ডাউনগ্রেড প্রত্যাখ্যান করেছে; জুলাইয়ে সমর্থন প্রতিষ্ঠিত হয়নি। |
| লেগ্যাসি ইনিশিয়ালাইজেশন এবং ক্যাটালগ তালিকা | পর্যবেক্ষিত: একটি পৃথক সংযোগে সমঝোতা হয়েছিল **2025-06-18** এবং তিনটি সর্বসাধারণের জন্য উন্মুক্ত টুল তালিকাভুক্ত হয়েছিল। কোনো টুল কল করা হয়নি। |
| অনুমোদন, সাবস্ক্রিপশন, এক্সটেনশন এবং টুল চালানো | যাচাই করা হয়নি: শুধু মেটাডেটা; ঘোষিত সক্ষমতাগুলো পরীক্ষা করা হয়নি। |
| Foundry Toolbox-এর hosted endpoint | যাচাই করা হয়নি: কোনো প্রজেক্ট endpoint বা ক্রেডেনশিয়াল ব্যবহার করা হয়নি। [3.16](../16-foundry-toolbox/README.md) এবং [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) সতর্কতাগুলো বজায় রেখেছে; CI-তে তাদের ক্লায়েন্ট স্থানীয় ফিক্সচার ব্যবহার করে। |
| Inspector, VS Code এবং অন্যান্য ইন্টারঅ্যাকটিভ হোস্ট | এই পর্যবেক্ষণে যাচাই করা হয়নি: এতে Python SDK ক্লায়েন্ট ব্যবহৃত হয়েছে, ওই হোস্টগুলো নয়। |

স্থানীয় `RemoteObservationTests` এই ক্যাপচারগুলো যাচাই করে, যোগাযোগ না করেই
Microsoft Learn-এ এমন একটি নেতিবাচক দাবিও রয়েছে, যা জুলাইয়ের
সমর্থন প্রমাণ করে না। একটি হোস্ট করা এন্ডপয়েন্ট তার SDK বা এই স্ন্যাপশটগুলো থেকে স্বাধীনভাবে পরিবর্তিত হতে পারে; কোনো পর্যবেক্ষণকে প্রোটোকল নিশ্চয়তা হিসেবে উপস্থাপন করবেন না।
স্ন্যাপশটগুলো থেকে স্বাধীনভাবে পরিবর্তিত হতে পারে; কোনো পর্যবেক্ষণকে প্রোটোকল নিশ্চয়তা হিসেবে উপস্থাপন করবেন না।

## এই পৃষ্ঠাটি কীভাবে হালনাগাদ করবেন

1. কোনো ঘর যোগ বা পরিবর্তন করুন কেবল তখনই, যখন নমুনা CI-তে চালানো হয় এমন একটি পরীক্ষা আছে, অথবা উল্লেখ করা আছে
   UNVERIFIED কারণ।
2. তারিখ এবং আপনি যে SDK পিনগুলো পরীক্ষা করেছেন, তা নথিভুক্ত করুন।
3. কোনো SDK এমন একটি বৈশিষ্ট্য যোগ করলে, যা ছিল **সমর্থিত নয় বলে প্রত্যাশিত**, ঘরটি পরিবর্তন করুন
   কেবল একটি পরীক্ষা পাস করার পর।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->