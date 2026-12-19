# Java মাইগ্রেশন কার্ড

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 রিভিশন থেকে Java MCP পিয়ারকে
2026-07-28-এ নিয়ে যেতে এই কার্ডটি ব্যবহার করুন। এতে কেবল মূল বৈশিষ্ট্যের সমতা অন্তর্ভুক্ত; এক্সটেনশন-সংক্রান্ত কোনো অনুশীলন নেই।

## লাইব্রেরি বেছে নিন

- **অফিশিয়াল SDK.** MCP Java SDK 2.2.0 ব্যবহার করুন (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API রয়েছে `io.modelcontextprotocol.modern.server` (এন্ট্রি
  পয়েন্টে `McpServer`) এবং `io.modelcontextprotocol.modern.client` (এন্ট্রি পয়েন্টে
  `McpClient`)। পুরোনো `io.modelcontextprotocol.server` এবং
  `io.modelcontextprotocol.client` প্যাকেজগুলো অপরিবর্তিত এবং এখনও কথা বলে
  পুরোনো রিভিশনগুলোর সঙ্গে। প্যাকেজ বেছে নিয়ে আপনি প্রোটোকল নির্বাচন করেন। দেখুন
  [2.2.0 রিলিজ নোট](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  এবং
  [আধুনিক সার্ভার নির্দেশিকা](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** আধুনিক প্রোটোকলটি স্পষ্টভাবে নির্বাচন করুন। সেটিং
  ছাড়া, সার্ভার বা সংযোগ পুরোনো প্রোটোকলেই থাকে:
  - সার্ভার: `spring.ai.mcp.server.protocol=MODERN`। দেখুন
    [MCP 2026-07-28 (“Modern”) সার্ভার](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - ক্লায়েন্ট: প্রতিটি `protocol: MODERN` এ সেট করুন
    `spring.ai.mcp.client.streamable-http.connections.<name>` এন্ট্রি। দেখুন
    [MCP 2026-07-28 (“Modern”) সংযোগ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** অফিশিয়াল MCP SDK নয়।
  [SDK তালিকায়](https://modelcontextprotocol.io/docs/sdk) Java-র জন্য
  `modelcontextprotocol/java-sdk` উল্লেখ করা হয়েছে। LangChain4j-এর কোনো নমুনা দেখায় না
  2026-07-28-এর সঙ্গে সামঞ্জস্য।

## পুরোনো stateless মানেই July stateless নয়

SDK-এর পুরোনো stateless সার্ভার (`McpStatelessSyncServer` সহ
`HttpServletStatelessServerTransport`) 2025-11-25 এবং তার আগের
রিভিশনগুলোতে কাজ করে। সেশন ছাড়া চালালেই এটি 2026-07-28 সার্ভার হয়ে যায় না।
2.2.0 রিলিজ নোটে বলা হয়েছে, নতুন প্রোটোকলটিকে নিজস্ব প্যাকেজে রাখা হয়েছে, “যাতে
এই ‘আধুনিক, stateless’ প্রোটোকলকে ‘পুরোনো, stateless’
বাস্তবায়ন থেকে আলাদা করে চেনা যায়।”

## কী কী বদলেছে

- কোনো `initialize` হ্যান্ডশেক নেই। আধুনিক সার্ভার প্রত্যাখ্যান করে `initialize`
  অসমর্থিত-সংস্করণ ত্রুটিসহ। ক্লায়েন্টরা কল করে `server/discover`, অথবা সরাসরি একটি
  অনুরোধ পাঠায়।
- প্রতিটি অনুরোধে প্রোটোকল সংস্করণ, ক্লায়েন্টের সক্ষমতা এবং ক্লায়েন্টের
  তথ্য থাকে `_meta`। এনভেলপ অনুপস্থিত থাকলে Invalid Params (`-32602`)ত্রুটি হয়, আর
  অসমর্থিত সংস্করণে `-32022`.
- কোনো `Mcp-Session-Id` হেডার নেই। অবস্থা সার্ভার-প্রদত্ত হ্যান্ডেলগুলোতে থাকে
  যেগুলো কলারের সঙ্গে আবদ্ধ।
- HTTP ক্লায়েন্টরা পাঠায় `Mcp-Method` এবং `Mcp-Name`, আর সার্ভার সেগুলো যাচাই করে
  বডির (`-32020` সঙ্গে অমিল হলে).
- সার্ভার-উদ্যোগে পাঠানো অনুরোধের বদলে বহু-রাউন্ড-ট্রিপ অনুরোধ ব্যবহৃত হয়:
  সার্ভার একটি ফলাফল ফেরত দেয় `resultType: "input_required"`সহ। Roots,
  sampling এবং logging
  [অবচিত](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  দেখুন
  [পরিবর্তন-তালিকা](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## টিয়ার ও এক্সটেনশন

Java হলো Tier 2-এ [SDK তালিকায়](https://modelcontextprotocol.io/docs/sdk).
SDK [টিয়ার পৃষ্ঠায়](https://modelcontextprotocol.io/community/sdk-tiers) বলা হয়েছে
Tier 2 SDK-গুলো “সক্রিয়ভাবে রক্ষণাবেক্ষণ করা হয় এবং পূর্ণ স্পেসিফিকেশন
সমর্থনের দিকে এগোচ্ছে”। কোনো টিয়ারই এক্সটেনশন সমর্থনের নিশ্চয়তা দেয় না: একই পৃষ্ঠায় বলা হয়েছে,
Tasks-এর মতো প্রোটোকল এক্সটেনশন “কোনো টিয়ারের জন্যই আবশ্যক নয়”। Java SDK
2.2.0-তে Tasks-কে “এখনও সমর্থিত নয়” হিসেবে তালিকাভুক্ত করা হয়েছে
[সার্ভারের](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
জন্য, এবং “Tasks-সহ এক্সটেনশন” তালিকাভুক্ত করা হয়েছে
[ক্লায়েন্টের](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
জন্য। এই কার্ডের ভিত্তিতে Java-তে এক্সটেনশন সমর্থনের দাবি করবেন না।

## সমতার পরীক্ষা চালান

Java-তে পোর্ট করা
[stateless core পাঠ](../../17-stateless-core/solution/java/README.md) চালায়
Python, TypeScript এবং C# সমাধানগুলোর মতো একই ভাষা-নিরপেক্ষ পরীক্ষা।
Temurin JDK 25.0.5.1+2, Maven 3.9.x এবং Python 3.13.17 ব্যবহার করুন। এখান থেকে
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

প্রত্যাশিত ফল:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **প্রোটোকল পরীক্ষা:** `Ran 5 tests` এবং `OK`.
- **ট্রান্সক্রিপ্ট পরীক্ষা:** `Ran 1 test` এবং `OK`। পরীক্ষাটি নয়টি ধাপই পুনরায় চালায়
  অভিন্ন wire transcript-এর।

এই পরীক্ষাগুলোতে রয়েছে সার্ভিস আবিষ্কার, প্রতি-অনুরোধের এনভেলপ ও সংস্করণ-ত্রুটি,
নির্দিষ্ট টুল-ক্রমসহ ক্যাশ-ইঙ্গিত, এবং দুটি প্রতিলিপি জুড়ে কলারের সঙ্গে আবদ্ধ একটি হ্যান্ডেল। এগুলোতে নেই বহু-রাউন্ড-ট্রিপ অনুরোধ,
এবং
`subscriptions/listen`, রিসোর্স বা কোনো এক্সটেনশন।

## পুরোনো-পিয়ার অনুশীলন চালান

এই [Java পুরোনো-পিয়ার অনুশীলন](../solution/java/README.md) SDK 2.2.0-এর
আধুনিক ও পুরোনো ক্লায়েন্টগুলোকে Python সমাধানের মতোই একই স্থির Python পিয়ারের সঙ্গে সংযুক্ত করে এবং wire পরীক্ষা করে।
একই JDK ও Maven ব্যবহার করুন, আর Python 3.10 বা
তার পরের সংস্করণ ব্যবহার করুন `python`হিসেবে। এখান থেকে
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

প্রত্যাশিত ফল `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`। পরীক্ষাগুলো
SDK 2.2.0 সম্পর্কে নিম্নলিখিত বিষয়গুলো পর্যবেক্ষণ করেছে:

- **স্বয়ংক্রিয়ভাবে পুরোনো পদ্ধতিতে ফেরার ব্যবস্থা নেই.** আধুনিক ক্লায়েন্ট কখনো পাঠায় না
  `initialize`, আর পুরোনো ক্লায়েন্ট সবসময়ই পাঠায়। প্যাকেজ বেছে নেওয়া মানে
  যুগ বেছে নেওয়া; তাই সমাধানটি কেবল আপনার অনুমতি থাকলেই পুরোনো পদ্ধতিতে ফেরে।
- **আধুনিক ক্লায়েন্ট নিজে থেকে অনুসন্ধান করে না.** আগে কল করুন `discover()` .
  এটি ছাড়া, `tools/call` 2025-11-25 পিয়ারের কাছে কোনো
  অনুরোধ ত্রুটি ছাড়াই সফল হয়, কারণ ক্লায়েন্ট অনুপস্থিত `resultType` -কে সম্পূর্ণ হিসেবে ধরে নেয়। কেবল একটি trace
  guard এটি ধরে ফেলতে পারে।
- **আধুনিক ক্লায়েন্ট যাচাই করে না `structuredContent`** -এর বিরুদ্ধে
  `outputSchema`। সমাধানটি SDK-এর
  `JsonSchemaValidator`দিয়ে যাচাই করে। পুরোনো ক্লায়েন্ট কেবল তখনই যাচাই করে, যখন আপনি কল করেন
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 এবং 403 আসে `McpHttpStatusException`** স্ট্যাটাস,
  হেডার এবং বডিসহ; তাই `WWW-Authenticate` চ্যালেঞ্জটি অক্ষত থাকে।
  সমাধানটি কখনো পাঠায় না `initialize` এর পরে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->