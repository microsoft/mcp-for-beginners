# Python-এর ব্যবহারিক সার্ভার ও ক্লায়েন্ট

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython ব্যবহার করুন `3.13.17`, অফিসিয়াল `mcp` SDK `2.3.0`এবং pytest `9.2.0`.
এটি এর একটি বিকল্প [ব্যবহারিক বাস্তবায়ন পাঠ](../../README.md):
পাঠটি শেষ করতে ৬০–১২০ মিনিট সময় রাখুন; সেটআপ ও ডাউনলোডের সময় এতে অন্তর্ভুক্ত নয়। আপনার
Python চালানোর অভিজ্ঞতা থাকা উচিত এবং tools ও resources সম্পর্কে ধারণা থাকা উচিত।
আপনি ক্লায়েন্ট চালাবেন, একটি tool call অনুসরণ করবেন এবং একটি prompt-কে
model response থেকে আলাদা করে চিনবেন।
SDK হলো MCP অ্যাপ্লিকেশন তৈরির একটি লাইব্রেরি। একটি resource template
কয়েক ধরনের resource address বর্ণনা করে, যেমন `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) এই বৈশিষ্ট্যগুলো প্রকাশ করে:

| ধরন | নাম বা URI | উদ্দেশ্য |
| --- | --- | --- |
| Tool | `completion` | এর একটি অনুকরণ করা প্রতিক্রিয়া ফেরত দিন `demo-model` |
| Tool | `add` | দুটি পূর্ণসংখ্যা যোগ করুন |
| Resource | `models://` | স্থানীয় প্রদর্শনী মডেলটির বর্ণনা দিন |
| Resource template | `greeting://{name}` | ব্যক্তিগতকৃত শুভেচ্ছা ফেরত দিন |
| Prompt | `review_code` | কোড পর্যালোচনার prompt তৈরি করুন |

কোনো model provider-এর সঙ্গে যোগাযোগ করা হয় না। Temperature ও token-এর মানগুলো
দৃষ্টান্তমূলক ইনপুট, প্রকৃত model generation বা ব্যবহার হওয়ার প্রমাণ নয়।
Tokens হলো model-এর ব্যবহৃত পাঠ্যের অংশ; temperature সাধারণত প্রভাবিত করে
model-এর প্রতিক্রিয়ায় কতটা বৈচিত্র্য থাকবে। এই সিমুলেশনে কোনো সেটিংই পরিবর্তন আনে না।

## ইনস্টল ও চালানো

এই ডিরেক্টরি থেকে, লক্ষ্য Python interpreter ব্যবহার করে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) নিজস্ব server subprocess চালু করে এবং বন্ধ করে
একই Python interpreter ব্যবহার করে। আলাদা terminal-এ আরেকটি server চালু করবেন না।
এটি আবিষ্কৃত সংস্করণ, tool-এর নাম ও যোগফলসহ JSON প্রিন্ট করে `12`,
অনুকরণ করা completion, model-এর বর্ণনা, শুভেচ্ছা এবং পর্যালোচনার prompt।
উদাহরণস্বরূপ, খুঁজুন `"sum": "12"` এবং `"greeting": "Hello, MCP Explorer!"`.

সক্রিয়করণে বাধা এলে, চালান
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
তারপর `.\.venv\Scripts\python.exe client.py` সক্রিয় না করেই। নিচের পরীক্ষাগুলোর জন্য
একই interpreter ব্যবহার করুন। কোনো import ব্যর্থ হলে, client চালানো interpreter-এ
ইনস্টল সফল হয়েছে কি না পরীক্ষা করুন।

**Windows-এর সীমাবদ্ধতা:** Python দিয়ে পরীক্ষার সময় discovery শেষ হওয়ার আগেই সময়সীমা পেরিয়ে গিয়েছিল
`3.13.14` এবং `mcp` `2.3.0`। উপরের সেটিংটি client-এর buffering বন্ধ করে, কিন্তু
SDK ফরোয়ার্ড করে না `PYTHONUNBUFFERED` server subprocess-এ। সেই প্রক্রিয়ায় buffering বন্ধ করতে, স্পষ্টভাবে কনফিগার করুন
সেই প্রক্রিয়ার জন্য `env={"PYTHONUNBUFFERED": "1"}` এ
`StdioServerParameters` অথবা যোগ করুন `-u` Python-এর server script-এর আগে
arguments-এ। pagination-এর সময়সীমা অতিক্রমের সমস্যার নিশ্চিত সমাধান হিসেবে কোনোটিই যাচাই করা হয়নি।

