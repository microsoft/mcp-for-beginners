# এন্টারপ্রাইজ অথ ল্যাব: TypeScript সমাধান

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই পোর্টটি ল্যাবের মূল চুক্তিটি একই প্রক্রিয়ায় চালায়, একই স্থানীয় ইস্যুকারী,
অডিয়েন্স এবং ক্লায়েন্ট ID-সহ, যেমন [Python সমাধান](../python/README.md)। এতে
কোনো MCP SDK লাগে না, কারণ এটি MCP ট্রান্সপোর্টের বদলে টোকেন ইস্যু করা ও যাচাই করার বিষয়টি কভার করে। প্রতিবার চালালে নতুন সাইনিং কী তৈরি হয়, তাই রিপোজিটরিতে কোনো
কী
থাকে না।

## পূর্বশর্ত

- Node.js 26.14.0
- ক্লাউড রিসোর্স, অ্যাকাউন্ট বা নেটওয়ার্ক অ্যাক্সেসের প্রয়োজন নেই

## চালান

এই ফোল্ডার থেকে চালান:

```powershell
npm ci
npm run build
npm test
```

যা আশা করা যায় `tests 13`, `pass 13`এবং `fail 0`। প্রতিটি পরিস্থিতির
টোকেনবিহীন সারাংশ প্রিন্ট করতে চালান `npm start`.

## পরীক্ষাগুলো কী প্রমাণ করে

প্রতিটি পরীক্ষা অডিট দিয়ে শেষ হয়, যা `src/audit.ts`-এ যাচাই করে প্রতিটি টোকেন
ইস্যু করা হয়েছে বা গ্রহণ করা হয়েছে কি না, এবং কোনো ফ্লো অ্যাক্সেসের পরিধি বাড়ালে ত্রুটি দেখায়। যে ফ্লো থেমে যাওয়ার কথা, সেটিতে কোনো টোকেন প্রতিক্রিয়া
বা টুলের ফলাফলও থাকে না।

| মানদণ্ড | পরীক্ষা |
| --- | --- |
| ID-JAG বিনিময়ে তিনটি স্বতন্ত্র অডিয়েন্স, এবং MCP সার্ভার একটি ID-JAG প্রত্যাখ্যান করে | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| ক্লায়েন্ট ক্রেডেনশিয়ালস টোকেনে কোনো ব্যবহারকারী সাবজেক্ট থাকে না এবং এটি ব্যবহারকারী-প্রতিনিধিত্বে চলা টুল কল করতে পারে না | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| ভুল অডিয়েন্সযুক্ত টোকেন প্রত্যাখ্যাত হয়, আর সঠিক অডিয়েন্সযুক্ত নিয়ন্ত্রণ টোকেনটি গ্রহণ করা হয় | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA বিজ্ঞাপিত না হলে ব্যবহারকারী-প্রতিনিধিত্বে ফিরে যাওয়া | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA বাধ্যতামূলক হলে অথবা বিকল্প ব্যবস্থা না থাকলে পরিচ্ছন্নভাবে ব্যর্থ হওয়া | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| একটি RFC 9207 `iss` অমিল হলে কোনো টোকেন অনুরোধ করার আগেই ক্লায়েন্ট থেমে যায় | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| রিফ্রেশ টোকেন প্রত্যাখ্যাত হলে একই স্কোপ নিয়ে পুনরায় অনুমোদন চাওয়া হয় | `handles a declined refresh token by re-authorizing with the same scopes` |
| কোনো `offline_access` অনুরোধ নয়, যদি AS সেটি তালিকাভুক্ত না করে | `doesn't ask for offline_access when the AS doesn't list it` |
| রিফ্রেশ কখনো স্কোপ যোগ করে না | `never lets a refresh add scopes` |
| SEP-2351 ক্রমে পাথযুক্ত মেটাডেটা URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ক্রেডেনশিয়াল ইস্যুকারী অনুযায়ী নির্ধারিত হয় | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE-সহ ব্যবহারকারী-প্রতিনিধিত্বে চলা, `resource`এবং স্টেপ-আপ | `user delegation steps up to notes:write and acts for Alice` |

আপনি যদি `iss` তুলনাটি `checkAuthorizationResponse` থেকে
`src/client.ts`সরিয়ে দেন, তাহলে দুটি RFC 9207 পরীক্ষা ব্যর্থ হবে।

## এই পোর্টে যা পুনরাবৃত্তি করা হয়নি

Python ল্যাবেও এগুলো কভার করা হয়েছে, কিন্তু এই পোর্টে নেই:

- ফিক্সচারের বিপরীতে MCP Python SDK অথ প্রোভাইডারগুলো
- সার্ভার সরানোর পর CIMD ও DCR নিবন্ধন, এবং DCR `application_type`
- ID-JAG দাবির লঙ্ঘন ও IdP গ্রুপ নীতির সারণিগুলো
- অমিলযুক্ত `Mcp-Method` অথবা `Mcp-Name` হেডার পাঠায় এমন একটি পরীক্ষা।
  রিসোর্স সার্ভার সেগুলো যাচাই করে, কিন্তু এই পোর্টের কোনো পরীক্ষাই অমিল পাঠায় না।
- ট্রান্সক্রিপ্ট ও README-এর সামঞ্জস্য যাচাই

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->