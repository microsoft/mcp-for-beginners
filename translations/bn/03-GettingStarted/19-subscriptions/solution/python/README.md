# Python-এ সাবস্ক্রিপশন

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

বোর্ডের পরিবর্তন শুনুন, প্রতিটি ইভেন্টে আবার ডেটা আনুন, এবং সার্ভার
স্ট্রিম বন্ধ করলে পুনরুদ্ধার করুন। পড়ুন [পাঠের সারসংক্ষেপ](../../README.md) আগে।

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux-এ সক্রিয় করুন `source .venv/bin/activate` এর বদলে।
একমাত্র পিন করা সংস্করণ হলো MCP SDK 2.3.0।

## চালান

```powershell
python -W error client.py
```

ক্লায়েন্টটি শুরু হয় `server.py` stdio-র মাধ্যমে, একটি সাবস্ক্রিপশনের
জীবনচক্র সম্পন্ন করে এবং একটি JSON প্রতিবেদন প্রিন্ট করে। এর সঙ্গে তুলনা করুন
[প্রত্যাশিত আউটপুট](../../README.md#run-the-lab).

## যাচাই করুন

```powershell
python -W error -m unittest -v test_subscriptions
```

১৪টি টেস্ট পাস হবে বলে প্রত্যাশা করুন। বেশিরভাগই সরাসরি একটি ইন-প্রসেস সার্ভারের সঙ্গে সংযোগ করে।
পরিবহন বিচ্ছিন্নতার টেস্টটি এর বদলে SDK-এর JSON-RPC ডিসপ্যাচারকে মেমরি
স্ট্রিমের ওপর চালায়, সমাপ্তির ফলাফল ছাড়াই সার্ভারের আউটপুট বন্ধ করে এবং একটি নতুন
এটি যাচাই করে `SubscriptionLost`, আবার শোনা, একটি নতুন স্ন্যাপশট
কোনো পরিবর্তন বাদ পড়ার পর, কোনো ইভেন্ট পুনরায় না পাঠানো এবং নতুন ইভেন্ট সরবরাহ করা।
পুনঃপ্রচেষ্টার টেস্টগুলো সার্ভারকে `recording_relay` থেকে
`wire_recorder.py`প্রথম `add_task` উত্তরটি বাদ দিয়ে, এবং
একটি `operation_key`. ডকুমেন্টেড-ক্লায়েন্ট টেস্টটি stdio ক্লায়েন্টকে একটি
সাবপ্রসেস হিসেবে চালায়, যার সঙ্গে `--record`এবং তারপর রেকর্ড করা ট্রেসটি পরীক্ষা করে।

## ওয়্যার ট্রেস রেকর্ড করুন

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

যেকোনো ভাষায় লেখা যেকোনো stdio সার্ভারের ট্রেস রেকর্ড করতে, এর
কমান্ডের সামনে রেকর্ডারটি বসান: `python wire_recorder.py --out trace.jsonl -- <server command>`.
দেখুন [listen stream-কে call stream থেকে আলাদা করে চিনুন](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->