# জাভা দিয়ে স্টেটলেস কোর

> এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

আবিষ্কার, প্রতি-অনুরোধের মেটাডেটা, স্পষ্ট হ্যান্ডেল এবং রেপ্লিকা-জুড়ে
অফিশিয়াল MCP Java SDK দিয়ে অনুমোদন। পড়ুন
[পাঠটি এবং শুধু স্থানীয় পরিচয়সংক্রান্ত সতর্কতা](../../README.md) HTTP চালানোর আগে
মোডে।

এই পোর্টে শুধু SDK-এর আধুনিক API ব্যবহার করা হয়েছে, `io.modelcontextprotocol.modern`। এতে
লিগ্যাসি `io.modelcontextprotocol.server` ও
`io.modelcontextprotocol.client` প্যাকেজ বা Spring ব্যবহার করা হয়নি। এটি Python,
TypeScript এবং C# সমাধানগুলোর মতো আচরণ করে এবং একই ভাষা-নিরপেক্ষ পরীক্ষায় উত্তীর্ণ হয়।

## পূর্বশর্ত ও সেটআপ

Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x এবং
স্ট্যান্ডার্ড-লাইব্রেরির টেস্ট রানারগুলোর জন্য Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
mvn -B -ntp clean verify
```

এটি কম্পাইল করে `--release 25`টি JUnit পরীক্ষা চালায় এবং দুটি
চালানো যায় এমন JAR তৈরি করে: `target\server.jar` এবং `target\client.jar`। কম্পাইলেশনে
সতর্কতাগুলোকে ত্রুটি হিসেবে গণ্য করা হয়।

নির্দিষ্ট সংস্করণগুলো হলো:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` সঙ্গে Jackson 3-এর JSON
  ম্যাপার).
- `tomcat-embed-core` 11.0.29, যে সার্ভলেট কনটেইনারে SDK চলে
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, যা stderr-এ লগ করে, ফলে STDIO পরিষ্কার থাকে।
- JUnit 6.1.3।

SDK নিজেই যুক্ত করে `reactor-core` 3.9.0-RC1, এটিই সেই সংস্করণ
`mcp-core` যা 2.2.0 নির্দিষ্ট করে। এই নমুনায় তা ওভাররাইড করা হয়নি।

সোর্স ফাইলগুলো রয়েছে `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` এতে দুটি টুল এবং শেয়ার করা বাস্কেট স্টোর আছে:
  কলারের সঙ্গে বাঁধা সার্ভার-প্রদত্ত হ্যান্ডেল, ৩০০ সেকেন্ডের মেয়াদ এবং
  ১০০টি বাস্কেটের সীমা।
- `StatelessServer.java` STDIO-তে একটি SDK `McpServer` চালায়, অথবা `--http`
  গেটওয়ের পেছনে দুটি Tomcat রেপ্লিকা চালায়।
- `LocalBoundary.java` এটি Origin, Host এবং
  শিক্ষামূলক টোকেন যাচাইয়ের জন্য একটি সার্ভলেট ফিল্টার। এটি ট্রান্সপোর্ট
  কনটেক্সটের মাধ্যমে কলারকে SDK-তে পাঠায়।
- `Gateway.java` এটি একটি রাউন্ড-রবিন HTTP গেটওয়ে, যা প্রতিটি রেসপন্সে একটি `X-Replica` হেডার
  যোগ করে।
- `StatelessClient.java` এটি SDK ক্লায়েন্ট: আবিষ্কার, অসমর্থিত-সংস্করণ
  পরীক্ষা, ক্যাশ-সংক্রান্ত ইঙ্গিত এবং এমন একটি হ্যান্ডেল যা অন্য রেপ্লিকাতেও কাজ চালিয়ে যায়।

## চালান

```powershell
java -jar target\client.jar
```

ক্লায়েন্ট চালু করে `target\server.jar` STDIO-তে এবং দেখায়:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

ক্লায়েন্ট রিভিশনটি নির্দিষ্ট করে এবং কোনো লিগ্যাসি
বিকল্প ছাড়াই প্রকৃত আবিষ্কার সম্পন্ন করে।

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন:

```powershell
java -jar target\server.jar --http
```

এটি দেখায় `{"url":"http://127.0.0.1:8017/mcp"}`। ব্যবহার করুন `--port 0` একটি
মুক্ত পোর্ট বেছে নিতে। অন্য একটি টার্মিনালে:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

প্রত্যাশিত ফল `Created on A; continued on B` (অথবা `B` তারপর `A`) এবং
`Documents: guide`। Ctrl+C দিয়ে সার্ভার বন্ধ করুন।

## যাচাই করুন

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