অন্য একটি stdio client-কে server চালু করতে দিতে, কনফিগার করুন `python server.py`.
সরাসরি ওই command চালালে standard
ইনপুট/আউটপুট (stdio)-তে MCP বার্তার জন্য অপেক্ষা করে। Server-এর log যায় standard error-এ (stderr)-এ, কখনোই
standard output (stdout)-এ নয়; সেখানে protocol-এর বার্তা যায়। এই নমুনায় কোনো remote
listener বা OAuth নেই। OAuth হলো অ্যাক্সেস দেওয়ার একটি কাঠামো, যা
service-গুলোতে প্রবেশাধিকার দেয়।

## বর্তমান protocol-এ discovery বুঝুন

Discovery-এর মাধ্যমে client জানতে পারে server কী কী সমর্থন করে। client বেছে নেয়
`mode="2026-07-28"` যাতে নীরবে পুরোনো কোনো সংস্করণ ব্যবহার করতে না পারে। SDK
-তে `2.3.0`সংস্করণ বেছে নিলে স্থানীয় discovery
ফলাফলও আগে থেকে পূরণ হয়। শুধু `session.discover()` কল করলে server-কে না জিজ্ঞেস করেই সেই সংরক্ষিত ফলাফল ফেরত আসতে পারে। প্রকৃত server যাচাই করতে, client পাঠায়
এর পরে, প্রতিক্রিয়াটি যাচাই করে, প্রস্তাবিত সংস্করণ পরীক্ষা করে,
`session.send_discover`এবং তারপর সেই প্রতিক্রিয়া ব্যবহার করে।
এরপরের request-গুলোতে protocol-এর সংস্করণ ও client-এর metadata থাকে

পরবর্তী request-গুলোতে protocol-এর সংস্করণ ও client metadata থাকে,
যা client-কে শনাক্ত করে। এই আধুনিক প্রক্রিয়ায় কোনো `initialize` /
`notifications/initialized` বিনিময় নেই।

## পরীক্ষাগুলো চালান

```powershell
python -m pytest -q tests
```

পাঁচটি পরীক্ষা প্রকৃত SDK server চালু করে, প্রতিটি বৈশিষ্ট্য ব্যবহার করে, অসমর্থিত
model ও ত্রুটিপূর্ণ argument প্রত্যাখ্যান করে, নথিভুক্ত দুই client চালায়,
এবং raw stdio ফলাফলের metadata ও অসমর্থিত সংস্করণের ত্রুটি যাচাই করে।
পরীক্ষাসমষ্টিতে আরও রয়েছে
[pagination server ও client](../../pagination/README.md)—সব
পৃষ্ঠা, মেয়াদোত্তীর্ণ ও অবৈধ cursor এবং অনুপস্থিত resource-সহ।

## server পরীক্ষা করুন

অনুসরণ করুন [Inspector CLI সেটআপ](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

virtual environment সক্রিয় রাখুন, যাতে Inspector একই interpreter
ও ইনস্টল করা SDK চালু করে।

## যাচাই করে চালিয়ে যান

খুঁজুন `add` এ [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) এবং এর call [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
কেন `review_code` নিজেই কোড পর্যালোচনা নয়? এটি একটি prompt ফেরত দেয়; এটি
কোনো model-কে call করে না।

client server আবিষ্কার করে এবং এর tools, resources ও prompt ব্যবহার করে।
completion-এর প্রতিক্রিয়াটি অনুকরণ করা, কোনো model দিয়ে তৈরি নয়। ফিরে যান
এই [পাঠের অনুশীলনে](../../README.md#exercise) অথবা চেষ্টা করুন
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->