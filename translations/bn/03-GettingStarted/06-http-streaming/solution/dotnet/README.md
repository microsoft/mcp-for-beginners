# .NET Streamable HTTP সার্ভার

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) অফিশিয়াল C# SDK 2.4.1।

Streamable HTTP-এর মাধ্যমে একটি স্থানীয় ক্যালকুলেটর সার্ভার চালান।

## আপনি যা শিখবেন

একটি HTTP সার্ভারের যোগ করার টুল খুঁজে বের করুন এবং সেটি কল করুন।

## পূর্বশর্ত

ব্যবহার করুন [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (রানটাইম 10.0.15) এবং [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector 2.18.0-এর জন্য).
এই ডিরেক্টরি থেকে নিচের কমান্ডগুলো চালান।
দেখে নিন [Streamable HTTP পাঠটি](../../README.md).

SDK স্টেটলেস অনুরোধ পরিবেশন করে `server/discover`প্রতি-অনুরোধের সংস্করণ ও সক্ষমতার মেটাডেটা এবং `resultType` ফিল্ড। বর্তমান HTTP ক্লায়েন্টগুলো পাঠায় `Mcp-Method` এবং টুল কলের ক্ষেত্রে `Mcp-Name`; কোনো initialization handshake বা protocol session নেই।

## -১- নির্ভরতাগুলো ইনস্টল করুন

```bash
dotnet restore
```

## -২- নমুনাটি চালান

```bash
dotnet run
```

সার্ভারটি ডিফল্টভাবে বাইন্ড করে `127.0.0.1:3001` এবং Streamable-এর মাধ্যমে MCP পরিবেশন করে
এ ঠিকানায় HTTP। `/mcp`ডিফল্ট Host allowlist-এ শুধু loopback নাম ও
ঠিকানা অনুমোদিত। কোনো `Origin` হেডার ছাড়া পাঠানো অনুরোধ গ্রহণ করা হয়; সরবরাহ করা
`Origin` অনুরোধের scheme ও authority-এর সঙ্গে হুবহু মিলতে হবে। এই স্থানীয়
ডেমোতে কোনো authentication নেই। দূর থেকে প্রকাশ করার আগে HTTPS ও authorization যোগ করুন এবং
`AllowedHosts` আপনার deployment hostname-এর জন্য কনফিগার করুন।

## -৩- নমুনাটি পরীক্ষা করুন

নিচেরটি চালানোর আগে আরেকটি টার্মিনাল খুলুন (সার্ভারটি এখনও চলছে কি না তা নিশ্চিত করতে।).

একটি টার্মিনালে সার্ভার চালু রেখে, আরেকটি টার্মিনাল খুলুন এবং নিচের কমান্ডটি চালান:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

এতে একটি ওয়েব সার্ভার চালু হওয়ার কথা, যেখানে নমুনাটি পরীক্ষা করার জন্য একটি ভিজ্যুয়াল ইন্টারফেস থাকবে।

> নির্বাচন করুন **Streamable HTTP** ট্রান্সপোর্টের ধরন হিসেবে এবং URL হিসেবে সেট করুন `http://127.0.0.1:3001/mcp`.

সার্ভারটি সংযুক্ত হলে: 

- টুলের তালিকা দেখতে চেষ্টা করুন এবং চালান `add_numbers`আর্গুমেন্ট হিসেবে 2 ও 4 দিলে ফলাফলে 6 দেখতে পাবেন।

> [!NOTE]
> C# মেথডটি কল করা হয় `AddNumbers`; MCP C# SDK এটিকে প্রকাশ করে snake_case হিসেবে `add_numbers`.

### CLI মোডে পরীক্ষা

নিচের কমান্ডটি চালিয়ে সরাসরি CLI মোডে এটি চালু করতে পারেন:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

তালিকায় থাকার কথা `add_numbers` পূর্ণসংখ্যার ইনপুট দিয়ে `a` এবং `b`। সম্পূর্ণ
প্রতিক্রিয়াগুলোতে আরও থাকে `resultType`, `ttlMs`এবং `cacheScope`.

কোনো টুল চালু করতে লিখুন:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

টুলের ফলে থাকা উচিত `3`.

> [!TIP]
> সম্পর্কে আরও পড়ুন [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### স্বয়ংক্রিয় প্রোটোকল পরীক্ষা

সম্পূর্ণ repository clone থেকে, অনুসরণ করুন [.NET পরীক্ষার নির্দেশাবলি](../../../tests/dotnet/README.md)। পরীক্ষাগুলো discovery, তালিকা তৈরি, `add_numbers`অসমর্থিত সংস্করণের ত্রুটি, HTTP metadata header, protocol session-এর অনুপস্থিতি এবং অননুমোদিত origin, তালিকাভুক্ত নয় এমন host ও স্বতন্ত্র GET stream প্রত্যাখ্যান করা হয় কি না—তা যাচাই করে।

যদি আপনার npm registry-তে নির্দিষ্ট Inspector release না থাকে, তাহলে লিঙ্ক করা
পরীক্ষার নির্দেশাবলিতে সোর্স থেকে এটি কীভাবে তৈরি করতে হয় তা ব্যাখ্যা করা হয়েছে। রাখুন
`--protocol-era modern` CLI-এর পুরোনো ডিফল্ট এড়াতে।

## সমস্যা সমাধান

Inspector সংযোগ করতে না পারলে, সার্ভারটি 3001 পোর্টে চলছে কি না এবং
উপরে দেখানো endpoint-সহ Streamable HTTP নির্বাচন করেছেন কি না তা পরীক্ষা করুন।

## আপনার বোঝাপড়া যাচাই করুন

এই loopback ডেমো কি কলকারীদের authentication করে? না। উপযুক্ত authorization যোগ করুন
এবং দূর থেকে ব্যবহারের জন্য উন্মুক্ত করার আগে deployment নিয়ন্ত্রণ ব্যবস্থা নিন।

## সারাংশ

স্থানীয় সার্ভারটি Streamable HTTP-এর মাধ্যমে ক্যালকুলেটর টুলের কল পরিচালনা করে।

## এরপর কী

এগিয়ে যান [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->