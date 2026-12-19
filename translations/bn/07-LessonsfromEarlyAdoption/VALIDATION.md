# মডিউল ০৭ যাচাইকরণ-প্রমাণ

**পরীক্ষিত:** 2026-12-03. **পরিধি:** ইংরেজি উৎস এবং শুধু নতুন স্থানীয় Python
নমুনার অধীনে `07-LessonsfromEarlyAdoption` । এই নথি প্রত্যয়ন করে না
অন্যান্য মডিউল, অনূদিত কপি, বাহ্যিক সার্ভার বা প্রোডাকশন স্থাপনা।

## ফলাফল

প্রতিস্থাপিত Python সার্ভার ও ক্লায়েন্টটি চালানো হয়েছে অফিসিয়াল
`mcp==2.3.0` প্যাকেজের সঙ্গে। **নয়টি ইন্টিগ্রেশন পরীক্ষা পাস করেছে** পুনরুদ্ধারের পর
নতুন পরিবেশে পিন করা সরাসরি নির্ভরতাগুলো। এগুলো প্রকৃত
stdio সাবপ্রসেস এবং আধুনিক raw অনুরোধ পরীক্ষা করে—মক করা SDK নয়।

তিনটি ব্যবসায়িক পরিস্থিতি কেবল উদাহরণস্বরূপ। আগে দাবি করা গ্রাহক-
ফলাফল এবং কমপ্লায়েন্স-সংক্রান্ত নিশ্চয়তার পক্ষে
প্রবন্ধগুলোতে কোনো প্রমাণ ছিল না, তাই সেগুলো সরিয়ে দেওয়া হয়েছে। প্রকৃত গ্রাহক-ফলাফল এখনো **যাচাই করা হয়নি**.

## অনুসন্ধান ও প্রতিস্থাপনের প্রমাণ

