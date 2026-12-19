# .NET দিয়ে স্টেটলেস কোর

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

বাস্তব ডিসকভারি, প্রতি-অনুরোধের মেটাডেটা, স্পষ্ট হ্যান্ডেল এবং রেপ্লিকা-জুড়ে
অনুমোদন। পড়ুন [পাঠটি এবং শুধুমাত্র স্থানীয় পরিচয়-সংক্রান্ত সতর্কবার্তা](../../README.md)
HTTP মোড চালানোর আগে।

## পূর্বশর্ত ও সেটআপ

স্ট্যান্ডার্ড-লাইব্রেরি টেস্ট রানারের জন্য .NET SDK 10.0.404 এবং Python 3.13.17 ব্যবহার করুন।
এই ডিরেক্টরিতে:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` এবং `ModelContextProtocol.AspNetCore` নির্দিষ্ট করা আছে
2.4.1, লক্ষ্য করে `net10.0`। SDK-এর ন্যূনতম সমর্থিত সংস্করণ 2.0.0; এই নমুনায় ব্যবহৃত হয়েছে
রিপোজিটরির আরও নতুন টার্গেট। কম্পাইল করার সময় সতর্কবার্তাকে ত্রুটি হিসেবে গণ্য করা হয়।

## চালান

```powershell
dotnet run --no-build -- --client
```

আশা করুন `Discovered 2026-07-28`, উভয় টুলের নাম এবং একটি ফলাফল যাতে রয়েছে `guide`.
ক্লায়েন্টটি রিভিশন নির্দিষ্ট করে এবং লিগ্যাসি ফলব্যাক ছাড়াই বাস্তব ডিসকভারি সম্পাদন করে।

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন:

```powershell
dotnet run --no-build -- --http
```

অন্য একটি টার্মিনালে:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

একটি JSON ফলাফল আশা করুন, যাতে রয়েছে `guide`। পরীক্ষাগুলো যাচাই করে যে তৈরি করা এবং
চালিয়ে যাওয়া ভিন্ন রেপ্লিকা ব্যবহার করে। Ctrl+C দিয়ে সার্ভার বন্ধ করুন।

## যাচাই করুন

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

পাঁচটি পরীক্ষা সফল হবে এবং দুটি টুল তালিকাভুক্ত হবে বলে আশা করুন। পরীক্ষাগুলো তাদের
নিজস্ব সার্ভার চালু করে এবং বন্ধ করে। API-এর উৎস-তথ্য ও প্রমাণের সীমাবদ্ধতা রয়েছে [পাঠে](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->