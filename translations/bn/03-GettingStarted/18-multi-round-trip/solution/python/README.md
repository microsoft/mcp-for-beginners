# Python-এ বহু-রাউন্ড-ট্রিপ ইনপুট

এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ফেরত দিতে শিখুন `input_required`, অবস্থা সুরক্ষিত রাখতে, ব্যবহারকারীর সিদ্ধান্ত নিতে এবং
সঠিক state echo-সহ পুনরায় চেষ্টা করতে। পাঠটির
[পরিচয় এবং replay-এর সীমানা পড়ুন](../../README.md#protect-continuation-state).

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-এ/Linux-এ `source .venv/bin/activate` এর পরিবর্তে ব্যবহার করে সক্রিয় করুন।
এখানে নির্দিষ্ট করা হয়েছে MCP SDK 2.3.0, Uvicorn 0.54.0 এবং httpx2 2.17.0।
SDK-র সমর্থনের সর্বনিম্ন সংস্করণ 2.0.0; এই নমুনায় রিপোজিটরির আরও নতুন লক্ষ্য সংস্করণটি ব্যবহার করা হয়েছে।

## চালান

```powershell
python -W error client.py
```

প্রত্যাশা করুন `input_required: original request has ended`. টাইপ করুন `brief` যখন
প্রম্পট করা হলে, তারপর প্রত্যাশা করুন `complete: brief note about MCP`দিয়ে পুনরাবৃত্তি করুন `decline`
অথবা `cancel`; কোনো নোট প্রত্যাশা করবেন না। ক্লায়েন্ট কখনো স্বয়ংক্রিয়ভাবে সম্মতি দেয় না।

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন:

```powershell
python -W error server.py --http
```

একই পরিবেশ ব্যবহার করে অন্য একটি টার্মিনালে:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ইন্টারঅ্যাকশন একই। Ctrl+C দিয়ে সার্ভারটি থামান।

## URL-মোডের ল্যাব চালান

`url_server.py` প্রকাশ করে `demo_forecast`যা নিজের তৈরি করা একটি API কী সংগ্রহ করে
নিজস্ব loopback পৃষ্ঠায়। `url_client.py` সঠিক URL দেখায়, এটি খোলার আগে জিজ্ঞাসা করে
ব্রাউজার খোলে, নিজে কখনো URL-টি আনে না এবং ফলাফলের জন্য মূল কলটি আবার চেষ্টা করে
ফলাফলের জন্য। প্রথমে
[পাঠটির ধাপে ধাপে নির্দেশিকা](../../README.md#ask-in-the-browser-without-exposing-credentials)
পড়ুন।

```powershell
python -W error url_client.py
```

টাইপ করুন `open`, পৃষ্ঠায় সাইন ইন করুন `local-process`, এমন একটি কী লিখুন, যেমন
`demo-key-12345`, তারপর টার্মিনালে Enter চাপুন। প্রত্যাশা করুন
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
টাইপ করুন `decline` এর পরিবর্তে দেখুন
`error: decline: the demo service isn't connected, so no forecast was fetched`.
যোগ করুন `--no-browser` ব্রাউজার না খুলে URL-টি প্রিন্ট করতে।

HTTP-এর জন্য, চালু রাখুন `python -W error url_server.py --http` চালু রেখে, তারপর চালান:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

পৃষ্ঠায় সাইন ইন করুন `local-alice`, এই ক্লায়েন্ট যে পরিচয় পাঠায়।

উভয় ক্লায়েন্টই এমন একটি `resultType` যা তারা চেনে না, সেটিকে
সম্পূর্ণ হিসেবে গণ্য না করে প্রত্যাখ্যান করে; দেখুন
[পদক্ষেপ নেওয়ার আগে resultType পরীক্ষা করুন](../../README.md#check-resulttype-before-you-act).

## যাচাই করুন

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

পাঁচটি প্রোটোকল পরীক্ষা পাস হবে বলে প্রত্যাশা করুন, `Ran 27 tests` সহ `OK` URL-মোডের জন্য
এবং `resultType` পরীক্ষাগুলোর জন্য, এবং `preview_note` টুলটি। পরীক্ষাগুলো চালু করে এবং বন্ধ করে
নিজস্ব সার্ভারগুলো এবং শুরু করার আগে প্রতিটি HTTP সার্ভারের সাড়া দেওয়ার জন্য অপেক্ষা করে।
Inspector আবিষ্কার পরীক্ষা করে; SDK ক্লায়েন্ট পরীক্ষাগুলো পুরো রাউন্ড ট্রিপ যাচাই করে।
দেখুন [API-র উৎস এবং প্রমাণ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->