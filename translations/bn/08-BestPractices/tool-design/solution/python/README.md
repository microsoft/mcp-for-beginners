# Python-এ টুল ডিজাইন

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এমন একটি অর্ডার ডেস্ক তৈরি করুন, যার টুলগুলোর মধ্যে একটি মডেল বেছে নিতে পারে এবং ক্লায়েন্ট সেগুলো
বিশ্বাস করার আগে যাচাই করতে পারে। আগে পড়ুন [পাঠের সারসংক্ষেপ](../../README.md) ।

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-এ/Linux-এ, সক্রিয় করুন `source .venv/bin/activate` এর পরিবর্তে।
`requirements.txt` MCP SDK 2.3.0-কে পিন করে, পাশাপাশি Pydantic এবং `jsonschema`
এটি যে সংস্করণগুলো নির্ধারণ করে, যাতে তৈরি হওয়া schema এবং এতে থাকা হ্যাশগুলো
`tool_pins.json` স্থিতিশীল থাকে।

## চালান

```powershell
python -W error demo.py
python pin_tools.py --check
```

ডেমোটি সংযোগ করে `server.py` এবং `untrusted_server.py` প্রক্রিয়ার মধ্যেই, এবং প্রিন্ট করে
একটি JSON প্রতিবেদন। এটির সঙ্গে তুলনা করুন [প্রত্যাশিত আউটপুট](../../README.md#run-the-lab).
পিন পরীক্ষা প্রিন্ট করে `All 4 tool definitions match their pins.` এবং প্রস্থান করে
কোড 0 দিয়ে। কোনো টুলের সংজ্ঞা বা টুলের ক্রম বদলে গেলে এটি কোড 1 দিয়ে প্রস্থান করে।

উদাহরণস্বরূপ, MCP Inspector দিয়ে stdio-তে অর্ডার ডেস্ক চালাতে, ব্যবহার করুন:

```powershell
python server.py
```

আপনি যদি কোনো টুলের নাম, শিরোনাম, বিবরণ, schema বা annotation পরিবর্তন করেন
ইচ্ছাকৃতভাবে, নতুন সংজ্ঞাটি পর্যালোচনা করুন, তারপর চালান `python pin_tools.py` পুনর্লিখতে
`tool_pins.json`.

## যাচাই করুন

```powershell
python -W error -m unittest -v test_tool_design
```

৩৭টি পরীক্ষা পাস হবে বলে আশা করুন। বেশিরভাগই সরাসরি প্রক্রিয়ার মধ্যেকার একটি সার্ভারে সংযোগ করে। একটি পরীক্ষা
চালু করে `server.py` একটি stdio সাবপ্রসেস হিসেবে দুবার, পরীক্ষা করতে যে টুলের তালিকাটি
পুনরায় চালুর পরও একই থাকে। নেটওয়ার্ক পরীক্ষাটি DNS lookup, loopback নয় এমন
socket connection এবং URL fetch আটকে রাখে, যখন এটি দূরবর্তী `$ref` মান পরীক্ষা করে।

আপনার কাছে যদি `pytest` ইনস্টল করা থাকে, তাহলে এটি একই পরীক্ষাসমষ্টি চালায়:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->