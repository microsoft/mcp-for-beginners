# C SDK দিয়ে নভেম্বরের পিয়ার মাইগ্রেট করুন# SDK

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

একই স্থির পুরোনো ও নতুন MCP পিয়ার চালান, যেমন
[Python সমাধান](../python/README.md) সরকারি C# SDK-এর সঙ্গে,
`ModelContextProtocol` 2.4.1, এবং ওয়্যার থেকে প্রমাণ করুন কোন রিভিশনটি চলেছে। প্রথমে পড়ুন
এর [পাঠের সারাংশ](../../README.md) এবং [C# কার্ডটি](../../cards/csharp.md)
।

স্ব-পরীক্ষাটি C-এর জন্য একই প্রশ্নগুলোর উত্তর দেয়# যেগুলোর উত্তর Python পরীক্ষাগুলো দেয়
Python-এর জন্য:

- ক্লায়েন্ট কি `initialize` হ্যান্ডশেক ছাড়াই 2026-07-28-এ পৌঁছায়?
- অনুমতি দিলেই কি এটি 2025-11-25-এ ফিরে যায়?
- নীরব ডাউনগ্রেড কি স্পষ্টভাবে ব্যর্থ হয়?
- "unsupported" এবং "failed" কি আলাদা রাখা হয়?

## পূর্বশর্ত

- **.NET SDK 10.0.404.** প্রকল্পটি লক্ষ্য করে `net10.0`.
- **Python 3.10 বা পরবর্তী সংস্করণ** আপনার `PATH` হিসেবে `python`। CI-তে 3.13.17 ব্যবহৃত হয়।
  পিয়ারগুলোতে শুধু Python-এর স্ট্যান্ডার্ড লাইব্রেরি ব্যবহৃত হয়, তাই ইনস্টল করার কিছু নেই
  pip দিয়ে। অন্য ইন্টারপ্রিটার ব্যবহার করতে, সেট করুন `PYTHON` পরিবেশ ভেরিয়েবলটি,
  উদাহরণস্বরূপ `$env:PYTHON = "py"`.

একমাত্র NuGet প্যাকেজটি হলো `ModelContextProtocol` 2.4.1। এরপর `dotnet restore`,
স্ব-পরীক্ষার জন্য নেটওয়ার্কের দরকার নেই: প্রতিটি পিয়ার আপনার মেশিনেই চলে, আর HTTP
পিয়ারটি শোনে `127.0.0.1`.

## এই ফোল্ডারে কী আছে

| ফাইল | ভূমিকা |
| --- | --- |
| `MigrationLab.csproj` | কনসোল অ্যাপ। সতর্কতাকে ত্রুটি হিসেবে গণ্য করে। |
| `Program.cs` | এন্ট্রি পয়েন্ট। স্ব-পরীক্ষা চালায়। `--trace-dir <folder>` প্রতিটি পরিস্থিতির জন্য একটি JSON Lines ট্রেসও লেখে। |
| `SelfTest.cs` | সাতটি পরীক্ষা। প্রতিটির জন্য `PASS` অথবা `FAIL` প্রিন্ট করে এবং কোনো পরীক্ষা ব্যর্থ হলে কোড 1 দিয়ে প্রস্থান করে। |
| `LabPolicy.cs` | SDK-এর ওপর ল্যাবের নির্ধারিত নিয়মগুলো: `ProveRevision`, `RequireModern` ট্রেস গার্ড, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, এবং একটি ছোট `outputSchema` চেকার। |
| `Wire.cs` | রেকর্ডার এবং পিয়ার চালু করার সরঞ্জামগুলো। |

পিয়ারগুলো কপি করা হয় না। স্ব-পরীক্ষাটি স্থির পিয়ারগুলো চালু করে
[`../python`](../python/README.md) এ `python`দিয়ে, তাই প্রতিটি ভাষা কথা বলে
একই বাইটের সঙ্গে:

| পিয়ার | ব্যবহারের ধরন |
| --- | --- |
| `auth_error_peer.py` | আধুনিক পিয়ার: কঠোর 2026-07-28 সার্ভার। এটি থাকলে `WEATHER_TOKEN=let-me-in`, `get_forecast` কাজ করে। এটি না থাকলে, কলটি ব্যর্থ হয় `-32010`. `--guard-discover` প্রোবটিও প্রত্যাখ্যান করে। |
| `legacy_peer.py` | একটি স্থির 2025-11-25 সার্ভার। `--discover-error` এটি কীভাবে উত্তর দেবে তা নির্ধারণ করে `server/discover`. |
| `broken_peer.py` | একটি মৃত পিয়ার, যা কখনো উত্তর দেয় না (`--mode silent`) অথবা নন-JSON লেখে (`--mode garbage`). |
| `http_peer.py` | একটি স্থির 2025-11-25 Streamable HTTP সার্ভার, যা উত্তর দেয় `server/discover` 400, 401, অথবা 403 দিয়ে। |

## চালান

রিপোজিটরির মূল ফোল্ডার থেকে:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

প্রত্যাশিত আউটপুট। প্রথম লাইনে আপনার মেশিনে সম্পূর্ণ পাথ দেখা যায়, আর
সময় ভিন্ন হতে পারে:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

চালাতে প্রায় 10 সেকেন্ড লাগে, যার বেশির ভাগই Python প্রসেস চালু করতে ব্যয় হয়। প্রতিটি অপেক্ষার
সময়সীমা নির্ধারিত: নীরব পিয়ারগুলো 0.5-সেকেন্ডের প্রোব টাইমআউট পায়, মৃত পিয়ারগুলো
6 সেকেন্ডের মধ্যে ব্যর্থ হয়, এবং প্রতিটি পরিস্থিতির সময়সীমা 30 সেকেন্ড।

ওয়্যার ট্রেসগুলো সংরক্ষণ করতে একটি ফোল্ডার দিন:

```powershell
dotnet run --no-build -- --trace-dir traces
```

প্রতিটি ফাইলে প্রতি বার্তার জন্য একটি করে JSON অবজেক্ট থাকে, যার সঙ্গে `seq`, `dir`
(`client->server` অথবা `server->client`)HTTP পরিস্থিতিতে HTTP স্ট্যাটাস,
এবং JSON-RPC `message`। C# ট্রেস কমিট করা হয় না, কারণ প্রতিটি রান
একই তথ্য যাচাই করে। কাজ শেষ হলে ফোল্ডারটি মুছে ফেলুন।

## ওয়্যার কীভাবে রেকর্ড করা হয়

SDK আপনার জন্য ওয়্যার লগ করে না, তাই ল্যাবটি ক্লায়েন্টের নিচে এটি রেকর্ড করে:

- **stdio.** `RecordingClientTransport` মোড়ক দেয় `StdioClientTransport`। এটি
  প্রতিটি `JsonRpcMessage` ক্লায়েন্টের পাঠানো বার্তা এবং SDK-এর
  পড়ে নেওয়া প্রতিটি বার্তা রেকর্ড করে।
- **HTTP.** `RecordingHandler`, একটি `DelegatingHandler` এ `HttpClient` যা
  `HttpClientTransport` ব্যবহার করে, প্রতিটি অনুরোধের বডি এবং প্রতিক্রিয়ার
  স্ট্যাটাস ও বডি রেকর্ড করে।

`ProveRevision` তারপর শুধু ওই বার্তাগুলো থেকেই যুগ নির্ধারণ করে। সফল
`initialize` লেগ্যাসি প্রমাণ করে। সফল `server/discover`, যার পরে শুধু
অনুরোধগুলো থাকে, যেগুলোতে `io.modelcontextprotocol/protocolVersion` বহন করা হয় `_meta`,
আধুনিক ব্যবহারের প্রমাণ দেয়। অন্য কিছুই প্রমাণিত নয়।

আধুনিক ট্রেসের সংক্ষিপ্ত রূপ। কোনো `initialize` পাঠানো হয় না, এবং প্রতিটি অনুরোধে
সংস্করণটি থাকে:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

এর বিপরীতে ফলব্যাক ট্রেস `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## প্রতিটি পরীক্ষা কী প্রমাণ করে

এর নিয়মগুলোতে **গাঢ় অক্ষরে** স্পেসিফিকেশন উদ্ধৃত করা হয়েছে। চিহ্নিত সারিগুলো *অনুশীলন* এই
ল্যাবের প্রকৌশলগত সিদ্ধান্ত, স্পেসিফিকেশনের আবশ্যকতা নয়।

| পরীক্ষা | যা প্রমাণ করে | নিয়ম |
| --- | --- | --- |
| 1. আধুনিক পিয়ার, কোনো `initialize` | ছাড়া `ProtocolVersion` রেখে দিলে `null`, ক্লায়েন্ট `auth_error_peer.py`দিয়ে 2026-07-28 নিয়ে আলোচনা করে। ওয়্যারটি ঠিক `server/discover`, `tools/list`, `tools/call`। প্রতিটি অনুরোধে সংস্করণটি থাকে `_meta`. `structuredContent` মেলে `outputSchema`এর সঙ্গে, এবং `RequireModern` পাস করে। | একটি ক্লায়েন্ট, যা উভয় যুগ সমর্থন করে **উচিত** দিয়ে প্রোব করা `server/discover` অন্য কোনো অনুরোধের আগে ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. পুরোনো পিয়ারে ফলব্যাক | `-32601`, `-32602`, এবং প্রোবের সময় `-32000` —দুটিই `initialize`. `NegotiatedProtocolVersion` ঘটায়। `2025-11-25`, `get_forecast` তারপরও কাজ করে, `ProveRevision` লেগ্যাসি বলে জানায়, এবং `RequireModern` নিক্ষেপ করে `SilentDowngradeException`একটি খালি `{}` ডিসকভার ফলাফল নিক্ষেপ করে `JsonException` এবং কোনো `initialize`. | ফলব্যাক **নির্দিষ্ট একটি ত্রুটি কোডের ওপর নির্ভরশীল** হওয়া উচিত নয় ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্ট ডাউনগ্রেড প্রত্যাখ্যান করে | দিয়ে `ProtocolVersion = "2026-07-28"`, ক্লায়েন্ট নিক্ষেপ করে `McpException` ("অনুরোধ করা প্রোটোকল সংস্করণ '2026-07-28' সমর্থন করে না") প্রোবের পরে এবং `initialize`এর আগে। ওয়্যারে শুধু `server/discover`থাকে, আর প্রমাণটি অনিশ্চিত। | শুধু-আধুনিক ক্লায়েন্টের **উচিত** প্রথমে প্রোব করা, যাতে এটি নির্ধারিতভাবে ব্যর্থ হয় এবং "ব্যবহারকারীকে করণীয়সহ ত্রুটির বার্তা দেখায়" ([সংস্করণ নির্ধারণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. নীরব ও মৃত পিয়ারের সময়সীমা নির্ধারিত | যে পিয়ার প্রোব উপেক্ষা করে, সেটি পায় `notifications/cancelled` 0.5-সেকেন্ডের `DiscoverProbeTimeout`পরে `initialize`, তারপর 2025-11-25-এ শেষ হয়। নির্দিষ্ট সংস্করণে বাঁধা থাকলে, একই পিয়ার ব্যর্থ হয় `McpException`। নীরব থাকা বা আবর্জনা লেখাসহ মৃত পিয়ার ব্যর্থ হয় `TimeoutException` 6 সেকেন্ডের মধ্যে, এবং এর ট্রেস অনিশ্চিতই থাকে। | লেগ্যাসি সার্ভার উত্তর দেয় "বাস্তবায়ন-নির্ধারিত ত্রুটিতে (সাধারণত `-32601` অথবা `-32602`) একেবারেই উত্তর দেয় না" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। 6-সেকেন্ডের সীমাটি *অনুশীলন*. |
| 5. প্রমাণীকরণ কখনো যুগ নির্বাচন করে না | HTTP-তে, প্রোবের সময় 401 ও 403 নিক্ষেপ করে `HttpRequestException`, এবং শুধু `server/discover` পাঠানো হয়। একটি খালি 400 হলে 2025-11-25-এ ফলব্যাক হয়, আর নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্ট তা প্রত্যাখ্যান করে। stdio-তে, SDK একটি `-32010` প্রোবের জবাবে পাঠায় `initialize`. `LabPolicy.ConnectAsync` ব্লক করে, যা `initialize` ওয়্যারে পৌঁছানোর আগেই থামায়, এবং তারপরও একটি `-32601` পিয়ারকে ফলব্যাক করতে দেয়। | দুই যুগ সমর্থনকারী ক্লায়েন্ট **পারতে পারে** আগে আধুনিক অনুরোধ চেষ্টা করতে, এবং `400 Bad Request` হলে **উচিত** বডি পরীক্ষা করা ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))। 401 ও 403 আসে [অনুমোদন-সংক্রান্ত কারণে](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)থেকে, সংস্করণ নির্ধারণের কারণে নয়। এর পরে ফলব্যাক প্রত্যাখ্যান করা `-32010` হলো *অনুশীলন*: স্পেসিফিকেশনের আক্ষরিক বক্তব্য থেকে ল্যাবের ইচ্ছাকৃত বিচ্যুতি। |
| 6. Unsupported মানে failed নয় | পুরোনো পিয়ারের ক্ষেত্রে, `resources` unsupported, কারণ `ServerCapabilities.Resources` হলো `null`, এবং কোনো `resources/list` পাঠানো হয় না। `get_alerts` unsupported, কারণ `tools/list` এতে এটি অন্তর্ভুক্ত নেই, এবং কোনো `tools/call` পাঠানো হয় না। একটি `get_forecast` টোকেন ছাড়া কল ব্যর্থ হয় `-32010`দিয়ে, এবং ক্লায়েন্ট 2026-07-28-এই থাকে—কোনো `initialize`. | *অনুশীলন.* Unsupported মানে অন্য পথ বেছে নেওয়া। Failed মানে কারণ অনুসন্ধান করা। |
| 7. আউটপুট স্কিমার নেতিবাচক কেস | দিয়ে `--bad-output`, উভয় পিয়ারই ফেরত দেয় `"temperature_c": "warm"` এবং কোনো `conditions`. `CallToolAsync` উভয় যুগেই ত্রুটি ছাড়াই ওই ফলাফল ফেরত দেয়। `TryToolAsync` এটি ফলাফলের সঙ্গে যাচাই করে `outputSchema` এবং জানায় `failed`. | সার্ভারগুলো **অবশ্যই** আউটপুট স্কিমার সঙ্গে সামঞ্জস্যপূর্ণ কাঠামোবদ্ধ ফলাফল ফেরত দেবে, এবং ক্লায়েন্টদের **উচিত** সেগুলো যাচাই করা ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

প্রতিটি পরীক্ষা সঠিক কারণেই ব্যর্থ হয়। যখন
`RefusePermissionDowngrade` এর অনুমতি যাচাই এবং স্কিমা যাচাই নিষ্ক্রিয় করা হয়েছিল, তখন 5 ও 7 নম্বর পরীক্ষা
ব্যর্থ হয়েছিল এবং রানটি কোড 1 দিয়ে শেষ হয়েছিল:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 কী করে

এই আচরণগুলো ওপরের রানগুলো থেকে এবং
[`McpClientImpl.cs` v2.4.1-এ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
এসেছে। স্ব-পরীক্ষা প্রতিটিই যাচাই করে, তাই SDK-র কোনো পরিবর্তনে এগুলো বদলে গেলে
রান ব্যর্থ হয়।

- **প্রোবের যেকোনো JSON-RPC ত্রুটিতে ফলব্যাক হয়,** এগুলো বাদে `-32020`, `-32021`,
  এবং `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  এর মধ্যে এটিও পড়ে `-32010`। SDK অনুমতি-সংক্রান্ত ত্রুটিকে বিশেষভাবে বিবেচনা করে না,
  যে কারণে ল্যাব মোড়ক দেয় `ConnectAsync`.
- **HTTP 400 ও 404-এ ফলব্যাক হয়। অন্য স্ট্যাটাসে হয় না**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 বা 403 দেখানো হয় `HttpRequestException`হিসেবে, তাই HTTP-তে SDK
  ইতিমধ্যেই অনুমতি-সংক্রান্ত ত্রুটিকে যুগ হিসেবে পড়তে অস্বীকার করে।
- **প্রোব টাইমআউট হলে ফলব্যাক হয়**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ক্লায়েন্ট আরও পাঠায় `notifications/cancelled` প্রোবের জন্য।
- **নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্টও প্রোব করে,** তারপর নিক্ষেপ করে `McpException` এর আগে
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  বার্তায় বলা হয় সার্ভারটির "initialize handshake প্রয়োজন বলে মনে হয়",
  এমনকি প্রোবটি প্রত্যাখ্যান করা হলেও `-32010`। খুঁজে পেতে ট্রেস পড়ুন
  আসল কারণটি।
- **খালি discover ফলাফল ফলব্যাকের সংকেত নয়.** `{}` নিক্ষেপ করে
  `JsonException` কারণ আবশ্যক `DiscoverResult` সদস্যগুলো অনুপস্থিত।
  পাঠের stdio সারণিতে এমন ফলাফলকে `DiscoverResult`" নয়"
  লেগ্যাসি হিসেবে বিবেচনা করা হয়েছে, এবং Python ল্যাব ফলব্যাক করে। C# ক্লায়েন্টটি বরং স্পষ্টভাবে ব্যর্থ হয়।
- **ক্লায়েন্ট যাচাই করে না `structuredContent`.** `CallToolAsync`
  এমন কনটেন্ট ফেরত দেয় যা ভেঙে দেয় `outputSchema` কোনো ত্রুটি ছাড়াই। নিজেই এটি যাচাই করুন
  যেমন `TryToolAsync` করে।
- **stdio রিডার JSON নয় এমন লাইন বাদ দেয়**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  আবর্জনা লেখে এমন পিয়ার আর নীরব পিয়ারকে একই রকম মনে হয়, আর রেকর্ডার
  পার্সারের উপরে বসে বলে ওই লাইনগুলো দেখতে পায় না।

`SchemaCheck` এর মধ্যে `LabPolicy.cs` শুধু ল্যাবের স্কিমাগুলোতে ব্যবহৃত কীওয়ার্ডগুলোই রয়েছে:
`type`, `enum`, `required`, `properties`, `items`, এবং `false` স্কিমা।
প্রোডাকশনে সম্পূর্ণ JSON Schema 2020-12 ভ্যালিডেটর ব্যবহার করুন।

## যাচাই করা হয়নি

এই কেসগুলো পরীক্ষা করা হয়নি, তাই এই README এগুলো সম্পর্কে কোনো দাবি করে না, এর বাইরে
SDK-এর সোর্সে যা বলা হয়েছে:

- **`-32022` পারস্পরিকভাবে সমর্থিত একটি সংস্করণসহ, অথবা কোনো পারস্পরিক সংস্করণ ছাড়া.** স্থিরীকৃত
  পিয়ারগুলো কেবল একটি আধুনিক সংস্করণ সমর্থন করে, তাই তারা SDK-এর
  পুনরায় চেষ্টা করার পথটি চালু করতে পারে না
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` এবং `-32021` প্রোবটিতে.** কোনো স্থিরীকৃত পিয়ার এগুলো পাঠায় না।
  সোর্সে ফলব্যাক ছাড়াই দুটিই আবার থ্রো করা হয়
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, রিডাইরেক্ট এবং HTTP টাইমআউট.** `http_peer.py` শুধু
  400, 401 এবং 403-এর উত্তর দেয়।
- **Linux এবং macOS.** স্ব-পরীক্ষাটি শুধু Windows-এ পাস করেছে। CI-তে এটি চলে
  `ubuntu-24.04`-এ, যা এই প্রকল্পে এখনো পর্যবেক্ষণ করা হয়নি।
- **কোল্ড স্টার্ট.** উত্তরদাতা পিয়ারগুলোকে ১০ সেকেন্ড দেওয়া হয়
  `DiscoverProbeTimeout`, যেমন [C# কার্ডে](../../cards/csharp.md) ইঙ্গিত করা হয়েছে।
  লোড থাকা বিল্ড এজেন্টে স্ব-পরীক্ষাটি কত সময় নেয়, তা মাপা হয়নি।
- **OAuth এবং `subscriptions/listen`.** ল্যাবে কোনোটিই অন্তর্ভুক্ত নয়।

ফিরে যান [পাঠের সারসংক্ষেপে](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->