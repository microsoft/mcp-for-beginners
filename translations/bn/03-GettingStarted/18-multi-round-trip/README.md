# বহু-রাউন্ড-ট্রিপে ব্যবহারকারীর ইনপুট

এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

মূল টুল অনুরোধটি খোলা না রেখেই ব্যবহারকারীকে নোটের ধরন বেছে নিতে বলুন
খোলা। সার্ভার ফেরত দেয় `input_required`; ক্লায়েন্ট সিদ্ধান্তটি পায় এবং
নতুন অনুরোধ ID দিয়ে আবার চেষ্টা করে। টুলটি শুধু লেখার পূর্বরূপ দেখায়: এটি কোনো
মডেল কল করে না, ফাইল সংরক্ষণ করে না বা বাস্তব জগতের কোনো কাজ করে না।

## শেখার লক্ষ্য

- প্রতিটি অনুরোধের ক্লায়েন্ট সক্ষমতায় ফর্ম-ভিত্তিক এলিসিটেশন ঘোষণা করুন।
- চিনতে শিখুন `input_required`, `inputRequests`এবং সুরক্ষিত `requestState`.
- অপরিবর্তিত অবস্থাই প্রতিধ্বনিত করুন `inputResponses` এবং নতুন JSON-RPC ID ব্যবহার করুন।
- গ্রহণ, প্রত্যাখ্যান, বাতিল, ত্রুটিপূর্ণ উত্তর এবং মেয়াদোত্তীর্ণ অবস্থা সামলান।
- পুনরাবৃত্তি-প্রতিরোধের দাবি না করে বা ব্যবহারকারীর ইনপুটকে অনুমোদন হিসেবে
  বিবেচনা না করে ধারাবাহিক অনুরোধকে তার কলকারী ও আর্গুমেন্টের সঙ্গে বেঁধে রাখুন।
- এমন `resultType` যা আপনার ক্লায়েন্ট চেনে না, সেটিকে সম্পূর্ণ হিসেবে বিবেচনা না করে
  প্রত্যাখ্যান করুন।
- URL-মোড এলিসিটেশন দিয়ে একটি গোপন তথ্য সংগ্রহ করুন: সঠিক গন্তব্যটি দেখান, সম্মতি চান,
  আগে থেকে কখনো আনবেন না, এবং ফলাফলের জন্য মূল অনুরোধটি আবার পাঠান।

## পূর্বশর্ত

সম্পন্ন করুন [ক্লায়েন্টের পাঠটি](../02-client/README.md) এবং
[স্টেটলেস অনুরোধগুলো](../17-stateless-core/README.md)। একটি বাস্তবায়ন বেছে নিন:

