# .NET নমুনাগুলো স্থানীয়ভাবে পরীক্ষা করুন

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
এটি অফিসিয়াল C# SDK 2.4.1.

## আপনি যা শিখবেন

এই ঐচ্ছিক, মধ্যবর্তী স্তরের রেফারেন্সটি ব্যবহার করুন
[পরীক্ষা ও ডিবাগিং](../../08-testing/README.md).
এটি ওই পাঠের ৪৫–৯০ মিনিটের হিসাবের অংশ, সেটআপের সময় বাদে।
আপনি নমুনাগুলো বিল্ড করবেন, পাঁচটি সার্ভারে একটি স্থানীয় পরীক্ষা চালাবেন, এবং একটি
লাইভ মডেলের পরীক্ষার ফল থেকে টুলের ফল আলাদা করে চিনবেন।

## পূর্বশর্ত

সম্পূর্ণ করুন [.NET-এ প্রথম সার্ভার](../../01-first-server/solution/dotnet/README.md).
ক্লায়েন্ট, টুল ও ট্রান্সপোর্ট সম্পর্কে ঝালিয়ে নিতে দেখুন
[মূল ধারণা](../../../01-CoreConcepts/README.md).
সম্পূর্ণ রিপোজিটরির ক্লোন, PowerShell 7, এবং
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15)। শুধু runtime দিয়ে নমুনাগুলো বিল্ড করা যায় না।

SDK না থাকলে `PATH`-এ, সেট করুন `DOTNET_HOST_PATH` এর `dotnet`
এক্সিকিউটেবল-এ এবং `DOTNET_ROOT` এর ইনস্টলেশন ডিরেক্টরিতে।

## পরীক্ষাটি কীভাবে কাজ করে

একটি *স্মোক টেস্ট* কয়েকটি অপরিহার্য অপারেশন শুরু থেকে শেষ পর্যন্ত পরীক্ষা করে। এই পরীক্ষাটি চালু করে
কম্পাইল করা Debug অ্যাসেম্বলিগুলো (DLL)গুলোর
টুলগুলো কল করে। একটি স্থানীয় বিকল্প মডেলের অনুরোধের উত্তর দেয়; কোনো ক্লাউড
শংসাপত্রের প্রয়োজন নেই।

## বিল্ড ও চালান

### ধাপ ১: নমুনাগুলো বিল্ড করুন

রিপোজিটরির মূল ডিরেক্টরি থেকে, এই PowerShell ব্লকটি চালান:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### ধাপ ২: স্মোক টেস্ট চালান

একই টার্মিনালে চালান:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

সফলভাবে চালালে শেষের দুটি লাইন হবে:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell SDK খুঁজে না পেলে, চালান `& $dotnet --list-sdks` এবং খুঁজুন
`10.0.404`। DLL অনুপস্থিত থাকলে, রিপোজিটরির মূল ডিরেক্টরি থেকে ধাপ ১ আবার চালান:
রানারটি খোঁজে `bin/Debug/net10.0`; Release বিল্ড নয়।

## পরীক্ষাগুলোতে যা অন্তর্ভুক্ত

ক্লায়েন্ট অনুরোধ করে `2026-07-28` —পুরোনো সংস্করণে ফিরে না গিয়ে।
এটি ব্যবহার করে `server/discover` প্রতিটি সার্ভার কী সমর্থন করে তা জানতে, `tools/list`
তার টুলগুলোর তালিকা করতে, এবং `tools/call` প্রতিটি টুল কল করতে। পরীক্ষাগুলো আরও যাচাই করে
ফলাফলের ধরন, ক্যাশের তথ্য, পুনরাবৃত্তিযোগ্য ক্রম এবং অসমর্থিত
সংস্করণ ত্রুটি (`-32022`)। HTTP অনুরোধে নিজস্ব রাউটিং তথ্য থাকে;
তাদের পুরোনো ইনিশিয়ালাইজেশন হ্যান্ডশেক বা সেশন হেডারের প্রয়োজন হয় না।

গাণিতিক ইউনিট পরীক্ষা ক্যালকুলেটরকে সরাসরি যাচাই করে, মৌলিক সংখ্যা
এবং শূন্য দিয়ে ভাগ করাসহ। মৌলিক ক্লায়েন্টকে দেখাতে হবে `Result: Sum 4`।
মডেল ক্লায়েন্টের ক্ষেত্রে, বিকল্পটি কল করতে বলে `add`; ইন্টারঅ্যাকটিভ অনুমোদন না থাকায়
ক্লায়েন্টটি MCP সার্ভারে পাঠানোর আগেই কলটি প্রত্যাখ্যান করে।

রানারটি প্রকৃতটিকেও কম্পাইল করে `02-client/client_example_csharp.cs`
একটি অস্থায়ী প্রজেক্টে এবং প্রকৃত stdio সার্ভারের বিরুদ্ধে চালায়।

তিনটি কন্ট্র্যাক্ট পরীক্ষা SDK-এর এমন আচরণ নির্দিষ্ট করে, যা সংস্করণ বাড়ালে বদলে যেতে পারে।
প্রতিটি পরীক্ষা ইন-প্রসেস সার্ভার ও ক্লায়েন্ট চালায় এবং ওয়্যারে থাকা JSON পড়ে:

