# C# মাইগ্রেশন কার্ড

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই কার্ডটি ব্যবহার করে স্থানান্তর করুন# 2025-11-25 রিভিশনের C
MCP পিয়ারকে# অফিশিয়াল C SDK 2.4.1-সহ 2026-07-28-এ। এতে 2.4.0 থেকে 2.4.1-এ
প্যাচ, stateless HTTP, discovery-first ক্লায়েন্ট, অবচিত API এবং
Tasks এক্সটেনশনটি কোথায় আছে, তা অন্তর্ভুক্ত।

## লাইব্রেরি বেছে নিন

- **অফিশিয়াল SDK.** C ব্যবহার করুন# .NET SDK 10.0.404-এ SDK 2.4.1 (runtime 10.0.15),
  লক্ষ্য করে `net10.0`. C# SDK তালিকায়
  [রয়েছে](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection এবং stdio।
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP সার্ভার
    (`WithHttpTransport` এবং `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1—দুটি প্যাকেজেই রয়েছে।
- **একটি প্যাকেজ, দুটি রিভিশন.** Java-এর মতো আলাদা কোনো “আধুনিক”
  প্যাকেজ নেই। সার্ভারে `ProtocolVersion` এবং
  ক্লায়েন্ট অপশনে

## দিয়ে রিভিশন বেছে নিন।

[2.4.0 থেকে 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
সংস্করণ 2.4.1
[2026-12-04-এ প্রকাশিত হয়েছে। এটি একটি serialization প্যাচ, প্রোটোকলের পরিবর্তন নয়।](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
তুলনা ভিউ

- **ক্লায়েন্টের discovery বা negotiation কোডে কোনো পরিবর্তন আনে না। পরিবর্তন তিনটি:
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  অ্যানোটেটেড কনটেন্ট `annotations` 2.4.0-এ, `icons`
  এবং রিসোর্স লিংকসহ কনটেন্ট `-32603` serialize করতে ব্যর্থ হতো। ক্লায়েন্ট পেত
  “An error occurred.” 2.4.1-এ
- **এটি ঠিক করা হয়েছে।
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  নাল প্রপার্টি `null` ডিফল্ট serializer অপশনগুলো এখন লিখে
  ব্যবহারকারী-নির্ধারিত প্রপার্টি, `structuredContent` এবং ক্লায়েন্টের পাঠানো টুল আর্গুমেন্টে। প্রোটোকল
  টাইপে নাল সদস্য বাদই থাকে। Tasks সার্ভার এখন সব সময় লেখে `ttlMs`
  (`null` মানে সীমাহীন), আর 2.4.0 Tasks ক্লায়েন্ট পড়তে পারে না
  `"ttlMs": null`. আগে Tasks ক্লায়েন্ট আপগ্রেড করুন, অথবা স্টোরের জন্য একটি সীমিত মান দিন
  `DefaultTimeToLive`.
- **স্যাম্পলিং মিডিয়া
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  স্যাম্পলিংয়ের ছবি ও অডিও ডেটা এখন আর দুবার base64-এ এনকোড হয় না।

এই পরিবর্তনগুলোর কোনোটিই পাঠে দেখানো কলগুলোকে প্রভাবিত করে না। প্রতিটি C# স্যাম্পল
যা তৈরি হয়েছে `0 Warning(s)` এবং `0 Error(s)` —দুই সংস্করণেই—উভয়টিতে তার টেস্ট স্যুট পাস করেছে।
এর কন্ট্রাক্ট চেকগুলো
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) প্রমাণ করে যে দুটি
সমস্যা ঠিক হয়েছে। 2.4.0-এ সেগুলো প্রত্যাশিত কারণেই ব্যর্থ হয়:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## সার্ভার: stateless HTTP ডিফল্ট

`HttpServerTransportOptions.SessionMode` ডিফল্ট হিসেবে
`HttpServerSessionMode.Stateless` 2026-07-28 থেকে (SEP-2567). `Stateless` হলো
এর ওপর একটি সুবিধাজনক প্রপার্টি `SessionMode`: `Stateless = true` নির্বাচন করে
`HttpServerSessionMode.Stateless`. পাঠের স্যাম্পলগুলো এটি স্পষ্টভাবে সেট করে, যাতে
উদ্দেশ্যটি বোঝা যায়:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28-এর অনুরোধ | `initialize` ক্লায়েন্ট |
| --- | --- | --- |
| `Stateless` (ডিফল্ট) | প্রতি অনুরোধে পরিবেশিত হয়। `Mcp-Session-Id`নেই; GET, DELETE এবং `/sse` বন্ধ থাকে। | কোনো সেশন নেই; প্রতিটি অনুরোধ স্বতন্ত্র। |
| `Stateful` | প্রত্যাখ্যান করা হয় `-32022`, তাই দুই-পথের ক্লায়েন্ট নিচের সংস্করণে নেমে যায়। | একটি সেশন পান। |
| `StatefulForInitializeClients` | একই এন্ডপয়েন্টে প্রতি অনুরোধে পরিবেশিত হয়। | একটি সেশন পান। ক্লায়েন্টগুলো ধীরে ধীরে স্থানান্তর করতে এটি ব্যবহার করুন। |

Stateless মোডে সার্ভার-টু-ক্লায়েন্ট অনুরোধ পাঠানো যায় না। এর বদলে মাল্টি-রাউন্ড-ট্রিপ
অনুরোধ (`input_required`) ব্যবহার করুন; দেখুন
[পাঠ 18](../../18-multi-round-trip/README.md). সেশনের ক্ষেত্রেই কেবল
প্রাসঙ্গিক অপশন, যেমন `IdleTimeout`, `MaxIdleSessionCount`এবং
`EventStreamStore`, এর অধীনে অপ্রচলিত। `MCP9006`.

`McpServerOptions.ProtocolVersion` সার্ভার কোন সংস্করণ গ্রহণ করবে তা নির্ধারণ করে:

- `null`: পাঁচটি রিভিশনই। `initialize` ক্লায়েন্টরা যে সংস্করণ চায়, সেটিই পায়
  অথবা `2025-11-25`. Discovery ক্লায়েন্টরা পায় `2026-07-28`.
- `"2026-07-28"`: সার্ভার প্রত্যাখ্যান করে `initialize`.
- আগের কোনো সংস্করণ: সার্ভার প্রতি-অনুরোধের মেটাডেটায় 2026-07-28 প্রত্যাখ্যান করে।

## ক্লায়েন্ট: প্রথমে discovery, তারপর fallback

`McpClientOptions.ProtocolVersion` negotiation নিয়ন্ত্রণ করে:

- **`null` (ডিফল্ট).** ক্লায়েন্ট 2026-07-28-কে অগ্রাধিকার দেয় এবং দিয়ে পরীক্ষা করে
  `server/discover`. পরীক্ষা ব্যর্থ হলে বা সময়সীমা পেরিয়ে গেলে, এটি
  `initialize` handshake-এ fallback করে এবং সার্ভার-সমর্থিত সংস্করণে নেমে যায়।
- **`"2026-07-28"`.** এটিই অনুরোধ করা সংস্করণ এবং সর্বনিম্ন সংস্করণ—দুটিই।
  ক্লায়েন্ট কখনো fallback করে না; বরং `McpException` ব্যর্থ হয়। প্রতিটি
  অনুরোধে থাকে `io.modelcontextprotocol/protocolVersion` এর `_meta`.
- **আগের সংস্করণ, যেমন `"2025-11-25"`.** ক্লায়েন্ট পরীক্ষাটি এড়িয়ে যায়
  এবং ব্যবহার করে `initialize`.

পরীক্ষাটি অপেক্ষা করে `DiscoverProbeTimeout`, ডিফল্টভাবে 5 সেকেন্ড। ধীরগতিতে চালু হওয়া
stdio চাইল্ড, যেমন `dotnet` ব্যস্ত build agent-এ DLL লোড হতে দেরি হলে, সময়সীমা
পেরিয়ে যেতে পারে। তখন নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্ট “The server does not support the requested
protocol version '2026-07-28'” ত্রুটি দেয়, আর নির্দিষ্ট সংস্করণে না-বাঁধা ক্লায়েন্ট নীরবে fallback করে
`initialize`. ধীরগতিতে চালু হওয়া peer-এর জন্য timeout বাড়ান:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 যাচাই করার সময় এমনটি ঘটেছিল। একসঙ্গে একাধিক স্যুট চলার সময়,
পাঠ 17 ও 18-এর stdio SDK ক্লায়েন্ট টেস্টে এই ত্রুটি হয়েছিল। আলাদাভাবে
চালালে, দুটি স্যুটই দুবার পাস করেছে।

## অবচিত API কম্পাইলের সময় সতর্কতা দেয়

Roots, sampling এবং logging একই diagnostic `MCP9005`ব্যবহার করে। প্রতিটি বার্তায় লেখা থাকে
“The *বৈশিষ্ট্যটি* 2026-07-28 স্পেসিফিকেশন সংস্করণ থেকে অবচিত
এবং ভবিষ্যতে সরিয়ে ফেলা হতে পারে। আরও তথ্যের জন্য SEP-2577 দেখুন।”
প্রভাবিত সদস্যগুলো:

- Roots: `McpClientHandlers.RootsHandler` এবং `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, দুটিই `McpServer.SampleAsync`
  ওভারলোড, `McpServer.AsSamplingChatClient`এবং
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

প্রতিটি সতর্কতাকে মাইগ্রেশনের কাজ হিসেবে ধরুন। সতর্কতা চেপে না রেখে সার্ভার-টু-ক্লায়েন্ট অনুরোধগুলো
মাল্টি-রাউন্ড-ট্রিপ অনুরোধে স্থানান্তর করুন। যদি
পুরোনো peer-এর জন্য কোনো কল রেখে দিতেই হয়, তাহলে শুধু সেই কলটির চারপাশে `MCP9005` দমন করুন। আরও যে
অপ্রচলিত API খুঁজে দেখবেন: `MCP9004` (legacy SSE), `MCP9006` (শুধু-সেশনের
HTTP অপশন), এবং `MCP9007` (`AuthorizationRedirectDelegate`; ব্যবহার করুন
`AuthorizationCallbackHandler`). দেখুন
[diagnostic-এর তালিকা](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
এই রিপোজিটরির C# স্যাম্পলগুলো কোনো সতর্কতা ছাড়াই বিল্ড হয়, তাই এগুলোর কোনোটিই
এই API-গুলো কল করে না।

## Tasks একটি আলাদা প্যাকেজ

Tasks এক্সটেনশনটি আসে
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
এর প্যাকেজ নির্ভর করে ঠিক `ModelContextProtocol [2.4.1]`এর ওপর, তাই দুটিই
একসঙ্গে আপগ্রেড করুন। এটিকে পরীক্ষামূলক হিসেবে চিহ্নিত করা হয়নি।

- সার্ভার: `WithTasks(store)` বিজ্ঞাপন করে `io.modelcontextprotocol/tasks` এবং
  পরিবেশন করে `tasks/get`, `tasks/update`, এবং `tasks/cancel`.
- ক্লায়েন্ট: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, এবং
  `CallToolWithPollingAsync`.

নিজেকেই পূরণ করতে হবে এমন দুটি ঘাটতি:

- `InMemoryMcpTaskStore` কোনো টাস্ককে তার আহ্বানকারীর সঙ্গে বাঁধে না।
- অনুরোধটি `tasks/cancel` স্টোর প্রত্যাখ্যান করলেও হ্যান্ডলার সেটি গ্রহণ করেছে বলে জানায়।
  বাতিলের অনুরোধ প্রত্যাখ্যান করতে স্টোরকে একটি exception throw করতে হবে।

C [Tasks# স্যাম্পলটি](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
opt-in, polling, বাতিল এবং প্রতিটি টাস্ককে তার আহ্বানকারীর সঙ্গে বাঁধে এমন একটি স্টোর দেখায়।

## এটি চালান

.NET SDK 10.0.404 এবং Python 3.13.17 ব্যবহার করুন। Python টেস্টগুলোতে শুধু
standard library ব্যবহৃত হয়। প্রতিটি ব্লক রিপোজিটরির রুট থেকে শুরু হয়।

Stateless core
([পাঠ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Multi round-trip
([পাঠ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03-এর smoke test এবং SDK contract check:
তালিকাভুক্ত সাতটি প্রজেক্ট বিল্ড করুন [.NET test guide-এ](../../tests/dotnet/README.md), তারপর চালান:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1-এ প্রত্যাশিত ফলাফলগুলো হলো:

- **বিল্ড হয়:** `0 Warning(s)` এবং `0 Error(s)` প্রতিটি প্রজেক্টের জন্য।
- **পাঠ 17-এর প্রোটোকল টেস্ট:** `Ran 5 tests` এবং `OK`.
- **পাঠ 17-এর transcript টেস্ট:** `Ran 1 test` এবং `OK`. টেস্টটি শেয়ার করা wire transcript-এর
  নয়টি ধাপই আবার চালায়,
  `first-request-without-discovery` থেকে `missing-envelope`.
- **পাঠ 18-এর প্রোটোকল টেস্ট:** `Ran 5 tests` এবং `OK`.
- **Smoke test:** তিনটি `PASS contract` লাইন (প্রোটোকল পিন, nullable
  structured output এবং annotated content), তারপর
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** পাঁচটি `PASS` চেক, তারপর
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

এই চেকগুলো discovery, প্রতি-অনুরোধের envelope ও সংস্করণ-সংক্রান্ত ত্রুটি,
cache hint, আহ্বানকারীর সঙ্গে বাঁধা handle, multi round-trip অনুরোধ এবং Tasks
এক্সটেনশন যাচাই করে। এগুলো `subscriptions/listen` বা authorization যাচাই করে না।

## পুরোনো peer-এর অনুশীলন চালান

C [মাইগ্রেশন স্ব-পরীক্ষাটি# স্থির করা](../solution/csharp/README.md) Python peer-গুলোকে
ব্যবহার করে চালায় [`solution/python`](../solution/python/README.md) SDK
2.4.1-সহ। এটি wire-এ কী ঘটেছে তা রেকর্ড করে এবং কোন রিভিশন চালানো হয়েছে তা প্রমাণ করে। আপনার কম্পিউটারে Python
3.10 বা পরবর্তী সংস্করণ থাকতে হবে। `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

সাতটি `PASS` চেক প্রত্যাশা করুন, তারপর
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

এই রানটি উপরে বর্ণিত ক্লায়েন্টের আচরণ নিশ্চিত করে এবং এমন কিছু বিবরণ দেখায় যা
এই কার্ডে অন্যত্র নেই:

- **probe-এ হওয়া প্রতিটি JSON-RPC ত্রুটিতে fallback হয়,** এতে রয়েছে `-32601`,
  `-32602`, `-32000`, এবং permission error-ও `-32010`. stdio-র ক্ষেত্রে,
  নির্দিষ্ট সংস্করণে না-বাঁধা ক্লায়েন্ট পাঠায় `initialize` একটি `-32010`এর পরে। ল্যাবের
  `ConnectAsync` wrapper সেটি থামিয়ে দেয় `initialize` wire-এ পৌঁছানোর আগেই।
- **HTTP 401 ও 403-এ fallback হয় না.** সেগুলো ত্রুটি হিসেবে দেখানো হয়
  `HttpRequestException`, এবং কেবল `server/discover` পাঠানো হয়। খালি
  HTTP 400-এ fallback হয়।
- **probe timeout হলে পাঠানো হয় `notifications/cancelled`,** তারপর `initialize`.
- **নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্টও probe করে,** তারপর ব্যর্থ হয় `McpException` তার আগে
  `initialize`. একটি `-32010`এর পরেও বার্তায় লেখা থাকে যে সার্ভারটি “মনে হচ্ছে
  initialize handshake প্রয়োজন”—তাই প্রকৃত কারণ জানতে trace দেখুন।
- **খালি `{}` discovery ফলাফল পেলে `JsonException`** fallback না করে
  ক্লায়েন্ট ব্যর্থ হয়।
- **ক্লায়েন্ট যাচাই করে না `structuredContent` এর বিপরীতে `outputSchema`.**
  নিজেই যাচাই করুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->