প্রত্যাশিত ফল:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **প্রোটোকল পরীক্ষা:** পাঁচটি পরীক্ষায় উত্তীর্ণ।
- **ট্রান্সক্রিপ্ট পরীক্ষা:** একটি উত্তীর্ণ পরীক্ষা, যা
  শেয়ার করা ওয়্যার ট্রান্সক্রিপ্টের নয়টি ধাপই পুনরায় চালায়।
- **ইনস্পেক্টর:** তালিকাভুক্ত দুটি টুল, এই ক্রমে: `create_basket` তারপর
  `add_document`.

পরীক্ষাগুলো নিজস্ব সার্ভার চালু ও বন্ধ করে। API-এর উৎস-তথ্য এবং প্রমাণের
সীমাবদ্ধতা রয়েছে [পাঠে](../../README.md#inspector-and-source-provenance).

## এখানে Java SDK কী করে আর কী করে না

SDK প্রোটোকলের মূল অংশ সামলায়। এই নমুনায় এর ওপর নির্ভর করা হয়েছে:

- `server/discover` এবং প্রতি-অনুরোধের `_meta` এনভেলপ। কোনো অনুরোধে
  `_meta` না থাকলে Invalid Params (`-32602`)ফেরত আসে। অসমর্থিত সংস্করণে ফেরত আসে
  `-32022`; সমর্থিত সংস্করণগুলোর তালিকা রয়েছে `data.supported`.
- ক্যাশ-সংক্রান্ত ইঙ্গিত। `ToolsFeature.ofSync` ডিফল্ট `tools/list` হয় `ttlMs=0` এবং
  `cacheScope=private`। রিপোজিটরি টুলগুলো নির্দিষ্ট একটি ক্রমে ফেরত দেয়।
- যাচাই করা যে `Mcp-Method` এবং `Mcp-Name` হেডারগুলো বডির সঙ্গে মেলে, আর
  `-32020` অমিল হলে ফেরত আসে।
- প্রতিটি টুলের ইনপুট
  ও আউটপুট স্কিমার বিপরীতে টুলের আর্গুমেন্ট এবং কাঠামোবদ্ধ ফলাফল যাচাই করা।
- এর মাধ্যমে Host হেডার যাচাই। `DefaultServerTransportSecurityValidator`.
- HTTP-তে কোনো সেশন হেডার নেই। প্রতিটি অনুরোধ আলাদাভাবে সামলানো হয়, তাই
  গেটওয়ে সেটিকে যেকোনো রেপ্লিকায় পাঠাতে পারে।

নমুনাটিতে কিছু বিষয় নিজস্বভাবে যোগ করা হয়েছে, আবার কিছু অংশ বাস্তবায়িত নয়:

- **Origin যাচাই.** পাঠটি শুধু `http` Origin গ্রহণ করে
  `localhost` অথবা `127.0.0.1`; খালি এবং নন-লুপব্যাক Origin-এ 403 ফেরত আসে।
- **কলারের পরিচয়.** বেয়ারার-টোকেন থেকে কলার নির্ধারণের ম্যাপিংটি নমুনার কোড এবং
  শুধু নথিভুক্ত দুটি স্থানীয় শিক্ষামূলক টোকেন গ্রহণ করে। SDK সেই
  `contextExtractor` হুকটি দেয়, যা কলারকে টুলে পাঠায়। STDIO-তে
  কোনো হেডার থাকে না, তাই কলার হলো `local-process`.
- **অসমর্থিত-সংস্করণ পরীক্ষা.** SDK ক্লায়েন্ট সবসময় নিজের প্রোটোকল
  সংস্করণ পাঠায়। ক্লায়েন্ট `1900-01-01` অনুরোধের এনভেলপ নিজে তৈরি করে এবং
  SDK ট্রান্সপোর্টের `exchange` মেথডের মাধ্যমে পাঠায়।
- **রেপ্লিকা ও গেটওয়ে.** দুটি রেপ্লিকাই একই JVM-এ চলে এবং বাস্কেট
  স্টোর ও বহু-রাউন্ড-ট্রিপ অনুরোধের অবস্থা সিল করার কী শেয়ার করে। আলাদা
  প্রসেসের বহরের জন্য ডেটাবেস ও কনফিগার করা শেয়ার করা কী লাগবে।
  গেটওয়েটি নমুনার কোড, SDK-এর অংশ নয়।
- **পরীক্ষা করা হয়নি.** বহু-রাউন্ড-ট্রিপ অনুরোধ (`input_required`),
  `subscriptions/listen`এবং রিসোর্স SDK সমর্থন করে, কিন্তু এই পাঠে সেগুলো ব্যবহার করা
  হয়নি, তাই পরীক্ষাগুলো সেগুলো যাচাই করে না।
- **সমর্থিত নয়.** Tasks এক্সটেনশনটি Java SDK 2.2.0-তে সমর্থিত নয়
  ([সার্ভার](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [ক্লায়েন্ট](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  এই নমুনায় এক্সটেনশন সমর্থনের কোনো দাবি করা হয়নি।
- **API-এর স্থিতিশীলতা.** 3.0 পর্যন্ত মাইনর রিলিজগুলোতে আধুনিক API পরিবর্তিত হতে পারে।
- **অস্থায়ী ডিরেক্টরি.** Tomcat-এর তৈরি করা অস্থায়ী ডিরেক্টরিগুলো ফাঁকা থাকে, যেগুলো
  `%TEMP%\mcp-for-beginners-17-java`-এর নিচে থাকে। চালানোর পরে আপনি সেগুলো মুছে ফেলতে পারেন।

## মাইগ্রেশনের পার্থক্য

2025-11-25 রিভিশনের জন্য লেখা Java সার্ভার থেকে এই পরিবর্তনগুলো করা হয়েছে।
উৎস:
[Java SDK 2.2.0-এর রিলিজ নোট](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
এবং [স্পেসিফিকেশন চেঞ্জলগ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x লাইনের ভেতরের API পরিবর্তনের জন্য দেখুন
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API বেছে নেওয়া.** 2025-11-25 সময়কালের সার্ভারে লিগ্যাসি
  `io.modelcontextprotocol.server.McpServer`ব্যবহার করা হয়। এই সার্ভারে ব্যবহৃত হয়
  `io.modelcontextprotocol.modern.server.McpServer`। আপনি প্রোটোকল বেছে নেন
  প্যাকেজ বেছে নিয়ে; কোনো কিছু স্বয়ংক্রিয়ভাবে বদলে যায় না।
- **হ্যান্ডশেক.** এবং `initialize` বিনিময় `notifications/initialized` বাদ গেছে। আধুনিক সার্ভার
  অসমর্থিত-সংস্করণ `initialize` ত্রুটি দিয়ে প্রত্যাখ্যান করে। ক্লায়েন্টরা কল করে
  , অথবা সরাসরি একটি অনুরোধ পাঠায়। `server/discover`।
- **সক্ষমতা ও সংস্করণ.** এগুলো একবার, সংযোগের সময় সমঝোতা করে নির্ধারণ করা হতো। এখন
  প্রতিটি অনুরোধে এগুলো থাকে `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, এবং
  `clientInfo`).
- **সেশন.** কোনো `Mcp-Session-Id` হেডার বা প্রতি-সেশনের অবস্থা নেই।
  সার্ভার কোনো সেশন হেডার পাঠায় না। অবস্থা থাকে কলারের সঙ্গে
  বাঁধা সার্ভার-প্রদত্ত হ্যান্ডেলে।
- **HTTP হেডার.** ক্লায়েন্টরা পাঠায় `Mcp-Method` এবং `Mcp-Name`, আর সার্ভার
  সেগুলো বডির সঙ্গে মিলিয়ে যাচাই করে।
- **ক্যাটালগ.** সার্ভারে নিবন্ধিত স্পেসিফিকেশনের জায়গায় এসেছে
  আপনার বাস্তবায়িত রিপোজিটরিগুলো, যেমন `McpSyncToolRepository`; এগুলোতে ক্যাশ-সংক্রান্ত
  ইঙ্গিত থাকে।
- **সার্ভার থেকে ক্লায়েন্টে অনুরোধ.** Sampling, elicitation, roots এবং ping-এর
  জায়গায় এসেছে `input_required` ফলাফল। Roots, sampling এবং logging
  অবচিত হয়েছে।

লিগ্যাসি স্টেটলেস বিকল্পটি (`McpStatelessSyncServer` সহ
`HttpServletStatelessServerTransport`) 2026-07-28 প্রোটোকল নয়। এটি এখনো
2025-11-25 এবং তার আগের রিভিশনগুলো ব্যবহার করে। 2.2.0-এর রিলিজ নোটে বলা হয়েছে, আধুনিক
প্যাকেজটি তৈরি করা হয়েছে “এই ‘আধুনিক, স্টেটলেস’ প্রোটোকলকে
‘লিগ্যাসি, স্টেটলেস’ বাস্তবায়ন থেকে আলাদা করে চেনানোর জন্য”। আপনি যদি Spring AI 2.1.0 ব্যবহার করেন, তাহলে
`MODERN` মোডটি স্পষ্টভাবে বেছে নিন; লিগ্যাসি ডিফল্ট থাকলেই সার্ভারটি এর সঙ্গে সামঞ্জস্যপূর্ণ হয়ে যায় না
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->