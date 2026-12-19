# Java-তে URL-mode elicitation ক্লায়েন্ট

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এটি ...-এর একটি Java পোর্ট `url_client.py`, পাঠের ... ক্লায়েন্টটি
[URL-mode lab](../../README.md#run-the-url-mode-lab)। এটি শুধু আধুনিক
API (`io.modelcontextprotocol.modern`) অফিশিয়াল
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ব্যবহার করে এবং Python `url_server.py`-এর সঙ্গে যোগাযোগ করে। এই ল্যাবের জন্য কোনো Java সার্ভার নেই।

ক্লায়েন্টটি সার্ভারের নাম, সম্পূর্ণ URL এবং গন্তব্য হোস্ট দেখায়, তারপর
কিছু খোলার আগে অনুমতি চায়। এটি কখনো নিজে URL-এ অনুরোধ পাঠায় না, এবং
শুধু মূল `tools/call`.

## পূর্বশর্ত

- Temurin JDK 25 (25.0.5.1+2 দিয়ে যাচাই করা হয়েছে) এবং Maven 3.9.x।
- এর [Python সমাধানের](../python/README.md) পরিবেশ, যা চালায়
  `url_server.py` এবং সমতুল্যতা যাচাই।

## বিল্ড ও পরীক্ষা

এ `solution/java`:

```powershell
mvn -B -ntp verify
```

প্রত্যাশা করুন `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` এবং
`BUILD SUCCESS`। বিল্ডটি লিখবে `target/url-client.jar`.

## চালানো

STDIO-র মাধ্যমে, ক্লায়েন্টটি শুরু করে `../python/url_server.py` দিয়ে `python` থেকে
আপনার `PATH`। Python পরিবেশ সক্রিয় করুন, তারপর `solution/java`:

```powershell
java -jar target/url-client.jar
```

যোগ করুন `--python <path>` অন্য ইন্টারপ্রেটার ব্যবহার করতে, `--no-browser` দেখাতে
ব্রাউজার খোলার পরিবর্তে URL, অথবা `--city` শহর পরিবর্তন করতে।

টাইপ করুন `open`। আপনার ডিফল্ট ব্রাউজারে পৃষ্ঠাটি খুলবে। সাইন ইন করুন এভাবে `local-process`,
একটি কাল্পনিক কী লিখুন, যেমন `demo-key-12345`, এবং নির্বাচন করুন **Connect**. ফিরে যান
টার্মিনালে এবং Enter চাপুন।

HTTP-এর জন্য, সার্ভারটি চালু করুন `solution/python` পরিবেশ সক্রিয় রেখে:

```powershell
python -W error url_server.py --http
```

তারপর, অন্য একটি টার্মিনালে `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ক্লায়েন্ট পাঠায় `Bearer local-alice`, তাই পৃষ্ঠায় এভাবে সাইন ইন করুন `local-alice`.
এই রানটিতে ব্যবহার করা হয়েছিল `--no-browser`, এবং ব্রাউজারের
ধাপটি শেষ হওয়ার আগে একবার Enter চাপা হয়েছিল। প্রতিবার চালালে পোর্ট ও লিঙ্ক ID আলাদা হয়:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

সার্ভারটি পুনরায় চালু করুন, ক্লায়েন্ট আবার চালান, এবং টাইপ করুন `decline` স্পষ্টভাবে দেখতে
সফল নয় এমন ফলাফল:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python ক্লায়েন্টের সঙ্গে সমতুল্যতা যাচাই

Python পরিবেশ সক্রিয় রেখে, `solution/java`-এ, বিল্ডের পরে:

```powershell
python -W error parity_check.py
```

প্রত্যাশা করুন `Ran 6 tests` এবং `OK`। প্রতিটি পরিস্থিতি একটি নতুন `url_server.py`,
দিয়ে শুরু হয়, কারণ সার্ভারটি সংযুক্ত কী মনে রাখে। স্ক্রিপ্টটি ব্যক্তির
উত্তর টাইপ করে এবং ব্রাউজারের মতো কাজ করে: এটি পৃষ্ঠাটি লোড করে, তারপর
পৃষ্ঠাটির নিজস্ব `Origin`দিয়ে ফর্ম জমা দেয়। কোনো আসল ব্রাউজার খোলে না। পরীক্ষাগুলো প্রমাণ করে:

- `test_http_open_connect_and_retry`: পোর্ট ও লিঙ্ক ID আড়াল করার পর
  Java ও Python-এর প্রতিলিপি অভিন্ন। দুটিতেই সম্মতি, আগেভাগের একটি
  পুনঃচেষ্টা, ব্রাউজারের ধাপ, এবং তারপর `complete:`.
- `test_http_decline`: অভিন্ন প্রতিলিপি, যার শেষে আছে `error: decline:`.
- `test_http_unrecognized_answer_cancels`: অভিন্ন প্রতিলিপি; একটি
  অপরিচিত উত্তর বাতিল করে এবং কখনো ব্রাউজার খোলে না।
- `test_stdio_open_connect_and_retry`: STDIO-র মাধ্যমে অভিন্ন প্রতিলিপি, যেখানে
  দিয়ে `local-process` সাইন-ইন করা হয়।
- `test_unknown_result_type_is_invalid_not_complete`: একটি প্রক্সি
  চূড়ান্ত `resultType` -কে `mystery`-এ পরিবর্তন করে, এবং Java ক্লায়েন্ট ফলাফল
  দেখানোর বদলে ব্যর্থ হয়।
- `test_known_gap_absent_result_type_is_accepted_as_complete`: একটি প্রক্সি সরিয়ে দেয়
  চূড়ান্ত `resultType`-টি, এবং Java ক্লায়েন্ট ফলাফলটিকে সম্পূর্ণ বলে গ্রহণ করে।
  দেখুন [এখানে Java SDK কী করে, আর কী করে না](#what-the-java-sdk-does-and-doesnt-do-here).

-এর JUnit পরীক্ষাগুলো `UrlClientTest` URL পরিদর্শন, কন্ট্রোল
এবং দেখতে-একই অক্ষর এস্কেপ করা, সম্মতি এবং একই লিঙ্ক দুবার না খোলা যাচাই করে।

## অনুশীলনের ধাপ ও প্রমাণ

এগুলো পাঠের Java সমতুল্যতা অনুশীলনের ছয়টি ধাপ।

1. **প্রচার করুন `elicitation.url` প্রতিটি অনুরোধে.** ক্লায়েন্টটি শুধু নিবন্ধন করে
   একটি URL হ্যান্ডলার `ToolSpec.urlElicitation`দিয়ে, এবং SDK নিবন্ধিত হ্যান্ডলারগুলো থেকে প্রতিটি
   অনুরোধের ক্লায়েন্ট সক্ষমতা তৈরি করে। `url_server.py`
   ক্লায়েন্ট প্রত্যাখ্যান করে এমন অনুরোধ `elicitation.url` ছাড়া `-32021` একটি লিঙ্ক তৈরি করার
   আগে, তাই প্রথম কল এবং আগেভাগের পুনঃচেষ্টা—দুটিই এটি প্রমাণ করে।
2. **সার্ভার, সম্পূর্ণ URL ও হোস্ট দেখান, তারপর জিজ্ঞাসা করুন.** দেখুন
   `UrlModeUser.consent`; প্রতিলিপিগুলো Python ক্লায়েন্টের সঙ্গে মেলে।
3. **শুধু এরপর খুলুন `open`.** শুধু `open` কল করে `java.awt.Desktop.browse` (অথবা
   URL-টি দেখায় `--no-browser`)। ক্লায়েন্টের এমন কোনো কোডপথ নেই, যা পাঠায়
   URL-এ অনুরোধ। `onlyOpenStartsTheBrowser` সম্মতির নিয়মটি যাচাই করে।
4. **মূল কলটি পুনরায় চেষ্টা করুন.** প্রতিটি `callOnce()` একটি নতুন ID-সহ নতুন JSON-RPC অনুরোধ পাঠায়
   । পুনঃচেষ্টায় একই আর্গুমেন্ট, হুবহু একই `requestState`,
   এবং `inputResponses.connect`থাকে। সার্ভারটি সিল করা অবস্থা গ্রহণ করে, যা এটি
   কলকারী ও আর্গুমেন্টের সঙ্গে আবদ্ধ করে, এবং কাজ সম্পন্ন করে।
5. **অপরিচিত একটি `resultType`.** SDK এটি করে, যেমন
   `test_unknown_result_type_is_invalid_not_complete` দেখায়। অনুপস্থিত
   `resultType` একটি পরিচিত সীমাবদ্ধতা, যা পরের অংশে বর্ণনা করা হয়েছে।
6. **Python ক্লায়েন্টের মতো একই লাইন দেখান.** চারটি প্রতিলিপি পরীক্ষা
   সম্পূর্ণ আউটপুট তুলনা করে, যার মধ্যে `complete:` এবং `error: decline:` লাইনও রয়েছে।

## এখানে Java SDK কী করে, আর কী করে না

- **করে:** `ToolSpec.callOnce()` ফেরত দেয় হয় একটি `CallToolResult` নয়তো একটি
  `InputRequiredResult`; তাই ক্লায়েন্ট নিজেই রাউন্ডগুলো চালায় এবং প্রতিটি
  `input_required` লাইন দেখায়, Python ক্লায়েন্টের মতো। `call()` রাউন্ডগুলো চালাবে
  নিবন্ধিত হ্যান্ডলারের মাধ্যমে আপনার হয়ে; দেখুন
  [নিজে রাউন্ড চালানো](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **করে:** প্রতিটি অনুরোধে শুধু সেই elicitation mode-গুলোই ঘোষণা করা হয়, যার একটি
  হ্যান্ডলার আছে। এই ক্লায়েন্ট শুধু URL mode ঘোষণা করে। Python ক্লায়েন্ট form
  এবং URL—দুটিই ঘোষণা করে, কারণ এর SDK একটি callback-এর জন্য উভয়ই প্রচার করে।
- **করে না:** অনুপস্থিত একটি `resultType`প্রত্যাখ্যান করে। 2026-07-28 থেকে, একটি ফলাফলে
  থাকে `resultType`, এবং ক্লায়েন্ট অনুপস্থিত মানকে শুধু `complete` হিসেবে ধরে
  আগের সংস্করণের সার্ভারগুলোর জন্য। Java SDK 2.2.0 অনুপস্থিত মানকে সব সার্ভারের ক্ষেত্রে
  `complete` হিসেবে ডিকোড করে, আর ডিকোড করা রেকর্ডে বলা থাকে না যে মানটি
  অনুপস্থিত ছিল, তাই এই ক্লায়েন্ট যাচাইটি যোগ করতে পারে না। `url_client.py` এটিকে প্রত্যাখ্যান করে।
- **নকশাগতভাবে আলাদা:** টার্মিনালে ইনপুট শেষ হওয়াকে `cancel`.
  হিসেবে গণ্য করা হয়। Python ক্লায়েন্ট থেমে যায় `EOFError`.
- **নকশাগতভাবে আলাদা:** ক্লায়েন্টটি URL পার্স করে `java.net.URI`দিয়ে, যা
  Python-এর তুলনায় কঠোর `urlsplit`। পার্স করা যায় না এমন URL এটি বাতিল করে। `URI` এটি কাঁচা authority থেকে হোস্ট পড়ে, তাই নন-ASCII হোস্টের ক্ষেত্রেও
  Punycode সতর্কতা দেখায়।
  UNVERIFIED
- **বাস্তব ব্রাউজার খোলা:** দিয়ে। স্বয়ংক্রিয় `Desktop.browse`পরীক্ষাগুলো ব্যবহার করে
  , তাই কোনো ব্রাউজার চালু হয় না। `--no-browser`অন্তর্ভুক্ত নয়
- **Java URL-mode সার্ভার, form mode, Tasks এবং অন্যান্য:** এক্সটেনশন।
  সমর্থিত নয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->