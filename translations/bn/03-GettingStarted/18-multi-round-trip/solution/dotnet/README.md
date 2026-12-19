# .NET দিয়ে বহু-রাউন্ড-ট্রিপ ইনপুট

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

শিখুন `InputRequiredException`, সময়সীমাবদ্ধ সুরক্ষিত অবস্থা এবং একটি SDK
এমন একটি elicitation হ্যান্ডলার, যা ব্যবহারকারীর কাছ থেকে বাস্তব সিদ্ধান্ত জানতে চায়। পড়ুন
[পরিচয় এবং রিপ্লে-সংক্রান্ত সীমানা](../../README.md#protect-continuation-state).

## পূর্বশর্ত ও সেটআপ

স্ট্যান্ডার্ড-লাইব্রেরি টেস্ট রানারের জন্য .NET SDK 10.0.404 এবং Python 3.13.17 ব্যবহার করুন।
এই ডিরেক্টরিতে:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` এবং `ModelContextProtocol.AspNetCore` নির্দিষ্ট করা হয়েছে
2.4.1, লক্ষ্য করে `net10.0`। SDK-এর ন্যূনতম সমর্থিত সংস্করণ 2.0.0; এই নমুনায় ব্যবহার করা হয়েছে
রিপোজিটরির আরও নতুন লক্ষ্য সংস্করণ। কম্পাইলেশনে সতর্কতাকে ত্রুটি হিসেবে গণ্য করা হয়।

## চালান

```powershell
dotnet run --no-build -- --client
```

প্রত্যাশা করুন `input_required: original request has ended`। টাইপ করুন `brief` যখন
প্রম্পট করা হবে, তারপর প্রত্যাশা করুন `complete: brief note about MCP`এটি দিয়ে আবার চেষ্টা করুন `decline`
অথবা `cancel`; কোনো নোট আসার কথা নয়। SDK অবস্থা প্রতিধ্বনিত করে এবং কেবল তখনই আবার চেষ্টা করে, যখন
হ্যান্ডলার ব্যবহারকারীর সিদ্ধান্ত ফেরত দেয়।

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন:

```powershell
dotnet run --no-build -- --http
```

অন্য একটি টার্মিনালে:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

ইন্টারঅ্যাকশনটি একই। Ctrl+C দিয়ে সার্ভার থামান।

## যাচাই করুন

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

পাঁচটি পরীক্ষা পাস হবে এবং `preview_note` টুলটি। পরীক্ষাগুলো নিজেদের সার্ভার চালু ও বন্ধ করে।
নিজস্ব সার্ভার। Inspector আবিষ্কারের বিষয়টি যাচাই করে; SDK ক্লায়েন্ট পরীক্ষাগুলো সম্পূর্ণ রাউন্ড ট্রিপটি পরীক্ষা করে।
সম্পূর্ণ রাউন্ড ট্রিপ। দেখুন [API-এর উৎস এবং প্রমাণ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->