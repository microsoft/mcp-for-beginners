# Python-এ স্টেটলেস কোর

এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ডিসকভারি, প্রতি-কলের মেটাডেটা, স্পষ্ট হ্যান্ডেল এবং একাধিক রেপ্লিকাজুড়ে
অনুমোদন শিখুন। পড়ুন [পাঠ এবং শুধু-স্থানীয় পরিচয়সংক্রান্ত সতর্কতা](../../README.md)
HTTP মোড চালানোর আগে।

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করে সক্রিয় করুন,
তারপর নির্দিষ্ট সংস্করণগুলো ইনস্টল করুন:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-এ/Linux-এ সক্রিয় করতে `source .venv/bin/activate` এর বদলে।
নির্দিষ্ট সংস্করণগুলো হলো MCP SDK 2.3.0, Uvicorn 0.54.0 এবং httpx2 2.17.0।
SDK-এর ন্যূনতম সমর্থিত সংস্করণ 2.0.0; রিপোজিটরির লক্ষ্য সংস্করণ 2.3.0।

## চালান

```powershell
python -W error client.py
```

যা প্রত্যাশিত তা হলো ডিসকভারি `2026-07-28`-এর, ইচ্ছাকৃতভাবে অসমর্থিত
সংস্করণ (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`-এর প্রত্যাখ্যান, এবং
`Documents: guide`উভয় STDIO কল রেপ্লিকা জানায় `stdio`.

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন:

```powershell
python -W error server.py --http
```

একই এনভায়রনমেন্ট ব্যবহার করে অন্য একটি টার্মিনালে:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

যা প্রত্যাশিত তা হলো তৈরি ও চালিয়ে যাওয়ার জন্য আলাদা রেপ্লিকা, সঙ্গে `Documents: guide`.
Ctrl+C দিয়ে সার্ভার বন্ধ করুন।

গেটওয়ে প্রতিক্রিয়ার খণ্ডগুলো সঙ্গে সঙ্গেই ফরোয়ার্ড করে, সাবস্ক্রিপশনের
স্বীকৃতিসহ। শুধু `subscriptions/listen` -এর কোনো রিড টাইমআউট নেই; সাধারণ
কলগুলোতে আপস্ট্রিম টাইমআউট পাঁচ সেকেন্ডই থাকে। ডাউনস্ট্রিম স্ট্রিম শেষ হলে এটি আপস্ট্রিম প্রতিক্রিয়া বন্ধ করে দেয়। দেখুন
পরিবর্তন [পাঠ 3.19](../../../19-subscriptions/README.md)
ঘটনা ও পুনরায় তালিকা চাওয়ার জন্য; এই উদাহরণের ক্যাটালগে কোনো পরিবর্তন হয় না।
স্পষ্ট সার্ভার সংস্করণটি প্রস্তাবিত প্রতিক্রিয়া পরিচয়
মেটাডেটা সরবরাহ করে। সেই পরিচয় কখনোই প্রশিক্ষণ-সংক্রান্ত শংসাপত্রের বিকল্প নয়।

## যাচাই করুন

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

যা প্রত্যাশিত তা হলো পাঁচটি পরীক্ষায় পাস এবং দুটি টুলের তালিকা। পরীক্ষাগুলো নিজেদের
সার্ভার চালু ও বন্ধ করে। API-এর উৎস-সংক্রান্ত তথ্য ও প্রমাণের সীমাবদ্ধতা রয়েছে [পাঠে](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->