| ভাষা | রানটাইম | নির্দিষ্ট SDK সংস্করণ | নির্দেশনা |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python সমাধান](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | মডিউলার প্যাকেজ 2.4.0; Node অ্যাডাপ্টার 2.1.2 | [TypeScript সমাধান](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` এবং ASP.NET Core ইন্টিগ্রেশন 2.4.1 | [C# সমাধান](solution/dotnet/README.md) |

কোনো ক্লাউড রিসোর্স বা মডেলের ক্রেডেনশিয়াল প্রয়োজন নেই। এগুলো রিপোজিটরির
নির্দিষ্ট সংস্করণ, সহায়তা প্রদানকারী সর্বপ্রথম সংস্করণ নয়; দেখুন
[সমর্থন-সীমার সারণি](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java-তে শুধু URL-মোড ক্লায়েন্ট রয়েছে; দেখুন
[সমতা অনুশীলন (Java)](#parity-exercise-java)। এখানে Rust বাস্তবায়িত হয়নি;
এর অনুপস্থিতি SDK-র কোনো বৈশিষ্ট্যগত সীমাবদ্ধতার প্রমাণ নয়।

## আদান-প্রদান চালান ও পর্যবেক্ষণ করুন

আপনার ভাষার README অনুসরণ করুন। ডিফল্টভাবে ক্লায়েন্ট একটি বাস্তব STDIO সার্ভার চালু করে।
HTTP-এর জন্য সার্ভারটি চালু করুন `--http`, তারপর ক্লায়েন্টে পাস করুন
`--url http://127.0.0.1:8018/mcp` ।

| ধাপ | প্রকৃত আচরণ |
| --- | --- |
| ইনপুটের আগে | ক্লায়েন্ট কল করে `preview_note` এর সঙ্গে `topic: "MCP"` এবং ফর্ম-এলিসিটেশন সক্ষমতার মেটাডেটা। |
| ইনপুট প্রয়োজন | সার্ভার সেই অনুরোধটি সম্পন্ন করে `resultType: "input_required"`দিয়ে, যা হলো একটি `style` ইনপুট অনুরোধ; এর পদ্ধতি `elicitation/create`এবং সুরক্ষিত ধারাবাহিকতার অবস্থা। |
| ব্যবহারকারীর সিদ্ধান্ত | ক্লায়েন্ট জিজ্ঞেস করে `brief`, `detailed`, `decline`, অথবা `cancel`। অচেনা ইনপুট অনুমোদন নয়। সার্ভার থেকে ক্লায়েন্টে কোনো অনুরোধ পাঠানো হয় না। |
| আবার চেষ্টা | ক্লায়েন্ট একই আর্গুমেন্টসহ একই টুলে, নতুন JSON-RPC ID দিয়ে, হুবহু `requestState`এবং `inputResponses.style`পুনরায় পাঠায়। সব প্রয়োজনীয় মেটাডেটা আবার পাঠানো হয়। |
| সম্পন্ন | সার্ভার অবস্থা ও উত্তর যাচাই করে, তারপর ফেরত দেয় `resultType: "complete"`। গ্রহণ করলে `brief` পাওয়া যায় `brief note about MCP`; প্রত্যাখ্যান/বা বাতিলে নোট ছাড়া একটি ত্রুটি ফলাফল পাওয়া যায়। |

Python ও TypeScript-এ দুটি কল স্পষ্টভাবে দেখানো হয়েছে। C# তার SDK-এর
এলিসিটেশন হ্যান্ডলার ও স্বয়ংক্রিয় পুনঃচেষ্টা ব্যবহার করে; ওয়্যার পরীক্ষাগুলো নতুন ID,
অপরিবর্তিত অবস্থা, আর্গুমেন্ট এবং ইনপুট উত্তর যাচাই করে, সেগুলো ধরে নেয় না।

ওই সক্ষমতা ছাড়া ফর্ম ইনপুট চাইলে ফেরত আসে `-32021`। Python ও C#
প্রতিটি টুল কলে এটি স্পষ্টভাবে পরীক্ষা করে। TypeScript-এর এলিসিটেশন সহায়কটি
ইনপুট অনুরোধ ফেরত দেওয়ার সময় এটি পরীক্ষা করে, যার মধ্যে অনুপস্থিত উত্তরের পর পুনরায় জিজ্ঞাসাও রয়েছে।
আগেই সম্পূর্ণ পূর্বরূপ ফেরত দিতে এলিসিটেশন প্রয়োজন হয় না। তিনটি SDK ক্লায়েন্টই
পুনঃচেষ্টা করার সময় ফর্ম সক্ষমতা ঘোষণা করতে থাকে।

### যাচাই করুন `resultType` কাজ করার আগে

মৌলিক [প্রোটোকল](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ফলাফলের জন্য তিনটি নিয়ম নির্ধারণ করে:

- একটি ফলাফলে **অবশ্যই** থাকতে হবে `resultType`। 2026-07-28 রিভিশনের সার্ভার যদি এটি
  বাদ দেয়, তবে সেটি একটি অবৈধ ফলাফল পাঠিয়েছে।
- এমন `resultType` মান যা ক্লায়েন্ট চেনে না **অবশ্যই** অবৈধ হিসেবে বিবেচনা করতে হবে। সমর্থিত সেটে রয়েছে মূল মানগুলো,
  এবং `complete` এর পাশাপাশি
  `input_required`সক্ষমতার মাধ্যমে ঘোষিত এক্সটেনশন থেকে আসা মানগুলো। এই ক্লায়েন্ট কোনোটি ঘোষণা করে না।
  ।
- ক্লায়েন্টদের **অবশ্যই** অনুপস্থিত `resultType` -কে `complete` শুধুমাত্র
  আগের প্রোটোকল রিভিশনের সার্ভারের সঙ্গে পশ্চাৎ-সামঞ্জস্যের জন্য বিবেচনা করতে হবে, যেগুলো
  এই ফিল্ড পাঠায় না।

2026-07-28 `resultType` সংযোগে Python SDK এমন টুল ফলাফল প্রত্যাখ্যান করে যাতে
নেই, কিন্তু অজানা স্ট্রিং যেমন `"mystery"`গ্রহণ করে। Python
ক্লায়েন্টগুলো এই ঘাটতি পূরণ করে একটি ছোট `known()` যাচাই দিয়ে, যা ফলাফল দেখানোর
পরিবর্তে ত্রুটি তোলে। `test_result_type.py` বাস্তব সার্ভারের বিরুদ্ধে উভয় ঘটনাই প্রমাণ করে।
।

## ধারাবাহিকতার অবস্থা সুরক্ষিত করুন

> [!WARNING]
> HTTP মোডে শিক্ষামূলক উদ্দেশ্যে সর্বজনীন পরিচয় ব্যবহার করা হয় `Bearer local-alice` এবং
> `Bearer local-bob`। এগুলো উৎপাদন-পর্যায়ের প্রমাণীকরণ নয়: অন্য কোনো স্থানীয়
> ব্যবহারকারী যেকোনো একটির ছদ্মবেশ নিতে পারে। লিসেনারগুলো শুধু loopback-এ bind করে, Host সীমিত করে,
> এবং ব্রাউজারের Origin হেডার প্রত্যাখ্যান করে। এগুলো উন্মুক্ত করবেন না বা টানেল করবেন না।

সার্ভার এই স্থানীয় সীমানায় পরিচয় নির্ধারণ করে, কখনোই `clientInfo`
বা টুল আর্গুমেন্ট থেকে নয়। STDIO-তে প্রসেস সীমানা ব্যবহার করা হয় এবং `local-process`.
উৎপাদন পরিবেশে স্বাধীনভাবে যাচাই করা ক্রেডেনশিয়াল ও প্রতিটি কলের জন্য
অনুমোদন প্রয়োজন।

| বাস্তবায়ন | অবস্থার সুরক্ষা |
| --- | --- |
| Python | `RequestStateSecurity` এলোমেলো প্রসেস-স্থানীয় কী, মেয়াদোত্তীর্ণ হওয়ার সময়সীমা, SDK অনুরোধ-বাঁধাই এবং কলকারী-বাঁধাই কলব্যাক ব্যবহার করে। |
| TypeScript | `createRequestStateCodec` এলোমেলো কী ও মেয়াদোত্তীর্ণ হওয়ার সময়সীমা ব্যবহার করে; স্বাক্ষরিত পদ্ধতি/কলকারী-বাঁধাইয়ের পাশাপাশি সুরক্ষিত টুল/টপিক মান পুনঃচেষ্টার সময় যাচাই করা হয়। টোকেনটি স্বাক্ষরিত, **এনক্রিপ্ট করা নয়**. |
| C# | ASP.NET Core-এর অস্থায়ী, সময়সীমাবদ্ধ ডেটা সুরক্ষা; পুনঃচেষ্টার সময় সুরক্ষিত কলকারী, পদ্ধতি, টুল ও টপিক যাচাই করা হয়। ব্যবহারকারীর প্রোফাইলে কোনো কী লেখা হয় না। |

অবস্থার মেয়াদ দশ মিনিট পর শেষ হয়। পরীক্ষায় `SAMPLE_STATE_TTL_SECONDS=1` -কে
সেট করে দীর্ঘ অপেক্ষা ছাড়াই মেয়াদোত্তীর্ণ হওয়ার ঘটনা পরীক্ষা করা হয়। পুনরায় চালু হলে সব বাস্তবায়নই তাদের কী হারায়।
বাস্তব বহু-ইনস্ট্যান্স স্থাপনার জন্য নিরাপদে ভাগ করা কী এবং একটি
সামঞ্জস্যপূর্ণ পরিচয়-সীমানা দরকার।

টোকেনগুলো ক্লায়েন্টের কাছে অস্বচ্ছ রাখুন এবং সেগুলোতে গোপন তথ্য রাখবেন না। অখণ্ডতা ও
মেয়াদোত্তীর্ণ হওয়া টোকেনকে একবার-ব্যবহারযোগ্য করে না। পরীক্ষায় ইচ্ছাকৃতভাবে একটি বৈধ
ধারাবাহিকতা পুনরায় ব্যবহার করে একই নিরীহ পূর্বরূপ পাওয়া হয়। পরিবর্তনকারী কোনো টুলের জন্য
স্থায়ী কলকারী-বাঁধা আইডেমপোটেন্সি বা লেনদেনভিত্তিক nonce গ্রহণ প্রয়োজন হবে।
ইনপুট যাচাই এবং ব্যবহারকারীর সম্মতি অনুমোদনের বিকল্প নয়।

## আচরণ যাচাই করুন

প্রতিটি ভাষা তার বাস্তব SDK সার্ভারের বিরুদ্ধে একই পাঁচটি পরীক্ষা চালায়। এগুলোতে রয়েছে
দুই পরিবহন পদ্ধতি, প্রকৃত SDK ক্লায়েন্ট, ঘোষিত সক্ষমতা, গ্রহণ/প্রত্যাখ্যান/
বাতিল, অবৈধ ধরন, অনুপস্থিত উত্তর, পরিবর্তন, কলকারীর/টপিক পরিবর্তন,
মেয়াদোত্তীর্ণ হওয়া এবং নিরাপদ পুনরায় ব্যবহার। ফরোয়ার্ডিং HTTP রেকর্ডার SDK ক্লায়েন্টের
নতুন পুনঃচেষ্টা ID এবং হুবহু অবস্থা প্রতিধ্বনি যাচাই করে। পরীক্ষায় নির্ধারিত উত্তর কেবল
পরীক্ষা-চালিত ক্লায়েন্টকেই দেওয়া হয়; স্বাভাবিক ক্লায়েন্ট ব্যবহারকারীর পছন্দের জন্য অপেক্ষা করে।

প্রতিটি সার্ভার শনাক্ত করতে এবং তালিকাভুক্ত করতে আধুনিক মোডে Inspector 2.18.0 ব্যবহার করুন `preview_note`.
রেকর্ড করা Inspector 2.17.0 পরীক্ষায় **টুল শনাক্তকরণ**, পরীক্ষা করা হয়েছিল, ইন্টারেক্টিভ MRTR
সম্পন্ন হওয়া নয়; সম্পূর্ণ ইনপুট আদান-প্রদানের জন্য SDK ক্লায়েন্ট বা পরীক্ষা ব্যবহার করুন।

HTTP পরীক্ষা শুরু হয় কেবল সার্ভার একটি বাস্তব `server/discover`
অনুরোধের জবাব দেওয়ার পর। শেয়ার করা `readiness.py` সহায়কটি সর্বোচ্চ ২০
সেকেন্ড পর্যন্ত বিরতি দিয়ে আবার চেষ্টা করে, তারপর শেষ ত্রুটিসহ ব্যর্থ হয়; তাই ধীর মেশিনে
মিথ্যা ব্যর্থতা ঘটে না। URL ছাপানোর আগেই সার্ভারগুলো লিসেন করা শুরু করে।

## ক্রেডেনশিয়াল প্রকাশ না করে ব্রাউজারে জিজ্ঞেস করুন

ফর্ম হলো যেন রিসেপশনিস্টের প্রশ্নের উত্তর মুখে দেওয়া: রিসেপশনিস্ট
আপনার উত্তর শোনেন এবং তা পৌঁছে দেন। URL মোড হলো রিসেপশনিস্ট আপনাকে
ব্যাংকের নিজস্ব একটি ব্যক্তিগত বুথ দেখিয়ে দেওয়ার মতো। আপনি
বুথে আপনার PIN লেখেন, আর রিসেপশনিস্ট কখনো তা শোনেন না। ফিরে এলে
রিসেপশনিস্ট আবার ব্যাংককে জিজ্ঞেস করেন, আর ব্যাংক জানায় আপনি কাজটি শেষ করেছেন কি না।

এই ল্যাবে রিসেপশনিস্ট হলো MCP ক্লায়েন্ট, বুথ হলো সার্ভারের হোস্ট করা একটি ছোট পৃষ্ঠা
এখানে `127.0.0.1`এবং আবার জিজ্ঞেস করা হলো মূল টুল
কলটি পুনরায় পাঠানো। `demo_forecast` কাল্পনিক পূর্বাভাস ফেরত দেওয়ার আগে টুলটির একটি কাল্পনিক API কী
প্রয়োজন। কীটি কখনো ক্লায়েন্ট, তার লগ বা মডেলের কাছে যায় না।
এই অংশটি শুধু Python-এ বাস্তবায়িত হয়েছে।

### ফর্ম মোড বা URL মোড বেছে নিন

| | ফর্ম মোড (`preview_note`) | URL মোড (`demo_forecast`) |
| --- | --- | --- |
| সার্ভার পাঠায় | `mode: "form"`, `message`এবং `requestedSchema` | `mode: "url"`, `message`এবং `url`; কোনো ফিল্ড নেই |
| ব্যক্তি উত্তর দেন | ক্লায়েন্টের নিজস্ব UI-তে | ব্রাউজারে, সার্ভারের পৃষ্ঠায় |
| ক্লায়েন্ট ফেরত দেয় | `accept` এর সঙ্গে `content`, `decline`অথবা `cancel` | `accept` (শুধু সম্মতি), `decline`অথবা `cancel`; কোনো বিষয়বস্তু নেই |
| উত্তরটি কে দেখে | ক্লায়েন্ট, তারপর সার্ভার | শুধু সার্ভার |
| যেখানে ব্যবহার করবেন | নোটের ধরন বেছে নেওয়ার মতো অসংবেদনশীল পছন্দ | পাসওয়ার্ড, API কী, অ্যাক্সেস টোকেন, পেমেন্ট ক্রেডেনশিয়াল |
| ক্লায়েন্টের সম্মতি | `elicitation.form` (একটি খালি `elicitation` অবজেক্টও ফর্ম বোঝায়) | `elicitation.url` |

> [!IMPORTANT]
> সার্ভারগুলো **কখনোই করা যাবে না** পাসওয়ার্ড, API কী, অ্যাক্সেস
> টোকেন বা পেমেন্ট ক্রেডেনশিয়াল চাইতে ফর্ম মোড ব্যবহার করতে, এবং **অবশ্যই** এসবের জন্য URL মোড ব্যবহার করতে হবে
> ([এলিসিটেশন: ব্যবহারকারীর সঙ্গে মিথস্ক্রিয়ার মডেল](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> ডেমোর জন্যও কখনো ফর্মে পাসওয়ার্ড ফিল্ড যোগ করবেন না।

### আদান-প্রদানটি অনুসরণ করুন

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **সম্মতি দিন.** ক্লায়েন্ট ঘোষণা করে
   `{"elicitation": {"form": {}, "url": {}}}` প্রতিটি অনুরোধের
   `_meta["io.modelcontextprotocol/clientCapabilities"]`এ। সার্ভারগুলো **কখনোই করা যাবে না**
   ক্লায়েন্ট যে মোড সমর্থন করে না তা পাঠাতে
   ([সক্ষমতা](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   না থাকলে `url`সার্ভার ত্রুটি ফেরত দেয় `-32021` দিয়ে
   `data.requiredCapabilities` এবং কোনো লিংক তৈরি করে না। ফর্মে বিকল্প ব্যবস্থা নেই,
   কারণ গোপন তথ্যের জন্য ফর্ম মোড ব্যবহার করা যায় না। যেকোনো
   পাস করলেই Python SDK উভয় মোড ঘোষণা করে, তাই `elicitation_callback`বাতিল করে `url_client.py` যেসব ফর্ম অনুরোধ এটি দেখায় না।
   ।
2. **অস্বচ্ছভাবে সম্পর্কিত করুন.** লিংকের শেষে থাকে এলোমেলো ৩২-অক্ষরের একটি ID। এতে
   কোনো ব্যবহারকারীর নাম, শহর বা কী থাকে না। সার্ভার নিজস্ব মেমরিতে মালিক ও মেয়াদোত্তীর্ণ হওয়ার সময় রাখে এবং একই ID
   -তে রাখে, যা `requestState`সিল করে দেয়, ফলে `MCPServer` ক্লায়েন্ট এটি পড়তে বা বদলাতে পারে না।
   ।
3. **সম্মতি চান.** ক্লায়েন্ট দেখায় কোন সার্ভার জিজ্ঞেস করছে, কারণটি,
   সম্পূর্ণ URL এবং হাইলাইট করা হোস্ট, পাশাপাশি Punycode,
   -এর আগে থাকা টেক্সট এবং `@`HTTPS-বিহীন পৃষ্ঠার জন্য সতর্কতা। কেবল `open` ব্রাউজার খোলে; অন্য যেকোনো
   উত্তর বাতিল হিসেবে গণ্য হয়। ক্লায়েন্ট কখনো URL বা এর মেটাডেটা সংগ্রহ করে না।
4. **বাইরে গিয়ে কাজটি সম্পন্ন করুন.** পৃষ্ঠাটি কী গ্রহণ করে কেবল সেই ব্যক্তির কাছ থেকে
   যিনি অনুরোধটি শুরু করেছেন, শুধু নিজস্ব origin থেকে এবং কেবল একবার।
5. **ফলাফলের জন্য আবার চেষ্টা করুন.** `accept` মানে “আমি সম্মতি দিয়েছি”, “আমি কাজটি শেষ করেছি” নয়।
   ক্লায়েন্ট মূল `tools/call` অনুরোধটি নতুন JSON-RPC ID দিয়ে,
   একই আর্গুমেন্ট, হুবহু `requestState`এবং `inputResponses.connect`.
   সার্ভার তার নিজস্ব স্টোর পরীক্ষা করে। পৃষ্ঠার কাজ শেষ না হলে সার্ভার
   আরেকটি `input_required` একই লিংকসহ ফেরত দেয়, এবং ক্লায়েন্ট
   আবার সম্মতি চায় না
   ([URL-মোড অনুরোধ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

রিভিশন 2026-07-28 সরিয়ে দিয়েছে `notifications/elicitation/complete` এবং
`elicitationId` ফিল্ড। ক্লায়েন্ট মূল
অনুরোধটি আবার পাঠিয়ে ফলাফল জানতে পারে, আর পুনঃচেষ্টা সম্পর্কিত করতে যে সার্ভারগুলোর প্রয়োজন, তারা নিজেদের শনাক্তকারী রাখে
`requestState` ([চেঞ্জলগের আইটেম ১১-তে](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
সম্পন্ন হওয়ার বিজ্ঞপ্তির জন্য অপেক্ষা করবেন না।

### URL-মোড ল্যাব চালান

এ `solution/python`-এ, যেখানে
[Python solution](solution/python/README.md) থেকে নেওয়া পরিবেশ সক্রিয় আছে:

```powershell
python -W error url_client.py
```

টাইপ করুন `open`। আপনার ডিফল্ট ব্রাউজারে পৃষ্ঠাটি খুলবে। এভাবে সাইন ইন করুন: `local-process`,
একটি কাল্পনিক কী লিখুন, যেমন `demo-key-12345` (৮–৬৪টি অক্ষর, সংখ্যা, হাইফেন বা
আন্ডারস্কোর)লিখে **Connect**. টার্মিনালে ফিরে Enter চাপুন।
প্রতিবার চালালে পোর্ট ও লিংক আইডি আলাদা হবে:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

কাজ শেষ হওয়ার আগে Enter চাপলে, আপনি দ্বিতীয় একটি
`input_required` লাইন দেখতে পাবেন এবং `The server says the browser step isn't finished yet.`
আবার চালিয়ে টাইপ করুন `decline` যাতে স্পষ্টভাবে ব্যর্থতার ফল দেখা যায়:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ব্যবহার করুন `--no-browser` ব্রাউজার খোলার বদলে URL প্রিন্ট করতে। HTTP-র জন্য,
চালান `python -W error url_server.py --http` একটি টার্মিনালে এবং
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` অন্যটিতে।
ক্লায়েন্ট পাঠায় `Bearer local-alice`, তাই পৃষ্ঠায় এভাবে সাইন ইন করুন: `local-alice`.
এই প্রশিক্ষণমূলক সাইন-ইনগুলো সর্বজনীন; বাস্তব পৃষ্ঠায় নিজস্ব সাইন-ইন থাকে, যেমন
একটি OpenID Connect সেশন।

### ল্যাবটি কীভাবে নিরাপত্তা নিয়মগুলো মেনে চলে

সব নিয়ম নেওয়া হয়েছে
[elicitation page](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
থেকে, যদি না অন্যভাবে উল্লেখ করা থাকে।

| নিয়ম | বাধ্যবাধকতা | এই ল্যাবে |
| --- | --- | --- |
| কোন সার্ভার তথ্য চাইছে তা দেখান | ক্লায়েন্ট **MUST** | প্রম্পটে সার্ভারের নাম ও পরিবহন-পদ্ধতি উল্লেখ থাকে। |
| প্রত্যাখ্যান ও বাতিল করার স্পষ্ট বিকল্প দিন | ক্লায়েন্ট **MUST** | `decline` এবং `cancel` প্রম্পটে; `cancel` অপেক্ষা করার সময়। |
| URL বা এর মেটাডেটা আগে থেকে আনবেন না | ক্লায়েন্ট **MUST NOT** | ক্লায়েন্ট কখনো পৃষ্ঠায় সংযোগ করে না; পরীক্ষায় পৃষ্ঠার প্রতিটি অনুরোধ গণনা করা হয়। |
| স্পষ্ট সম্মতি ছাড়া URL খুলবেন না | ক্লায়েন্ট **MUST NOT** | শুধু `open` ব্রাউজার চালু করে। |
| সম্মতি নেওয়ার আগে সম্পূর্ণ URL দেখান | ক্লায়েন্ট **MUST** | `Full URL:` লাইন, যেখানে ASCII-বহির্ভূত অক্ষরগুলো এস্কেপ করা থাকে। |
| ডোমেইনটি হাইলাইট করুন; Punycode সম্পর্কে সতর্ক করুন | ক্লায়েন্ট **SHOULD** | `Destination: >>> host <<<` এবং সতর্কবার্তা। |
| URL এমনভাবে খুলুন, যাতে ক্লায়েন্ট ও মডেল বিষয়বস্তু বা ইনপুট দেখতে না পারে | ক্লায়েন্ট **MUST** | সিস্টেম ব্রাউজার এটি খোলে; ক্লায়েন্ট কখনো পৃষ্ঠাটি পড়ে না। |
| URL-এ ব্যবহারকারীর কোনো ডেটা বা আগে থেকে প্রমাণীকৃত অ্যাক্সেস থাকবে না | সার্ভার **MUST NOT** | লিংকে শুধু একটি এলোমেলো আইডি থাকে; পৃষ্ঠায় তবুও সাইন ইন করতে হয়। |
| যে ব্যবহারকারী ধাপটি সম্পন্ন করেন, তিনিই ধাপটি শুরু করেছিলেন | সার্ভার **MUST** | পৃষ্ঠার সাইন-ইন অবশ্যই লিংক তৈরি করা আহ্বানকারীর সঙ্গে মিলতে হবে। |
| elicitation-কে ক্লায়েন্ট ও ব্যবহারকারীর পরিচয়ের সঙ্গে যুক্ত করুন | সার্ভার **MUST** | লিংক ও সিল করা `requestState` আহ্বানকারীর সঙ্গে যুক্ত থাকে। |
| পরিচয়পত্র ক্লায়েন্টের মধ্য দিয়ে যায় না; সার্ভার সেগুলো ক্লায়েন্টকে পাঠায় না | **MUST** ([OAuth flows বিভাগ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | টুলের ফলাফলে শুধু বলা হয় যে কীটি সার্ভারেই ছিল। |
| প্রত্যাখ্যান ও বাতিলের ঘটনা সামলান | সার্ভার **MUST** | সার্ভার লিংকটি বাতিল করে এবং একটি ত্রুটির ফল ফেরত দেয়। |
| ডেভেলপমেন্টের বাইরে HTTPS ব্যবহার করুন | সার্ভার **SHOULD** | Loopback HTTP শুধু এই ল্যাবের জন্য। |

এই পছন্দগুলো অনুশীলনের জন্য, প্রোটোকলের নিয়ম নয়: প্রতিটি লিংক একবার কাজ করে এবং
দশ মিনিট পর অনুরোধের অবস্থা মেয়াদোত্তীর্ণ হলে সেটিও মেয়াদোত্তীর্ণ হয়; পৃষ্ঠাটি যাচাই করে `Host`
এবং `Origin` এবং পাঠায় `no-store` এবং একটি সীমাবদ্ধ Content Security Policy।
URL মোড একটি তৃতীয়-পক্ষের পরিষেবায় সংযোগ করে; এটি MCP সার্ভারে সাইন-ইন নয়।
সার্ভারগুলো **MUST NOT** নিজেদের ব্যবহারকারীদের অনুমোদন করতে URL মোডের ওপর নির্ভর করবে।

### URL মোড যাচাই

এ `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

প্রত্যাশা করুন `Ran 27 tests` এবং `OK`। ইনজেক্ট করা কলব্যাকের মাধ্যমে পরীক্ষাগুলো ব্যবহারকারীর হয়ে উত্তর দেয় এবং স্থানীয় HTTP ক্লায়েন্ট দিয়ে ব্রাউজারের ভূমিকা পালন করে, তাই কোনো বাস্তব ব্রাউজার
খোলে না।
খোলে না।

| যা প্রমাণিত | পরীক্ষাগুলোতে `test_url_mode.py` যদি না অন্যভাবে উল্লেখ করা থাকে |
| --- | --- |
| স্থানীয়ভাবে চালু করতে সম্মতি | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| সঠিক গন্তব্য ও সম্মতি | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| আগাম আনা হয় না | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| অস্বচ্ছ সম্বন্ধ-স্থাপন | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| গোপন তথ্য ক্লায়েন্টের বাইরে থাকে | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ফলাফলের জন্য পুনরায় চেষ্টা; কোনো `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| ফর্ম বনাম URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| প্রত্যাখ্যানের ফল স্পষ্টভাবে ব্যর্থতা | `test_decline_discards_the_link_and_a_replay_starts_over` |
| একই ব্যবহারকারী শুরু ও শেষ করেন | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| অজানা `resultType` অবৈধ | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### সমতুল্যতা অনুশীলন (Java)

URL-মোড ক্লায়েন্টটিকে Java SDK-এর আধুনিক API-তে পোর্ট করুন
(`io.modelcontextprotocol.modern`)। একটি সম্পূর্ণ সমাধান আছে
[Java URL-mode client](solution/java/README.md)। এটি শুধু ক্লায়েন্ট; এটি কথা বলে
Python-এর সঙ্গে `url_server.py`.

1. প্রচার করুন `elicitation.url` প্রতিটি অনুরোধের ক্লায়েন্ট-সক্ষমতায়।
2. যখন কোনো টুল ফেরত দেয় `input_required` URL-মোড অনুরোধসহ, তখন প্রিন্ট করুন
   সার্ভারের নাম, সম্পূর্ণ URL ও হোস্ট; এরপর পড়ুন `open`, `decline`, অথবা
   `cancel`.
3. শুধু এরপরই URL খুলুন `open`, সঙ্গে `java.awt.Desktop.browse` অথবা
   এটি প্রিন্ট করুন। ক্লায়েন্ট থেকে URL-এ কোনো HTTP অনুরোধ পাঠাবেন না।
4. মূলটি পুনরায় চেষ্টা করুন `tools/call` নতুন অনুরোধ আইডি, একই
   আর্গুমেন্ট এবং হুবহু `requestState`সহ, এবং `inputResponses.connect`.
5. যেকোনোটি প্রত্যাখ্যান করুন `resultType` ছাড়া `complete` অথবা `input_required`.
6. এটিকে নির্দেশ করুন `url_server.py --http` এবং যাচাই করুন যে এটি একই
   `complete:` এবং `error: decline:` লাইন প্রিন্ট করে কি না, যা Python ক্লায়েন্টও প্রিন্ট করে।

সম্পূর্ণ সমাধানটিতে ৪টি JUnit পরীক্ষা আছে, এবং `parity_check.py` ৬টি পরিস্থিতি চালায়
যেগুলো Java ও Python-এর ট্রান্সক্রিপ্ট লাইন ধরে তুলনা করে। একটি ঘাটতি রয়ে গেছে:
Java SDK 2.2.0 এমন ফলাফল গ্রহণ করে যাতে `resultType` নেই `complete`হিসেবে, এমনকি
2026-07-28 সার্ভার থেকেও; একটি সমতুল্যতা পরীক্ষায় তা নথিভুক্ত আছে। বাস্তব ব্রাউজার খোলা
**যাচাই করা হয়নি**; স্বয়ংক্রিয় পরীক্ষাগুলো ব্যবহার করে `--no-browser`.

## এটি যেগুলোর বিকল্প

Elicitation-এ ব্যবহৃত হয় বর্তমান
[MRTR প্যাটার্ন](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
এটি অবচিত Sampling বা Roots পেলোডকে সুপারিশকৃত API-তে রূপান্তর করে না।
মডেল জেনারেশনের জন্য, বিদ্যমান
[সরাসরি-প্রোভাইডার ক্লায়েন্টগুলো](../03-llm-client/README.md) অথবা
[সরাসরি কোনো মডেল কল করুন (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
কনটেক্সটের জন্য, ব্যবহার করুন [অনুমোদিত নথির আর্গুমেন্ট](../17-stateless-core/README.md).
দেখুন [যেখানে পাঠ ৩.১৪ সরিয়েছে](../14-sampling/README.md) এবং
[অবচিত রেজিস্ট্রি](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## উৎসের প্রমাণপঞ্জি

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  এবং `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR নির্দেশিকা](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  এবং `packages/server/src/server/requestStateCodec.ts`
  ([উৎস](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  এবং `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([উৎস](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL মোডে ইনস্টল করা `mcp==2.3.0` টাইপগুলো `ElicitRequestURLParams` ব্যবহার করা হয়
  `InputRequiredResult` (`mcp_types/_types.py`)। ক্লায়েন্টের সক্ষমতা আসে
  থেকে `ClientSession` (`mcp/client/session.py`), যা ফর্ম ও URL
  মোড একসঙ্গে ঘোষণা করে, যখনই কোনো `elicitation_callback` সেট করা থাকে।
- স্পেসিফিকেশন: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [বহু রাউন্ড-ট্রিপ অনুরোধ (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` নিয়মাবলি](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  এবং [পরিবর্তন-লগ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

নথিভুক্ত চালানো ও সীমাবদ্ধতাগুলো রয়েছে [মাইগ্রেশন প্রতিবেদনে](../../working/mcp-2026-07-28-migration.md).
ফিরে যান [মডিউলের শেখার পথে](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->