নিচের মূল উৎসের লিংকগুলো পর্যালোচিত বেসলাইনে পিন করা হয়েছে,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`পরিবর্তনশীল ব্রাঞ্চে নয়।

| অনুসন্ধান | মূল প্রমাণ | সমাধান ও প্রমাণ |
| --- | --- | --- |
| 07-01: সূত্রহীন ব্যবহারকারী এবং সংখ্যাগত ফলাফল | [সহায়তার ফলাফল](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) দাবিতে বলা হয়েছে, খরচ 30% কমেছে এবং সামঞ্জস্য 45% বেড়েছে; [অর্থায়নের ফলাফল](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) দাবিতে বলা হয়েছে, স্থাপনা 40% দ্রুত হয়েছে। এই পরিসংখ্যানগুলোর সঙ্গে কোনো গবেষণা, গ্রাহক-পরিচয়, ডেটাসেট বা পরিমাপ-পদ্ধতি দেওয়া নেই। | **যাচাই করা হয়নি**, পরিমাপ করা ফলাফল নয়। [README.md](README.md) এখন উদ্ভাবিত পরিস্থিতিগুলো শনাক্ত করে, সেগুলোর ক্ষেত্রভিত্তিক শিক্ষাগুলো অক্ষুণ্ণ রাখে এবং ফলাফল কীভাবে পরিমাপ করা যেতে পারে তা নির্দিষ্ট করে। বিকল্প কোনো কর্মদক্ষতার পরিসংখ্যান দাবি করা হয়নি। |
| 07-02: Python অংশটি চালানো যায় এমন অফিসিয়াল-SDK উদাহরণ নয় | [মূল আমদানি ও হ্যান্ডলারগুলো](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ব্যবহার করে `modelcontextprotocol.create_server`, `ServerConfig`এবং অ্যাপ্লিকেশন-নির্দিষ্ট, সংজ্ঞায়িত নয় এমন হ্যান্ডলার। পরিচ্ছন্ন অফিসিয়াল-SDK পরিবেশে, `find_spec("modelcontextprotocol")` ফেরত দিয়েছে `None`; `mcp.server.mcpserver.MCPServer` সফলভাবে আমদানি করা হয়েছে। | প্রতিস্থাপন করা হয়েছে [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) এবং [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)দিয়ে, যা ভিত্তি করে তৈরি [অফিসিয়াল নিবন্ধন উদাহরণের ওপর](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)এবং প্রকৃত stdio পরীক্ষার ওপর। |
| 07-03: স্বাস্থ্যসেবা অংশ ও কমপ্লায়েন্স নিশ্চয়তার চালানো যায় এমন ভিত্তি নেই | [মূল C# অংশটি](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ব্যবহার করে `MCPHostClient`, `EncryptionLevel.Medical`এবং `HIPAACompliantAuthProvider` কোনো প্যাকেজ ছাড়া/প্রকল্প বাস্তবায়ন, তারপর পূর্ণ HIPAA কমপ্লায়েন্সের দাবি করে। | এর বদলে চালানো হয়েছে একটি কৃত্রিম স্বাস্থ্যসেবা-রেফারেন্স টুল। ক্লিনিক্যাল উপযোগিতা ও কমপ্লায়েন্স এখনো **যাচাই করা হয়নি**; কোনো ক্লিনিক্যাল বা আইনি মূল্যায়ন করা হয়নি। সরিয়ে ফেলা অংশটি কম্পাইল করা হয়েছিল—এমন কোনো দাবি নেই। |
| 07-04: অর্থসংক্রান্ত অংশটির চালানো যায় এমন বাস্তবায়ন নেই | [মূল Java অংশটি](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) উল্লেখ করে `org.mcp`, `SOCCompliantAccessControl`এবং সোর্স বা বিল্ড ম্যানিফেস্ট ছাড়া অ্যাপ্লিকেশন-নির্দিষ্ট প্রোভাইডার ব্যবহার করে। | এর বদলে MCP-এর ওপর সীমাবদ্ধ দশমিক গাণিতিক হিসাব বাস্তবায়িত হয়েছে। পরীক্ষায় একটি পরিচিত ফল, শূন্য/পূর্ণ সম্ভাব্যতা ও পুনরুদ্ধার, সর্বোচ্চ এক্সপোজার, অর্ধ-সেন্ট রাউন্ডিং এবং অবৈধ ইনপুট অন্তর্ভুক্ত। পুরোনো অংশটির Java কম্পাইলেশন **যাচাই করা হয়নি**; এই মডিউলে কোনো সম্পূর্ণ Java প্রকল্প ছিল না। |
| 07-05: পুনর্গঠিত Playwright ও Azure উদাহরণ প্রকাশকের চালানো যায় এমন বাস্তবায়ন নয় | [মূল ব্রাউজার কোড](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ব্যবহার করে `createServer` থেকে `modelcontextprotocol`; [Azure অংশে](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) পরিচালিত হোস্টিং এবং একটি `mcp.microsoft.com/v1` কাস্টম রিসোর্সের উল্লেখ আছে, কিন্তু বাস্তবায়ন নেই। | এর বদলে প্রকাশকের সোর্স-লিংক এবং নির্দিষ্ট পরীক্ষার সীমা দেওয়া হয়েছে। [Playwright সোর্সে](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) এর প্রকৃত প্যাকেজ চিহ্নিত করা হয়েছে। [Azure সোর্সে](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) সার্ভিস টুল ও রিমোট হোস্টিংয়ের পার্থক্য দেখানো হয়েছে। কোনো বাহ্যিক বাস্তবায়ন চালানো হয়নি। |
| 07-06: সেটআপ নির্দেশনায় অমিল প্যাকেজ ও পুরোনো হোস্ট-নির্দেশনা আছে | [মূল বিক্রেতা-নির্দেশিকা](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code কনফিগারেশন পাঠায় `settings.json`এ; 278, 319 এবং 338 নম্বর লাইনে পুরোনো MarkItDown, Playwright ও Dev Box প্যাকেজের নাম রয়েছে। | [সংশোধিত নির্দেশিকায়](microsoft-mcp-servers.md) বর্তমান হোস্ট-নির্দেশনা ও পিন করা প্রকাশক-প্রমাণের লিংক রয়েছে। সঠিকভাবে নথিভুক্ত পরিচয়গুলো হলো Python `markitdown-mcp`, npm `@playwright/mcp`এবং ডিরেক্টরিতে তালিকাভুক্ত `@microsoft/devbox-mcp`। ইনস্টলেশন এখনো **যাচাই করা হয়নি**; পিন না করা এক-ক্লিক কমান্ডগুলো নীরবে বিকল্প দিয়ে বদলানোর বদলে সরিয়ে দেওয়া হয়েছে। |
| 07-07: পুরোনো Foundry কমান্ডটি বর্তমান সার্ভিসের নির্দেশনা নয় | [মূল Foundry সেটআপে](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) পরীক্ষামূলক Git-ভিত্তিক বাস্তবায়ন ইনস্টল করা হয়। | প্রকাশকের [নোটিশে](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) স্পষ্টভাবে ওই তথ্যকে পুরোনো হিসেবে চিহ্নিত করে রিমোট প্রিভিউয়ের নির্দেশ দেওয়া হয়েছে। নির্দেশিকায় এখন এই পার্থক্য অক্ষুণ্ণ আছে। প্রিভিউয়ের প্রাপ্যতা ও প্রোটোকল সমর্থন এখনো **যাচাই করা হয়নি**. |
| 07-08: বাহ্যিক সার্ভারের বর্ণনায় সামঞ্জস্য ও ফলাফল অতিরঞ্জিত করা হয়েছে | [মূল সারসংক্ষেপে](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) পরিমাপ ছাড়াই বাস্তব-জগতের প্রভাব দাবি করা হয়েছে; [ব্রাউজার-সংক্রান্ত উপাখ্যানে](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) চালানো যায় এমন কোনো আর্টিফ্যাক্ট ছাড়াই দাবি করা হয়েছে যে তৈরি করা পরীক্ষা প্রথমবারেই পাস করেছে। | প্রতিটি বাহ্যিক ইন্টিগ্রেশনের জন্য এখন স্পষ্টভাবে উল্লেখ আছে **যাচাই করা হয়নি** প্রোটোকল/চালানোর সীমা। সোর্সের বর্ণনা আবিষ্কারের ফলাফল, নিরাপত্তা সনদ বা পরিমাপ করা উৎপাদনশীলতার প্রমাণ নয়। অনুপলব্ধ SQL ব্লগের কৃতিত্ব-উল্লেখ এবং অসমর্থিত উপাখ্যানগুলো সরিয়ে দেওয়া হয়েছে। |

এগুলো নথিপত্র এবং নমুনা পুনরুৎপাদনযোগ্যতা-সংক্রান্ত অনুসন্ধান। এই নথিতে
ব্যক্তিগত দুর্বলতার তথ্য প্রকাশ করা হয়নি বা পূর্ণাঙ্গ
নিরাপত্তা মূল্যায়নের দাবি করা হয়নি।

## উৎস ও সংস্করণ যাচাই

পর্যালোচনার সময় [সর্বশেষ স্পেসিফিকেশনের URL](https://modelcontextprotocol.io/specification/latest)
রিডাইরেক্ট হয়েছে `2026-07-28.md` এ।
[সংস্করণভিত্তিক চেঞ্জলগে](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
স্টেটলেস অনুরোধ, আবিষ্কার, ফলাফলের মেটাডেটা, ক্যাশ ফিল্ড এবং
পরীক্ষায় ব্যবহৃত ত্রুটি-কোডের পরিবর্তন সংজ্ঞায়িত করা হয়েছে।

অফিসিয়াল Python SDK ট্যাগটি `v2.3.0` GitHub-এর Git reference API-এর মাধ্যমে
কমিটে `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ইনস্টল করা প্যাকেজের রিপোর্ট করা সংস্করণ `2.3.0`। নিবন্ধন, প্রম্পট,
আবিষ্কার এবং গ্রহণ-সংক্রান্ত সোর্স-লিংক আছে [নমুনা README-তে](samples/python/README.md).
ডোমেইন ফিক্সচার ও সূত্র মৌলিক শিক্ষামূলক কোড।

