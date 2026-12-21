# TypeScript-এ বহু-রাউন্ড-ট্রিপ ইনপুট

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

টাইপযুক্ত elicitation helper, স্বাক্ষরিত state, স্পষ্ট user input এবং একটি পুনঃচেষ্টা শিখুন
নতুন ID-সহ। পড়ুন [পরিচয় ও replay-এর সীমানা](../../README.md#protect-continuation-state).

## পূর্বশর্ত ও সেটআপ

স্ট্যান্ডার্ড-লাইব্রেরি টেস্ট রানারের জন্য Node.js 26.14.0 এবং Python 3.13.17 ব্যবহার করুন।
এই ডিরেক্টরিতে:

```powershell
npm ci
npm run build
```

মডিউলার ক্লায়েন্ট/সার্ভার/কোর প্যাকেজগুলো 2.4.0-এ পিন করা আছে, Node adapter-টি
2.1.2-এ, Zod 4.6.7-এ এবং TypeScript 6.0.3-এ পিন করা আছে। মডিউলার SDK-এর ন্যূনতম সমর্থিত সংস্করণ
হলো 2.0.0; এই নমুনায় রিপোজিটরির নতুনতর লক্ষ্য সংস্করণটি ব্যবহার করা হয়েছে।

এই `cross-spawn` upstream 7.1.1 রিলিজের কমিটটি পিন করে
`f408280b07671b1c24d22c7282259016da80403a`, রিপোজিটরির রীতি অনুসরণ করে
প্যাচ করা Windows process-spawning dependency-এর জন্য। npm আর্কাইভের অখণ্ডতা যাচাই করে
lockfile-এর; TLS বাইপাস করার দরকার নেই।

## চালান

```powershell
npm run client
```

আশা করুন `input_required: original request has ended`। টাইপ করুন `brief` যখন
অনুরোধ করা হলে। কনটেন্ট অ্যারেতে রয়েছে `complete:` কনটেন্ট অ্যারেতে রয়েছে `brief note about MCP`.
আবার চালান `decline` অথবা `cancel`; কোনো নোট ছাড়া একটি error result আশা করুন।

HTTP-এর ক্ষেত্রে, এই সার্ভারটি চালু রাখুন:

```powershell
npm start -- --http
```

অন্য একটি টার্মিনালে:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

ইন্টারঅ্যাকশনটি একই। Ctrl+C দিয়ে সার্ভারটি বন্ধ করুন।

## যাচাই করুন

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

পাঁচটি টেস্ট পাস হবে এবং `preview_note` টুলটি। টেস্টগুলো নিজস্ব সার্ভার চালু ও বন্ধ করে।
নিজস্ব সার্ভার। Inspector discovery যাচাই করে; SDK client-এর টেস্টগুলো সম্পূর্ণ round trip পরীক্ষা করে। দেখুন
দেখুন [API-এর সোর্স ও প্রমাণ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->