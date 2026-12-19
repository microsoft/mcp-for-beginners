# Python-এ এন্টারপ্রাইজ অথেনটিকেশন

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ব্যবহারকারী প্রতিনিধি, ক্লায়েন্ট ক্রেডেনশিয়ালস এক্সটেনশন এবং Enterprise-Managed
একটি স্থানীয় IdP, একটি স্থানীয় MCP authorization server এবং দুটি
স্থানীয় MCP server-এর বিপরীতে Authorization চালান। আগে পড়ুন [পাঠের সারসংক্ষেপ](../../README.md) ।

> [!CAUTION]
> এগুলো শেখানোর জন্য তৈরি নমুনা, উৎপাদন পরিবেশের কোড নয়। এগুলো
> মেমরিতে তৈরি অস্থায়ী ES256 কী দিয়ে টোকেনে স্বাক্ষর করে, একটি নির্দিষ্ট ঘড়ি ব্যবহার করে এবং
> "HTTP" অনুরোধগুলোকে ফাংশন কলের মাধ্যমে পাঠায়। এগুলো কোনো JWKS প্রকাশ করে না, কী ঘোরায় না,
> গোপন তথ্য নিরাপদে সংরক্ষণ করে না বা সকেট খোলে না। বাস্তব স্থাপনায় আপনার পরিচয় প্রদানকারী এবং
> MCP SDK-এর OAuth সমর্থন ব্যবহার করুন।

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-এ/Linux-এ সক্রিয় করতে ব্যবহার করুন `source .venv/bin/activate` এর পরিবর্তে।
একমাত্র নির্দিষ্ট সংস্করণ হলো MCP SDK 2.3.0। এটি PyJWT এবং `cryptography`ও ইনস্টল করে, যা
নমুনাগুলো টোকেনে স্বাক্ষর করতে ব্যবহার করে। pytest দিয়ে পরীক্ষা চালাতে, এটিও ইনস্টল করুন
`"pytest>=9.2.0,<10"`। স্ট্যান্ডার্ড লাইব্রেরির `unittest` রানারও কাজ করে।

## চালান

```powershell
python -W error demo.py
```

ডেমোটি আটটি পরিস্থিতি চালায় এবং একটি JSON প্রতিবেদন দেখায়। প্রতিবেদনে কখনো
টোকেন থাকে না। এর সঙ্গে তুলনা করুন
[প্রত্যাশিত আউটপুট](../../README.md#expected-output).

HTTP ট্রান্সক্রিপ্টগুলো আবার তৈরি করতে `../../transcripts`চালান:

```powershell
python -W error demo.py --write-transcripts
```

একটি পরীক্ষা সংরক্ষিত ট্রান্সক্রিপ্টগুলোর সঙ্গে নতুন আউটপুট তুলনা করে, তাই নমুনায় পরিবর্তন
করলেই সেগুলো আবার তৈরি করুন।

## যাচাই করুন

```powershell
python -W error -m pytest -q
```

অথবা, pytest ছাড়াই:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

৩৩টি পরীক্ষা পাস হবে বলে আশা করা যায়। এগুলোর কোনো নেটওয়ার্কের দরকার নেই: একটি পরীক্ষা সকেট নিষ্ক্রিয় করে
এবং প্রতিটি পরিস্থিতি চালায়। প্রতিটি পরীক্ষা শেষে একটি অডিট করা হয়, যা জারি করা বা
গৃহীত প্রতিটি টোকেনকে কনফিগারেশন থেকে নেওয়া সীমার সঙ্গে যাচাই করে। তাই কোনো ফ্লো
অ্যাক্সেস বাড়ালে, সেটি চালানো পরীক্ষায় ব্যর্থ হবে। দেখুন
[আচরণ যাচাই করুন](../../README.md#verify-the-behavior) কোন পরীক্ষাগুলো মেলানো হয়েছে
প্রতিটি মানদণ্ডের সঙ্গে।

## এই ডিরেক্টরিতে কী আছে

| ফাইল | এর কাজ |
| --- | --- |
| `idp.py` | Enterprise IdP। ব্যবহারকারীদের সাইন ইন করায়, তারপর একটি ID token-কে ID-JAG-এ রূপান্তর করে (RFC 8693) গ্রুপ নীতির অধীনে। |
| `authorization_server.py` | পাথযুক্ত issuer-সহ MCP authorization server। সমর্থন করে `authorization_code` PKCE-সহ `refresh_token`, `client_credentials`এবং ID-JAG-এর জন্য JWT bearer grant। কনফিগার না করা থাকলে refresh token প্রত্যাখ্যান করে। |
| `resource_server.py` | MCP server-এর HTTP স্তর। যাচাই করে `typ`, `iss`, `aud`scope এবং `Mcp-Method` ও `Mcp-Name` হেডার, এবং সুরক্ষিত রিসোর্সের মেটাডেটা পরিবেশন করে। |
| `discovery.py` | SEP-2351-এর ক্রমে মেটাডেটা URL তৈরি করে এবং মেটাডেটা যাচাই করে `issuer`. |
| `client.py` | তিনটি ক্লায়েন্ট: ব্যবহারকারী প্রতিনিধি, পরিষেবা এবং EMA এজেন্ট। এ ছাড়া RFC 9207 যাচাই, এক্সটেনশন আলোচনা, ফলব্যাক এবং issuer-ভিত্তিক ক্রেডেনশিয়াল। |
| `world.py` | পক্ষগুলোকে একটি ইন-মেমরি জগতে যুক্ত করে, হোস্ট ও পাথ অনুযায়ী অনুরোধ পাঠায় এবং নিজের মালিকানাধীন নয় এমন যেকোনো হোস্ট প্রত্যাখ্যান করে। |
| `tokens.py` | শুধু শেখানোর জন্য JWT স্বাক্ষর ও যাচাইয়ের সহায়ক উপকরণ। |
| `wire.py` | HTTP-আকৃতির ছোট অনুরোধ ও প্রতিক্রিয়ার ধরন। |
| `asgi.py` | ASGI অ্যাডাপ্টার, যাতে MCP SDK-এর OAuth provider-গুলো নমুনাগুলোকে একই প্রক্রিয়ার মধ্যে কল করতে পারে। |
| `demo.py` | পরিস্থিতিগুলো চালায়, প্রতিবেদন দেখায় এবং ট্রান্সক্রিপ্ট তৈরি করে। |
| `test_enterprise_auth.py` | পরীক্ষাগুলো। |

## নমুনার অন্য সেটিং চেষ্টা করুন

`world.build_world()` একবারে একটি বিষয় পরিবর্তন করার জন্য keyword argument গ্রহণ করে।
উদাহরণস্বরূপ, authorization server-এর মেটাডেটায় ID-JAG profile বন্ধ করুন
এবং EMA agent-কে একটি fallback client দিন। এই ডিরেক্টরি থেকে:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

প্রত্যাশিত আউটপুট:

```text
200 ['fallback:authorization_code']
```

ছাড়া `fallback=`এজেন্টটি `ExtensionUnavailable` কোনো টোকেন অনুরোধ পাঠানোর আগেই ত্রুটি ছুড়ে দেয়। পড়ুন
অন্য সেটিংগুলো সম্পর্কে `build_world` -এ `world.py` যেমন
এর মতো `metadata_location`, `issue_refresh_tokens`, `include_iss`এবং
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->