বাহ্যিক সক্ষমতার বর্ণনাগুলো এই প্রকাশক-উৎসগুলোর সঙ্গে মিলিয়ে দেখা হয়েছে:

| প্রকাশকের রিপোজিটরি | পর্যালোচিত রিভিশন | উৎস |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ডিরেক্টরি](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) এবং [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [অবচয়-সংক্রান্ত নোটিশ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL এবং Microsoft 365 Agents Toolkit-এর বর্ণনার সূত্র হিসেবে উল্লেখ করা হয়েছে
Microsoft ডিরেক্টরিকে, সেগুলোর বাস্তবায়ন পরীক্ষা করাকে নয়।
দশটি বাহ্যিক ইন্টিগ্রেশনের কোনোটি চালানো হয়েছে—এমন দাবি করা হয়নি।

## স্থানীয় যাচাই পুনরুৎপাদন করুন

PowerShell-এ রিপোজিটরির মূল ডিরেক্টরি থেকে:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

নথিভুক্ত রানটিতে ভার্চুয়াল এনভায়রনমেন্টটি রিপোজিটরিতে কমিট না করে সেশন আর্টিফ্যাক্ট
স্টোরেজে রাখা হয়েছিল। কমান্ডগুলো ওই
এনভায়রনমেন্টের পূর্ণাঙ্গ Python এক্সিকিউটেবল ব্যবহার করেছে; উপরের আপেক্ষিক-পাথের সংস্করণটি
অবদানকারীদের জন্য সমতুল্য কর্মপ্রবাহ।

| পরীক্ষা | পর্যবেক্ষিত ফলাফল |
| --- | --- |
| রানটাইম | Windows x64, CPython `3.13.17` |
| নতুন করে নির্ভরতা পুনরুদ্ধার | এক্সিট 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | এক্সিট 0; `No broken requirements found.` |
| Python কম্পাইলেশন | এক্সিট 0 |
| Pytest | এক্সিট 0; `9 passed` |
| নথিভুক্ত ক্লায়েন্ট | এক্সিট 0; নিচে পর্যবেক্ষিত ফিল্ড |
| Markdown লিন্ট | এক্সিট 0; CLI `0.24.2`, ইঞ্জিন `0.42.2` |

পর্যবেক্ষিত ক্লায়েন্ট ফিল্ড (উদ্ধৃতাংশ, সম্পূর্ণ আউটপুট নয়):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

এই [ইন্টিগ্রেশন পরীক্ষাগুলো](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) প্রতিষ্ঠা করে:

- ক্যাশিং নিষ্ক্রিয় রেখে সার্ভার থেকে প্রকৃত আবিষ্কার, এরপর টাইপ-নির্দিষ্ট
  সক্ষমতা যাচাই, টুল, রিসোর্স এবং প্রম্পট।
- উভয় সহায়তা-বিষয় ও মানব-পর্যালোচনা চিহ্ন, নির্দিষ্ট স্বাস্থ্যসেবা ফিক্সচার,
  এবং `"12.00"` প্রত্যাশিত-ক্ষতির ফলাফল।
- পাঁচটি আর্থিক সীমা-পরীক্ষা, যার মধ্যে শূন্য/পূর্ণ ক্ষতির সীমা, সর্বোচ্চ
  এক্সপোজার এবং অর্ধ-সেন্টে half-round-up আচরণ অন্তর্ভুক্ত।
- অজানা/অনুপস্থিত ফিক্সচার আর্গুমেন্ট এবং চৌদ্দটি অবৈধ
  আর্থিক মানের জন্য স্পষ্ট ত্রুটি—যার মধ্যে রয়েছে non-finite, ঋণাত্মক, সীমার বাইরে,
  অতিরিক্ত নির্ভুলতা, ভুল টাইপ, বৈজ্ঞানিক নোটেশন এবং শেষে newline-সহ ইনপুট।
- অনুপস্থিত-রিসোর্স JSON-RPC `-32602`.
- সম্পূর্ণ নথিভুক্ত ক্লায়েন্টকে পৃথক প্রক্রিয়া হিসেবে চালানো।
- ইনিশিয়ালাইজেশন **ছাড়াই raw stdio আবিষ্কার ও তালিকা তৈরি**, প্রয়োজনীয় ফলাফল
  এবং ক্যাশ ফিল্ড, সার্ভার-পরিচয় মেটাডেটা, এবং অসমর্থিত সংস্করণ- `-32022`.

raw অনুরোধগুলো উচ্চ-স্তরের ক্লায়েন্টের serialization থেকে স্বতন্ত্র।
এটি প্রোটোকল-সামঞ্জস্যের পূর্ণাঙ্গ পরীক্ষা নয়।

## স্বতন্ত্র Inspector CLI যাচাই

2026-12-03 তারিখে অফিসিয়াল Inspector CLI-এর রিপোর্ট করা সংস্করণ ছিল `2.17.0` এবং
সফলভাবে নতুন সার্ভারের টুলগুলো তালিকাভুক্ত ও কল করেছে **আধুনিক** মোডে।
শুধু-পঠনযোগ্য সোর্স চেকআউটটি যাচাই করা হয়েছে
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js-এর রিপোর্ট করা সংস্করণ `v26.14.0`। এটি প্রমাণ দেয় **সোর্স থেকে বিল্ড করা CLI-এর জন্য,**,
প্রকাশিত npm প্যাকেজ, ব্রাউজার UI বা Inspector ট্রির অডিটের জন্য নয়।

দুটি চালনাই শূন্য এক্সিট কোডে শেষ হয়েছে। `tools/list` তিনটি টুল ফেরত দিয়েছে:
`lookup_support_article`, `get_training_case`, এবং `estimate_demo_expected_loss`.
কল করলে `estimate_demo_expected_loss` ফেরত দিয়েছে `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, এবং `formula_version="demo-el-v1"`.

নিচের কমান্ডগুলো উপরের একই Python পরিবেশ ব্যবহার করে। সেট করুন `$node` তে
Node এক্সিকিউটেবল, `$inspector` তে সোর্স বিল্ডের
`clients\cli\build\index.js`এবং `$artifacts` তে বিদ্যমান ব্যক্তিগত অস্থায়ী
ডিরেক্টরি, যার মধ্যে আছে `inspector-client.json` সহ `{}`। কনফিগারেশন ও অবস্থা ওই
অস্থায়ী ডিরেক্টরিতে থাকে, অন্য ব্যবহারকারীর Inspector কনফিগারেশনে নয়।

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` দশমিক ইনপুটকে স্ট্রিং হিসেবে অক্ষুণ্ণ রাখে, নির্ভর করে না
কী/মান জবরদস্তিকরণের ওপর। প্রতিটি কমান্ড নিজস্ব stdio সার্ভার প্রক্রিয়া চালু করে।
নথিভুক্ত রানটিতে সম্পূর্ণ ফলাফলের JSON ফাইল এবং সংশ্লিষ্ট
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, এবং
`module07-inspector-loss.stderr.log` সেশন আর্টিফ্যাক্ট স্টোরেজে স্থায়ীভাবে রাখা হয়েছে। পার্স করা
ফলাফলগুলোতে ঠিক তিনটি টুল এবং একটি সফল, কৃত্রিম
প্রত্যাশিত-ক্ষতির ফলাফল আছে কি না, তা যাচাই করা হয়েছে `"12.00"`.

এতে শুধু স্থানীয় সার্ভারের জন্য একাধিক ক্লায়েন্টের প্রমাণ যোগ হয়। এটি
বাহ্যিক ইন্টিগ্রেশন, HTTP, UI কর্মপ্রবাহ বা পূর্ণ প্রোটোকল-সামঞ্জস্য যাচাই করে না।

## সীমাবদ্ধতা ও চলমান যাচাই

**যাচাই করা হয়নি:** HTTP ট্রান্সপোর্ট ও হেডার, রিমোট OAuth/অনুমোদন, ক্লাউড
স্থাপনা, ব্রাউজার কর্মপ্রবাহ, EHR/ডেটাবেস ইন্টিগ্রেশন, প্রোভাইডার কল,
ক্লিনিক্যাল কার্যকারিতা, ঝুঁকি-মডেলের বৈধতা, কমপ্লায়েন্স, বাহ্যিক সার্ভারের
রিভিশন, Windows-বহির্ভূত চালনা এবং CPython ছাড়া অন্য
`3.13.17`রানটাইম সংস্করণ। স্থানীয় ফিক্সচার পরীক্ষায় এগুলোর কোনোটিই প্রয়োজন হয়নি বা পরীক্ষা করা হয়নি।

নির্ভরতাগুলো সরাসরি সংস্করণ-পিন; এগুলো সম্পূর্ণ ট্রানজিটিভ লকফাইল নয়।
ভবিষ্যতে প্যাকেজের প্রাপ্যতা ও পরিচ্ছন্ন পরিবেশে পুনরুদ্ধারের জন্য নতুন প্রমাণ দরকার।
এই পরীক্ষাগুলো পাস করলেই ভবিষ্যতের হালনাগাদ অবস্থা বা নিরাপত্তা প্রতিষ্ঠিত হয় না।

যাচাইকরণ চুক্তিতে রয়েছে `requirements-test.txt`, উপরের pytest
কমান্ড এবং নথিভুক্ত ক্লায়েন্ট কমান্ড। এটি
সমন্বয়কারী root-CI দায়িত্বপ্রাপ্তকে দেওয়া হয়েছে; এই মডিউল-সীমিত পরিবর্তনে root workflow সম্পাদনা করা হয়নি
বা সেগুলো চালানো হয়েছে বলে দাবি করা হয়নি।

যেসব ইংরেজি পরিবর্তনের জন্য স্বাভাবিক স্বয়ংক্রিয় পুনঃঅনুবাদ প্রয়োজন:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, এবং
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
এর অধীনে কোনো ফাইল `translations/` বা `translated_images/` পরিবর্তন করা হয়নি।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->