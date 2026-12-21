# MCP 2026-07-28 মাইগ্রেশন তালিকা

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**তালিকার তারিখ:** 2026-12-04.
**ভিত্তি:** `752147d06c4577ba597d187625e29159ffa7b783`.
**অবস্থা:** স্তর ১ মাইগ্রেশন, স্তর ২ অপসারণ এবং স্তর ৩ নমুনার ফলাফলসহ তালিকা;
সমগ্র রিপোজিটরির কাজ সম্পূর্ণ হওয়ার সনদ নয়।
স্তর ১ (মাইগ্রেশন) ফলাফল নথিভুক্ত করা হয়েছে
[স্তর ১-এর ফলাফল](#layer-1-outcomes-migration-pr)। প্রকৃত অপসারণ নথিভুক্ত করা হয়েছে
এ [অপসারণ খতিয়ান](#removal-ledger) এবং
[স্তর ২-এর ফলাফল](#layer-2-outcomes-removal-pr)। নতুন চালানো যায় এমন উদাহরণ এবং
অবশিষ্ট ঘাটতি নথিভুক্ত করা হয়েছে [স্তর ৩-এর ফলাফল](#layer-3-outcomes-feature-pr).

## পরিধি ও পদ্ধতি

রিপোজিটরির কোনো ফাইল সম্পাদনা করার আগে, ট্র্যাক করা ১৩,৮৮৭টি পাথের সবগুলো তালিকাভুক্ত করা হয়েছিল।
প্রতিটি ট্র্যাক করা অনুবাদসহ, টেক্সট ফাইলগুলোতে অনুসন্ধান করা হয়েছিল অনুরোধকৃত
সংস্করণ, জীবনচক্র, Roots, Sampling, Logging, পরিবহন, Tasks এবং অগ্রগতি
সংক্রান্ত প্যাটার্নের জন্য। কীওয়ার্ড মিলে যাওয়া থেকে স্বতন্ত্রভাবে নির্ভরতা ম্যানিফেস্টগুলোর তালিকা করা হয়েছিল।
তালিকায় ৭৭টি ম্যানিফেস্ট, ইংরেজি পাঠের ১৬০টি/নমুনা README বা মডিউল
Markdown এন্ট্রি, পুরোনো বা নতুন প্রোটোকল পরিভাষার সঙ্গে মেলা ১৫৬টি ইংরেজি ফাইল এবং
৫৫টি ভাষার ডিরেক্টরিতে মেলা ২,৮৯৬টি অনূদিত ফাইল পাওয়া গেছে।
এগুলো ফাইলের সংখ্যা, ত্রুটিপূর্ণ নমুনার সংখ্যা নয়।

অনুসন্ধানে অন্তর্ভুক্ত ছিল `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, সেশন স্টোর,
স্টিকি রাউটিং, `roots/list`, `list_roots`, `listRoots`, Roots কলব্যাক/পরিবর্তন
বিজ্ঞপ্তি, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, রিসোর্স সাবস্ক্রিপশন, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, এবং ক্লায়েন্ট-থেকে-সার্ভার অগ্রগতি।
এক্সটেনশন সেটে নোটবুক, স্ক্রিপ্ট, ম্যানিফেস্ট এবং লকফাইলও অন্তর্ভুক্ত ছিল।

আগের পরিবর্তনগুলোতে অধিকাংশ নমুনা ইতিমধ্যেই পোর্ট করা হয়েছে। কোনো শব্দ মিলে যাওয়া
পুরোনো ওয়্যার আচরণের প্রমাণ নয়। উদাহরণস্বরূপ, নেগেটিভ টেস্টে যাচাই করা হয় যে সরিয়ে ফেলা
হেডারটি অনুপস্থিত; Apps পাঠে একটি সাধারণ টুলের নাম `ping`; এবং Java
ব্যবহার করে `initialize` একটি কী জেনারেটরের জন্য। এগুলোর কোনোটিই প্রোটোকলের keep-alive নয়।

## প্রামাণ্য সূত্র এবং অনুরোধের সঙ্গে পার্থক্য

নমুনা শ্রেণিবদ্ধ করার আগে পড়ুন:

- [চূড়ান্ত পরিবর্তন-তালিকা](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [অবচিত বৈশিষ্ট্যের রেজিস্ট্রি](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [রিলিজ-ক্যান্ডিডেট ব্লগ](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK অবচয়](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [বিদ্যমান মাইগ্রেশন পাঠ](../01-CoreConcepts/mcp-2026-07-28.md)
- [চূড়ান্ত সংস্করণ নির্ধারণের নিয়ম](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [চূড়ান্ত MRTR নিয়ম](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks এক্সটেনশন](https://modelcontextprotocol.io/extensions/tasks)

| অনুরোধকৃত বৈশিষ্ট্যগুচ্ছ | যাচাইকৃত অবস্থা ও বাস্তবায়নগত ফলাফল |
| --- | --- |
| হ্যান্ডশেক, প্রোটোকল সেশন হেডার, প্রোটোকল keep-alive | আধুনিক কোর থেকে সরানো হয়েছে; নেগেটিভ টেস্ট এবং ইচ্ছাকৃত সামঞ্জস্য-সংক্রান্ত নথি রাখুন, সক্রিয় ব্যবহারের সুপারিশ নয়। |
| Roots, Sampling, Logging সক্ষমতা | অবচিত, সরানো হয়নি; অপসারণের earliest eligible তারিখ 2027-07-28 বা তার পরের কোনো revision। নতুন উদাহরণে এগুলো যোগ করবেন না। |
| Sampling-এর বিকল্প | প্রামাণ্য রেজিস্ট্রিতে সরাসরি provider API ব্যবহারের সুপারিশ করা হয়েছে। MRTR এখনও-অবচিত Sampling payload-এর সরবরাহ পদ্ধতি বদলায়; এটি Sampling-কে সক্রিয়, অবচয়হীন বৈশিষ্ট্যে পরিণত করে না। বিদ্যমান সরাসরি-provider উদাহরণ পছন্দ করুন। |
| Elicitation | MRTR ব্যবহার করুন। চূড়ান্ত `inputRequests` মানগুলোতে রয়েছে `method` এবং `params`; RC ব্লগের অপ্রচলিত `type`/`schema` আকৃতি অনুলিপি করবেন না। |
| Roots-এর বিকল্প | সুনির্দিষ্ট tool argument, resource URI অথবা server configuration ব্যবহার করুন। এমবেড করা Roots অনুরোধ সামঞ্জস্যের জন্য সমর্থিত, নতুন নকশার পছন্দের পদ্ধতি নয়। |
| অনুরোধের মেটাডেটা | প্রোটোকল সংস্করণ ও ক্লায়েন্ট সক্ষমতা আবশ্যক; ক্লায়েন্ট পরিচয় SHOULD, MUST নয়। এই উদাহরণগুলোতে পরিচয় পাঠান। এটি প্রমাণীকরণ নয়। |
| আবিষ্কার ও HTTP রাউটিং | আবিষ্কার বাস্তবায়ন করুন; HTTP হেডারে method ও protocol version প্রতিফলিত করুন। `Mcp-Name` প্রযোজ্য নামযুক্ত অপারেশনগুলোতে, নির্বিচারে প্রতিটি RPC-তে নয়। |
| ফলাফল ও ক্যাশ-সংকেত | সাধারণ কোর ফলাফলে ব্যবহৃত হয় `complete`; MRTR-এ ব্যবহৃত হয় `input_required`ক্যাশযোগ্য সম্পন্ন আবিষ্কার/তালিকা/পঠন ফলাফলের জন্য প্রয়োজন `ttlMs` এবং `cacheScope`; প্রতিটি ফলাফল ক্যাশযোগ্য নয়। |
| Tasks | এক্সটেনশনটি যোগ করে `resultType: "task"`. সব প্রতিক্রিয়াকে `complete`করতে বাধ্য না করে এটি রাখুন। get/update/cancel; সরানো list/ফলাফল অপারেশন এর বিকল্প নয়। |
| বিজ্ঞপ্তি ও স্ট্রিমিং | পরিবর্তনের জন্য সম্মতিসূচক POST-response subscription ব্যবহার করুন। অগ্রগতি সার্ভার-থেকে-ক্লায়েন্ট এবং অনুরোধ-নির্দিষ্ট। স্বতন্ত্র GET বা event replay/পুনরারম্ভ নেই। |
| লগ | stderr-এ ভাষার logging এবং OpenTelemetry পছন্দ করুন। প্রতি-অনুরোধ প্রোটোকল logging এখনও অবচিত সামঞ্জস্য-আচরণ, নতুন পর্যবেক্ষণযোগ্যতার উদাহরণ নয়। |
| অনুমোদন ও স্কিমা | কোড বিনিময়ের আগে উপস্থিত issuer যাচাই করুন; credential-কে issuer-এর সঙ্গে বাঁধুন; DCR-এর চেয়ে CIMD/প্রাক-নিবন্ধন পছন্দ করুন। স্থানীয় reference এবং সীমাবদ্ধ validation-সহ প্রকৃত JSON Schema 2020-12 সমর্থন ব্যবহার করুন। |
| আক্ষরিক শূন্য-মিল নিরীক্ষা | রাখা অনুবাদ, প্রয়োজনীয় ঐতিহাসিক মাইগ্রেশন প্রতিবেদন/কলআউট, নেগেটিভ টেস্ট এবং বৈধ এমবেড করা সামঞ্জস্য payload-এর সঙ্গে অসংগত। কাঁচা মিলের সংখ্যা জানান এবং প্রতিটি ব্যতিক্রম শ্রেণিবদ্ধ করুন; শূন্য দেখানোর জন্য উপযোগী টেস্ট মুছবেন না বা ইতিহাস নতুন করে লিখবেন না। |

অবচিত বৈশিষ্ট্যের রেজিস্ট্রির এই বক্তব্য যে কোনো বৈশিষ্ট্য সরানো হয়নি *এর
জীবনচক্র নীতি* পরিবর্তন-তালিকার breaking removal-গুলোকে নাকচ করে না।
ঐতিহাসিক রিলিজ-ক্যান্ডিডেট ব্লগ নয়, চূড়ান্ত স্পেসিফিকেশনই চূড়ান্ত নির্দেশনা।

## SDK সমর্থন

প্রোটোকল সমর্থন বড়
সংস্করণ থেকে অনুমান না করে রিলিজ নোট যাচাই করা হয়েছে। সমর্থনের ন্যূনতম সংস্করণ এবং রিপোজিটরিতে পরীক্ষিত/নির্দিষ্ট লক্ষ্য আলাদা।
বর্তমান লক্ষ্যগুলো বজায় রাখুন, যা প্রয়োজন [AGENTS.md](../AGENTS.md)অনুযায়ী;
ইতিমধ্যে মাইগ্রেট করা নমুনাকে সমর্থনকারী প্রথম রিলিজে নামিয়ে না এনে।
স্থানীয় কম্পাইলার বা প্যাকেজ মিরর অনুপস্থিত বলে কোনো নমুনা LEGACY নয়।

| SDK | রিলিজ-প্রমাণে প্রতিষ্ঠিত প্রথম স্থিতিশীল সমর্থন | বিদ্যমান রিপোজিটরি লক্ষ্য | সতর্কতা |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | ব্যবহার করুন `MCPServer` এবং আধুনিক `Client`; প্রকৃত discovery traffic পরীক্ষা করুন। |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) এবং এর সঙ্গে মেলা modular package | 2.4.0; Node adapter 2.1.2 | পুরোনো monolithic/legacy adapter লক্ষ্য নয়। প্যাকেজগুলোর adapter সংস্করণ স্বতন্ত্র। |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | যাচাই করুন discovery/শুধু package reference নয়, প্রতি-অনুরোধ negotiation। |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | ব্যবহার করুন `io.modelcontextprotocol.modern`. রিলিজ নোটে স্পষ্ট বলা হয়েছে, আধুনিক client extension এখনও সমর্থিত নয়। |
| Spring AI | [সমর্থনকারী যাচাইকৃত রিলিজ 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | স্পষ্ট `MODERN` server configuration-এ রয়েছে। সমর্থনকারী earliest release স্বাধীনভাবে প্রতিষ্ঠিত হয়নি। |
| Rust | [শুধু rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` এখনও legacy lifecycle নির্বাচন করে; স্পষ্ট discovery lifecycle ব্যবহার করুন। |
| Inspector | [2.17.0 বর্তমান স্থিতিশীল সংস্করণ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | রিলিজে নিরাপত্তা সংশোধন রয়েছে। মিররের পুরোনো default ব্যবহার করবেন না। |

## নমুনার তালিকা ও সিদ্ধান্ত

বাঁকা বন্ধনীর মধ্যে থাকা পাথগুলো পাশাপাশি থাকা ফোল্ডার বোঝায়, অতিরিক্ত অনিরীক্ষিত প্রকল্প নয়।
`ok` মানে static inventory-তে শনাক্ত করা সক্রিয় নিষিদ্ধ ব্যবহার নেই; কার্যসম্পাদন
তবুও **যাচাই-না-করা** থাকবে, যতক্ষণ না নিচে নথিভুক্ত হয়। সমর্থনকারী SDK সংস্করণ মানেই
দাবি নয় যে প্রতিটি ঐচ্ছিক এক্সটেনশন বাস্তবায়িত। ভাগ করা test manifest-গুলো তাদের মালিকানাধীন নমুনার SDK উত্তরাধিকারসূত্রে পায়; শুধু cloud SDK-নির্ভর উদাহরণ MCP server SDK নয়।
—

| ফাইল/ফোল্ডার | পাঠ | ভাষা/SDK | ব্যবহৃত বৈশিষ্ট্য | অবস্থা (সরানো/অবচিত/ঠিক) | SDK কি 2026-07-28 সমর্থন করে? (হ্যাঁ/না + সংস্করণ) | সিদ্ধান্ত (মাইগ্রেট / অপসারণ / লেগ্যাসি / রাখুন) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | নিরাপত্তা | TypeScript modular SDK | আধুনিক HTTP, CIMD, issuer যাচাই, স্পষ্ট DCR সামঞ্জস্য | ঠিক | হ্যাঁ, 2.4.0 | রাখুন |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | প্রথম সার্ভার | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ঠিক | হ্যাঁ, 2.4.0 / Java 2.2.0-সহ 2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | রাখুন |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | ক্লায়েন্ট | C#, Java, Python, Rust, TypeScript | আধুনিক discovery ও calculator call | ঠিক | হ্যাঁ, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | রাখুন |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | ক্লায়েন্ট তালিকা | C#, Java, Python, TypeScript | সুইটগুলোতে অন্তর্ভুক্ত আধুনিক ক্লায়েন্ট উদাহরণ | ঠিক | হ্যাঁ, মালিকানাধীন suite সংস্করণ নির্দিষ্ট করে | রাখুন |
| `03-GettingStarted/02-client/client_example_rust.rs` | অনাথ ক্লায়েন্ট তালিকা | Rust | লেগ্যাসি `serve()` এবং অস্তিত্বহীন পাশাপাশি calculator path | সরানো হয়েছে | হ্যাঁ, rmcp 3.12.1 বিকল্পটি সমর্থন করে | অপসারণ: স্তর ২-এ সম্পন্ন; চালানো যায় এমন Rust সমাধানের অনুলিপি |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | মডেল ক্লায়েন্ট | C#, Java, Python, Rust, TypeScript | সরাসরি provider integration এবং tool dispatch | ঠিক | হ্যাঁ, মালিকানাধীন manifest-গুলো বর্তমান লক্ষ্য ব্যবহার করে | রাখুন |
| `03-GettingStarted/04-vscode/solution` | VS Code | হোস্ট কনফিগারেশন | স্থানীয় calculator চালু করুন | ঠিক | হ্যাঁ, উল্লেখিত আধুনিক সার্ভার; হোস্ট সমর্থন আলাদা | রাখুন |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | আধুনিক স্থানীয় পরিবহন | ঠিক | হ্যাঁ, 2.4.0 / 2.3.0 | রাখুন |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | বর্তমান modular server, কিন্তু প্যাকেজের বিবরণ অপ্রচলিত | ঠিক | হ্যাঁ, 2.4.0 | মাইগ্রেট: specification label সংশোধন করুন এবং executable যাচাই করুন। **স্তর ১-এ সম্পন্ন:** `package.json` বিবরণে এখন 2026-07-28 বলা হয়েছে; build, raw stdio wire এবং Inspector 2.17.0 যাচাই করা হয়েছে (ফলাফল দেখুন) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | অনুরোধ-নির্দিষ্ট অগ্রগতি এবং stateless call | ঠিক | হ্যাঁ, 2.4.0 / 2.3.0 | রাখুন |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | আধুনিক client, MODERN server, অগ্রগতি | ঠিক | হ্যাঁ, 2.2.0 / Spring AI 2.1.0 | রাখুন |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | স্পষ্ট discovery, stateless HTTP | ঠিক | হ্যাঁ, 3.12.1 | রাখুন |
| `03-GettingStarted/07-aitk/solution` | Toolkit অ্যাসাইনমেন্ট | Python তালিকা | Calculator-এর বর্গমূল টুল | ঠিক | হ্যাঁ, উল্লিখিত Python 2.3.0 সমাধান | রাখুন |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | উন্নত সার্ভার | Python/TypeScript | স্কিমা ও নিম্ন-স্তরের tool handler | ঠিক | হ্যাঁ, 2.3.0 / 2.4.0 | রাখুন |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | স্থানীয় bearer প্রমাণীকরণ | Python/TypeScript | সুরক্ষিত আধুনিক endpoint | ঠিক | হ্যাঁ, 2.3.0 / 2.4.0 | রাখুন |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT ল্যাব | JWT লাইব্রেরি, MCP SDK নেই | Token যাচাইয়ের অনুশীলন | ঠিক | সঙ্গী আধুনিক auth নমুনার মাধ্যমে হ্যাঁ; স্বতন্ত্র MCP dependency নেই | রাখুন |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | সীমাবদ্ধ প্রমাণীকরণ | Python/TypeScript | JWT access token এবং আধুনিক tool | ঠিক | হ্যাঁ, 2.3.0 / 2.4.0 | রাখুন |
| `03-GettingStarted/14-sampling/code/python` | ক্লায়েন্ট-মালিকানাধীন মডেল অনুরোধ | Python | অবচিত Sampling এমবেড করা MRTR, provider callback, সরাসরি LLM তুলনা | অবচিত | হ্যাঁ, 2.3.0; অসমর্থিত-SDK ব্যতিক্রম নয় | অপসারণ: স্তর ২-এ সম্পন্ন; সরাসরি-provider এবং elicitation বিকল্পের লিংক করা হয়েছে |
| `03-GettingStarted/14-sampling/solution/python` | পণ্য-বিবরণের অ্যাসাইনমেন্ট | Python | MRTR-এর মাধ্যমে একই অবচিত Sampling payload | অবচিত | Y, 2.3.0 | অপসারণ: Layer 2-তে করা হয়েছে; প্রতিস্থাপন নোটে উপযোগী শিক্ষণীয় বিষয় রাখা হয়েছে |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI রিসোর্স, স্যান্ডবক্সে চালিত হোস্ট, অ্যাপ টুল কল | ঠিক আছে | Y, core 2.4.0; ext-apps 2.0.4 | রাখুন; অ্যাপ্লিকেশনের টুলের নামকে অপসারিত core RPC থেকে আলাদা করে দেখান |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps লঞ্চার | npm wrapper | চাইল্ড প্রজেক্ট চালু করা | ঠিক আছে | চাইল্ড ম্যানিফেস্টের মাধ্যমে Y | রাখুন |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | বাহ্যিক পরিষেবার সঙ্গে Toolbox আবিষ্কার | ঠিক আছে | Y, MCP 2.3.0; লাইভ পরিষেবা যাচাই করা হয়নি | রাখুন |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | ক্যালকুলেটর | ছয়টি প্রধান ভাষাই | টুল, আবিষ্কার, আধুনিক ট্রান্সপোর্ট | ঠিক আছে | Y, বর্তমান লক্ষ্য সংস্করণ-পিন | রাখুন |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | শেয়ার করা যাচাই | C#, Node, Python | আধুনিক আচরণের ইতিবাচক পরীক্ষা এবং অপসারিত মেথডের নেতিবাচক অ্যাসারশন | ঠিক আছে | Y, সংশ্লিষ্ট নমুনার সংস্করণ-পিন | শুধু পরিবর্তিত অংশের সঙ্গে যুক্ত পরীক্ষাগুলো স্থানান্তর করুন/অপসারিত নমুনা; নেতিবাচক অ্যাসারশন রাখুন |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | ব্যবহারিক ডিপ্লয়মেন্ট | C#/Aspire | আধুনিক HTTP এবং সার্ভিসের ডিফল্ট সেটিংস | ঠিক আছে | Y, MCP 2.4.0; অবকাঠামো প্রকল্পগুলোর MCP নির্ভরতা নেই | রাখুন |
| `04-PracticalImplementation/samples/java/containerapp` | কনটেন্ট নিরাপত্তা | Java/LangChain4j | আধুনিক টুল কল এবং বাহ্যিক নিরাপত্তা provider | ঠিক আছে | Y, আধুনিক client কনফিগার করা হয়েছে; provider-এর জন্য credentials প্রয়োজন | রাখুন |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | ব্যবহারিক সার্ভার | JavaScript, TypeScript, Python | আধুনিক টুল/রিসোর্স/প্রম্পট | ঠিক আছে | Y, 2.4.0 / 2.3.0 | রাখুন |
| `04-PracticalImplementation/pagination` | পৃষ্ঠাঙ্কন | Python | সীমাবদ্ধ তালিকা তৈরি ও কার্সর | ঠিক আছে | Y, শেয়ার করা Python 2.3.0 suite | রাখুন |
| `05-AdvancedTopics/samples` এবং root requirements | শেয়ার করা উন্নত suite | Python | স্পষ্ট handle, MRTR elicitation, অগ্রগতি, সরাসরি provider, queue transport | ঠিক আছে | Y, 2.3.0 | রাখুন; ভাষার সমর্থন আলাদাভাবে বাড়ান |
| `05-AdvancedTopics/mcp-root-contexts` | স্পষ্ট context | Python-এর শেয়ার করা suite | স্পষ্ট আর্গুমেন্ট/রিসোর্স ও অনুমোদিত handle, Roots capability নয় | ঠিক আছে | Y, 2.3.0 | রাখুন: ইতিমধ্যেই একটি কার্যকর প্রতিস্থাপন |
| `05-AdvancedTopics/mcp-sampling` | সরাসরি provider থেকে তৈরি | Python-এর শেয়ার করা suite | Provider Responses API, protocol Sampling নয় | ঠিক আছে | Y, 2.3.0 | রাখুন: registry-প্রস্তাবিত প্রতিস্থাপন |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | আধুনিক সুরক্ষিত সার্ভার | ঠিক আছে | Y, 2.2.0 / 2.1.0 | রাখুন |
| `05-AdvancedTopics/web-search-mcp` | ওয়েব অনুসন্ধান | Python-এর শেয়ার করা suite | অনুসন্ধান টুল এবং সরাসরি provider কল | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent ইন্টিগ্রেশন | Python/নোটবুক | স্থানীয় MCP bridge এবং cloud সীমানা | ঠিক আছে | Y, শেয়ার করা 2.3.0 পিন; লাইভ পরিষেবা যাচাই করা হয়নি | রাখুন |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | হোস্ট করা agent | Provider/agent SDK | বাহ্যিক Toolbox অনুমোদন এবং টুল অনুসন্ধান | ঠিক আছে | সরাসরি MCP server SDK নেই; বাহ্যিক protocol যাচাই করা হয়নি | রাখুন; পরিষেবা-সংস্করণ-সংক্রান্ত সতর্কতাগুলো স্পষ্টভাবে বজায় রাখুন |
| `06-CommunityContributions/samples/python` | CSV অবদান | Python | আধুনিক টুল এবং সীমাবদ্ধ CSV ইনপুট | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `07-LessonsfromEarlyAdoption/samples/python` | প্রাথমিক গ্রহণের পরিস্থিতি | Python | আধুনিক টুল এবং provider-নিরপেক্ষ পরীক্ষা | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `08-BestPractices/samples/python` | সর্বোত্তম অনুশীলন | Python | টুল যাচাই, সীমাবদ্ধ আচরণ, আধুনিক metadata | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `08-BestPractices/reliability-sidecars/python` | নির্ভরযোগ্যতা sidecar | Python, MCP নির্ভরতা নেই | অ্যাপ্লিকেশন-স্তরের পুনঃচেষ্টা ও idempotency | ঠিক আছে | wire SDK নেই; আধুনিক সার্ভারের পাশাপাশি ব্যবহারযোগ্য | রাখুন |
| `09-CaseStudy/docs-mcp/solution/python` | ডকুমেন্টেশন পুনরুদ্ধার | Python | আধুনিক ডকুমেন্টেশন টুল ও অধ্যয়ন পরিকল্পনা | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `09-CaseStudy/docs-mcp/solution/scenario3` | এডিটর ডকুমেন্টেশন | হোস্ট কনফিগারেশন | VS Code-এ বাহ্যিক সার্ভার | ঠিক আছে | বাহ্যিক হোস্ট/সার্ভারের আচরণ যাচাই করা হয়নি | রাখুন |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` এবং root pyproject | ওয়ার্কফ্লো ল্যাব | Python | ব্রাউজার/আবহাওয়া/GitHub টুল, আবিষ্কার, স্পষ্ট অনুমোদন | ঠিক আছে | Y, 2.3.0 | রাখুন |
| `11-MCPServerHandsOnLabs/solution` এবং requirements-test | ডেটাবেস/RAG ল্যাব | Python | আধুনিক টুল, MRTR, অবচিত protocol logging কল | অবচিত | Y, 2.3.0 | log নির্গমন stderr-এ স্থানান্তর করুন এবং নির্ভরশীল যাচাইগুলো হালনাগাদ করুন/ডকুমেন্টেশন **Layer 1-এ সম্পন্ন:** `sales_summary` এর মাধ্যমে stderr-এ log `logging`; wire test, পাঁচটি ল্যাব README এবং `VALIDATION.md` হালনাগাদ (ফলাফল দেখুন) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` ইংরেজি পাঠের গদ্য | পাঠ্যক্রম | ডকুমেন্টেশন এবং ইনলাইন স্নিপেট | বর্তমান ব্যাখ্যা ও ঐতিহাসিক/অবচিত হওয়ার উল্লেখ | ঠিক আছে | স্নিপেটের ক্ষেত্রে সংশ্লিষ্ট SDK টেবিল প্রয়োগ করুন | অবশিষ্ট সুপারিশগুলো স্থানান্তর করুন/শুধু নেভিগেশন; যথার্থ সতর্কতাগুলো অক্ষুণ্ণ রাখুন |
| `01-CoreConcepts/mcp-2026-07-28.md` | কী পরিবর্তন হয়েছে | ঐতিহাসিক তুলনা | ইচ্ছাকৃতভাবে আগের/পরের wire উদাহরণ | ঠিক আছে | চালানোর উপযোগী পুরোনো নমুনা নয় | রাখুন; কখনো মুছবেন না |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | ঐতিহাসিক প্রমাণ | ডকুমেন্টেশন | আগের সংস্করণ ও নথিভুক্ত সীমাবদ্ধতা | ঠিক আছে | চালানো যায় এমন নমুনা নয় | ইতিহাস রাখুন; বর্তমান ফলাফল যুক্ত করুন |
| `translations/**`, `translated_images/**` | তৈরি করা পাঠ্যক্রম | তৈরি করা কপি | পুরোনো protocol উল্লেখ, ইতিমধ্যে অপসারিত ইংরেজি পাঠসহ | অবচিত/অপসারিত উল্লেখ | অনূদিত গদ্য দেখে SDK সমর্থন অনুমান করবেন না | অপরিবর্তিত রাখুন; প্রভাবিত ইংরেজি উৎস থেকে আবার তৈরি করুন |

এই প্রাথমিক তালিকায় অসমর্থিত SDK-র কোনো নিশ্চিত LEGACY নমুনা নেই।
শুধু এই মেশিনে চালানো যায় না বলে আধুনিক-সক্ষম SDK-তে ভুল LEGACY ব্যানার যোগ করবেন না
বৈশিষ্ট্য সমর্থনের ঘাটতি ঘাটতি-তালিকায় থাকা উচিত।

## অপসারণের নথি

Layer 2-তে Layer 1-এর ভিত্তি থেকে নিম্নলিখিত ফাইলগুলো মুছে ফেলা হয়েছে। নিচের path-গুলো
ঐতিহাসিক নথি, আর অস্তিত্বহীন ফাইলের লিংক নয়। সুরক্ষিত
কী পরিবর্তন হয়েছে পাঠ এবং তৈরি করা অনুবাদ অপরিবর্তিত রয়েছে।

| প্রকৃত অপসারণ বা রাখা অংশ | কারণ | এর বদলে যা এসেছে |
| --- | --- | --- |
| মুছুন `03-GettingStarted/02-client/client_example_rust.rs` | পুরোনো lifecycle; চালানো যায় এমন আধুনিক Rust client-এর পুনরাবৃত্তি এবং এর স্বতন্ত্র manifest নেই/পরীক্ষার entry; এমন sibling server-এর উল্লেখ আছে যার অস্তিত্ব নেই | [আধুনিক Rust সমাধান](../03-GettingStarted/02-client/solution/rust/README.md); client পাঠে ওই লিংক রাখা হয়েছে এবং প্রতিস্থাপন নোট যোগ করা হয়েছে |
| মুছুন `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport আধুনিক হলেও Sampling অবচিত; সরাসরি provider তুলনাটি বিদ্যমান generation শিক্ষার পুনরাবৃত্তি | [সরাসরি provider-ভিত্তিক model client](../03-GettingStarted/03-llm-client/README.md), [সরাসরি generation](../05-AdvancedTopics/mcp-sampling/README.md)এবং [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| মুছুন `03-GettingStarted/14-sampling/solution/README.md` এবং `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | পণ্য-অ্যাসাইনমেন্টে একই অবচিত capability-র পুনরাবৃত্তি আছে এবং মুছে ফেলা provider helper-এর ওপর নির্ভরশীল | [পাঠের প্রতিস্থাপন নোট](../03-GettingStarted/14-sampling/README.md); একই অ্যাসাইনমেন্টের পুনরাবৃত্তি বা ভবিষ্যতের নমুনায় ভাঙা লিংক নেই |
| থেকে টিউটোরিয়ালের অংশ ও স্নিপেট সরান `03-GettingStarted/14-sampling/README.md` | পুরোনো লেখায় ভুলভাবে বলা হয়েছিল যে MRTR-এর কারণে Sampling এখন বর্তমান | বিদ্যমান রুটে সংক্ষিপ্ত প্রতিস্থাপন নোট, সঙ্গে সরাসরি provider/বর্তমান elicitation এবং নীতিমালায় নির্ধারিত অবচিত হওয়ার/চেঞ্জলগের লিংক |
| মুছুন `03-GettingStarted/tests/python/test_sampling.py`; কেবল capability-নিরপেক্ষ সুরক্ষা যাচাইগুলো প্রতিস্থাপন করুন | নমুনা-নির্দিষ্ট ক্যাটালগ/provider যাচাইয়ের জন্য আর কোনো সংশ্লিষ্ট নমুনা নেই; সম্পর্কহীন continuation সুরক্ষা মুছে ফেললে পরীক্ষার আওতা কমে যাবে | [শুধু পরীক্ষার জন্য elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regression](../../../03-GettingStarted/tests/python/test_mrtr.py)এবং বিদ্যমান [সরাসরি provider পরীক্ষা](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` প্রমাণীকৃত subject-এর সঙ্গে সংযোগ বজায় রাখে |
| স্বতন্ত্র Roots/Module 05-এ Sampling পাঠের ফোল্ডারের নাম | অপসারণের প্রার্থী নয়: বিষয়বস্তুতে ইতিমধ্যেই স্পষ্ট context শেখানো হয়/সরাসরি API | বর্তমান প্রতিস্থাপনগুলো রাখুন এবং অবচিত হওয়ার নোট স্পষ্ট করুন |
| নামের Apps application tool `ping` | অপসারিত core RPC নয়; সাধারণ `tools/call` নাম অ্যাপ্লিকেশন-নির্ধারিত | Apps-এর কার্যকারিতা রাখুন; বিভ্রান্তি এড়াতে প্রয়োজন হলেই শুধু স্পষ্ট করুন বা নাম বদলান |

মোট ১৫টি ফাইল সরানো হয়েছে: Rust-এর তালিকা, পাঠ ১৪-এর ১৩টি কোড/ডকুমেন্টেশন
ফাইল এবং Sampling test ফাইল। পাঠের রুটটি সংক্ষিপ্ত নোট হিসেবে রয়ে গেছে।
কোনো SDK সংস্করণ বদলায়নি; দুটি অপ্রচলিত manifest সরানো সংস্করণ হালনাগাদ নয়।

আগত নেভিগেশনের সংশোধনগুলো root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, client ও advanced-server পাঠ, Apps
নেভিগেশন, শেয়ার করা Python test ডকুমেন্টেশন এবং বর্তমান `changelog.md`
entry অন্তর্ভুক্ত করে। ঐতিহাসিক changelog/নিরীক্ষার path-এর উল্লেখ ইতিহাস হিসেবে আছে, সক্রিয়
লিংক বা নির্দেশনা হিসেবে নয়। `.github/samples.json` এখন আর নিবন্ধন করে না
মুছে ফেলা নমুনা; প্রতিস্থাপন নোটে Python fence আর প্রত্যাশা করে না এমন ডকুমেন্টেশন snippet পরীক্ষা
এবং CI নির্বাচন regression অবসরপ্রাপ্ত root-গুলো প্রত্যাখ্যান করে।

Continuation-এর অখণ্ডতা, মেয়াদোত্তীর্ণ হওয়া, অনুরোধ/caller-এর সঙ্গে সংযোগ এবং একই replay
বাস্তব SDK elicitation-এর মাধ্যমে পরীক্ষায় রাখা হয়েছে। শুধু পরীক্ষার fixture কোনো
নতুন ঘাটতি-নমুনা, production অনুমোদন ব্যবস্থা বা Layer 3-এর বিকল্প নয়।

## পাঠ্যক্রমের মানচিত্র

ভাষা বলতে চালানো যায় এমন সোর্স বা দেখানো স্নিপেট বোঝায়, অনুবাদ নয়।
Module 03 সাধারণত Python, TypeScript, C#, Java এবং Rust সমর্থন করে; এর JavaScript
ক্যালকুলেটরটিও একটি পূর্ণাঙ্গ উদাহরণ। Module 05 মূলত Python, সঙ্গে Java
OAuth এবং Python/C# hosted agent নিয়ে। নিচে কোনো ভাষা না থাকলে তা SDK ব্যর্থতা বোঝায় না।

| Module/পাঠ | ধারণা | ভাষা বা ধরন |
| --- | --- | --- |
| 00 ভূমিকা; শব্দকোষ | Host, client, server, পরিভাষা | ধারণাভিত্তিক |
| 01 মূল ধারণা; কী পরিবর্তন হয়েছে | টুল/রিসোর্স/প্রম্পট, metadata, আবিষ্কার, ঐতিহাসিক পার্থক্য | Python, JavaScript, C#, Java স্নিপেট; migration ডায়াগ্রাম |
| 02 নিরাপত্তা; নিরাপত্তা নিয়ন্ত্রণ; সর্বোত্তম অনুশীলন এবং দ্রুত-তথ্য পৃষ্ঠা | অনুমোদনের সীমানা, prompt injection, আস্থা, scope | ধারণা, TypeScript CIMD নমুনা |
| 02 Azure Content Safety এবং বাস্তবায়ন নির্দেশিকা | Provider-এর নিরাপত্তা সীমানা | ব্যবহারিক নমুনার সঙ্গে যুক্ত ধারণা |
| 03.01 প্রথম সার্ভার | টুল ও transport | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | আবিষ্কার, টুলের তালিকা/কল করা | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Client-নিয়ন্ত্রিত সরাসরি provider ইন্টিগ্রেশন | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host কনফিগারেশন | JSON এবং চালানো যায় এমন সার্ভারের লিংক |
| 03.05 Stdio | স্থানীয় প্রক্রিয়া transport, stderr ব্যবহারের শৃঙ্খলা | Python, TypeScript, C# |
| 03.06 HTTP streaming | Stateless HTTP, অনুরোধ-নির্দিষ্ট অগ্রগতি | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/model নিয়ে পরীক্ষা | Python অ্যাসাইনমেন্ট এবং host নির্দেশনা |
| 03.08 পরীক্ষা | Wire assertion এবং provider mock | শেয়ার করা Python, Node, C#, Java, Rust suite |
| 03.09 ডিপ্লয়মেন্ট | Stateless ডিপ্লয়মেন্ট এবং অনুমোদন | ধারণাভিত্তিক |
| 03.10 উন্নত | নিম্ন-স্তরের টুল ও যাচাই | Python, TypeScript |
| 03.11 সাধারণ auth | Bearer/JWT access token, scope | Python, TypeScript |
| 03.12 Host | Host-নির্দিষ্ট কনফিগারেশন | JSON এবং নির্দেশনা |
| 03.13 Inspector | টুল আবিষ্কার, চালনা, ডিবাগিং | Inspector কমান্ড |
| 03.14 Sampling-এর প্রতিস্থাপন নোট | সরাসরি provider এবং elicitation-এর দিকনির্দেশ; Layer 2-তে অবচিত টিউটোরিয়াল সরানো হয়েছে | শুধু রেফারেন্স; চালানো যায় এমন Sampling ডেমো নেই |
| 03.15 Apps | UI রিসোর্স, টুল, স্যান্ডবক্সে চালিত host | শুধু TypeScript |
| 03.16 Foundry Toolbox | বাহ্যিক Toolbox টুল | Python; cloud প্রয়োজন |
| 03.17 Stateless core | আবিষ্কার, metadata, স্পষ্ট handle, round-robin listener, ব্যক্তিগত cache hint | Python, TypeScript, C# |
| 03.18 একাধিক round-trip-এ ইনপুট | Elicitation, ব্যবহারকারীর সিদ্ধান্ত, সুরক্ষিত state, retry ID, replay সীমা | Python, TypeScript, C# |
| 03 ক্যালকুলেটর | টুল বাস্তবায়ন, ত্রুটি, আধুনিক wire যাচাই | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 ব্যবহারিক বাস্তবায়ন; পৃষ্ঠাঙ্কন | টুল/রিসোর্স/প্রম্পট, কনটেন্ট নিরাপত্তা, ডিপ্লয়মেন্ট, পৃষ্ঠা বিভাজন | Python, TypeScript, JavaScript, C#, Java; Python-এ পৃষ্ঠা বিভাজন |
| 05.01 ইন্টিগ্রেশন | Provider-এর সীমানা | শেয়ার করা Python |
| 05.02 মাল্টিমোডাল | টাইপযুক্ত ছবি/অডিও/টেক্সট কনটেন্ট | শেয়ার করা Python |
| 05.03 OAuth | OAuth-সুরক্ষিত আধুনিক MCP | Java/Spring AI |
| 05.04 স্পষ্ট context | অনুমোদিত তালিকার আর্গুমেন্ট, resource URI, মেয়াদোত্তীর্ণ handle | শেয়ার করা Python |
| 05.05 রাউটিং | অ্যাপ্লিকেশন রাউটিং; header নির্দেশনা | শেয়ার করা Python; চালানো যায় এমন header gateway নেই |
| 05.06 সরাসরি generation | সরাসরি provider API, বাজেট, ব্যর্থতা সামলানো | শেয়ার করা Python |
| 05.07 স্কেলিং | রেপ্লিকা এবং অ্যাপ্লিকেশনের অবস্থা | ধারণাগত; চালানো যায় এমন রাউন্ড-রবিন উদাহরণ নেই |
| 05.08 নিরাপত্তা | প্রতি অপারেশনে অনুমোদন | Python লিংক ও নির্দেশনা |
| 05.09 ওয়েব অনুসন্ধান | প্রোভাইডার-সমর্থিত টুল | Python |
| 05.10 রিয়েল-টাইম স্ট্রিমিং | সীমাবদ্ধ অগ্রগতি/বাতিলকরণ | শেয়ার করা Python; চালানো যায় এমন সাবস্ক্রিপশন উদাহরণ নেই |
| 05.11 রিয়েল-টাইম অনুসন্ধান | প্রসঙ্গ-সচেতন কোয়েরি | শেয়ার করা Python |
| 05.12 Entra | পরিচয় ও অনুমোদন | নির্দেশনা; ক্লাউড সীমানা |
| 05.13 Foundry এজেন্ট ইন্টিগ্রেশন | MCP ব্রিজ এবং প্রোভাইডার বিচ্ছিন্নতা | Python/নোটবুক |
| 05.14 প্রসঙ্গ প্রকৌশল | প্রসঙ্গ বাজেট ও পুনরুদ্ধার | শেয়ার করা Python |
| 05.15 কাস্টম ট্রান্সপোর্ট | প্রকৃত MCP বার্তা বহনকারী ইন-প্রসেস কিউ | Python |
| 05.16 প্রোটোকল বৈশিষ্ট্য | আবিষ্কার, MRTR elicitation, অগ্রগতি, ক্যাশ ইঙ্গিত | শেয়ার করা Python |
| 05.17 প্রতিপক্ষ এজেন্ট | শেয়ার করা টুল, পরস্পরবিরোধী যুক্তির ভূমিকা | শেয়ার করা Python |
| 05.18 হোস্টেড এজেন্ট | টুলবক্স আবিষ্কার, অনুমোদন, টুল অনুসন্ধান | Python, C#; ক্লাউড আবশ্যক |
| 06 কমিউনিটি | অবদান নকশা এবং সীমাবদ্ধ CSV টুল | Python |
| 07 প্রাথমিক গ্রহণ; Microsoft সার্ভার | পরিস্থিতির সুবিধা-অসুবিধা এবং হোস্ট/সার্ভিস সীমানা | Python পরিস্থিতি ও ধারণাগত নির্দেশনা |
| 08 সেরা অনুশীলন; নির্ভরযোগ্যতার সাইডকার | যাচাইকরণ, পুনঃচেষ্টা, আইডেমপোটেন্সি, বাতিলকরণ | Python |
| 09 কেস স্টাডি সূচি | প্রোডাকশন প্যাটার্ন ও সতর্কতা | ধারণাগত |
| 09 Azure DevOps/YouTube | বাহ্যিক অটোমেশন এবং লেখার অনুমোদন | ধারণাগত/বাহ্যিক |
| 09 API Management | API-থেকে-টুল গেটওয়ে | বাহ্যিক/ক্লাউড নির্দেশনা |
| 09 Docs MCP, পরিস্থিতি 1-3 | পুনরুদ্ধার, অধ্যয়ন পরিকল্পনা, এডিটর ইন্টিগ্রেশন | Python এবং হোস্ট কনফিগারেশন |
| 09 Publora | দূরবর্তী প্রকাশনা এবং অনুমোদন | বাহ্যিক সার্ভিস নির্দেশনা |
| 09 ভ্রমণ এজেন্ট | এজেন্ট অর্কেস্ট্রেশন | বাহ্যিক নমুনার নির্দেশনা |
| 10 ল্যাব 1 | মডেল এবং হোস্ট | টুলকিট কনফিগারেশন |
| 10 ল্যাব 2 | ব্রাউজার টুল এবং মডেল ক্লায়েন্ট | Python |
| 10 ল্যাব 3 | আবহাওয়া সার্ভার এবং Inspector | Python |
| 10 ল্যাব 4 | অনুমোদিত GitHub/VS Code অটোমেশন | Python |
| 11.00 ভূমিকা | ডেটাবেস ইন্টিগ্রেশন | শেয়ার করা Python খুচরা সমাধান |
| 11.01 আর্কিটেকচার | রিপোজিটরি/প্রোভাইডার সীমানা | শেয়ার করা Python খুচরা সমাধান |
| 11.02 নিরাপত্তা | স্টোর অনুমোদন ও টেন্যান্সি | শেয়ার করা Python খুচরা সমাধান |
| 11.03 সেটআপ | নির্ভরতা ও স্থানীয় সার্ভিস | Python, SQL, কনটেইনার |
| 11.04 ডেটাবেস | স্কিমা, সারি-স্তরের নিরাপত্তা, ভেক্টর | SQL |
| 11.05 MCP সার্ভার | আধুনিক লাইফসাইকেল ও MRTR | Python |
| 11.06 টুল | সীমাবদ্ধ খুচরা কোয়েরি | Python |
| 11.07 সেম্যান্টিক অনুসন্ধান | এমবেডিং সীমানা ও পুনরুদ্ধার | Python, PostgreSQL/pgvector |
| 11.08 পরীক্ষা | প্রোটোকল ও ডেটাবেস ইন্টিগ্রেশন | Python |
| 11.09 VS Code | স্থানীয় হোস্ট কনফিগারেশন | JSON |
| 11.10 ডিপ্লয়মেন্ট | সুরক্ষিত দূরবর্তী সীমানা | নির্দেশনা; স্থানীয় নমুনাটি stdio |
| 11.11 মনিটরিং | অ্যাপ্লিকেশন লগ ও মেট্রিক | Python; প্রোটোকল লগিংয়ে মাইগ্রেশন প্রয়োজন |
| 11.12 সেরা অনুশীলন | অনুমোদন, ব্যর্থতা ব্যবস্থাপনা, অপারেশন | শেয়ার করা Python সমাধান |
| 12 টুলিং; 12.01 Copilot অ্যাপ | হোস্ট সেটআপ এবং টুল অনুমোদন | কনফিগারেশন ও নির্দেশনা |

## ঘাটতি বিশ্লেষণ

P1 হলো মূল সার্ভার/ক্লায়েন্টের সঠিকতা এবং সরিয়ে ফেলা শিক্ষণ-উপাদানের প্রতিস্থাপন।
P2 হলো ঐচ্ছিক এক্সটেনশন, অপারেশনাল গভীরতা এবং অতিরিক্ত ভাষাগত সমতা।
P3 হলো সহায়ক শিক্ষণ-পদ্ধতি। প্রস্তাবিত পাথগুলো তৈরি না হওয়া পর্যন্ত লিংক নয়।
সম্পূর্ণ রিপোজিটরির সোর্স অনুসন্ধানে চালানো যায় এমন কোনো `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, বা JSON Schema `2020-12` অনুশীলন স্পষ্টভাবে পাওয়া যায়নি।
SDK-তে অন্তর্নিহিত সমর্থন থাকা মানেই কোনো পাঠে সেই বৈশিষ্ট্য অনুশীলন করানো নয়।

| ধারণা | বর্তমানে অন্তর্ভুক্ত? (কোথায়) | ঘাটতি | প্রস্তাবিত নমুনা | লক্ষ্য মডিউল | ভাষা | অগ্রাধিকার (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| স্টেটলেস অনুরোধ এবং সুস্পষ্ট হ্যান্ডেল | [03.17](../03-GettingStarted/17-stateless-core/README.md), স্তর 3-এ যোগ করা হয়েছে | তিনটি ভাষার জন্য সম্পন্ন; বিতরণকৃত স্থায়িত্ব পরিধির বাইরে | শেয়ার করা অ্যাপ্লিকেশন স্টোর, সুস্পষ্ট বাস্কেট হ্যান্ডেল, দুটি লিসেনার, অ্যাফিনিটি নেই | 03 | Python, TypeScript, C# | P1 |
| আবিষ্কার এবং সংস্করণ নির্বাচন | [03.17](../03-GettingStarted/17-stateless-core/README.md), স্তর 3-এ যোগ করা হয়েছে | তিনটি ভাষার জন্য সম্পন্ন; Python-এর নির্দিষ্ট পিন CI-তে যাচাই করা হয়েছে | প্রকৃত STDIO আবিষ্কার, অসমর্থিত প্রারম্ভিক-সংস্করণ ত্রুটি, HTTP পুনরুদ্ধার, শুধু আধুনিক SDK ক্লায়েন্ট | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), স্তর 3-এ যোগ করা হয়েছে | তিনটি ভাষার জন্য সম্পন্ন; Python-এর নির্দিষ্ট পিন CI-তে যাচাই করা হয়েছে | সংবেদনশীল নয় এমন ব্যবহারকারী ইনপুট, গ্রহণ/প্রত্যাখ্যান/বাতিল, সুরক্ষিত অবস্থা, হুবহু প্রতিধ্বনি এবং নতুন ID | 03 | Python, TypeScript, C# | P1 |
| Roots প্রতিস্থাপন | [03.17](../03-GettingStarted/17-stateless-core/README.md), স্তর 3-এ যোগ করা হয়েছে | তিনটি ভাষার জন্য সম্পন্ন | সাধারণ আর্গুমেন্ট হিসেবে অনুমোদিত নথির কী; নির্বিচার পাথ বা Roots সক্ষমতা নয় | 03 | Python, TypeScript, C# | P1 |
| Sampling প্রতিস্থাপন | 03.03-এ সরাসরি প্রোভাইডার ক্লায়েন্ট; 05.06-এ জেনারেশন; [প্রতিস্থাপন নোট](../03-GettingStarted/14-sampling/README.md) | পুনর্ব্যবহার এবং নতুন ক্রস-ল্যাঙ্গুয়েজ ব্যবহারকারী-ইনপুট/প্রসঙ্গ লিংকের মাধ্যমে সম্পন্ন | Sampling payload-এর পুনরাবৃত্ত নমুনা নয়; MRTR অবচিত Sampling-কে আবার চালু করে না | 03 এবং 05 | বিদ্যমান Python, TypeScript, C#, Java, Rust ক্লায়েন্ট | P1 |
| পরিবর্তন সাবস্ক্রিপশন | প্রোটোকল স্ট্রিমিং পাঠে গদ্য/পাঠ | চালানো যায় এমন ঐচ্ছিক স্ট্রিম, স্বীকৃতি, নোটিফিকেশন ট্যাগিং বা সংযোগ বিচ্ছিন্ন হলে পরিষ্কারের ব্যবস্থা নেই | `mcp-subscriptions` | 05 | Python, TypeScript, C# সোর্স যাচাইয়ের পরে | P2 |
| Tasks এক্সটেনশন | মূল-ধারণা এবং মাইগ্রেশন পাঠের গদ্য | চালানো যায় এমন স্থায়ী টাস্ক/পাওয়া/আপডেট/বাতিল লাইফসাইকেল নেই | `mcp-tasks` সুস্পষ্ট এক্সটেনশন নেগোশিয়েশন এবং টার্মিনাল ত্রুটিসহ | 05 | Python, TypeScript, C# সোর্স যাচাইয়ের পরে; Java 2.2 আধুনিক ক্লায়েন্টের এক্সটেনশন ঘাটতি নিশ্চিত | P2 |
| MCP Apps | চালানো যায় এমন TypeScript সার্ভার/03.15-এ হোস্ট | Python/C# সমতা এবং হোস্ট ম্যাট্রিক্স | আরেকটি TypeScript কপি নয়, বিদ্যমান পাঠটি সম্প্রসারণ করুন | 03.15 | Python, C# শুধু এক্সটেনশন SDK API যাচাই করা হলে | P2 |
| ক্যাশের পরিসর এবং রাউটিং হেডার | [03.17](../03-GettingStarted/17-stateless-core/README.md) গেটওয়ে এবং ওয়্যার যাচাই | হেডারের সামঞ্জস্য/প্রাইভেট শূন্য-TTL ইঙ্গিত অন্তর্ভুক্ত; ক্যাশ-হিট বিচ্ছিন্নতা এখনো স্থগিত | ক্যাশ বাস্তবায়ন বা পরীক্ষিত ক্যাশ পুনর্ব্যবহারের দাবি নেই | 03/05 | Python, TypeScript, C# | সোর্স যাচাইয়ের পরে |
| OpenTelemetry এবং stderr | stderr লগার এবং মনিটরিংবিষয়ক গদ্য | ট্রেস-প্রসঙ্গ প্রচারের অনুশীলন নেই; retail এখনো অবচিত প্রোটোকল লগ তৈরি করে | `mcp-observability`, সুস্পষ্ট `_meta` প্রসঙ্গ এবং stderr ধারণ | 05 | Python, TypeScript, C# সোর্স যাচাইয়ের পরে | P2 |
| অনুমোদন আরও শক্তিশালী করা | TypeScript CIMD নমুনা এবং issuer পরীক্ষা | অতিরিক্ত ভাষাগত সমতা; বাহ্যিক auth সার্ভিস পরীক্ষিত বলে ধরে নেওয়া যায় না | পুনরাবৃত্তি না করে বিদ্যমান auth পাঠটি সম্প্রসারণ করুন | 02 | Python, C# যাচাইকৃত auth SDK সমর্থনের পরে | P2 |
| সম্পূর্ণ JSON Schema 2020-12 | সাধারণভাবে তৈরি করা স্কিমা | নির্দিষ্ট `$defs`/`$ref`/কম্পোজিশন এবং নন-অবজেক্ট আউটপুটের প্রদর্শনী নেই | `mcp-json-schema` শুধু স্থানীয় রেফারেন্স রেজোলিউশন এবং যাচাইকরণ-সীমাসহ | 05 | Python, TypeScript, C# সোর্স যাচাইয়ের পরে | P2 |
| মাইগ্রেশনের আগে/মাইগ্রেশনের পরে | সুরক্ষিত 01 কী পরিবর্তন হয়েছে পাঠ | পাশাপাশি তুলনামূলক মাইগ্রেশন ডিফ চালানো যায় না | প্রতিস্থাপনের উদাহরণ প্রমাণিত হলে বিদ্যমান পাঠে টীকা-সহ ডিফ যোগ করুন | 01 | প্রথমে Python; পুরোনো সুপারিশগুলো পুনরুজ্জীবিত করবেন না | P3 |

## যাচাইকরণ পরিকল্পনা ও প্রমাণ

**ইনভেন্টরি সম্পন্ন:** সম্পূর্ণ ট্র্যাক করা-ফাইল স্ক্যান, SDK ম্যানিফেস্ট, ইংরেজি বিষয়সূচি,
সরকারি স্পেসিফিকেশনের সঙ্গে তুলনা, এবং রিলিজ-নোটে সমর্থন যাচাই।
**স্তর 1 সম্পাদনের প্রমাণ:** নথিভুক্ত
[স্তর 1-এর ফলাফল](#layer-1-outcomes-migration-pr)। স্তর 1-এ যেসব নমুনা পরিবর্তন করা হয়নি, সেগুলো
আবার চালানো হয়নি, এবং রিপোজিটরির আগের পরীক্ষার দাবিগুলো নতুন
প্রমাণ নয়।

প্রাথমিক পরিবেশ অনুসন্ধানে কেবল Windows Store Python launcher পাওয়া গেছে; PATH-এ
Node/npm/Java/Maven/Rust কমান্ড ছিল না, এবং .NET launcher জানিয়েছে যে কোনো
SDK ইনস্টল করা নেই। Python ইনভেন্টরি চালানোর প্রচেষ্টা Python প্রসেস শুরু করতে পারেনি এবং
সেটি থামানো হয়; সম্পন্ন ইনভেন্টরিতে PowerShell/এর পরিবর্তে .NET ব্যবহৃত হয়েছে।
নির্দিষ্ট অনুপস্থিত-টুল ত্রুটির পর বিচ্ছিন্নভাবে টুল সরবরাহের চেষ্টা করুন; শেয়ার করা
মেশিনের সেটিংস পরিবর্তন করবেন না। অনুপলব্ধ রানটাইমের জন্য
sandbox-কে দোষ দেবেন না বা নমুনাটিকে ভুলভাবে LEGACY বলবেন না।

প্রতিটি পরিবর্তিত/বা নতুন নমুনার জন্য নথিভুক্ত করুন: সুনির্দিষ্ট SDK/রানটাইম, বিল্ড/পরীক্ষার কমান্ড,
এক্সিট কোড, প্রোটোকল/সংস্করণ ত্রুটি, অনুরোধের মেটাডেটা, `resultType`, ক্যাশ ইঙ্গিত,
এতে প্রকাশিত বৈশিষ্ট্য, এবং Inspector 2.17.0-এর ফলাফল। অবচিতকরণ সতর্কতা এলে ব্যর্থ হিসেবে ধরুন।
Raw HTTP-এর জন্য আবশ্যক হেডার এবং প্রোটোকল সেশন-স্টেটের অনুপস্থিতি যাচাই করুন।
শুধু পরীক্ষায় প্রোভাইডার সীমানা মক করুন; লাইভ-প্রোভাইডার যাচাই আলাদাভাবে জানান।
যাচাইকরণের জন্য শুরু করা প্রতিটি প্রসেস পরিষ্কারভাবে বন্ধ করুন।

ইংরেজি ও অনূদিত সংস্করণে স্থানীয় লিংক-টার্গেট ও ফ্র্যাগমেন্ট যাচাই চালান;
আগে থেকেই থাকা অনূদিত ত্রুটি ও নতুন রিগ্রেশন আলাদা করে দেখুন। অনুবাদ ফাইল
ম্যানুয়ালি মেরামত করা যাবে না। বাহ্যিক লিংকের প্রাপ্যতা আলাদা নেটওয়ার্ক
যাচাই; শুধু সিনট্যাক্স পরীক্ষা করা Markdown grep লিংক পরীক্ষক নয়।
কোনো শ্রেণির যাচাই বাকি থাকলে বা ব্যর্থ হলে ভাঙা লিংক একটিও নেই বলে দাবি করবেন না।

## স্তর 1-এর ফলাফল (মাইগ্রেশন PR)

তারিখ: 2026-12-04। ব্রাঞ্চ `leestott-migrate-samples-mcp-2026-07-28`.

### যে পরিবর্তনগুলো করা হয়েছে

| পাথ | পরিবর্তন | কারণ |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` লগ `sales_summary row_count=<n>` Python-এর মাধ্যমে `logging` (stderr-এ) এর পরিবর্তে `ctx.session.send_log_message` | প্রোটোকল Logging সক্ষমতা 2026-07-28 তারিখে অবচিত হয়েছে; SDK সহায়ক ফাংশনটি বেসলাইন রানে `MCPDeprecationWarning` (4টি সতর্কতা দিয়েছে) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | কল `logging.basicConfig(level=logging.INFO)` টেস্ট সার্ভারের এন্ট্রি পয়েন্টে | ওয়্যার পরীক্ষায় stderr লাইনটি দৃশ্যমান করুন |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` ফিক্সচার stderr ধারণ করে; `test_wire_mrtr_and_stderr_logging` কোনোটি নেই বলে যাচাই করে `notifications/message` এমনকি `io.modelcontextprotocol/logLevel: info`ও যাচাই করে যে stderr লাইনটি এসেছে এবং পুনঃচেষ্টায় কোনো লগ নোটিফিকেশন পাঠানো হয়নি | প্রোটোকল লগ নোটিফিকেশন এসেছে—এমন দাবির পরীক্ষা প্রতিস্থাপন করে |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | পাঠে এখন বলা হয়েছে যে অপারেটর লগ stderr-এ যায় এবং প্রোটোকল লগ নোটিফিকেশন পাঠানো হয় না; `08-Testing` এতে দেখানো হয়েছে একটি `-W error` pytest কমান্ড | ইংরেজি পাঠগুলোকে কোডের সঙ্গে সামঞ্জস্যপূর্ণ রাখুন |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | আপডেট করা সারি এবং একটি "2026-12-04 পুনঃযাচাইকরণ" উপবিভাগ | ব্যতিক্রম ও প্রমাণ নথিভুক্ত করুন |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` বলছে 2026-07-28 (ছিল 2025-11-25) | পুরোনো লেবেল; কোডে আগে থেকেই ব্যবহৃত হয়েছে `serveStdio` দিয়ে `legacy: "reject"` |
| `changelog.md` | নতুন "December 4, 2026" এন্ট্রি | উল্লেখযোগ্য পরিবর্তনের জন্য রিপোজিটরির রীতি |

### SDK সংস্করণ আপডেট

কোনোটিই নয়। প্রতিটি ম্যানিফেস্ট ইতিমধ্যে AGENTS.md-এর লক্ষ্য পিনের সঙ্গে মেলে (Python `mcp`
2.3.0, Node adapter 2.1.2-সহ TypeScript 2.4.0, C# net10.0-এ 2.4.0, Java SDK
Spring AI 2.1.0-সহ 2.2.0, `rmcp` 3.12.1, Inspector 2.17.0)। সমর্থনের ন্যূনতম সংস্করণ
ওপরের SDK সারণিতে আলাদাভাবে জানানো হয়েছে এবং কোনো সংস্করণই পুরোনো করা হয়নি।

### যাচাইকৃত এন্ট্রি পয়েন্ট (স্থির পর্যালোচনা; পরিবর্তনের দরকার নেই)

| ক্ষেত্র | প্রমাণ | ফলাফল |
| --- | --- | --- |
| TypeScript/JavaScript ক্লায়েন্ট | `versionNegotiation` 2026-07-28-এ পিন করা | আধুনিক; পরিবর্তন নেই |
| TypeScript/JavaScript stdio সার্ভার | `serveStdio(..., { legacy: "reject" })` | আধুনিক; পরিবর্তন নেই |
| TypeScript/JavaScript HTTP সার্ভার | `createMcpHandler` প্রতি-অনুরোধ ট্রান্সপোর্ট | আধুনিক; পরিবর্তন নেই |
| C# | প্রতিটি ক্লায়েন্ট সেট করে `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP সার্ভার ব্যবহার করে `WithHttpTransport(o => o.Stateless = true)` | আধুনিক; পরিবর্তন নেই |
| Java | প্রতিটি import হলো `io.modelcontextprotocol.modern.*`; Spring AI সার্ভার নির্বাচন করে `MODERN` | আধুনিক; পরিবর্তন নেই |
| Rust stdio সার্ভার (`01-first-server/solution/rust`, `samples/rust`) | এগুলো কল করে `.serve(stdio())` কিন্তু ওভাররাইড করে `supported_protocol_versions()` শুধু `[V_2026_07_28]` তে। rmcp 3.12.1-এ `serve_server_with_ct_inner` উত্তর দেয় `server/discover`, সম্পূর্ণ inline `_meta`সহ প্রথম অনুরোধ গ্রহণ করে, এবং প্রত্যাখ্যান করে `initialize` কারণ `negotiate_protocol_version` হ্যান্ডশেক ছাড়া কোনো সংস্করণ খুঁজে পায় না। ইনভেন্টরিতে সতর্কতাটি `serve()` ক্লায়েন্ট-পক্ষের ক্ষেত্রে প্রযোজ্য। | সোর্স পড়ে আধুনিক বলে প্রতীয়মান; **সম্পাদনের মাধ্যমে যাচাই করা হয়নি** (Rust toolchain সরবরাহ করা হয়নি; কোনো Rust ফাইল পরিবর্তন করা হয়নি) |
| Python `docs_client.py` | ডিফল্ট হলো `PROTOCOL_VERSION` বাস্তব `send_discover`; `--legacy-server` একটি স্পষ্ট বাহ্যিক এন্ডপয়েন্টের জন্য অপ্ট-ইন করা হয়, stderr-এ একটি বিজ্ঞপ্তি দেখায় এবং বান্ডল করা ডেমোর জন্য প্রত্যাখ্যাত হয় | ইচ্ছাকৃত সামঞ্জস্যের বিকল্প; কোনো পরিবর্তন নেই |
| Python `ClientSession(*streams)` চালানো হয়েছিল `05-AdvancedTopics/samples/queue_transport.py` | চালানো হয়েছে `python -W error`: আবিষ্কারের তালিকায় 2026-07-28 রয়েছে, `tools/list` এবং `tools/call` সফল হয়, exit 0 | আধুনিক; কোনো পরিবর্তন নেই |
| অনাথ `client_example_rust.rs`, lesson-14 স্যাম্পলিং ফোল্ডার | স্পর্শ করা হয়নি | অপসারণ স্তরের অন্তর্ভুক্ত |

### যাচাইকরণের প্রমাণ

হোস্ট রানটাইমগুলো একটি বিচ্ছিন্ন সেশন ফোল্ডারে প্রস্তুত করা হয়েছিল; কোনো শেয়ার্ড
পরিবেশ পরিবর্তন করা হয়নি। Python 3.13.17 (অফিশিয়াল NuGet প্যাকেজ), Node 26.14.0
(অফিশিয়ালটির সঙ্গে SHA-256 মিলিয়ে যাচাই করা হয়েছে `SHASUMS256.txt`) এবং npm 11.21.3।

| পরীক্ষা | কমান্ড (উল্লিখিত ডিরেক্টরি থেকে) | ফলাফল |
| --- | --- | --- |
| সংশোধনের আগের Labs-এর বেসলাইন | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` চালিয়ে `11-MCPServerHandsOnLabs/solution` | ৩৯টি পাস, ১টি স্কিপ, ৪টি `MCPDeprecationWarning` থেকে `server.py:99` |
| ফিল্টারটি পুরোনো কোড ধরেছে | পুরোনোটি দিয়ে একই কমান্ড `server.py` পুনঃস্থাপন করা হয়েছে | ৪টি ব্যর্থ |
| সংশোধনের পর Labs | একই কমান্ড | ৩৯টি পাস, ১টি স্কিপ, কোনো সতর্কতা নেই (চূড়ান্ত রান 2026-12-04 16:42 UTC) |
| Labs ইনস্টল ও কম্পাইল (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | কোনো ভাঙা requirements নেই; exit 0 |
| TypeScript stdio বিল্ড | `npm ci` তারপর `npm run build` চালিয়ে `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio wire | stdio-র ওপর Raw JSON-RPC | `server/discover` ফেরত দেয় `resultType: "complete"` সহ `supportedVersions: ["2026-07-28"]`; `tools/list` এবং `tools/call` সফল হয়; `ping` এবং `initialize` -32601 ফেরত দেয়; stdout-এ শুধু JSON-RPC থাকে |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` এবং `tools/call` | সফল হয় |
| Queue transport নমুনা | `python -W error queue_transport.py` চালিয়ে `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` পরিবর্তিত ৭টি Markdown ফাইলে, বেসলাইনের সঙ্গে তুলনা করে | পরিবর্তনের আগে ও পরে ৩৫১টি ফলাফল; নতুন কোনো ফলাফল নেই (সবই আগে থেকে ছিল, প্রধানত MD013/MD022/পুরোনো `changelog.md` এন্ট্রিগুলোতে MD032) |
| স্থানীয় লিংক ও ফ্র্যাগমেন্ট | পরিবর্তিত ৭টি Markdown ফাইলের ওপর স্ক্রিপ্ট | ৮০টি স্থানীয় লিংক পরীক্ষা করা হয়েছে, ০টি অনুপস্থিত, ০টি ভুল ফ্র্যাগমেন্ট |

### যাচাই না-করা বিষয় ও প্রতিবন্ধকতা

- **Labs ডেটাবেস পরীক্ষা.** একটি পরীক্ষা স্কিপ করা হয়েছে, কারণ `TEST_DATABASE_URL` সেট করা নেই। কোনো লাইভ PostgreSQL/pgvector উপলভ্য ছিল না।
- **স্থানীয় `httpx2` পিন.** `requirements-test.txt` 2.17.0 পিন করে; একমাত্র পৌঁছানো যায় এমন ইনডেক্স (একটি পুরোনো Microsoft প্যাকেজ প্রক্সি) সর্বোচ্চ 2.16.2 পর্যন্ত যায় এবং `files.pythonhosted.org` এই হোস্ট থেকে TLS হ্যান্ডশেক ব্যর্থ হয়। স্থানীয় Labs স্যুটটি 2.16.2 দিয়ে চালানো হয়েছে। TLS এড়ানোর কোনো ফ্ল্যাগ বা গ্লোবাল ইনস্টল ব্যবহার করা হয়নি। **সমন্বয়কারী জানিয়েছেন, আপস্ট্রিম CI আপডেট:** [layer 1 Linux Labs কাজ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) সঠিক সংস্করণটি ইনস্টল করেছে `mcp==2.3.0` এবং `httpx2==2.17.0`; `python -m pytest -q` ফেরত দিয়েছে `39 passed, 1 skipped in 3.00s` সংস্করণ `2026-12-04T16:51:34.6614726Z`। এতে CI-তে নির্দিষ্ট পিনসহ অফলাইন Labs চালানোর বিষয়টি সমাধান হয়েছে, স্থানীয় মিররের সীমাবদ্ধতা নয়।
- **Labs সার্ভারের জন্য Inspector.** এই পরিবর্তনের জন্য আবার চালানো হয়নি; আগের নথিভুক্ত রানটি রয়েছে `VALIDATION.md`। stdio wire পরীক্ষায় একই আচরণ যাচাই করা হয়।
- **Inspector-এর ওয়েব মোড.** Inspector 2.17.0-তে ডিফল্ট হিসেবে লেগ্যাসি প্রোটোকল যুগ নির্ধারিত, তাই আধুনিক-শুধু সার্ভারের বিরুদ্ধে CLI-এর তাৎক্ষণিক রান প্রত্যাখ্যাত হয়, যদি না `--protocol-era modern` পাস করা হয়। বিদ্যমান `npm run inspector` স্ক্রিপ্ট ও README-গুলো পরিবর্তন করা হয়নি; ব্যবহারকারীরা UI-তে আধুনিক যুগ নির্বাচন করেন। শুধু পর্যবেক্ষণ হিসেবে নথিভুক্ত।
- **TypeScript stdio সংস্করণ পিনিং.** `serveStdio` সংযোগটিকে প্রথম অনুরোধের সংস্করণে পিন করে। প্রথম অনুরোধ হিসেবে একটি অবৈধ `protocolVersion` দিলে -32022 ফেরত আসে, কিন্তু বৈধ প্রথম অনুরোধের পর ভিন্ন সংস্করণ প্রত্যাখ্যান করা হয় না। এটি TypeScript SDK 2.4.0 মাইগ্রেশন নোটের সঙ্গে মেলে এবং নমুনার কোনো ত্রুটি নয়।
- **layer 1-এ চালানো হয়নি:** Java, C# ও Rust নমুনা (কোনো JDK/Maven, .NET SDK বা Rust toolchain প্রস্তুত করা হয়নি, এবং ওই কোডের কোনো পরিবর্তনও হয়নি); পাশাপাশি সেই নমুনা স্যুটগুলোও, যেগুলো layer 1 স্পর্শ করেনি। এগুলোকে সমর্থনের ঘাটতি বা LEGACY অবস্থা হিসেবে ব্যাখ্যা করবেন না।
- **রিপোজিটরির লিংক বেসলাইন (সমন্বয়কারীর প্রতিবেদনে).** 8,375টি ট্র্যাক করা Markdown ফাইল এবং 36,470টি স্থানীয়-লক্ষ্য প্রার্থী পরীক্ষা করা হয়েছে; inline-code-এর 56টি false positive বাদ দেওয়া হয়েছে। অনুপস্থিত স্থানীয় লক্ষ্য: ইংরেজি 0, তৈরি করা অনুবাদ 2,413টি (উদাহরণস্বরূপ `translations/ar/01-CoreConcepts/README.md:71` থেকে `./mcp-2026-07-28-release-candidate.md`, এবং `translations/ar/02-Security/README.md:492` থেকে `./mcp-security-best-practices-2025.md`)। এগুলো এই কাজের আগের এবং হাতে সম্পাদনা করা যায় না। বাহ্যিক HTTP লিংক (54,630টি উপস্থিতি) এবং ফ্র্যাগমেন্টযুক্ত 973টি লিংক পরীক্ষা করা হয়নি, তাই রিপোজিটরি জুড়ে “কোনো ভাঙা লিংক নেই” এমন দাবি করা হচ্ছে না।

### শ্রেণিবদ্ধ grep ব্যতিক্রম

ইচ্ছাকৃতভাবে আক্ষরিক শূন্য-ম্যাচ grep তৈরি করা হয়নি। সুরক্ষিত মাইগ্রেশন পাঠের বাইরে অবশিষ্ট হিটগুলো হলো:
নিচেরগুলো:

- এমন নেতিবাচক অ্যাসারশন, যেখানে বলা হয় `Mcp-Session-Id` অনুপস্থিত: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, এবং Java ও Rust পরীক্ষা।
- `05-AdvancedTopics/tests/test_advanced.py:195`, যা অ্যাসার্ট করে যে `ping` এবং `logging/setLevel` প্রত্যাখ্যাত হয়।
- ঐতিহাসিক বা ব্যাখ্যামূলক `2025-11-25` এর পাঠ্য `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` এবং `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` এবং `03-GettingStarted/tests/python/test_sampling.py` layer 1-এ ছিল; দুটিই layer 2-তে সরানো হয়েছে।
- সমস্ত `translations/` কনটেন্ট, যা সম্পাদনা না করে পুনরায় তৈরি করা হয়।

### অনুবাদ পুনরায় তৈরির প্রয়োজন এমন ইংরেজি ফাইল

শুধু Markdown অনুবাদ করা হয়। `translations/` পরিবর্তন করা হয়নি।

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown-বহির্ভূত পরিবর্তন (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) এবং এই কাজের প্রতিবেদন পুনরায় তৈরির প্রয়োজন নেই।

## Layer 2-এর ফলাফল (অপসারণ PR)

তারিখ: 2026-12-04। ব্রাঞ্চ `leestott-mcp-invalid-sample-removals`.
বেস: `leestott-migrate-samples-mcp-2026-07-28` এ
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

এই [অপসারণের হিসাবখাতা](#removal-ledger) প্রতিটি প্রকৃত মুছে ফেলা আইটেম এবং তার
প্রতিস্থাপন নথিভুক্ত করে। SDK আপগ্রেড, নতুন কারিকুলাম নমুনা বা হাতে করা অনুবাদ সম্পাদনা নেই।

### অপসারণের যাচাইকরণ প্রমাণ

স্থানীয় রানটাইম: বিচ্ছিন্ন CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, এবং httpx2 **2.16.2**.
প্রোভাইডারের সংস্করণটি ডায়াগনস্টিক বিকল্প, রিপোজিটরির
OpenAI 3.61.0 পিন নয়; নিচের সীমাবদ্ধতা দেখুন। কোনো ম্যানিফেস্টের সংস্করণ কমানো হয়নি।
Node 26.14.0 ক্যাশে থাকা Inspector 2.17.0 লঞ্চারটি সরাসরি চালায়, যার
`MCP_CATALOG_PATH` ব্যবহারকারীর হোম ডিরেক্টরির বদলে সেশন-সম্পর্কিত আর্টিফ্যাক্টে সীমাবদ্ধ।
অন্যথায় উল্লেখ না থাকলে, নিচের সব কমান্ড রিপোজিটরির রুট থেকে চালানো হয়েছে।

| পরীক্ষা | কমান্ড বা প্রমাণ | ফলাফল |
| --- | --- | --- |
| নির্দিষ্ট ধারাবাহিকতা/auth রিগ্রেশন | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | ৪.২০ সেকেন্ডে ১১টি পাস; কোনো সতর্কতা নেই |
| টিকে থাকা Module 03 Python স্যুট | একই সতর্কতা-ফ্ল্যাগসহ `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | ৩৯.৭২ সেকেন্ডে ৪৭টি পাস; প্রকৃত SDK stdio/HTTP, সরাসরি-প্রোভাইডার সীমান্ত মক করা হয়েছে, কোনো সতর্কতা নেই |
| কালেকশন, নির্ভরতা, সিনট্যাক্স | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | ৪৭টি কালেক্ট হয়েছে; কোনো ভাঙা requirements নেই; exit 0 |
| স্যুট নির্বাচন ও রেজিস্ট্রি | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | ৫১টি পাস; চালানো যায় এমন ৩০টি স্যুট রুট নির্বাচিত; অবসরপ্রাপ্ত নমুনার কোনো রুট নেই |
| বিদ্যমান বর্তমান MRTR প্রতিস্থাপন | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0; `Protocol: 2026-07-28 complete`, সাতটি টুল, রিসোর্স/প্রম্পটের ফলাফল, `beginner brief about weather`, তিনটি পর্যবেক্ষণ |
| Inspector, শুধু পরীক্ষার জন্য ফিক্সচার | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; পুনরায় চালান `--method tools/call --tool-name list_records` | তালিকাভুক্ত করে `record` এবং `list_records`; একটি খালি তালিকা ফেরত দেয়, `isError: false`; exit 0 |
| Inspector, টিকে থাকা MRTR সার্ভার | একই `tools/list` কমান্ডটি দিয়ে `05-AdvancedTopics/samples/advanced_server.py` | সাতটি বর্তমান টুল; exit 0। SDK ক্লায়েন্ট পরীক্ষায় ইন্টার‌্যাক্টিভ elicitation পরীক্ষা করা হয়েছে/এই CLI কলটিতে নয় |
| সব ইংরেজি স্থানীয় লিংক ও অ্যাঙ্কর | শুধু-পঠন `md_link_audit.py --english` layer 1 সেশন থেকে, এই সেশনে JSON প্রতিবেদনসহ | ১৭৭টি ইংরেজি Markdown ফাইল, ১,৬৯৬টি স্থানীয় লিংক, ০টি অনুপস্থিত লক্ষ্য, ০টি ভুল ফ্র্যাগমেন্ট; ১,০৬১টি বাহ্যিক লিংক আনা হয়নি |
| পুরো রিপোজিটরির স্থানীয় লক্ষ্য | সমন্বয়কারীর inline/রেফারেন্স PowerShell অডিট, মুছে ফেলার আইটেম stage করার পর | 8,372টি Markdown ফাইল, 36,370টি স্থানীয় গন্তব্যের প্রার্থী, ইংরেজিতে 0টি অনুপস্থিত; তৈরি করা অনুবাদে 2,468টি অনুপস্থিত |
| সুরক্ষিত ফাইল ও মুছে ফেলা আইটেম | `git diff --cached --exit-code` অনুবাদ, অনূদিত ছবি, what's-changed পাঠ এবং Module 05-এর উভয় প্রতিস্থাপন পাঠের জন্য; মুছে ফেলা সব path-এর ফাইলসিস্টেমে অস্তিত্ব যাচাই | সুরক্ষিত কনটেন্ট অপরিবর্তিত; মুছে ফেলা লক্ষ্যগুলো অনুপস্থিত |

সংরক্ষিত কভারেজ: অন্তর্বর্তী `input_required` এবং সম্পূর্ণ ফলাফল, আবিষ্কার,
ক্যাশে-সংক্রান্ত ইঙ্গিত, অসমর্থিত সংস্করণ-সংক্রান্ত ত্রুটি, অনুপস্থিত elicitation সক্ষমতা,
পরিবর্তিত/মেয়াদোত্তীর্ণ অবস্থা, পরিবর্তিত আর্গুমেন্ট, ভুল টুলের পুনর্ব্যবহার, প্রমাণীকৃত
বিষয়-সংযোগ, গৃহীত/প্রত্যাখ্যাত/বাতিল ইনপুট এবং অভিন্ন পুনরায় চালানো।
কাঁচা authorization পুনঃচেষ্টাগুলোতে এখন নতুন JSON-RPC ID ব্যবহার হয়। বিদ্যমান নেতিবাচক
সরানো হেডারগুলোর wire অ্যাসারশন/method অক্ষত আছে।

### অপসারণের বাকি সীমাবদ্ধতা

- **Markdown lint পরিষ্কার নয়.** ডিফল্ট `markdownlint-cli2` দশটি
  পরিবর্তিত Markdown ফাইলে 757টি ফলাফল দেখায়, layer 1 বেসলাইনের 747টির তুলনায়।
  শুধু MD013 (৮০-কলামের লাইনের দৈর্ঘ্য) যোগ করা লাইনগুলোতে দেখা যায়, প্রধানত
  প্রয়োজনীয় তালিকা/প্রমাণের টেবিলগুলোতে; দৈর্ঘ্যসংক্রান্ত নিয়ম ছাড়া নতুন কোনো নিয়মভিত্তিক ব্যর্থতা নেই।
  রিপোজিটরিতে যুক্তিসংগত দৈর্ঘ্যের অনুরোধ করা হয়েছে, কঠোর সীমা নয়। বিদ্যমান
  ফরম্যাটিং এই অপসারণ স্তরের অংশ হিসেবে নতুন করে লেখা হয়নি।
- **সঠিক স্থানীয় নির্ভরতার সেট: যাচাই করা হয়নি.** কনফিগার করা প্যাকেজ প্রক্সিতে
  OpenAI কেবল 3.60.0 পর্যন্ত আছে, তাই অপরিবর্তিত
  `openai==3.61.0` নির্ভরতা ইনস্টল করতে গেলে ব্যর্থ হয়। সরাসরি PyPI-তে
  `files.pythonhosted.org`TLS হ্যান্ডশেক ব্যর্থ হয়। ৪৭টি পরীক্ষার রানে ডায়াগনস্টিক OpenAI 3.60.0 ব্যবহার করা হয়েছে;
  এটি প্রোভাইডারের সঠিক পিন নিশ্চিত করে না। কোনো অনিরাপদ TLS ওভাররাইড,
  শেয়ার্ড মেশিনের সেটিং পরিবর্তন বা রিপোজিটরির পিন পরিবর্তন করা হয়নি।
- **তৈরি করা অনুবাদগুলো পুনরায় তৈরি করা দরকার.** স্থানীয় অনুপস্থিত
  লক্ষ্যগুলোর মধ্যে বেসলাইনের 2,413টি ছাড়াও **৫৫টি নতুন পুরোনো লিংক**:
  `translations/<language>/03-GettingStarted/02-client/README.md` এখনও লিংক করে
  দিকে `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  ইংরেজি ক্লায়েন্ট সোর্স এখন চালানো যায় এমন সমাধানের দিকে নির্দেশ করে। পুনরায় তৈরি করুন
  হাতে সম্পাদনা না করে বা ভুয়া কোড শিম রেখে না দিয়ে ৫৫টি প্রতিরূপই।
- **লিংকের পরিধি.** পুরো রিপোজিটরির regex অডিট তার 54,491টি
  বাহ্যিক-লিংক প্রার্থী আনে না বা 981টি ফ্র্যাগমেন্টযুক্ত প্রার্থী যাচাই করে না।
  পৃথক ইংরেজি অডিট স্থানীয় Markdown ফ্র্যাগমেন্ট যাচাই করে, সব
  অনূদিত অ্যাঙ্কর বা সম্পূর্ণ রেন্ডার করা সাইট নয়। প্রার্থীর সংখ্যা
  প্রাথমিক অডিট থেকে আলাদা, কারণ inline-code-এর false positive আগেই বাদ দেওয়া হয়।
  এটি ইংরেজিতে শূন্য ভাঙা স্থানীয় রেফারেন্সের দাবি, রিপোজিটরি জুড়ে শূন্যের নয়।
- **অপরিবর্তিত নমুনার রানটাইম.** Rust, Java ও C# স্থানীয়ভাবে চালানো হয়নি;
  সংশ্লিষ্ট কোনো SDK ইনস্টল করা নেই এবং তাদের সোর্স পরিবর্তন করা হয়নি।
  লাইভ প্রোভাইডার কল ও ক্লাউড অনুমোদন **যাচাই করা হয়নি** ছাড়া
  ক্রেডেনশিয়াল। নতুন ফিক্সচারটি শুধু পরীক্ষার জন্য, স্থাপনযোগ্য নতুন পাঠ নয়।
- **আক্ষরিকভাবে শূন্য grep ফলের দাবি ইচ্ছাকৃতভাবে করা হচ্ছে না.** অপসারিত ফিচারের শব্দগুলো
  নেতিবাচক পরীক্ষা, ঐতিহাসিক রেকর্ড, অবচিতকরণ ব্যাখ্যা,
  সুরক্ষিত what's-changed পাঠ এবং অপরিবর্তনীয় অনুবাদে রয়ে গেছে, আর Apps
  টুলের নামেও আছে। সক্রিয় lesson-14 Sampling বাস্তবায়নগুলো মুছে ফেলা হয়েছে;
  শূন্য সংখ্যা দেখানোর জন্য নামগুলো আড়াল করা হয়নি।

### লেয়ার 2 পুনরুৎপাদনের জন্য ইংরেজি উৎস

নিচে তালিকাভুক্ত তৈরি করা ভাষাগুলোতে এই পরিবর্তিত ইংরেজি উৎসগুলো
পুনরুৎপাদন করুন; অনূদিত ফাইল হাতে সম্পাদনা করবেন না:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

এই মুছে ফেলা উৎসগুলোর পুরোনো তৈরি-করা প্রতিরূপগুলোর সমন্বয় করুন বা সরিয়ে ফেলুন
অনুবাদ কর্মপ্রবাহের মাধ্যমে:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

এই কাজের প্রতিবেদন এবং Markdown-বহির্ভূত ফিক্সচারের/কনফিগারেশন/পরীক্ষা ফাইলগুলোর
অনুবাদ পুনরুৎপাদনের প্রয়োজন নেই। বিদ্যমান তৈরি-করা লিংকগুলো ওই কর্মপ্রবাহ চালু
না হওয়া পর্যন্ত পুরোনো থাকতে পারে; এই PR-এ সেগুলো ঠিক করা হয়েছে বলে দেখানো হয়নি।

### অনুবাদ পরিষ্কারের অনুরোধ: অবরুদ্ধ

পরবর্তী এক অনুরোধে পুরোনো অনুবাদ মুছে ফেলার কথা বলা হয়েছিল। ট্র্যাক করা পথ পরীক্ষা করে
দেখা গেছে **প্রকৃতপক্ষে 165টি অনাথ অনূদিত ফাইল রয়েছে**: উপরে মুছে ফেলা তিনটি ইংরেজি
README পথের প্রতিটিরই সব 55টি তৈরি-করা ভাষায় প্রতিরূপ রয়েছে।
অনূদিত lesson-14-এর 55টি মূল README-র এখন ইংরেজি উৎস রয়েছে (যা হলো
প্রতিস্থাপন নোটটি); একইভাবে, পুরোনো Rust
লিংক থাকা 55টি ক্লায়েন্ট পাঠেরও। এই 110টি ফাইল মুছে ফেলার বদলে পুনরুৎপাদন করতে হবে।

নথিভুক্ত Co-op Translator কর্মপ্রবাহটি এই ব্রাঞ্চে নেই:
`.github/workflows/` এতে কেবল `samples-ci.yml`রয়েছে। রিপোজিটরির সক্রিয়
কর্মপ্রবাহ তালিকাতেও অনুবাদ/পরিষ্কারের কোনো কর্মপ্রবাহ নেই। ফলে,
স্বয়ংক্রিয় পরিষ্কার চালানো যায়নি। তৈরি-করা ফাইল হাতে সম্পাদনা করা হয়নি, বা
মুছে ফেলার স্ক্রিপ্ট দিয়ে বিকল্প সমাধানও করা হয়নি। রিপোজিটরির রক্ষণাবেক্ষণকারীদের
165টি অনাথ ফাইলের সমন্বয় এবং প্রভাবিত উৎসগুলোর পুনরুৎপাদনের জন্য অনুমোদিত অনুবাদ
প্রক্রিয়াটি ফিরিয়ে আনতে হবে; এই PR-এ তা হয়েছে বলে দাবি করা হচ্ছে না।

## লেয়ার 3-এর ফলাফল (ফিচার PR)

তারিখ: 2026-12-04। নতুন নমুনাগুলো প্রথম-সমর্থন স্তরে নামিয়ে না এনে
রিপোজিটরির বিদ্যমান টার্গেট পিন ব্যবহার করে। তৈরি-করা কোনো অনুবাদ সম্পাদনা করা হয়নি।

### স্টেটলেসব কোর নমুনা

যোগ করা হয়েছে [03.17](../03-GettingStarted/17-stateless-core/README.md) Python,
TypeScript এবং C# সার্ভার ও SDK ক্লায়েন্টসহ। দুটি স্বতন্ত্র HTTP লিসেনার
একটি সীমাবদ্ধ ইন-প্রসেস স্টোর ভাগ করে নেয়; তৃতীয় একটি লিসেনার রাউন্ড-রবিন পদ্ধতিতে ফরোয়ার্ড করে।
এটি লিসেনারগুলোর মধ্যে হ্যান্ডেল ভাগাভাগি প্রমাণ করে, পৃথক-প্রসেসে স্থায়ী স্টোরেজ নয়।
সব লিসেনার শুধু লুপব্যাকেই চলে। শিক্ষামূলক উদ্দেশ্যে প্রকাশিত ক্রেডেনশিয়ালগুলো প্রকৃত
প্রমাণীকরণ নয়, এবং `clientInfo` কখনো মালিক সরবরাহ করে না।

| বাস্তবায়ন | নতুন পিন | বিল্ড/রান প্রমাণ | Inspector 2.17.0, আধুনিক STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17-এ পাঁচটি পরীক্ষা পাস করেছে, তবে `-W error`; স্থানীয় httpx2 ছিল 2.16.2, তাই সুনির্দিষ্ট-পিন HTTP যাচাই **যাচাই করা হয়নি** | `tools/list` এবং `tools/call create_basket` একই ডায়াগনস্টিক পরিবেশে পাস করেছে |
| TypeScript | মডুলার ক্লায়েন্ট/সার্ভার/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; Node 26.14.0-এ পাঁচটি পরীক্ষা পাস করেছে | `tools/list` এবং `tools/call create_basket` পাস করেছে |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 বিল্ড: শূন্য সতর্কতা/ত্রুটি; পাঁচটি পরীক্ষা পাস করেছে | `tools/list` এবং `tools/call create_basket` পাস করেছে |

প্রতিটি ভাষার README-তে কমান্ড রয়েছে। সাধারণ স্ট্যান্ডার্ড-লাইব্রেরি পরীক্ষা ড্রাইভারটি
প্রকৃত SDK বাস্তবায়ন চালায় এবং প্রকৃত SDK-ক্লায়েন্ট HTTP
ট্রাফিক রেকর্ড করে। এটি আবিষ্কার, প্রতিটি অনুরোধের মেটাডেটা, মিলে যাওয়া রাউটিং
হেডার, `complete`, ব্যক্তিগত/শূন্য-TTL টুল-তালিকা ইঙ্গিত, স্থিতিশীল টুল সাজানো,
অসমর্থিত সংস্করণ (`-32022`), অনুপস্থিত মেটাডেটা (`-32602`), নির্দিষ্ট-হেডার
অমিল (`-32020`), ক্রস-রেপ্লিকা ধারাবাহিকতা, ভুল-মালিককে প্রত্যাখ্যান, অননুমোদিত
ডকুমেন্ট কী, পুনরাবৃত্তি-নিরাপদ সংযোজন এবং স্থানীয় HTTP সীমানা প্রত্যাখ্যান যাচাই করে।
নতুন STDIO প্রসেস আলাদাভাবে প্রারম্ভিক-সংস্করণ প্রত্যাখ্যান পরীক্ষা করে।

পর্যালোচনায় TypeScript গেটওয়ের একটি বাগ ধরা পড়ে, যা পরীক্ষা রেকর্ডারের
হেডার স্বাভাবিকীকরণের কারণে আড়াল ছিল। সরাসরি খণ্ডিত অনুরোধে ঠিক করার আগেই HTTP 500 পুনরুৎপাদন করা হয়।
গেটওয়েটি এখন আগত `Transfer-Encoding` হেডারটি
এর পাশাপাশি সরিয়ে দেয় `Content-Length` এবং বাফার করা বডি ফরোয়ার্ড করার আগে `fetch`.
ভাগ করা ক্রস-রেপ্লিকা পরীক্ষাটি তিনটি গেটওয়ের মধ্য দিয়ে সরাসরি প্রকৃত খণ্ডিত তৈরি ও ধারাবাহিকতা
অনুরোধ পাঠায়, রেকর্ডার ছাড়াই।

কনফিগার করা প্রক্সিতে Python-এর সুনির্দিষ্ট-পিন পুনরুদ্ধার ব্যর্থ হয়, কারণ এটি
httpx2 2.16.2-এ থেমে যায়। PyPI-তে নিরাপদে আবার চেষ্টা করে 2.17.0 পাওয়া গেলেও files.pythonhosted.org-এ TLS
হ্যান্ডশেক ব্যর্থ হয়। পিন কমানো হয়নি এবং TLS যাচাই
বন্ধও করা হয়নি। নিচে নথিভুক্ত অনুযায়ী সুনির্দিষ্ট-পিন CI পরে পাস করেছে। Inspector-এর C# শাটডাউন লগে
স্বয়ংক্রিয় সাবস্ক্রিপশন বাতিল হওয়াও অন্তর্ভুক্ত; কমান্ডগুলো শূন্য কোডে শেষ হয়।
এটি অবচিতকরণ সতর্কতা নয়, কিংবা পরীক্ষিত সাবস্ক্রিপশন পাঠও নয়।

### একাধিক রাউন্ড-ট্রিপের নমুনা

যোগ করা হয়েছে [03.18](../03-GettingStarted/18-multi-round-trip/README.md) একই তিনটি
ভাষায়, একই SDK/রানটাইম পিনসহ। শুধু-পঠনযোগ্য `preview_note` টুলটি
একটি সংবেদনশীলতাহীন স্টাইল পছন্দ জানতে চায়। Python/ও TypeScript-এ স্পষ্ট পুনঃচেষ্টা দেখানো হয়েছে;
C# SDK-এর ইনপুট হ্যান্ডলার ব্যবহার করে। সব ক্লায়েন্ট সিদ্ধান্তের জন্য অপেক্ষা করে।

| বাস্তবায়ন | স্টেট সুরক্ষা ও সক্ষমতা পরিচালনা | বিল্ড/রান প্রমাণ | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, এলোমেলো কী, কলকারীর/অনুরোধ-সংযোগ, দশ মিনিটের TTL; স্পষ্ট form-capability গেট | পাঁচটি পরীক্ষা পাস করেছে, সঙ্গে `-W error`; স্থানীয় httpx2 2.16.2 থাকায় সুনির্দিষ্ট 2.17.0 যাচাই **যাচাই করা হয়নি** | আধুনিক STDIO আবিষ্কার ও `tools/list` পাস করেছে |
| TypeScript | SDK-স্বাক্ষরিত কোডেক, এলোমেলো কী, কলকারীর/মেথড-সংযোগ, যাচাইকৃত টুল/বিষয়, TTL; SDK প্রতিটি নতুন ইনপুট অনুরোধে গেট প্রয়োগ করে | বিল্ড পাস করেছে; পাঁচটি পরীক্ষা পাস করেছে | আধুনিক STDIO আবিষ্কার ও `tools/list` পাস করেছে |
| C# | ক্ষণস্থায়ী, সময়সীমাবদ্ধ ডেটা সুরক্ষা, কলকারীর/মেথড/টুল/বিষয়-সংযোগ; স্পষ্ট সক্ষমতা ব্যতিক্রম | বিল্ড: শূন্য সতর্কতা/ত্রুটি; পাঁচটি পরীক্ষা পাস করেছে | আধুনিক STDIO আবিষ্কার ও `tools/list` পাস করেছে |

কভারেজে রয়েছে অপরিবর্তিত `input_required` এবং `complete` ফলাফল, অনুপস্থিত/শুধু-URL
form সক্ষমতা, পুনরায় প্রম্পটের সক্ষমতা যাচাই, গ্রহণ/প্রত্যাখ্যান/বাতিল, অবৈধ
স্টাইল, অনুপস্থিত উত্তর, পরিবর্তিত স্টেট, মেয়াদোত্তীর্ণতা, ভিন্ন কলকারী/বিষয়, এবং
শুধু-পঠনযোগ্য প্রিভিউয়ের নিরাপদ পুনরাবৃত্তি। প্রকৃত SDK ক্লায়েন্টগুলো STDIO ও HTTP-তে পরীক্ষা করা হয়েছে, যার মধ্যে রয়েছে
প্রত্যাখ্যান/বাতিল/অচেনা ইনপুট। রেকর্ড করা HTTP
ট্রাফিক নতুন পুনঃচেষ্টা ID, হুবহু স্টেট প্রতিধ্বনি, অপরিবর্তিত আর্গুমেন্ট,
`inputResponses`, form সক্ষমতা, মেটাডেটা এবং রাউটিং হেডার প্রমাণ করে।
Inspector রানগুলো শুধু আবিষ্কার নিশ্চিত করে, **নয়** ইন্টারঅ্যাকটিভ সমাপ্তি।

Python ও C# প্রতিটি টুল কলে form সক্ষমতা অনুপস্থিত থাকলে প্রত্যাখ্যান করে। TypeScript
নতুন ইনপুট অনুরোধকে গেট করে; আগের উত্তরের পর সম্পূর্ণ ফলাফলে আরেকটি ইনপুট সক্ষমতা যাচাই
প্রয়োজন হয় না। কোনো ভাষাই স্টেটের অখণ্ডতাকে একবার-ব্যবহারের প্রয়োগ হিসেবে গণ্য করে না।
TypeScript টোকেন স্বাক্ষরিত, এনক্রিপ্ট করা নয়। সব কী
প্রসেস-স্থানীয়; কোনো প্রোডাকশন পরিচয়, স্থায়ী nonce স্টোর, বিতরণকৃত
কী পরিষেবা বা বাহ্যিক প্রদানকারী পরীক্ষিত হয়েছে বলে দাবি করা হয়নি।

### অবশিষ্ট ঘাটতি ও যাচাইয়ের সীমা

- P1 বাস্তবায়ন এবং প্রাথমিক ভাষাগুলোর সমতা রয়েছে। Python-এর সুনির্দিষ্ট
  নির্ভরতা কার্যকর করা স্থানীয় পরিবেশের বাধা, SDK-র ঘাটতি নয়;
  উভয় নতুন Python নমুনার সুনির্দিষ্ট-পিন Linux CI পরে পাস করেছে।
  লেয়ার 2-এর Linux CI আলাদাভাবে mcp 2.3.0 ইনস্টল করে এবং 47টি ভাগ করা পরীক্ষা পাস করেছে
  ([রান 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  তবে এটি এই নতুন নমুনা বা httpx2 2.17.0-এর প্রমাণ নয়।
- P2 সাবস্ক্রিপশন, Tasks, OpenTelemetry প্রচার, উন্নত JSON Schema
  অনুশীলন, ক্যাশ-হিট বিচ্ছিন্নতা এবং অতিরিক্ত Apps/প্রমাণীকরণ ভাষার সমতা
  স্থগিত রাখা হয়েছে। বিদ্যমান TypeScript Apps/CIMD উদাহরণগুলো পুনরায় তৈরি করা হয়নি।
  Java 2.2-এর আধুনিক-ক্লায়েন্ট এক্সটেনশন সীমাবদ্ধতা আলাদাভাবে
  নথিভুক্ত রিলিজ-নোটের ঘাটতি হিসেবেই রয়েছে; নতুন অসমর্থিত-SDK দাবি অনুমান করা হয়নি।
- উভয় পরিবারই বিদ্যমান নমুনা CI ব্যবস্থায় নিবন্ধিত। ভাগ করা
  ড্রাইভারের পরিবর্তনগুলো ছয়টি নমুনাই নির্বাচন করে; পাঠ-নির্দিষ্ট পরীক্ষাগুলো
  সংশ্লিষ্ট তিনটি ভাষার রূপ নির্বাচন করে। নির্বাচক স্যুটে 53টি পরীক্ষা পাস করেছে।
- নতুন আটটি README-ই MD013 নিষ্ক্রিয় রেখে markdownlint-cli2 0.24.2-এ পাস করেছে,
  কারণ এই রিপোজিটরি কঠোর লাইন-দৈর্ঘ্য নির্ধারণ করে না। নির্ভরতাগুলোর
  `node_modules` ডকুমেন্টেশন বাদ।
- ইংরেজি স্থানীয় লক্ষ্য ও শিরোনামের অংশগুলো বাহ্যিক URL এবং তৈরি-করা অনুবাদ থেকে আলাদাভাবে
  যাচাই করা হয়। স্টেজ করা উৎস নিরীক্ষায় 185টি ইংরেজি ফাইল এবং 1,748টি স্থানীয় লিংক পরীক্ষা করা হয়েছে:
  অনুপস্থিত লক্ষ্য শূন্য এবং ভুল অংশ শূন্য; 1,087টি বাহ্যিক লিংক আনা হয়নি। বাহ্যিক HTTP-এর প্রাপ্যতা ও
  তৈরি-করা অনুবাদ মেরামত
  এখনও **যাচাই করা হয়নি** এখানে; লেয়ার 2-এর পরিষ্কারের
  বাধা এখনও প্রযোজ্য। রিপোজিটরিজুড়ে ভাঙা লিংক শূন্য বলে কোনো দাবি করা হচ্ছে না।
- ট্র্যাক করা ফাইলের পুনরাবৃত্ত প্যাটার্ন নিরীক্ষায় এখনও ঐতিহাসিক ব্যাখ্যা,
  নেতিবাচক পরীক্ষা, বিদ্যমান সামঞ্জস্য বিষয়বস্তু এবং তৈরি-করা অনুবাদ পাওয়া যায়।
  নতুন সার্ভারগুলো অপসারিত অপারেশন বাস্তবায়ন করে না; ভাগ করা ড্রাইভারের
  অনুপস্থিতি-সংক্রান্ত অ্যাসারশন ইচ্ছাকৃত। আক্ষরিক শূন্য-মিল ফল দেখাতে
  ঐতিহাসিক তালিকা মুছে ফেলা হয়নি।

### নিরাপত্তা-সংক্রান্ত পরবর্তী কাজ

খোলা ইস্যু বাছাইয়ে নিরাপত্তা ত্রুটির কথা জানানো কোনো সাধারণ খোলা ইস্যু পাওয়া যায়নি।
Dependabot সতর্কতা 1599/1601-এ চিহ্নিত হয়েছে `python-dotenv==1.2.1` Python
মডেল-ক্লায়েন্ট ও scoped-auth সমাধানগুলোতে। পৃথক একটি কমিটে দুটিকেই 1.2.2-এ পিন করা হয়েছে,
যা
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
এর জন্য প্রথম প্যাচযুক্ত রিলিজ। মডেল-ক্লায়েন্টের ছয়টি/প্রাসঙ্গিক অথ পরীক্ষা সতর্কতাকে ত্রুটি ধরে পাস করেছে।
এই নমুনাগুলো dotenv ফাইল লোড করে; পরামর্শে প্রভাবিত rewrite API-গুলোর
ব্যবহার পাওয়া যায়নি, তাই নমুনাগুলোতে শোষণযোগ্যতার দাবি করা হচ্ছে না।

সরাসরি GitHub পরীক্ষা জানায়, 1599/1601 এখনও খোলা আছে, যতক্ষণ না এই সংশোধনটি ডিফল্ট
ব্রাঞ্চে পৌঁছে আবার স্ক্যান করা হয়। সতর্কতা 1602/1603 এখন ঠিক হয়েছে, কারণ lesson-14
অপসারণ main-এ পৌঁছেছে; 1310 আগেই ঠিক ছিল। কোনো সতর্কতা হাতে করে বাতিল করা হয়নি।

চূড়ান্ত npm পুনরুদ্ধারে আরও দুটি ট্রানজিটিভ `cross-spawn` পরামর্শও প্রকাশ পেয়েছে
TypeScript-এর নতুন দুই লকফাইলেই: গুরুতর
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
এবং উচ্চ [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
দুটিই নির্ধারিত 7.0.6-কে প্রভাবিত করে এবং 7.1.0-এ প্যাচ করা হয়েছে। নমুনা ক্লায়েন্টগুলো
যেকোনো কমান্ড গ্রহণ না করে নির্দিষ্ট এক্সিকিউটেবল চালায়; নির্ভরতার সন্ধানটি
নমুনায় শোষণের প্রমাণিত দাবিও নয়।

কনফিগার করা npm মিররে 7.1.0 নেই এবং সরাসরি npm registry-তে TLS ব্যর্থ হয়েছে।
বিদ্যমান lesson-3.05 রীতি অনুসরণ করে, দুটি নতুন ম্যানিফেস্টেই এখন upstream 7.1.0 রিলিজ আর্কাইভে
`cross-spawn` অপরিবর্তনীয় commit-এ override করা হয়েছে
`515dc55a97592a3d96745b8ed47d084baff00f1f`. GitHub-এর মাধ্যমে টীকা-যুক্ত রিলিজ ট্যাগ যাচাই করা হয়েছে;
এর ট্যাগ GPG-যাচাইকৃত নয়। npm লক এন্ট্রি ও
SHA-512 অখণ্ডতা মান তৈরি করেছে, এবং `npm ci` আর্কাইভ যাচাই করেছে। `npm ls cross-spawn`
প্রতিটি নমুনায় কেবল 7.1.0 দেখায়। উভয় বিল্ড এবং TypeScript-এর দশটি পরীক্ষাই
আবার পাস করেছে। MCP SDK পিন অপরিবর্তিত।

পরবর্তী একটি `npm audit --json` কনফিগার করা অডিট প্রক্সিতে HTTP 429 দিয়ে ব্যর্থ হয়েছে।
রেট
সীমার কারণে দ্বিতীয় নমুনার পুনরাবৃত্ত অডিট চালানো হয়নি। তাই নতুন করে সম্পূর্ণ npm audit **যাচাই করা হয়নি**, এবং দুর্বলতা-শূন্য
দাবিও করা হচ্ছে না; নির্দিষ্ট দুটি পরামর্শের পরিসর ও প্যাচযুক্ত upstream সংস্করণ
GitHub দিয়ে স্বাধীনভাবে যাচাই করা হয়েছে।

### ফিচার PR খোলার পর CI প্রমাণ

[রান 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
আলাদা cross-spawn পরবর্তী কাজের আগের রিভিশনে `271314b463f09e460101b68ab10130c1373491f5`,
সফলভাবে সম্পন্ন হয়েছে। নতুন ছয়টি নমুনা জবই পাস করেছে।
Python-এর stateless জবটি `145239511138` ইনস্টল করেছে `httpx2==2.17.0` এবং পাস করেছে
5.978s-এ পাঁচটি পরীক্ষা; MRTR জব `145239511018` একই সুনির্দিষ্ট পিন ইনস্টল করে
9.536s-এ পাঁচটি পরীক্ষা পাস করেছে। এতে অপরিবর্তিত Python উৎসগুলোর সুনির্দিষ্ট-পিন কার্যকর হওয়া নিশ্চিত হয়,
স্থানীয় মিররের সীমাবদ্ধতা আড়াল না করেই।
ভাগ করা Python জবটি `145239515462` dotenv 1.2.2 ইনস্টল করে 47টি পরীক্ষা পাস করেছে।
পরবর্তী শুধু-নির্ভরতা-সংক্রান্ত TypeScript পরিবর্তনগুলো স্থানীয়ভাবে আবার বিল্ড ও পরীক্ষা করা হয়েছে;
এই আগের CI রান চূড়ান্ত লকফাইলগুলোর প্রমাণ নয়।

### লেয়ার 3 পুনরুৎপাদনের জন্য ইংরেজি উৎস

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

কাজের প্রতিবেদন ও কোড/কনফিগারেশন/পরীক্ষার ফাইলগুলোর অনুবাদের প্রয়োজন নেই।
অপসারণ স্তরটি ইতিমধ্যে PR 1353-এর মাধ্যমে মার্জ হয়েছে; ফিচার PR-টি main-কে লক্ষ্য করে
রিবেস না করে বা ওই অপসারণগুলো আবার অন্তর্ভুক্ত না করেই।

## PR বিভাজন ও অনুবাদ পুনরায় তৈরি

1. `chore(samples): migrate to MCP spec 2026-07-28`: এই তালিকা, অবশিষ্ট
   মাইগ্রেশন, নির্ভরশীল পরীক্ষা/ডকুমেন্টেশন এবং প্রকৃত যাচাইকরণ-প্রমাণ।
2. `chore(content): remove samples invalid under MCP 2026-07-28`: অনুমোদিত পরিসরের
   অপসারণ, প্রতিস্থাপন-সংক্রান্ত নোট, লিংক ও স্যুট নিবন্ধন; কারণগুলো উল্লেখ করুন।
3. `feat(samples): add MCP 2026-07-28 samples`: প্রথমে P1 নমুনা, প্রতি
   নতুন নমুনার জন্য একটি কমিট, চালানো যায় এমন ভাষাগত সমতা, এরপর সমর্থিত ও যাচাইকৃত হলেই কেবল P2।

প্রতিটি PR-এ অবশ্যই সংশ্লিষ্ট টেবিল এবং সংস্করণে প্রকৃত পরিবর্তন (সহ
পিনগুলো আগে থেকেই মিলে গেলে “none”), সম্পাদনের প্রমাণ, অমীমাংসিত ঘাটতি এবং
অনুবাদ পুনরায় তৈরি করতে হবে এমন সঠিক ইংরেজি ফাইলগুলো অন্তর্ভুক্ত থাকতে হবে।
পরবর্তী PR-গুলো আগের স্তরের ওপর নির্ভরশীল; এর আগে নতুন বিষয়বস্তু মার্জ করবেন না
অপসারণ স্তর পর্যালোচনা করা হয়েছে। কোনো PR স্বয়ংক্রিয়ভাবে মার্জ করবেন না।

Layer 1-এর প্রকৃত ইংরেজি-উৎসের তালিকা এখানে আছে
[Layer 1-এর ফলাফল](#english-files-needing-translation-regeneration); Layer 2-এর
তালিকা এখানে আছে [Layer 2-এর ফলাফল](#english-sources-for-layer-2-regeneration).
Layer 3-এ নিজস্ব `git diff --name-only` তালিকা যোগ করতে হবে। সংশ্লিষ্ট তৈরি করা
ভাষাগুলো হলো: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW।

এই স্ন্যাপশটের আগের ইংরেজি মাইগ্রেশনগুলোর জন্যও অনুবাদ পুনরায় তৈরি করার প্রয়োজন হতে পারে:
২,৮৯৬টি সংশ্লিষ্ট অনুবাদে এখনও প্রোটোকল-সংক্রান্ত পরিভাষা রয়েছে। এই সংখ্যাটি
তালিকার একটি সতর্কসংকেত, ওই সব অনুবাদ ভুল—তার প্রমাণ নয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->