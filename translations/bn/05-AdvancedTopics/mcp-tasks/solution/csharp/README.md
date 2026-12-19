# C-তে টাস্ক# (.NET)

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই সংস্করণে আনুষ্ঠানিক
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
প্যাকেজটি ব্যবহার করা হয়েছে, এক্সটেনশনটি হাতে লিখে তৈরি করার বদলে। আগে
[পাঠের সারসংক্ষেপ](../../README.md) পড়ুন। [Python সমাধানটি](../python/README.md)
সম্পূর্ণ ল্যাব। এটি একটি ছোট উদাহরণ। এতে দেখানো হয়েছে কীভাবে অপ্ট-ইন করতে হয়, টাস্ক
হ্যান্ডেল করতে হয়, পোলিং ও বাতিল করতে হয় এবং প্রতিটি টাস্ককে সেই কলারের সঙ্গে যুক্ত করতে হয়, যে
এটি তৈরি করেছে।

## পূর্বশর্ত

| টুল বা প্যাকেজ | সংস্করণ |
| --- | --- |
| .NET SDK | 10.0.404 (টার্গেট `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks একটি এক্সটেনশন, তাই এটি নিজস্ব প্যাকেজে সরবরাহ করা হয়। মূল
`ModelContextProtocol` প্যাকেজে এটি অন্তর্ভুক্ত নেই।

## ফাইল

| ফাইল | এর কাজ |
| --- | --- |
| `TasksReport.csproj` | প্রকল্প এবং এর প্যাকেজের নির্দিষ্ট সংস্করণগুলো। |
| `ReportTools.cs` | ধীরগতির `generate_report` টুল। এটি টাস্ক সম্পর্কে কিছু জানে না। |
| `OwnedTaskStore.cs` | একটি `IMcpTaskStore` র‍্যাপার, যা প্রতিটি টাস্ককে সেটি তৈরি করা কলারের সঙ্গে যুক্ত করে। |
| `Program.cs` | stdio সার্ভার। `AddReportServer` টুলটি নিবন্ধন করে এবং কল করে `WithTasks(store)`. |
| `SelfTest.cs` | প্রকৃত SDK-এর বিরুদ্ধে পাঁচটি গ্রহণযোগ্যতা যাচাই, চালানো হয় `--self-test`. |

## স্ব-পরীক্ষা চালান

এই ডিরেক্টরিতে:

```powershell
dotnet run -- --self-test
```

এক্সিট কোড `0` শুধুমাত্র সব যাচাই সফল হলেই। এই আউটপুটটি প্রত্যাশা করুন। টাস্ক ID
প্রতিবার চালানোর সময় ভিন্ন হয়।

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

প্রথম চারটি যাচাই ইন-মেমোরি স্ট্রিমের মাধ্যমে দুইজন কলার, Alice এবং Bob-কে
সংযুক্ত করে। প্রতিটি কলার নিজস্ব সার্ভার ইনস্ট্যান্স পায়, তবে দুজনেই একটি টাস্ক
স্টোর ভাগ করে নেয়—একটি ডিপ্লয়মেন্টের দুইজন সাইন-ইন করা ব্যবহারকারীর মতো। শেষ যাচাইটি এই
প্রোগ্রামটিকে চাইল্ড প্রসেসে stdio সার্ভার হিসেবে চালায়।

প্রতিটি ক্লায়েন্ট নির্দিষ্ট করে `McpClientOptions.ProtocolVersion` হিসেবে `2026-07-28`, তাই
শুধু পুরোনো রিভিশনে কথা বলতে পারে এমন সার্ভার এই রানটি ব্যর্থ করে। এটি পুরোনো সংস্করণে
ফিরে যায় না।

## সার্ভার চালান

ছাড়া `--self-test`, প্রোগ্রামটি একটি stdio MCP সার্ভার। কোনো MCP হোস্টকে
এটির দিকে নির্দেশ করুন:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

লগ stderr-এ যায়, কারণ stdout-এ JSON-RPC বার্তা থাকে।

## এটি যেভাবে কাজ করে

সার্ভার একবারই অপ্ট-ইন করে:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ঘোষণা করে `io.modelcontextprotocol/tasks` এক্সটেনশনটি এবং
পরিবেশন করে `tasks/get`, `tasks/update`, এবং `tasks/cancel`। ডিফল্টভাবে প্রতিটি টুল
টাস্ক হিসেবে চালানো যায়। অনুরোধে অপ্ট-ইন করা হলেই কেবল কোনো কল টাস্কে পরিণত হয়:

- `CallToolAsync` অপ্ট-ইন করে না, তাই ফলাফলটি
  `resultType: "complete"`.
- `CallToolAsTaskAsync` অনুরোধে এক্সটেনশনটি যোগ করে। সার্ভার ফেরত দেয়
  একটি `CreateTaskResult` সহ `resultType: "task"`, একটি টাস্ক ID এবং একটি পোল
  ব্যবধান, তারপর টুলটি ব্যাকগ্রাউন্ডে চালায়।
- `GetTaskAsync(taskId)` ফেরত দেয় `working` টাস্কটি
  `completed`, `failed`অবস্থায় পৌঁছানো পর্যন্ত, অথবা `cancelled`। কলগুলোর মাঝে অপেক্ষা `PollIntervalMs` করুন।
- `CancelTaskAsync(taskId)` শুধু জানায় যে আপনি টাস্কটি থামাতে চান। চালিয়ে যান
  চূড়ান্ত অবস্থা দেখতে পোলিং করা। ইতিমধ্যে শেষ হয়ে যাওয়া টাস্কের অবস্থা অপরিবর্তিত
  থাকে।

## টাস্ককে কলারের সঙ্গে যুক্ত করুন

`InMemoryMcpTaskStore` কে একটি টাস্ক তৈরি করেছে, তা ট্র্যাক করে না। একে একা ব্যবহার করলে, যেকোনো
ক্লায়েন্ট টাস্ক ID জানতে পারলে সেটি পড়তে বা বাতিল করতে পারে। `OwnedTaskStore`
প্রতি কলারের জন্য ভাগ করা স্টোরটিকে একবার করে মোড়কবদ্ধ করে:

- `CreateTaskAsync` কলারকে মালিক হিসেবে নথিভুক্ত করে।
- `GetTaskAsync` ফেরত দেয় `null` অন্য কোনো কলারের টাস্কের জন্য। এরপর SDK
  উত্তর দেয় `-32602 Unknown task`, অনুপস্থিত ID-এর ক্ষেত্রেও একই ত্রুটি, ফলে
  কেউ অন্য কলারের টাস্ক ID খুঁজে বের করার চেষ্টা করতে পারে না।
- `SetCancelledAsync` এবং `ResolveInputRequestsAsync` একই ত্রুটি ছুড়ে দেয়
  অন্য কোনো কলারের টাস্কের জন্য।

বাতিলের অনুরোধ প্রত্যাখ্যান করলে অবশ্যই **ছুড়ে দিতে হবে**. SDK 2.4.1-এ, `tasks/cancel` হ্যান্ডলার
উপেক্ষা করে `bool` যা `SetCancelledAsync` ফেরত দেয়। এরপর এটি একই সার্ভার ইনস্ট্যান্সে থাকলে চলমান কাজটি বাতিল করে, এবং সবসময়
স্বীকার করে।
যাচাইটি `different caller denied` ব্যর্থ হয়, যদি স্টোর
কলারকে উপেক্ষা করে বা `false` ছুড়ে দেওয়ার বদলে ফেরত দেয়।

## সীমাবদ্ধতা

- **ইন-মেমোরি স্টোর.** রিস্টার্টের পর টাস্কগুলো টিকে থাকে না।
  [Python সমাধানটি](../python/README.md) একটি স্থায়ী SQLite স্টোর দেখায়, যা
  নতুন প্রসেস থেকে টাস্ক পুনরায় শুরু করে।
- **কলারের পরিচয় একটি নির্দিষ্ট স্ট্রিং.** stdio-তে একজন স্থানীয় ব্যবহারকারী থাকে, তাই
  সার্ভার ব্যবহার করে `local:stdio`। HTTP-এর ক্ষেত্রে, কলারকে প্রমাণীকৃত প্রিন্সিপাল থেকে নির্ধারণ করুন। HTTP-তে এই বাইন্ডিং
  যাচাই করা হয়নি **এই নমুনায়**: এটি
  বাস্তবায়নও করা হয়নি, পরীক্ষা করাও হয়নি।
- **দুটি প্যাকেজই একসঙ্গে আপগ্রেড করুন.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ঠিক `ModelContextProtocol` 2.4.1 (`[2.4.1]`)এর ওপর নির্ভরশীল, তাই নির্দিষ্ট করুন
  দুটিরই একই সংস্করণ। আপগ্রেড করার আগে
  [রিলিজ নোট](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  পড়ুন।
- **আগে ক্লায়েন্ট আপগ্রেড করুন.** 2.4.1 থেকে শুরু করে, Tasks-এর ফলাফলে সবসময় অন্তর্ভুক্ত থাকে
  `ttlMs`, এবং সীমাহীন মেয়াদ পাঠানো হয় `"ttlMs": null`হিসেবে। Tasks ক্লায়েন্ট
  2.4.0-এ এই তথ্য পড়তে পারে না `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  এই সার্ভার নির্ধারণ করে `DefaultTimeToLive` ১৫ মিনিট, তাই এটি একটি সংখ্যা পাঠায়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->