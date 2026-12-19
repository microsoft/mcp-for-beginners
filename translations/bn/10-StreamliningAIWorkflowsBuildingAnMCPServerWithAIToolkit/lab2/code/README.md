# ব্রাউজার এজেন্টের নমুনা

CPython ব্যবহার করুন **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, এবং ঐচ্ছিক debugpy **1.8.22**.
এই পাঠে লক্ষ্য করা হয়েছে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
সার্ভারটি নির্দিষ্ট সংস্করণবিহীন কোনো বাহ্যিক
MCP সার্ভার চালু করার বদলে সরাসরি Playwright-কে মোড়ক হিসেবে ব্যবহার করে।

এটি হলো এর সঙ্গে চালানোর উপযোগী সহচর [ল্যাব 2](../README.md)। এটি একটি MCP
বান্ডল করা পৃষ্ঠার জন্য সার্ভার এবং এর একমাত্র শুধু-পঠনযোগ্য টুল চালানোর জন্য একটি ক্লায়েন্ট শুরু করে।
নিচের কমান্ডগুলো চালানোর আগে Python 3.13.17 ইনস্টল করুন।

## ইনস্টল ও চালান

PowerShell-এ এই ডিরেক্টরি থেকে:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

শংসাপত্রবিহীন ডিফল্টটি stdio ব্যবহার করে। এটি স্পষ্টভাবে সার্ভারটি শনাক্ত করে,
প্রোটোকল প্রিন্ট করে `2026-07-28`এবং শিরোনামসহ একটি পৃষ্ঠার সারাংশ ফেরত দেয়
`MCP browser lesson` এবং তিনটি শিরোনাম। Chromium নেভিগেট করে
`https://lesson.invalid/`কিন্তু Playwright সেই অনুরোধটি পূরণ করে
`lesson.html`; অন্য সব নেটওয়ার্ক অনুরোধ বাতিল করা হয়।

uv-এর জন্য, সেট করুন `UV_PROJECT_ENVIRONMENT` সংক্ষিপ্ত, নির্দিষ্ট পাথে
`$env:TEMP\mcp10-browser-uv` সিঙ্ক করার আগে। এই কমান্ডগুলো চালান:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