- **প্রোটোকল নির্দিষ্টকরণ.** একটি ক্লায়েন্ট, যার `McpClientOptions.ProtocolVersion` হিসেবে সেট করা
  `2026-07-28` সংস্করণটি প্রতিটি অনুরোধের `_meta`-এ পাঠায়। এমন সার্ভারের ক্ষেত্রে
  যা শুধু সমর্থন করে `2025-11-25`সেটি পুরোনো সংস্করণে ফিরে না গিয়ে ব্যর্থ হয়
  `initialize`.
- **Nullable কাঠামোবদ্ধ আউটপুট.** একটি `null` সদস্য, যা টুলের আউটপুটের
  স্কিমায় আবশ্যক বলে নির্ধারিত, লেখা হয় `null`হিসেবে, এবং একটি scalar `null` ফলাফল
  গ্রহণ করা হয়। যে স্কিমা অনুমতি দেয় না `null` সেটি প্রত্যাখ্যান করে।
- **টীকা-যুক্ত বিষয়বস্তু.** বিষয়বস্তুর `annotations` (audience এবং priority) এবং
  resource-link `icons` অক্ষতভাবে রাউন্ড-ট্রিপ হয়। অজানা audience ভূমিকা প্রত্যাখ্যাত হয়।

nullable ও annotated পরীক্ষাগুলো ব্যর্থ হয় C# SDK 2.4.0-এ, যা বাদ দিয়েছিল
আবশ্যক `null` সদস্যগুলো এবং ফিরিয়েছিল `-32603` annotated content-এর জন্য। সংস্করণ
2.4.1 উভয় সমস্যার সমাধান করেছে।

এই সার্ভারগুলো টুল ঘোষণা করে, resource বা prompt নয়। টেস্ট স্যুট
লাইভ ক্লাউড কল, Docker, ডিপ্লয়মেন্ট, ইন্টারঅ্যাকটিভ এডিটর বা নেটিভ
ahead-of-time প্রকাশনা (স্বতন্ত্র এক্সিকিউটেবল তৈরি করা).
কোনো শংসাপত্র বা খরচসাপেক্ষ পরিষেবার প্রয়োজন নেই।

## Inspector CLI পরীক্ষা

নিজে কোনো নির্দিষ্ট ফলাফল পরীক্ষা করতে, Node.js 26.14.0 LTS এবং
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
এই ঐচ্ছিক ধাপটি SDK পরীক্ষাগুলো থেকে আলাদা।

পাস করুন `--protocol-era modern` এই পাঠের প্রোটোকল পরীক্ষা করতে। চালু করুন একটি
কম্পাইল করা DLL, এর বদলে `dotnet run` যাতে বিল্ডের আউটপুট
সংযোগে না আসে। আপনার registry-তে নির্দিষ্ট Inspector
সংস্করণটি না থাকলে, পুরোনো সংস্করণের বদলে মিল থাকা source release ব্যবহার করুন।

অনুসরণ করুন [Inspector source-build guide](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
সংস্করণ যাচাই পর্যন্ত। ওই PowerShell সেশনে, `$inspector` ধরে রাখে
বিল্ড করা CLI ফাইলটির পরম পাথ। এই রিপোজিটরির মূল ডিরেক্টরিতে ফিরে,
এরপর প্রথম সার্ভারের টুলগুলোর তালিকা দেখান এবং কল করুন `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

তালিকায় রয়েছে `add`; কলটি টেক্সট ফেরত দেয় `Sum 6`। HTTP-এর ক্ষেত্রে, চালু করুন
আগে HTTP নমুনাটি এবং এক্সিকিউটেবল ও DLL আর্গুমেন্টগুলো বদলে দিন
`http://127.0.0.1:3001/mcp --transport http`। টুলের নাম ব্যবহার করুন `add_numbers`;
; এর ফলাফলের টেক্সট হলো `6`। CLI-এর JSON আউটপুটে টুলের ডেটা মোড়ানো থাকে `result`.
এই কমান্ডগুলো ইন্টারঅ্যাকটিভ Inspector UI পরীক্ষা করে না।

## নেটিভ নির্ভরতা স্ক্যান

প্রজেক্ট ও সেগুলোর নির্ভরশীল প্যাকেজ পরীক্ষা করতে, একই
PowerShell সেশন ব্যবহার করুন, যেটি ধাপ ১-এ ব্যবহার করেছেন:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

স্ক্যানারের আউটপুটের পাশাপাশি এর exit code-ও পড়ুন। কমান্ড সফল হলেও
দুর্বলতাযুক্ত প্যাকেজ দেখাতে পারে; পরামর্শসূত্র অনুপলব্ধ থাকা মানে
স্ক্যান পরিষ্কার নয়।

## আপনার বোঝাপড়া যাচাই করুন

মক করা মডেল কলটি টুল চালায় না কেন? পরীক্ষা ইন্টারঅ্যাকটিভ অনুমোদন ছাড়া
চলে, তাই ক্লায়েন্ট প্রস্তাবিত কলটি প্রত্যাখ্যান করে।

## সারাংশ ও পরবর্তী ধাপ

স্থানীয় পরীক্ষাগুলো লাইভ
মডেলকে কল না করেই নমুনাগুলোর সঙ্গে একটি প্রকৃত ক্লায়েন্ট যুক্ত করে। ফিরে যান [পরীক্ষা ও ডিবাগিং](../../08-testing/README.md) এ
আপনার নিজের সার্ভারের জন্য একটি পরীক্ষা বেছে নিতে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->