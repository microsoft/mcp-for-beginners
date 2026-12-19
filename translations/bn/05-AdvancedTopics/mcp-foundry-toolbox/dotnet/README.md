# .NET নমুনা: Foundry Toolbox-সহ হোস্ট করা এজেন্ট

**ঐচ্ছিক – ক্লাউড প্রয়োজন.** এই নমুনাটি
[পাঠ 5.18](../README.md)-এর অন্তর্ভুক্ত, যা বিনামূল্যের প্রাথমিক শিক্ষার ধারার বাইরে।

> [!WARNING]
> **Azure প্রয়োজন (পেইড রিসোর্স).** আপনার একটি Azure সাবস্ক্রিপশন, একটি
> টুলবক্স-সহ Microsoft Foundry প্রজেক্ট এবং একটি ডিপ্লয় করা মডেল লাগবে। এই
> রিসোর্সগুলো চালু থাকা অবস্থায় অর্থ খরচ হতে পারে। কাজ শেষ হলে
> [পরিষ্কার করুন](#clean-up) ।

<!-- Separate callouts. -->

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**হোস্ট করা এন্ডপয়েন্ট-সংক্রান্ত সতর্কতা:** এই লক্ষ্যটি এই কোর্সের স্থানীয় কোড
এবং টুলিংয়ের ক্ষেত্রে প্রযোজ্য, হোস্ট করা Foundry Toolbox এন্ডপয়েন্টের ক্ষেত্রে নয়। এই নমুনাটি
এন্ডপয়েন্টটি MCP-এর কোন সংস্করণ ব্যবহার করে, তা নিশ্চিত করে না। নির্ভর করার আগে
[পাঠ 5.18](../README.md) যেকোনো `2026-07-28` আচরণের ওপর, এবং
এ অগ্রগতি অনুসরণ করুন [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## এখানে কী আছে

| প্রজেক্ট | উদ্দেশ্য |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | হোস্ট করা এজেন্ট `http://localhost:8088`। এটি এমন একটি টুলবক্স থেকে টুল পায়, যাতে রয়েছে `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | এজেন্টকে একটি প্রশ্ন পাঠায় এবং অনুমোদন-প্রয়োজন এমন কোনো টুল চালানোর আগে আপনার কাছে অনুমতি চায়। |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | অনুমোদন যাচাই। কোনো প্যাকেজ নির্ভরতা নেই, তাই পরীক্ষা করা সহজ। |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | অনুমোদন যাচাইয়ের অফলাইন স্মোক টেস্ট। Azure দরকার নেই। |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | আপনার সেটিংসের টেমপ্লেট। এটি কপি করে `.env`-এ রাখুন; কখনো কমিট করবেন না `.env`. |

`HostedAgent` ব্যবহার করে `Microsoft.Agents.AI.Foundry` এবং
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, যেগুলো হলো
প্রিরিলিজ প্যাকেজ।

## পূর্বশর্ত

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- একটি Azure সাবস্ক্রিপশন, একটি Foundry প্রজেক্ট, একটি ডিপ্লয় করা চ্যাট মডেল এবং একটি
  টুলবক্স। অনুমোদনের ডেমোর জন্য, টুলবক্সের একটি টুলকে
  `require_approval=always`হিসেবে চিহ্নিত করুন। দেখুন
  [টুলবক্সের এন্ডপয়েন্ট সংগ্রহ করুন](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- প্রজেক্টে অ্যাক্সেস-সহ সাইন ইন করা [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  দিয়ে `az login`।

## সেটআপ

এই কমান্ডগুলো চালান এই `dotnet` ফোল্ডার থেকে:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

সম্পাদনা করুন `.env` এবং সেট করুন:

- `FOUNDRY_PROJECT_ENDPOINT`: আপনার প্রজেক্টের এন্ডপয়েন্ট,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: আপনার মডেল ডিপ্লয়মেন্টের নাম।
- `TOOLBOX_NAME`: আপনার টুলবক্সের নাম।

এর কোনোটি অনুপস্থিত থাকলে এজেন্টটি ত্রুটি দেখিয়ে থেমে যায়। `AddFoundryToolboxes`
টুলবক্সের কনজিউমার এন্ডপয়েন্টে সংযোগ করে, তাই এই নমুনাটি সবসময়
টুলবক্সের ডিফল্ট সংস্করণ অনুসরণ করে। নতুন সংস্করণ ব্যবহার করতে, সেটিকে প্রমোট করুন; দেখুন
[টুলবক্সের সংস্করণ পিন করুন](../README.md#pin-a-toolbox-version).

## অফলাইন টেস্ট চালান

```bash
dotnet run --project tests
```

রানটি প্রতিটি যাচাইয়ের জন্য `PASS` দেখায় এবং কোনো
যাচাই ব্যর্থ হলে শূন্যের চেয়ে ভিন্ন কোড দিয়ে শেষ হয়।

## এজেন্ট ও কলার চালান

1. একটি টার্মিনালে হোস্ট করা এজেন্টটি চালু করুন:

   ```bash
   dotnet run --project HostedAgent
   ```

2. দ্বিতীয় টার্মিনালে, আপনার অনুমোদন-প্রয়োজন এমন টুল ব্যবহার করে এমন একটি প্রশ্ন করুন:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. এজেন্ট অনুমোদন-প্রয়োজন এমন কোনো টুল ব্যবহার করতে চাইলে, কলারটি টুলের
   নাম ও আর্গুমেন্ট দেখায় এবং জানতে চায় `Approve this MCP tool call? (y/N):`। লিখুন `n`
   (অথবা Enter চাপুন) এবং নিশ্চিত করুন যে টুলটি চলছে না। কলারটি
   আবার চালান এবং লিখুন `y` এটি চালানোর অনুমতি দিতে।

কলারে ইনপুট রিডাইরেক্ট করলে, এটি কিছু না জিজ্ঞেস করেই প্রতিটি অনুমোদনের অনুরোধ প্রত্যাখ্যান করে। কলারটি কখনো
পাঠায় না `"store": false`কারণ হোস্টের প্রয়োজন
আপনার উত্তরকে তার অনুরোধের সঙ্গে মেলানোর জন্য সংরক্ষিত অবস্থা। দেখুন
[অনুমোদন দেওয়া আপনার কোডের কাজ](../README.md#approval-is-your-codes-job).

## পরিষ্কার করুন

1. Ctrl+C দিয়ে এজেন্ট থামান এবং মুছে ফেলুন `.env`.
2. টুলবক্স এবং আপনার তৈরি করা অন্য যেকোনো রিসোর্স মুছে ফেলুন। কাজ শেষ হলে অনুসরণ করুন
   [পরিষ্কার করুন](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->