দেখুন
[মডিউলের সেটআপ ও প্ল্যাটফর্ম-সংক্রান্ত নোট](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP ব্যবহার করুন

একটি টার্মিনালে, এই নমুনা ডিরেক্টরিতে ফিরে যান এবং সেট করুন `$python` আপনার তৈরি করা পরিবেশের
ইন্টারপ্রেটারে। pip-এর জন্য:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv-এর জন্য, প্রজেক্টের পরিবেশটি সেই একই পাথে সেট করুন যেটি আপনি ব্যবহার করেছিলেন `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

সার্ভারটি শুরু করুন:

```powershell
& $python .\browser_server.py http
```

দ্বিতীয় একটি টার্মিনালে, এই নমুনা ডিরেক্টরিতে ফিরে যান এবং সেট করুন `$python` আপনার তৈরি করা পরিবেশের
ইন্টারপ্রেটারে। pip-এর জন্য:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv-এর জন্য, প্রজেক্টের পরিবেশটি সেই একই পাথে সেট করুন যেটি আপনি ব্যবহার করেছিলেন `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

এরপর যেকোনো একটি পরিবেশ ব্যবহার করে ক্লায়েন্টটি শুরু করুন:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` লিসেনার এবং Host/Origin অনুমোদিত তালিকা একসঙ্গে পরিবর্তন করে।
ক্লায়েন্টের URL-টিও আপডেট করুন। সার্ভারটি শুধু loopback-এ বাইন্ড করে; এই
প্রমাণীকরণহীন প্রশিক্ষণ সার্ভারটি প্রকাশ্যে উন্মুক্ত করবেন না। কাজ শেষ হলে Ctrl+C দিয়ে এটি থামান।

## ঐচ্ছিক Microsoft Foundry ইনফারেন্স

টুল ব্যবহারে সক্ষম কোনো বিদ্যমান ডিপ্লয়মেন্ট ব্যবহার করুন। এন্ডপয়েন্টটি HTTPS
রিসোর্সের বেস URL হতে হবে, প্রজেক্ট URL নয় বা `/openai/v1/`.
দিয়ে শেষ হওয়া URL নয়। শংসাপত্র টার্মিনালে বা অনুমোদিত গোপনীয়তা ব্যবস্থাপনায় সেট করুন, সোর্স
কন্ট্রোলে কখনো নয়। উদাহরণস্বরূপ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

এতে অর্থপ্রদত্ত ইনফারেন্স চালু হয়। ক্লায়েন্টটি
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
ব্যবহার করে, যেখানে আপনার ডিপ্লয়মেন্টের নাম, অ্যাসিঙ্ক্রোনাস কল, স্বয়ংক্রিয় ইনফারেন্স পুনঃচেষ্টা বন্ধ এবং
সীমাবদ্ধ টুল লুপ রয়েছে। এটি MCP Sampling বা অবসরপ্রাপ্ত GitHub Models
এন্ডপয়েন্ট ব্যবহার করে না। অনুপস্থিত শংসাপত্র
বা অনুপলব্ধ ডিপ্লয়মেন্টের বদলে হার্ডকোড করা মডেল ব্যবহার না করে প্রদানকারীর ত্রুটির কথা জানান।

## পরিদর্শন, ডিবাগ ও পরীক্ষা

ব্যবহার করুন [শেয়ার করা Inspector নির্দেশাবলি](../../inspector/README.md) এর সঙ্গে
`browser_server.py stdio` অথবা HTTP এন্ডপয়েন্ট। কল করুন `inspect_lesson_page`
এর সঙ্গে `{}`। Chromium অনুপস্থিত থাকলে টুলের ত্রুটি দেখা যায়: ব্রাউজার-ইনস্টল
কমান্ডটি চালান, সিস্টেমের ব্রাউজারটি সামঞ্জস্যপূর্ণ ধরে নেবেন না।

Python ব্রেকপয়েন্টের জন্য, VS Code-এ এই ভার্চুয়াল পরিবেশটি নির্বাচন করুন এবং
Python Debugger দিয়ে স্ক্রিপ্টটি চালু করুন, অথবা চালান:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

ডিবাগারটি 5678 পোর্টে সংযুক্ত করুন এবং ক্লায়েন্টটিকে আলাদাভাবে সংযোগ করুন।
আগে থেকে কনফিগার করা কোনো Toolkit ডিবাগ প্রোফাইল অন্তর্ভুক্ত নেই।

সব পরীক্ষার জন্য, তৈরি করুন [মডিউল-রুট যাচাইকরণ পরিবেশ](../../README.md#install-and-test-the-complete-module),
তারপর মডিউল ডিরেক্টরি থেকে চালান:

```powershell
& $python -m pytest -q tests
```

এতে প্রকৃত ব্রাউজার চালানো, আধুনিক stdio/HTTP আবিষ্কার ও ওয়্যার
মেটাডেটা, টাইপ করা প্রদানকারী টুল বার্তা এবং অবৈধ প্রদানকারী কল পরীক্ষা করা হয়। লাইভ
Foundry ইনফারেন্স এবং ভিজ্যুয়াল হোস্টের জন্য আলাদা ইন্টার‌্যাক্টিভ যাচাই প্রয়োজন।

## সমস্যা সমাধান

- ব্রাউজার টুলে Chromium অনুপস্থিত দেখালে চালান
  `& $python -m playwright install chromium` একই পরিবেশে।
- HTTP সংযোগ করতে ব্যর্থ হলে, প্রথমে সার্ভারটি চালু করুন, URL ও পোর্ট পরীক্ষা করুন,
  এবং ওই পোর্ট ব্যবহার করছে এমন অন্য কোনো সার্ভার বন্ধ করুন।
- যদি `server/discover` সময়সীমা অতিক্রম করে, নির্বাচিত Python সংস্করণ ও
  পরিবেশ পরীক্ষা করুন এবং সার্ভারের ত্রুটি খুঁজুন। সময়সীমা অতিক্রম করার অর্থ, আবিষ্কার সম্পন্ন হয়নি;
  এটিকে সফল চালনা হিসেবে ধরবেন না বা নীরবে পুরোনো
  প্রোটোকল ব্যবহার করবেন না। stdio এখনও অনুপলব্ধ থাকলে, স্থানীয়
  [Streamable HTTP ধাপগুলো](#use-streamable-http) এর বদলে চেষ্টা করুন।
- যদি `--model` পরিবেশ ভেরিয়েবল অনুপস্থিত দেখায়, উপরে বর্ণিত তিনটি
  `AZURE_OPENAI_...` মান সেট করুন। ডিপ্লয়মেন্টে প্রবেশাধিকার পরীক্ষা করুন এবং
  সোর্স ফাইলে শংসাপত্র না রেখে প্রদানকারীর ত্রুটির বিবরণ দেখুন।

ফিরে যান [ল্যাব 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->