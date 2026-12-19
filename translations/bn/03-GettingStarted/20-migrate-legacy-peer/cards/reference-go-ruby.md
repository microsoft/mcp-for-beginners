# Go ও Ruby-র তথ্যসূত্র নোট

> এই পাঠে লক্ষ্য রাখা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এগুলো তথ্যসূত্র নোট, কোনো ট্র্যাক নয়। কোর্সে Go বা Ruby-র
সমাধান নেই, তাই শেয়ার করা ট্রান্সক্রিপ্টের বিপরীতে চালানোর মতো কিছুই এখানে নেই। প্রতিটি
নোটে মাইগ্রেশন টিমের প্রায়ই করা একটি প্রশ্নের উত্তর দেওয়া হয়েছে, সঙ্গে এমন একটি রিলিজের লিংক
যেটি প্রশ্নটির উত্তর দেয়।

> [!NOTE]
> **যাচাই করা হয়নি:** এই ল্যাবের জন্য Go বা Ruby কোনোটিই ইনস্টল বা চালানো হয়নি। নিচের প্রতিটি
> বক্তব্য ট্যাগ করা সোর্স ও লিংক করা রিলিজ
> নোট থেকে উদ্ধৃত বা সেগুলোর ভাবানুবাদ।

## Go 1.9.0: স্টেটফুল HTTP নীরবে নিম্নতর সংস্করণে সমঝোতা করে

Go SDK 1.9.0 হলো বাগ-সংশোধন ও হার্ডেনিং রিলিজ। এর
[রিলিজ নোটে](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
বলা হয়েছে, “এটি কোনো নতুন প্রোটোকল রিভিশন যোগ করে না: `2026-07-28` এখনও সর্বশেষ সংস্করণ
SDK সেটিই সমঝোতা করে”। 2026-07-28-এর সমর্থন এসেছে
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
এবং ওই রিলিজে যাচাই করার সেটিংটির নাম উল্লেখ করা হয়েছে:

> স্ট্রিমেবল HTTP ট্রান্সপোর্ট প্রোটোকল সংস্করণে অনুরোধ গ্রহণ করে
> `2026-07-28` শুধু তখনই, যখন `StreamableHTTPOptions.Stateless = true`আপনি চাইলে
> HTTP-তে নতুন প্রোটোকলটি প্রকাশ করতে, সেট করুন `Stateless = true`; আর যদি চান
> স্টেটফুল সেশন বজায় রাখতে, তাহলে আপনার ক্লায়েন্টগুলো নেমে যাবে `2025-11-25`.

ফিল্ডটি হলো `Stateless bool` এতে `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0-এ L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
এর মন্তব্যে এটিকে সেশনবিহীন MCP-এর সঙ্গে যুক্ত করা হয়েছে
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
স্টেটলেস মোডে, হ্যান্ডলার কেবল `POST`গ্রহণ করে, আর `GET` এবং `DELETE` পায়
`405 Method Not Allowed` (L157, L414-423).

**এই ল্যাবের জন্য এটি কেন গুরুত্বপূর্ণ.** একটি স্টেটফুল Go সার্ভার আধুনিক
ক্লায়েন্টকে ব্যর্থ করে না। এটি উত্তর দেয়, আর ক্লায়েন্ট 2025-11-25 সংস্করণে এসে পৌঁছায়। Python SDK 2.3.0-তেও এমন একটি মন্তব্য
আছে: এমন একটি সার্ভার, যা উত্তর দেয় `server/discover` কিন্তু
কোনো আধুনিক সংস্করণের ঘোষণা দেয় না (“go-sdk-এর স্টেটফুল স্ট্রিমেবল ডিফল্ট এমনটাই
করে”) পায় `initialize` ফলব্যাক (`mcp/client/_probe.py` L104-111). এটাই
এই ল্যাবের গার্ড যে নীরব ডাউনগ্রেডটি `require_modern()` ধরে ফেলে। আপনি যদি
Go HTTP সার্ভার মাইগ্রেট করেন, সেট করুন `Stateless = true` এবং শুধু বিল্ড নয়, একটি ট্রেসও পরীক্ষা করুন।
।

## Ruby 1.13.0: একাধিক প্রসেসের জন্য একটি সাবস্ক্রিপশন বাস

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
একটি প্লাগযোগ্য সাবস্ক্রিপশন বাস যোগ করেছে
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). এটি যে
সমস্যার সমাধান করে, সেটি স্কেলিং-সংক্রান্ত: একটি `subscriptions/listen` স্ট্রিম সেই প্রসেসেই থাকে
যেটি এটি গ্রহণ করেছে, তাই অন্য কোনো ওয়ার্কার বা রেপ্লিকা থেকে প্রকাশিত পরিবর্তন কখনোই সেটিতে
পৌঁছাত না। PR-এ এটিকে “আধুনিক লাইফসাইকেলে আন্তঃপ্রসেস স্টেটের
একমাত্র অবশিষ্ট অংশ” বলা হয়েছে।

- Streamable HTTP ট্রান্সপোর্টে একটি বাস দিন, সঙ্গে `subscription_bus:`
  কিওয়ার্ডটি
  ([`streamable_http_transport.rb` v1.13.0-এ L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  এটিকে সাড়া দিতে হবে `publish` এবং `subscribe`; না হলে ট্রান্সপোর্টটি ত্রুটি ছুড়ে দেয়
  `ArgumentError` (L380-382).
- ডিফল্টটি `MCP::Server::SubscriptionBus` প্রসেসের অভ্যন্তরীণ
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- তে [সাবস্ক্রিপশন গাইড](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-ভিত্তিক একটি বাসের খসড়া দেখায়। SDK-এর সঙ্গে কোনো ব্রোকার অ্যাডাপ্টার দেওয়া হয় না।

**Python-এর সঙ্গে তুলনা করুন.** এর
[সাবস্ক্রিপশন পাঠে](../../19-subscriptions/README.md) Python-এর
`InMemorySubscriptionBus` ব্যবহার করা হয়েছে এবং বলা হয়েছে, লোড ব্যালান্সারের পেছনের রেপ্লিকাগুলোর প্রয়োজন
একটি `SubscriptionBus` শেয়ার্ড পাবলিশ-সাবস্ক্রাইব সার্ভিস-ভিত্তিক। Ruby PR-এ
বলা হয়েছে, Python-এর `SubscriptionBus` ও TypeScript-এর
`ServerEventBus`একই সংযোগবিন্দু এখানে আনা হয়েছে। তিনটির ক্ষেত্রেই নকশার প্রশ্নটি একই: কোন
প্রসেসে স্ট্রিমটি থাকে, আর অন্য কোথাও করা পরিবর্তন কীভাবে সেটিতে পৌঁছায়?

## টিয়ার কোনো ফিচারের প্রতিশ্রুতি নয়

তে থাকা [SDK তালিকা](https://modelcontextprotocol.io/docs/sdk)অনুযায়ী, Go ও Ruby
দুটিই Tier 1। [SDK টিয়ারস পেজে](https://modelcontextprotocol.io/community/sdk-tiers)
বলা হয়েছে, Tasks-এর মতো প্রোটোকল এক্সটেনশন “কোনো টিয়ারের জন্য আবশ্যক নয়”। আপনার প্রয়োজনীয় ফিচারের জন্য
প্রতিটি রিলিজের নোট দেখে নিন।

ফিরে যান [পাঠের সারসংক্ষেপে](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->