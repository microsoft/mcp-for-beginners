# মডেল কনটেক্সট প্রোটোকল (MCP) নতুনদের জন্য

![MCP-for-beginners](../../translated_images/bn/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub অবদানকারীরা](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub ইস্যু](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub পুল রিকোয়েস্ট](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![পুল রিকোয়েস্ট স্বাগত](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP-এর শীর্ষ তালিকা](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub পর্যবেক্ষক](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub স্টার](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

এই উন্মুক্ত-সোর্স পাঠ্যক্রমে মডেল কনটেক্সট প্রোটোকলের মৌলিক বিষয়গুলো পরিচয় করিয়ে দেওয়া হয়েছে (MCP) .NET-এ বাস্তবজগতের, বিভিন্ন ভাষাভিত্তিক উদাহরণের মাধ্যমে (C#), Java, TypeScript, JavaScript, Rust এবং Python-এ। এটি ডেভেলপারদের জন্য তৈরি এবং প্রথম অনুরোধ-ভিত্তিক সার্ভার থেকে শুরু করে আবিষ্কার, অনুমোদন, পরীক্ষা, স্থাপন, রাউটিং ও স্কেলিং পর্যন্ত মডুলার, সম্প্রসারণযোগ্য এবং সুরক্ষিত AI কর্মপ্রবাহ তৈরির ব্যবহারিক কৌশলে মনোযোগ দেয়।

## আপনি যা শিখবেন

- MCP হোস্ট, ক্লায়েন্ট, সার্ভার এবং তাদের সক্ষমতা ব্যাখ্যা করুন।
- MCP-এর স্টেটলেস, অনুরোধ-ভিত্তিক মডেল কীভাবে কাজ করে তা ব্যাখ্যা করুন: কোনো সেশন সেটআপের প্রয়োজন নেই, সার্ভার নিজেদের পরিচয় দেয় `server/discover`দিয়ে, এবং প্রতিটি অনুরোধে নিজস্ব মেটাডেটা থাকে।
- একটি MCP সার্ভার তৈরি ও পরীক্ষা করুন এবং একটি ক্লায়েন্ট সংযুক্ত করুন।
- MCP অ্যাপ্লিকেশনে নিরাপত্তা-চর্চা প্রয়োগ করুন।
- ব্যবহারিক প্রকল্পে MCP ব্যবহার করুন এবং উন্নত প্যাটার্ন অনুসন্ধান করুন।

## দ্রুত শুরু

আপনার প্রাথমিক প্রোগ্রামিং জ্ঞান দরকার, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)এবং [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), যার মধ্যে npm অন্তর্ভুক্ত।

1. রিপোজিটরিটি ক্লোন করুন এবং VS Code-এ খুলুন:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   অনুবাদ ছাড়া ডাউনলোড করতে [বহুভাষিক সমর্থন](#multi-language-support).
2. ইনস্টল ও বিল্ড করুন [TypeScript first-server নমুনাটি](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. চালান `npm run inspector` নমুনায় দেওয়া নির্দেশ অনুসারে। প্যাচ করা Inspector 2.18.0 রিলিজ ব্যবহার করুন, আধুনিক প্রোটোকল নির্বাচন করুন, সংযোগ করুন এবং আহ্বান করুন `add` দিয়ে `1` এবং `2`; ফলাফল হওয়া উচিত `3`। [Inspector নির্দেশিকা](./03-GettingStarted/13-mcp-inspector/README.md) টুলটি এবং 2.17.0 নিরাপত্তা পরামর্শ ব্যাখ্যা করে।

   আপনার রেজিস্ট্রি থেকে Inspector প্যাকেজটি পাওয়া না গেলে, অনুসরণ করুন [সোর্স বিল্ডের নির্দেশাবলি](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), তারপর নমুনা ডিরেক্টরি থেকে এই কমান্ডটি চালান এবং `<inspector-cli-path>` এর জায়গায় বিল্ড করা CLI পাথ দিন:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. এগিয়ে যান [প্রথম-সার্ভার পাঠ](./03-GettingStarted/01-first-server/README.md) এবং [শেখার যাত্রা](#your-learning-journey)। অন্য ভাষা ব্যবহার করতে, বেছে নিন একটি [ক্যালকুলেটর নমুনা](#basic-mcp-calculator-samples)—যেমন [Python ক্যালকুলেটর](./03-GettingStarted/samples/python/README.md).

## এর MCP সংস্করণ

এই পাঠ্যক্রমটি লক্ষ্য রাখে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)। MCP তারিখ-ভিত্তিক প্রোটোকল সংস্করণ ব্যবহার করে; দেখুন [স্পেসিফিকেশন সংস্করণ নির্ধারণ](https://modelcontextprotocol.io/specification/versioning) এবং [MCP-তে কী পরিবর্তন হয়েছে](./01-CoreConcepts/mcp-2026-07-28.md) বিস্তারিত জানতে।

সংস্করণ `2026-07-28` বাদ দেয় `initialize` হ্যান্ডশেক এবং `Mcp-Session-Id` প্রোটোকল সেশন। কোনো টুল কল করার আগে আপনাকে সেশন খুলতে হয় না: প্রতিটি অনুরোধে প্রোটোকল সংস্করণ এবং ক্লায়েন্টের সক্ষমতা থাকে, আর ক্লায়েন্ট প্রথমে `server/discover` আহ্বান করে জানতে পারে সার্ভার কী সমর্থন করে। অ্যাপ্লিকেশনগুলো তাদের নিজস্ব অবস্থা রাখতে পারে; MCP-এর শুধু প্রোটোকলে সেই অবস্থা বহন করার প্রয়োজন নেই। যেসব পাঠে ইচ্ছাকৃতভাবে পুরোনো আচরণ রাখা হয়েছে, সেগুলোকে লিগ্যাসি হিসেবে চিহ্নিত করা হয়েছে।

## বর্তমান অবস্থা

4 ডিসেম্বর, 2026 অনুযায়ী, 00-12 মডিউলের পাঠ এবং প্রথম-পক্ষের নমুনাগুলো MCP লক্ষ্য করে `2026-07-28`। পাঠে উল্লেখ করা বহিরাগত সার্ভার, হোস্ট এবং প্রদানকারীরা অন্য সংস্করণও সমর্থন করতে পারে।

- **স্বয়ংক্রিয় পরীক্ষা:** এর [নমুনা যাচাইকরণ কর্মপ্রবাহের](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([সংজ্ঞাটি](../../.github/workflows/samples-ci.yml)) এতে 60টি কাজ পাস করেছে `main` কমিটে `7977ad14`; একটি শর্তসাপেক্ষ কাজ এড়িয়ে যাওয়া হয়েছে। এতে Rust, Java, JavaScript ও TypeScript, .NET এবং Python রয়েছে। কিছু কাজে একাধিক নমুনা অন্তর্ভুক্ত করা যৌথ টেস্ট স্যুট রয়েছে। পরবর্তী পরিবর্তনগুলো সংশ্লিষ্ট পুল রিকোয়েস্টেই যাচাই করা হয়।
- **পরীক্ষাগুলো যা প্রমাণ করে না:** এগুলো অফলাইন বিল্ড ও পরীক্ষা চালায়। পাঠের প্রতিটি কোড স্নিপেট চালায় না এবং লাইভ মডেল বা ক্লাউড প্রদানকারী, সাইন-ইন প্রবাহ কিংবা গ্রাফিক্যাল টুল পরীক্ষা করে না। আপনার নিজস্ব অ্যাকাউন্ট বা রিসোর্স দরকার এমন ধাপের জন্য প্রতিটি পাঠের পূর্বশর্ত দেখুন।
- **বিস্তারিত ও ইতিহাস:** এর [পরিবর্তন-তালিকায়](./changelog.md) পাঠ্যক্রমের পরিবর্তনগুলো তারিখ অনুসারে দেওয়া আছে। [প্রতিকার প্রতিবেদন](./REMEDIATION_REPORT.md) যাচাইয়ের পরিধি এবং বাকি ঘাটতি নথিভুক্ত করে, আর [নিরীক্ষা প্রতিবেদন](./AUDIT_REPORT.md) হলো 2 ডিসেম্বরের ঐতিহাসিক ভিত্তিমাপক।
- **অনুবাদ:** শুধু ইংরেজি ফাইলগুলো হাতে হালনাগাদ করা হয়। অনূদিত কপিগুলো স্বয়ংক্রিয়ভাবে তৈরি হয় এবং সাম্প্রতিক ইংরেজি পরিবর্তনের তুলনায় পিছিয়ে থাকতে পারে।

## আপনার শেখার যাত্রা

এই ধাপগুলো ক্রমানুসারে অনুসরণ করুন, অথবা কোনো বিষয় বেছে নিতে পাঠ্যক্রমের সারণি ব্যবহার করুন।

1. **বুঝুন:** শুরু করুন [ভূমিকা](./00-Introduction/README.md) এবং [মূল ধারণাগুলো](./01-CoreConcepts/README.md).
2. **তৈরি করুন:** একটি তৈরি করুন [প্রথম সার্ভার](./03-GettingStarted/01-first-server/README.md), [ক্লায়েন্ট](./03-GettingStarted/02-client/README.md), এবং [LLM ক্লায়েন্ট](./03-GettingStarted/03-llm-client/README.md)। এরপর দেখুন [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)এবং [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)। ঐচ্ছিকভাবে চেষ্টা করুন [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) এবং অন্যান্য [MCP হোস্ট](./03-GettingStarted/12-mcp-hosts/README.md).
3. **সুরক্ষিত করুন:** অধ্যয়ন করুন [নিরাপত্তা](./02-Security/README.md), [সাধারণ প্রমাণীকরণ](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)এবং [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **প্রয়োগ করুন:** অনুসন্ধান করুন [পরীক্ষা](./03-GettingStarted/08-testing/README.md), [স্থাপন](./03-GettingStarted/09-deployment/README.md), [ব্যবহারিক বাস্তবায়ন](./04-PracticalImplementation/README.md), [সেরা অনুশীলন](./08-BestPractices/README.md)এবং [কেস স্টাডি](./09-CaseStudy/README.md).
5. **আরও এগিয়ে যান:** বাকি বিষয়গুলোর মধ্য থেকে বেছে নিন [উন্নত বিষয়](./05-AdvancedTopics/README.md), [কমিউনিটির অবদান](./06-CommunityContributions/README.md), [প্রাথমিক গ্রহণ-সংক্রান্ত পাঠ](./07-LessonsfromEarlyAdoption/README.md), [কর্মশালা](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ডেটাবেস ল্যাব](./11-MCPServerHandsOnLabs/README.md)এবং [টুলিং](./12-tooling/README.md)। ঐচ্ছিকভাবে দেখুন [উন্নত সার্ভার ব্যবহার](./03-GettingStarted/10-advanced/README.md), [MRTR উদ্দীপন](./05-AdvancedTopics/mcp-protocol-features/README.md)এবং [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## সম্পূর্ণ পাঠ্যক্রম

সময়গুলো আনুমানিক পরিকল্পনার হিসাব, মাপা সময় নয়; সেটআপ, ডাউনলোড এবং ক্লাউড ব্যবস্থা করার সময় এতে ধরা হয়নি। সূচকগুলো নেভিগেশনের জন্য, অতিরিক্ত সময়-নির্ধারিত পাঠ নয়। **নবীন** স্তরে MCP-এর কোনো অভিজ্ঞতা নেই বলে ধরে নেওয়া হয়েছে; **মধ্যবর্তী** স্তরে স্থানীয় টুল তৈরি করতে পারেন বলে ধরে নেওয়া হয়েছে; **উন্নত** স্তরে সেটিকে সুরক্ষিত ও পরীক্ষা করতে পারেন বলে ধরে নেওয়া হয়েছে। প্রতিটি লিঙ্ক করা পাঠে নিজস্ব পূর্বশর্ত দেওয়া আছে।

| মডিউল | বিষয় | বিবরণ | লিঙ্ক | স্তর | আনুমানিক সময় |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP-এর পরিচিতি | মডেল কনটেক্সট প্রোটোকলের সংক্ষিপ্ত বিবরণ এবং AI পাইপলাইনে এর গুরুত্ব | [আরও পড়ুন](./00-Introduction/README.md) | নবীন | 20–40 মিনিট |
| 0.1 | MCP শব্দকোষ | হোস্ট, ক্লায়েন্ট, সার্ভার, আবিষ্কার, অনুমোদন এবং অন্যান্য মূল পরিভাষার সহজ ভাষায় সংজ্ঞা | [শব্দকোষ](./00-Introduction/glossary.md) | নবীন | তথ্যসূত্র |
| 01 | মূল ধারণার ব্যাখ্যা | MCP-এর মূল ধারণাগুলোর গভীর অনুসন্ধান | [আরও পড়ুন](./01-CoreConcepts/README.md) | নবীন | 20–40 মিনিট |
| 1.1 | MCP-তে কী পরিবর্তন হয়েছে (2026-07-28) | বর্তমান স্পেসিফিকেশনে স্টেটলেস প্রোটোকল, Extensions ফ্রেমওয়ার্ক এবং বৈশিষ্ট্য অবলোপন | [নির্দেশিকা](./01-CoreConcepts/mcp-2026-07-28.md) | নবীন | 20–40 মিনিট |
| 02 | MCP-তে নিরাপত্তা | নিরাপত্তা হুমকি ও সেরা অনুশীলন; এন্টারপ্রাইজ চেকলিস্ট ঐচ্ছিক | [আরও পড়ুন](./02-Security/README.md) | নবীন | 20–40 মিনিট |
| 2.1 | CIMD এবং DCR অনুমোদন | সুরক্ষিত MCP সার্ভার ব্যবহার করে পছন্দের CIMD নিবন্ধনের সঙ্গে অবলোপিত DCR বিকল্পের তুলনা | [নমুনা](./02-Security/samples/cimd-dcr-auth/README.md) | উন্নত | 60–120 মিনিট |
| 03 | MCP দিয়ে শুরু করা | পরিবেশ সেটআপ, মৌলিক সার্ভার/ক্লায়েন্ট, ইন্টিগ্রেশন | [আরও পড়ুন](./03-GettingStarted/README.md) | নবীন | নেভিগেশন |
| 3.1 | প্রথম সার্ভার | আপনার প্রথম MCP সার্ভার তৈরি করুন | [নির্দেশিকা](./03-GettingStarted/01-first-server/README.md) | নবীন | 45–90 মিনিট |
| 3.2 | প্রথম ক্লায়েন্ট | একটি মৌলিক MCP ক্লায়েন্ট তৈরি করুন | [নির্দেশিকা](./03-GettingStarted/02-client/README.md) | নবীন | 45–90 মিনিট |
| 3.3 | LLM-সহ ক্লায়েন্ট | বৃহৎ ভাষা মডেল সংযুক্ত করুন | [নির্দেশিকা](./03-GettingStarted/03-llm-client/README.md) | নবীন | 45–90 মিনিট |
| 3.4 | VS Code ইন্টিগ্রেশন | VS Code-এ MCP সার্ভার ব্যবহার করুন | [নির্দেশিকা](./03-GettingStarted/04-vscode/README.md) | নবীন | 45–90 মিনিট |
| 3.5 | stdio সার্ভার | stdio ট্রান্সপোর্ট ব্যবহার করে সার্ভার তৈরি করুন | [নির্দেশিকা](./03-GettingStarted/05-stdio-server/README.md) | নবীন | 45–90 মিনিট |
| 3.6 | HTTP স্ট্রিমিং | MCP-তে HTTP স্ট্রিমিং বাস্তবায়ন করুন | [নির্দেশিকা](./03-GettingStarted/06-http-streaming/README.md) | নবীন | 45–90 মিনিট |
| 3.7 | Microsoft Foundry Toolkit | MCP-এর সঙ্গে Microsoft Foundry Toolkit ব্যবহার করুন | [নির্দেশিকা](./03-GettingStarted/07-aitk/README.md) | নবীন | 45–90 মিনিট |
| 3.8 | পরীক্ষা | আপনার MCP সার্ভার বাস্তবায়ন পরীক্ষা করুন | [নির্দেশিকা](./03-GettingStarted/08-testing/README.md) | মধ্যবর্তী | 45–90 মিনিট |
| 3.9 | স্থাপন | MCP সার্ভার প্রোডাকশনে স্থাপন করুন | [নির্দেশিকা](./03-GettingStarted/09-deployment/README.md) | মধ্যবর্তী | 60–120 মিনিট |
| 3.10 | উন্নত সার্ভার ব্যবহার | উন্নত বৈশিষ্ট্য ব্যবহার ও উন্নত স্থাপত্যের জন্য উন্নত সার্ভার ব্যবহার করুন | [নির্দেশিকা](./03-GettingStarted/10-advanced/README.md) | উন্নত | 60–120 মিনিট |
| 3.11 | সাধারণ প্রমাণীকরণ | শুরু থেকেই প্রমাণীকরণ এবং RBAC শেখানো একটি অধ্যায় | [নির্দেশিকা](./03-GettingStarted/11-simple-auth/README.md) | মধ্যবর্তী | 60–120 মিনিট |
| 3.12 | MCP হোস্ট | Claude Desktop, Cursor, Cline এবং অন্যান্য MCP হোস্ট কনফিগার করুন | [নির্দেশিকা](./03-GettingStarted/12-mcp-hosts/README.md) | নবীন | 45–90 মিনিট |
| 3.13 | MCP Inspector | Inspector টুল দিয়ে MCP সার্ভার ডিবাগ ও পরীক্ষা করুন | [নির্দেশিকা](./03-GettingStarted/13-mcp-inspector/README.md) | নবীন | 30–45 মিনিট |
| 3.14 | ব্যবহারকারী বা মডেলকে জিজ্ঞাসা করুন (স্থানান্তরিত) | পুরোনো বুকমার্কের জন্য রাখা হয়েছে: 3.18-এ ব্যবহারকারীকে জিজ্ঞাসা করুন, 5.6 বা 3.3-এ মডেলকে জিজ্ঞাসা করুন | [এখন কোথায় যাবেন](./03-GettingStarted/14-sampling/README.md) | তথ্যসূত্র | 5 মিনিট |
| 3.15 | MCP Apps | MCP Apps তৈরি করুন | [নির্দেশিকা](./03-GettingStarted/15-mcp-apps/README.md) | উন্নত | 60–120 মিনিট |
| 3.16 | Foundry Toolbox কী? | **ঐচ্ছিক – ক্লাউড প্রয়োজন.** MCP Inspector ও Python দিয়ে Microsoft Foundry toolbox-এর টুলগুলোর তালিকা দেখুন; Azure দরকার (পেইড রিসোর্স) | [নির্দেশিকা](./03-GettingStarted/16-foundry-toolbox/README.md) | মধ্যবর্তী | 30–45 মিনিট |
| 3.17 | স্টেটলেস অনুরোধ ও স্পষ্ট হ্যান্ডেল | ডিসকভারি, মেটাডেটা, কলার-নির্দিষ্ট বাস্কেট এবং রাউন্ড-রবিন রাউটিংয়ের পেছনে দুটি রিপ্লিকা; Python, TypeScript, C#এবং কোর এক্সচেঞ্জের Java ও Rust পোর্ট | [গাইড](./03-GettingStarted/17-stateless-core/README.md) | মধ্যবর্তী | ৪৫–৬০ মিনিট |
| 3.18 | একাধিক রাউন্ড-ট্রিপের ব্যবহারকারী ইনপুট | Elicitation, স্পষ্ট সম্মতি, সুরক্ষিত ধারাবাহিকতার অবস্থা এবং নিরাপদ পুনঃচেষ্টা; URL মোড ব্রাউজারে জিজ্ঞাসা করে, কিন্তু ক্রেডেনশিয়াল প্রকাশ করে না; Python, TypeScript, C#এবং Java URL-মোডের সমতুল্য ক্লায়েন্ট | [গাইড](./03-GettingStarted/18-multi-round-trip/README.md) | মধ্যবর্তী | ৪৫–৬০ মিনিট |
| 3.19 | সাবস্ক্রিপশন ও পরিবর্তনের ইভেন্ট | পরিবর্তন শুনুন, স্বীকৃতি দিন, ফিল্টার করুন, স্ট্রিম বিচ্ছিন্ন হলে আবার শুনুন এবং অপারেশন কী দিয়ে পুনঃচেষ্টার ডুপ্লিকেট বাদ দিন; Python | [গাইড](./03-GettingStarted/19-subscriptions/README.md) | মধ্যবর্তী | ৩০–৪৫ মিনিট |
| 3.20 | নভেম্বরের পিয়ার স্থানান্তর করুন | পুরোনো ও নতুন পিয়ার পরীক্ষা করুন, কেবল অনুমোদিত হলেই ফলব্যাক করুন এবং অনুমোদন ত্রুটির ক্ষেত্রে কখনো নয়; ওয়্যার ট্রেস দিয়ে প্রমাণ করুন কোন রিভিশনটি চলেছে; Python ল্যাব, সঙ্গে Python, TypeScript, C-এর জন্য মাইগ্রেশন কার্ড#Java এবং Rust | [গাইড](./03-GettingStarted/20-migrate-legacy-peer/README.md) | উন্নত | ৬০–৭৫ মিনিট |
| 04 | ব্যবহারিক বাস্তবায়ন | SDK, ডিবাগিং, পরীক্ষা, পুনর্ব্যবহারযোগ্য প্রম্পট টেমপ্লেট | [আরও পড়ুন](./04-PracticalImplementation/README.md) | মধ্যবর্তী | ৬০–১২০ মিনিট |
| 4.1 | পেজিনেশন | কার্সর-ভিত্তিক পেজিনেশন দিয়ে বড় ফলাফলসমষ্টি সামলান | [গাইড](./04-PracticalImplementation/pagination/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 4.2 | ক্যাশিং | কোনো টেন্যান্টের ডেটা ভাগাভাগি না করে একটি ক্যাটালগ ক্যাশ করুন: `ttlMs`, `cacheScope`অনুমোদনের প্রতিটি প্রেক্ষাপটের জন্য ব্যক্তিগত ক্যাশ এবং পরিবর্তনে ইনভ্যালিডেশন | [গাইড](./04-PracticalImplementation/caching/README.md) | মধ্যবর্তী | ৩০–৪৫ মিনিট |
| 05 | MCP-এর উন্নত বিষয় | মাল্টি-মোডাল AI, স্কেলিং, এন্টারপ্রাইজ ব্যবহার | [আরও পড়ুন](./05-AdvancedTopics/README.md) | উন্নত | নেভিগেশন |
| 5.1 | Azure ইন্টিগ্রেশন | Azure-এর সঙ্গে MCP ইন্টিগ্রেশন | [গাইড](./05-AdvancedTopics/mcp-integration/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.2 | মাল্টি-মোডালিটি | একাধিক মোডালিটি নিয়ে কাজ | [গাইড](./05-AdvancedTopics/mcp-multi-modality/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.3 | OAuth2 ডেমো | OAuth2 প্রমাণীকরণ বাস্তবায়ন | [গাইড](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | মধ্যবর্তী | ৬০–১২০ মিনিট |
| 5.4 | স্পষ্ট প্রেক্ষাপট | আর্গুমেন্ট, রিসোর্স URI এবং সার্ভার-প্রদত্ত হ্যান্ডেল ব্যবহার করুন; MCP-তে লিগ্যাসি Roots অবচিত `2026-07-28` | [গাইড](./05-AdvancedTopics/mcp-root-contexts/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.5 | রাউটিং | MCP রাউটিং কৌশল | [গাইড](./05-AdvancedTopics/mcp-routing/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.6 | সরাসরি একটি মডেল কল করুন | খরচের সীমা ও পৃথক সম্মতিসহ সরাসরি কোনো মডেল প্রোভাইডারের মাধ্যমে তৈরি করুন; MCP-তে লিগ্যাসি Sampling অবচিত `2026-07-28` | [গাইড](./05-AdvancedTopics/mcp-sampling/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.7 | স্কেলিং | MCP বাস্তবায়ন স্কেল করুন | [গাইড](./05-AdvancedTopics/mcp-scaling/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.8 | নিরাপত্তা | উন্নত নিরাপত্তা বিবেচনা | [গাইড](./05-AdvancedTopics/mcp-security/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.9 | ওয়েব অনুসন্ধান | ওয়েব অনুসন্ধান সক্ষমতা বাস্তবায়ন | [গাইড](./05-AdvancedTopics/web-search-mcp/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.10 | রিয়েলটাইম স্ট্রিমিং | রিয়েলটাইম স্ট্রিমিং কার্যকারিতা তৈরি করুন | [গাইড](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.11 | রিয়েলটাইম অনুসন্ধান | রিয়েলটাইম অনুসন্ধান বাস্তবায়ন | [গাইড](./05-AdvancedTopics/mcp-realtimesearch/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.12 | Entra ID প্রমাণীকরণ | Microsoft Entra ID দিয়ে প্রমাণীকরণ | [গাইড](./05-AdvancedTopics/mcp-security-entra/README.md) | মধ্যবর্তী | ৬০–১২০ মিনিট |
| 5.13 | Foundry ইন্টিগ্রেশন | Microsoft Foundry-এর সঙ্গে ইন্টিগ্রেট করুন | [গাইড](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.14 | কনটেক্সট ইঞ্জিনিয়ারিং | কার্যকর কনটেক্সট ইঞ্জিনিয়ারিংয়ের কৌশল | [গাইড](./05-AdvancedTopics/mcp-contextengineering/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.15 | MCP কাস্টম ট্রান্সপোর্ট | কাস্টম ট্রান্সপোর্ট বাস্তবায়ন | [গাইড](./05-AdvancedTopics/mcp-transport/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.16 | প্রোটোকল বৈশিষ্ট্য | অগ্রগতি বিজ্ঞপ্তি, বাতিলকরণ, রিসোর্স টেমপ্লেট | [গাইড](./05-AdvancedTopics/mcp-protocol-features/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.17 | প্রতিপক্ষধর্মী মাল্টি-এজেন্ট যুক্তি | একটি বিচারক এজেন্টের মূল্যায়নের জন্য দুটি এজেন্ট শেয়ার করা MCP টুল ব্যবহার করে বিপরীত পক্ষের যুক্তি দেয় | [গাইড](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | উন্নত | ৬০–১২০ মিনিট |
| 5.18 | Foundry Toolbox-সহ হোস্টেড এজেন্ট | **ঐচ্ছিক – ক্লাউড প্রয়োজন.** Foundry toolbox ব্যবহারকারী Python বা .NET হোস্টেড এজেন্ট; এতে কলার-পক্ষের অনুমোদন যাচাই, সংস্করণ পিনিং এবং টুল অনুসন্ধান রয়েছে; Azure প্রয়োজন (অর্থপ্রদত্ত রিসোর্স) | [গাইড](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | উন্নত | ৬০–৯০ মিনিট |
| 5.19 | বেটা এক্সটেনশন | **ঐচ্ছিক বিষয়.** জীবনচক্রের পর্যায় অনুযায়ী Skills, Server Cards ও Events তুলনা করুন; স্থানীয় poll-mode Events ফিক্সচার চালান | [গাইড](./05-AdvancedTopics/mcp-beta-extensions/README.md) | উন্নত | ৪৫–৬০ মিনিট |
| 5.20 | Tasks এক্সটেনশন | প্রতিশ্রুতি নয়, একটি টাস্ক ফেরত দিন: অংশগ্রহণে সম্মতি দিন, পোল করুন, ইনপুট দিন, বাতিল করুন এবং পুনরায় চালুর পর চালিয়ে যান (বেটা এক্সটেনশন); Python, C# | [গাইড](./05-AdvancedTopics/mcp-tasks/README.md) | উন্নত | ৬০–৭৫ মিনিট |
| 5.21 | গেটওয়ে নীতি | গেটওয়ে যে অনুরোধটি আসলে ফরোয়ার্ড করে সেটিকে অনুমোদন দিন: রাউটিং এবং `Mcp-Param-*` হেডারগুলো বডির সঙ্গে মিলিয়ে দেখুন, টোকেন থেকে অনুমোদন দিন, স্কোপের মাত্রা বাড়ান, W3C ট্রেস কনটেক্সট পাঠান এবং হারিয়ে যাওয়া রাইট নিরাপদে পুনরায় চেষ্টা করুন; Python, TypeScript; ঐচ্ছিক APIM নীতি | [গাইড](./05-AdvancedTopics/mcp-gateway-policy/README.md) | উন্নত | ৭৫–৯০ মিনিট |
| 5.22 | এন্টারপ্রাইজ প্রমাণীকরণ (ঐচ্ছিক বিষয়) | এই টোকেনটি কে ইস্যু করেছে, আর কার জন্য? ব্যবহারকারী ডেলিগেশন, ক্লায়েন্ট ক্রেডেনশিয়াল (M2M) এবং Enterprise-Managed Authorization ID-JAG এক্সচেঞ্জ—ইস্যুকারী ও অডিয়েন্স অনুসারে তুলনা করুন; কেবল স্থানীয় ইস্যুকারী ব্যবহার করুন; Python, TypeScript | [গাইড](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | উন্নত | ৬০–৯০ মিনিট |
| 06 | কমিউনিটির অবদান | MCP ইকোসিস্টেমে কীভাবে অবদান রাখবেন | [গাইড](./06-CommunityContributions/README.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 6.1 | ডিসকভারির অর্থ বিশ্বাস নয় | রেজিস্ট্রি তালিকা যাচাই করুন, টুল সংজ্ঞা পিন করুন এবং ডিসকভারিকে অনুমতি থেকে আলাদা রাখুন | [গাইড](./06-CommunityContributions/discover-vs-trust/README.md) | মধ্যবর্তী | ৪৫–৬০ মিনিট |
| 07 | প্রাথমিক গ্রহণকারীদের অভিজ্ঞতা | বাস্তবায়নের বাস্তব অভিজ্ঞতা | [গাইড](./07-LessonsfromEarlyAdoption/README.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 7.1 | Microsoft MCP সার্ভার | Microsoft MCP সার্ভারের উদাহরণ দেখুন | [গাইড](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 08 | MCP-এর সর্বোত্তম অনুশীলন | কর্মক্ষমতা, ত্রুটি-সহনশীলতা, স্থিতিস্থাপকতা | [গাইড](./08-BestPractices/README.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 8.1 | নির্ভরযোগ্যতা সাইডকার | নির্ভরযোগ্যতার নকশার ধরন দেখুন | [গাইড](./08-BestPractices/reliability-sidecars/README.md) | মধ্যবর্তী | ৬০–১২০ মিনিট |
| 8.2 | টুল ডিজাইন | এমন টুল ডিজাইন করুন যা মডেল বেছে নিতে পারে এবং ক্লায়েন্ট বিশ্বাস করতে পারে: কাঠামোবদ্ধ ফলাফল, স্কিমার সীমা, পিন করা সংজ্ঞা | [গাইড](./08-BestPractices/tool-design/README.md) | মধ্যবর্তী | ৬০–৯০ মিনিট |
| 09 | MCP কেস স্টাডি | ব্যবহারিক বাস্তবায়নের উদাহরণ | [গাইড](./09-CaseStudy/README.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 9.1 | ডকুমেন্টেশন MCP কেস স্টাডি | একটি ডকুমেন্টেশন সার্ভারের পরিস্থিতি দেখুন | [গাইড](./09-CaseStudy/docs-mcp/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 10 | হাতে-কলমে কর্মশালা | Microsoft Foundry Toolkit দিয়ে MCP সার্ভার তৈরি | [কর্মশালা](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | মধ্যবর্তী | নেভিগেশন |
| 10.1 | মডেল ও এজেন্ট | মডেল ও এজেন্ট দেখুন | [ল্যাব ১](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 10.2 | ব্রাউজার এজেন্ট | একটি ব্রাউজার এজেন্ট সংযুক্ত করুন | [ল্যাব ২](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 10.3 | আবহাওয়া সার্ভার | একটি আবহাওয়া সার্ভার তৈরি করুন | [ল্যাব ৩](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 10.4 | ডেভেলপমেন্ট ওয়ার্কফ্লো | Git ও এডিটর ওয়ার্কফ্লো স্বয়ংক্রিয় করুন | [ল্যাব ৪](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |
| 11 | MCP সার্ভার ডেটাবেস ইন্টিগ্রেশন | PostgreSQL ইন্টিগ্রেশনের জন্য ১৩টি ল্যাবের পূর্ণাঙ্গ হাতে-কলমে শেখার পথ | [ল্যাব](./11-MCPServerHandsOnLabs/README.md) | উন্নত | নেভিগেশন |
| 11.1 | ভূমিকা | ডেটাবেস ইন্টিগ্রেশন ও রিটেইল অ্যানালিটিক্স ব্যবহারের ক্ষেত্রসহ MCP-এর সারসংক্ষেপ | [ল্যাব ০০](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.2 | কোর আর্কিটেকচার | MCP সার্ভারের আর্কিটেকচার, ডেটাবেস স্তর এবং নিরাপত্তার নকশার ধরন বোঝা | [ল্যাব ০১](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.3 | নিরাপত্তা ও মাল্টি-টেন্যান্সি | Row Level Security, প্রমাণীকরণ এবং মাল্টি-টেন্যান্ট ডেটা অ্যাক্সেস | [ল্যাব ০২](./11-MCPServerHandsOnLabs/02-Security/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.4 | পরিবেশ সেটআপ | ডেভেলপমেন্ট পরিবেশ, Docker ও Azure রিসোর্স সেটআপ | [ল্যাব ০৩](./11-MCPServerHandsOnLabs/03-Setup/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.5 | ডেটাবেস ডিজাইন | PostgreSQL সেটআপ, রিটেইল স্কিমা ডিজাইন এবং নমুনা ডেটা | [ল্যাব ০৪](./11-MCPServerHandsOnLabs/04-Database/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.6 | MCP সার্ভার বাস্তবায়ন | ডেটাবেস ইন্টিগ্রেশনসহ একটি সার্ভার তৈরি | [ল্যাব ০৫](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.7 | টুল ডেভেলপমেন্ট | ডেটাবেস কোয়েরি টুল এবং স্কিমা ইনট্রোস্পেকশন তৈরি | [ল্যাব ০৬](./11-MCPServerHandsOnLabs/06-Tools/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.8 | সেম্যান্টিক অনুসন্ধান | Azure OpenAI ও pgvector দিয়ে ভেক্টর এমবেডিং বাস্তবায়ন | [ল্যাব ০৭](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.9 | পরীক্ষা ও ডিবাগিং | পরীক্ষার কৌশল, ডিবাগিং টুল এবং যাচাইয়ের পদ্ধতি | [ল্যাব ০৮](./11-MCPServerHandsOnLabs/08-Testing/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.10 | VS Code ইন্টিগ্রেশন | VS Code MCP ইন্টিগ্রেশন ও AI Chat ব্যবহারের কনফিগারেশন | [ল্যাব ০৯](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.11 | ডিপ্লয়মেন্ট কৌশল | Docker ডিপ্লয়মেন্ট, Azure Container Apps এবং স্কেলিং বিবেচনা | [ল্যাব ১০](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.11a | দুটি বাস্তব রিপ্লিকা | **ঐচ্ছিক বিষয়.** শেয়ার করা স্টোরসহ দুটি রিপ্লিকা প্রক্রিয়ায় একই কল চালান, একটিকে পুনরায় চালু করুন, নিরাপদে পুনরায় চেষ্টা করুন এবং ট্রেসগুলোর মধ্যে সম্পর্ক স্থাপন করুন; বাজেট-সীমাবদ্ধ Azure টেমপ্লেট ঐচ্ছিক | [গাইড](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | উন্নত | ৪৫–৬০ মিনিট |
| 11.12 | মনিটরিং | Application Insights, লগিং, কর্মক্ষমতা মনিটরিং | [ল্যাব ১১](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 11.13 | সর্বোত্তম অনুশীলন | কর্মক্ষমতা অপ্টিমাইজেশন, নিরাপত্তা কঠোরকরণ এবং প্রোডাকশন টিপস | [ল্যাব ১২](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | উন্নত | প্রতিটি ৪৫–৯০ মিনিট |
| 12 | টুলিং | MCP সার্ভারকে হোস্ট অ্যাপ্লিকেশনের সঙ্গে সংযুক্ত করুন | [গাইড](./12-tooling/README.md) | মধ্যবর্তী | ২০–৪০ মিনিট |
| 12.1 | Copilot অ্যাপ | Copilot অ্যাপে MCP সার্ভার ব্যবহার করুন | [গাইড](./12-tooling/01-copilot-app/README.md) | মধ্যবর্তী | ৪৫–৯০ মিনিট |

## নমুনা কোড প্রকল্প

শুরু করতে একটি ক্যালকুলেটর নমুনা বেছে নিন, তারপর ব্যবহারিক বাস্তবায়নগুলো দেখুন।

### মৌলিক MCP ক্যালকুলেটর নমুনা

| ভাষা | বিবরণ | লিংক |
|----------|-------------|------|
| C# | MCP সার্ভারের উদাহরণ | [কোড দেখুন](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP ক্যালকুলেটর | [কোড দেখুন](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP ডেমো | [কোড দেখুন](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP সার্ভার | [কোড দেখুন](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP উদাহরণ | [কোড দেখুন](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP উদাহরণ | [কোড দেখুন](./03-GettingStarted/samples/rust/README.md) |

### উন্নত MCP বাস্তবায়ন

| ভাষা | বিবরণ | লিংক |
|----------|-------------|------|
| C# | উন্নত নমুনা | [কোড দেখুন](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring-সহ Java | কনটেইনার অ্যাপের উদাহরণ | [কোড দেখুন](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | উন্নত নমুনা | [কোড দেখুন](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | জটিল বাস্তবায়ন | [কোড দেখুন](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | কনটেইনারের নমুনা | [কোড দেখুন](./04-PracticalImplementation/samples/typescript/README.md) |

## প্রয়োজনীয় পটভূমি

MCP হলো একটি প্রোটোকল: তথ্য বিনিময়ের জন্য নিয়মের একটি অভিন্ন সেট। একটি MCP **হোস্ট** হলো এমন একটি অ্যাপ্লিকেশন, যা মডেলের সঙ্গে মিথস্ক্রিয়া পরিচালনা করে এবং প্রতিটি MCP-এর জন্য একটি MCP **ক্লায়েন্ট** তৈরি করে, যার সঙ্গে এটি সংযুক্ত হয়। প্রতিটি ক্লায়েন্ট ঠিক একটি **সার্ভারের** সঙ্গে যোগাযোগ করে। সার্ভারগুলো টুল, রিসোর্স ও প্রম্পটের মতো সক্ষমতা প্রকাশ করে। মডেল নিজে MCP ক্লায়েন্ট নয়।

## সহায়তা ও রিসোর্স

- ব্যবহার করুন [অধ্যয়ন নির্দেশিকা](./study_guide.md) দৃশ্যমান মানচিত্র ও প্রস্তাবিত শেখার পথের জন্য, [শব্দকোষ](./00-Introduction/glossary.md) অপরিচিত পরিভাষার জন্য, এবং [পরিবর্তন-তালিকা](./changelog.md) পাঠ্যক্রমের হালনাগাদের জন্য।
- যোগ দিন [Microsoft Foundry Discord-এ](https://discord.gg/nTYy5BXMWG) MCP নিয়ে আলোচনার জন্য, অথবা দেখুন [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) পণ্যের বিষয়ে মতামত ও ত্রুটি জানাতে।
- দেখুন [MCP ডকুমেন্টেশন](https://modelcontextprotocol.io/) এবং [MCP কমিউনিটি](https://modelcontextprotocol.io/community/communication).

### বহু-ভাষা সমর্থন

#### অনূদিত [Co-op Translator-এর মাধ্যমে](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফার্সি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে পছন্দ করেন??**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যার ফলে ডাউনলোডের আকার উল্লেখযোগ্যভাবে বেড়ে যায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পূর্ণ করার জন্য প্রয়োজনীয় সবকিছু পেয়ে যাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 শেখার কমিউনিটিতে অবদান

আপনার মতো শিক্ষার্থীদের অবদানে এই পাঠ্যক্রম আরও সমৃদ্ধ হয়! আপনি বানান ভুল ঠিক করুন, আরও স্পষ্ট ব্যাখ্যার প্রস্তাব দিন বা নতুন উদাহরণ যোগ করুন—আপনার অবদান অন্য নতুন শিক্ষার্থীদের সফল হতে সাহায্য করে।

Microsoft Valued Professional-কে ধন্যবাদ [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) কোডের নমুনা অবদান রাখার জন্য।

অবদান রাখার প্রক্রিয়াটি সবার জন্য স্বাগতপূর্ণ ও সহায়ক করে তৈরি করা হয়েছে। অধিকাংশ অবদানের জন্য Contributor License Agreement (CLA)প্রয়োজন হয়, তবে স্বয়ংক্রিয় টুলগুলো আপনাকে সহজেই পুরো প্রক্রিয়াটি সম্পন্ন করতে পথ দেখাবে।

## 📜 ওপেন সোর্সে শেখা

এই সম্পূর্ণ পাঠ্যক্রমটি MIT [লাইসেন্স](../../LICENSE)এর অধীনে উপলভ্য, অর্থাৎ আপনি এটি অবাধে ব্যবহার, পরিবর্তন ও শেয়ার করতে পারেন। এটি বিশ্বের সর্বত্র ডেভেলপারদের কাছে MCP-সংক্রান্ত জ্ঞান পৌঁছে দেওয়ার আমাদের লক্ষ্যকে সমর্থন করে।
## 🤝 অবদান রাখার নির্দেশিকা

এই প্রকল্পে অবদান ও পরামর্শ স্বাগত। অধিকাংশ অবদানের ক্ষেত্রে আপনাকে সম্মত হতে হবে
Contributor License Agreement-এ (CLA) যাতে ঘোষণা করা হয় যে আপনার অধিকার রয়েছে এবং আপনি আমাদের
আপনার অবদান ব্যবহারের অধিকার দিচ্ছেন। বিস্তারিত জানতে দেখুন <https://cla.opensource.microsoft.com>.

আপনি যখন একটি pull request জমা দেবেন, তখন একটি CLA বট স্বয়ংক্রিয়ভাবে নির্ধারণ করবে যে আপনাকে
একটি CLA দিতে হবে কি না এবং সেই অনুযায়ী PR-টি সাজিয়ে দেবে (যেমন, স্ট্যাটাস চেক বা মন্তব্য)। শুধু অনুসরণ করুন
বটের দেওয়া নির্দেশাবলি। আমাদের CLA ব্যবহার করে এমন সব রিপোজিটরিতে এটি আপনাকে মাত্র একবারই করতে হবে।

এই প্রকল্পটি গ্রহণ করেছে [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
আরও তথ্যের জন্য দেখুন [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) অথবা
যোগাযোগ করুন [opencode@microsoft.com](mailto:opencode@microsoft.com) অতিরিক্ত কোনো প্রশ্ন বা মন্তব্য থাকলে।

---

*আপনার MCP যাত্রা শুরু করতে প্রস্তুত? শুরু করুন [মডিউল 00 - MCP পরিচিতি](./00-Introduction/README.md) এবং Model Context Protocol উন্নয়নের জগতে আপনার প্রথম পদক্ষেপ নিন!*



## 🎒 অন্যান্য কোর্স
আমাদের দল অন্যান্য কোর্সও তৈরি করে! দেখে নিন:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![নতুনদের জন্য LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![নতুনদের জন্য LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![নতুনদের জন্য LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / এজেন্ট
[![নতুনদের জন্য AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য AI এজেন্ট](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### জেনারেটিভ AI সিরিজ
[![নতুনদের জন্য জেনারেটিভ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### মূল বিষয় শেখা
[![নতুনদের জন্য ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য ডেটা সায়েন্স](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য সাইবার নিরাপত্তা](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![নতুনদের জন্য ওয়েব ডেভেলপমেন্ট](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য XR ডেভেলপমেন্ট](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot সিরিজ
[![AI-সহ যুগ্ম প্রোগ্রামিংয়ের জন্য Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C-এর জন্য Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot অ্যাডভেঞ্চার](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->