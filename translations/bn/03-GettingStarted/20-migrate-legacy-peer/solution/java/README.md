# Java-তে পুরোনো-পিয়ার অনুশীলন

> এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এটি পাঠের পুরোনো-পিয়ার/আধুনিক-পিয়ার অনুশীলনের Java সংস্করণ। আপনি
অফিশিয়াল
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
একই স্থির করা পিয়ারগুলোর সঙ্গে যুক্ত করবেন, যেগুলো [Python সমাধান](../python/README.md) ব্যবহার করে,
তারপর ওয়্যার থেকে প্রমাণ করবেন কোন প্রোটোকল রিভিশন চলেছে। এতে মূল বৈশিষ্ট্যগুলো
শুধুই রয়েছে। Java-র জন্য কোনো এক্সটেনশন অনুশীলন নেই।

Java SDK 2.2.0-তে স্বয়ংক্রিয় ফলব্যাক নেই। এর আধুনিক ক্লায়েন্ট
(`io.modelcontextprotocol.modern.client`) শুধু 2026-07-28-এ কথা বলে এবং কখনো
পাঠায় `initialize`। এর লিগ্যাসি ক্লায়েন্ট (`io.modelcontextprotocol.client`)
2025-এর রিভিশনগুলোতে কথা বলে এবং সব সময় শুরু করে `initialize`দিয়ে। কোনোটিই
অন্যটিতে স্যুইচ করে না। তাই এই সমাধানে ডাউনগ্রেডকে স্পষ্টভাবে
ঐচ্ছিক রাখা হয়েছে, এবং পরীক্ষাগুলো দেখায় যে 2026-07-28 আবশ্যক এমন ক্লায়েন্ট
পুরোনো পিয়ারে নীরবে 2025-11-25 চালানোর বদলে স্পষ্টভাবে ব্যর্থ হয়।

আগে পড়ুন [পাঠটি](../../README.md) এবং
[Java মাইগ্রেশন কার্ডটি](../../cards/java.md) । এগুলো সেই নিয়মগুলো ব্যাখ্যা করে, যেগুলো এই
স্যুট পরীক্ষা করে।

## পূর্বশর্ত

- Temurin JDK 25 (25.0.5.1+2 দিয়ে যাচাই করা হয়েছে) এবং Maven 3.9.x (যাচাই করা হয়েছে
  3.9.11).
- আপনার সিস্টেমে Python 3.10 বা পরবর্তী সংস্করণ `PATH` হিসেবে `python`। পিয়ারগুলো শুধু
  Python-এর স্ট্যান্ডার্ড লাইব্রেরি ব্যবহার করে, তাই সেগুলোর জন্য আপনাকে কিছু ইনস্টল করতে হবে না। আপনার
  ইন্টারপ্রেটারের নাম অন্য হলে, সেট করুন `PYTHON` এনভায়রনমেন্ট ভেরিয়েবলটি, যেমন
  উদাহরণস্বরূপ `$env:PYTHON = "python3"`.

প্রকল্পে নির্দিষ্ট করা আছে `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
লগের জন্য 2.0.20 এবং JUnit 6.1.3।

## পরীক্ষাগুলো চালান

এই ফোল্ডার থেকে:

```powershell
mvn -B -ntp verify
```

যা প্রত্যাশিত `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` এবং
`BUILD SUCCESS` প্রায় 20 সেকেন্ডের মধ্যে। প্রতিটি পরীক্ষা নিজের পিয়ার প্রসেস চালু করে
এবং পরীক্ষা শেষ হলে সেটি বন্ধ করে। একটি ক্লাস চালাতে যোগ করুন
`-Dtest=SilentDowngradeTest`.

চালানোর সময় ইচ্ছাকৃতভাবে SDK-র কিছু লগ লাইনও দেখায়। এগুলো প্রত্যাশিত:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: একটি লিগ্যাসি পিয়ার প্রোবের উত্তর দিয়েছে `{}`.
- `Ignoring a malformed message from the server` এবং
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  গারবেজ পিয়ার, প্রথমে আধুনিক এবং পরে লিগ্যাসি ট্রান্সপোর্টের চোখে যেমনটি দেখা গেছে।
- `Tool call result validation failed`: লিগ্যাসি ক্লায়েন্ট প্রত্যাখ্যান করছে
  `--bad-output`.
- `MCP server process failed with code 1`: Windows এই এক্সিট কোডটি জানায়
  যখন লিগ্যাসি ক্লায়েন্ট কোনো পিয়ার থামায়।

## স্যুটটি কীভাবে কাজ করে

স্যুটে MCP সার্ভার নেই। পরীক্ষাগুলো Python পিয়ারগুলো চালু করে
থেকে `../python` দিয়ে `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| পিয়ার | এটি কী |
| --- | --- |
| `auth_error_peer.py` | একটি কঠোর 2026-07-28 stdio সার্ভার। `get_forecast` এটি চায় `WEATHER_TOKEN=let-me-in`, নইলে এটি ফেরত দেয় `-32010`। এটি উত্তর দেয় `initialize` দিয়ে `-32022`। টোকেনসহ এটিই আধুনিক পিয়ার। |
| `legacy_peer.py` | একটি স্থির 2025-11-25 stdio সার্ভার। `--discover-error` এটি কীভাবে উত্তর দেবে তা বেছে নেয় `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, অথবা নীরব থাকে। |
| `broken_peer.py` | একটি মৃত পিয়ার, যা নীরব থাকে অথবা গারবেজ লেখে। |
| `http_peer.py` | একটি স্থির 2025-11-25 Streamable HTTP সার্ভার, যা উত্তর দেয় `server/discover` 400, 401 বা 403 দিয়ে। |
<!-- markdownlint-enable MD013 -->

এর ক্লাসগুলো `src/main/java/com/microsoft/mcp/sample/migration` ল্যাবের কাজ
করে:

- `Negotiator` হলো সংযোগ নীতি। এটি `server/discover`
  আধুনিক ক্লায়েন্টের মাধ্যমে প্রোব করে এবং উত্তরের ভিত্তিতে যুগ নির্ধারণ করে। এটি
  শুধু তখনই লিগ্যাসি ক্লায়েন্টে `Options.allowLegacy()` ফিরে যায়, যখন
  `Options.strict()` কখনো ফলব্যাক করে না।
- `RecordingTransport` এবং `RecordingLegacyTransport` SDK-র নিজস্ব
  ট্রান্সপোর্ট মোড়ক দিয়ে প্রতিটি JSON-RPC বার্তা একটি `WireTrace`.
- `RevisionProof.prove()` ট্রেস থেকেই নির্ধারণ করে কোন রিভিশন চলেছে।
  `requireModern()` নিক্ষেপ করে `SilentDowngrade` যদি না ট্রেসে একটি
  সফল `server/discover` এবং পরবর্তী প্রতিটি অনুরোধে `2026-07-28`
  থাকার প্রমাণ থাকে `_meta`। CI গার্ড হিসেবে এটি ব্যবহার করুন।
- `Exercise.tryTool()` এবং `tryResources()` ফেরত দেয় একটি `Outcome`:
  `unsupported` যখন পিয়ার কোনো সক্ষমতা ঘোষণা করে না বা কোনো টুলের তালিকা দেয় না
  (কোনো কিছু পাঠানো হয় না), `failed` যখন কোনো অনুরোধ পাঠানো হয়েছে এবং ব্যর্থ হয়েছে, অথবা `ok`.
- `NegotiationException` নীতির প্রতিটি ফলাফলের জন্য একটি করে সাবক্লাস আছে:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, এবং `SilentDowngrade`। পরীক্ষাগুলো শুধু
  কিছু একটা ব্যর্থ হয়েছে কি না নয়, বরং ধরনটি যাচাই করে।

### ওয়্যার কীভাবে রেকর্ড করা হয়

দুই SDK ক্লায়েন্টই এমন একটি ট্রান্সপোর্ট নেয় যা আপনি তৈরি করে সরবরাহ করেন। আধুনিক ক্লায়েন্টের
`McpClientTransport` একটি মেথড আছে, `exchange()`তাই `RecordingTransport`
অনুরোধটি আসল ট্রান্সপোর্টে পাঠানোর আগে প্রতিটি অনুরোধ রেকর্ড করে, এবং
ফিরে আসা প্রতিটি বার্তা রেকর্ড করে। `RecordingLegacyTransport` লিগ্যাসি ক্লায়েন্টের ক্ষেত্রেও
একই কাজ করে `sendMessage()` এবং `connect()` মেথডগুলোর জন্য।

ক্লায়েন্টের পাঠানো প্রতিটি বার্তা এই মোড়কের মধ্য দিয়ে যায়, তাই পাঠানো
মেথডের তালিকা সম্পূর্ণ। কোনো পরীক্ষা যখন নিশ্চিত করে যে ক্লায়েন্ট ঠিক
`server/discover`, `tools/list`, এবং `tools/call`পাঠিয়েছে, তখন তা প্রমাণ করে যে কোনো
`initialize` পাঠানো হয়নি। পিয়ারকে সহযোগিতা করতে হয় না।

## প্রতিটি পরীক্ষা কী প্রমাণ করে

পরীক্ষার নাম দেখানো হয়েছে `Class.method`হিসেবে। প্রতিটি ক্লাস Python ক্লাসটির
সঙ্গে [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) যার নামের শেষে আছে
`Tests` এর বদলে `Test`। উদাহরণস্বরূপ, `StdioCompatibilityTest` এর প্রতিরূপ
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| পরীক্ষা | এটি কী প্রমাণ করে | নিয়ম |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | আধুনিক পিয়ারের বিপরীতে, একটি কঠোর ক্লায়েন্ট সমঝোতা করে `2026-07-28`। ক্লায়েন্ট ঠিক `server/discover`, `tools/list`, `tools/call`পাঠায়, তাই কোনো `initialize`. `structuredContent` এর সঙ্গে মেলে `outputSchema`, এবং `requireModern()` উত্তীর্ণ হয়। | একটি দুই-যুগ সমর্থনকারী ক্লায়েন্ট "**উচিত** দিয়ে প্রোব করা `server/discover` অন্য কোনো অনুরোধ পাঠানোর আগে ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | একটি `-32022` যা তালিকাভুক্ত করে `2026-07-28` SDK-কে আবার চেষ্টা করায় `server/discover` একবার। ফলাফল আধুনিক হয়, কোনো ফলব্যাক ছাড়াই—লিগ্যাসি অনুমোদিত থাকলেও। একটি স্টাব ট্রান্সপোর্ট ব্যবহার করে। | ক্লায়েন্টের **উচিত** থেকে পারস্পরিকভাবে সমর্থিত সংস্করণ বেছে নেওয়া `supported` তালিকাটি এবং অনুরোধটি আবার চেষ্টা করা ([ভার্সনিং](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | একটি `-32022` যা শুধু তালিকাভুক্ত করে `2099-01-01` নিক্ষেপ করে `NoMutualVersion`, লিগ্যাসি অনুমোদিত থাকলেও। একটি স্টাব ব্যবহার করে। | ভার্সনিং: “কোনো সামঞ্জস্যপূর্ণ সংস্করণ না থাকলে ব্যবহারকারীর কাছে ত্রুটি দেখান”; stdio: “ **না** এতে ফলব্যাক করুন `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` এবং `-32021` নিক্ষেপ করুন `ModernPeer`। একটি স্টাব ব্যবহার করে। | “একটি স্বীকৃত আধুনিক JSON-RPC ত্রুটি ... একটি আধুনিক সার্ভার শনাক্ত করে” ([ভার্সনিং](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, এবং `{}` সবগুলোই ফলব্যাক করে `initialize` -এ `2025-11-25` যখন লিগ্যাসি অনুমোদিত থাকে। ট্রেসটি `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, এবং `requireModern()` এটিকে প্রত্যাখ্যান করে `legacy`. | “ফলব্যাক **অবশ্যই নয়** কোনো একটি নির্দিষ্ট ত্রুটি কোডের ওপর নির্ভরশীল” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-সেকেন্ডের প্রোব টাইমআউটের মধ্যে উত্তর না এলে অনুমোদিত অবস্থায় ফলব্যাক হয়। একটি কঠোর ক্লায়েন্ট নিক্ষেপ করে `DowngradeRefused` (“সার্ভার থেকে কোনো উত্তর নেই/1 সেকেন্ডের মধ্যে আবিষ্কার করুন”) এর বদলে। | “যুক্তিসংগত টাইমআউটের মধ্যে সাড়া দেয় না: সার্ভারটি লিগ্যাসি” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | নীরব বা গারবেজ পিয়ার নিক্ষেপ করে `PeerUnavailable` 7 সেকেন্ডের মধ্যে, ফলব্যাকের পরেও। ট্রেসটি অপরিবর্তিত থাকে `unproven`. | অনুশীলন: প্রতিটি অপেক্ষার সময়সীমা নির্ধারণ করুন |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | এর বিপরীতে একটি কঠোর ক্লায়েন্ট `legacy_peer` (`-32601` এবং `-32000`) নিক্ষেপ করে `DowngradeRefused` বার্তাসহ “সার্ভার/আবিষ্কার ব্যর্থ হয়েছে -32601 দিয়ে (মেথড পাওয়া যায়নি)। পিয়ারটি 2025-11-25 সার্ভার হতে পারে, কিন্তু এই ক্লায়েন্টের 2026-07-28 প্রয়োজন এবং এটি initialize-এ ফলব্যাক করবে না।” শুধু `server/discover` পাঠানো হয়েছিল। | লিগ্যাসি সার্ভারের বিপরীতে আধুনিক ক্লায়েন্ট: “stdio-তে, ক্লায়েন্টদের **উচিত** প্রথমে পাঠানো, যাতে নির্ধারিতভাবে ব্যর্থ হয়; এরপর ক্লায়েন্ট ব্যবহারকারীর কাছে কার্যকর ত্রুটির বার্তা দেখায়” `server/discover` প্রথমে পাঠাতে ([ভার্সনিং](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | একটি সাধারণ আধুনিক ক্লায়েন্ট, কোনো প্রোব ছাড়া, পাঠায় `tools/call` প্রতি `legacy_peer`। পিয়ারটি 2025-এর নিয়মে এটি চালায় এবং SDK কোনো ত্রুটি ছাড়াই পূর্বাভাস ফেরত দেয়। শুধু `requireModern()` লক্ষ্য করে: “ট্রেসে unproven দেখায়: অনুরোধগুলোর উত্তর দেওয়া হয়েছে, কিন্তু কোনো হ্যান্ডশেক বা আবিষ্কার সফল হয়নি”। | “প্রোব করা এখনও **সুপারিশকৃত**: কিছু লিগ্যাসি সার্ভার ... যুগ-অস্পষ্ট মেথড প্রক্রিয়া করবে (যেমন `tools/call`) লিগ্যাসি শব্দার্থের অধীনে” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK-র লিগ্যাসি ক্লায়েন্ট পাঠায় `initialize` এবং `notifications/initialized` এবং পায় `2025-11-25`। শুধু সেই প্যাকেজটি বেছে নিলেই 2025 পাওয়া যায়। `requireModern()` তবুও ট্রেসটিকে প্রত্যাখ্যান করে `legacy`. | অনুশীলন: ডাউনগ্রেডকে দৃশ্যমান পছন্দে পরিণত করুন |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | একটি ট্রেস যেখানে দুটিই `server/discover` এবং `initialize` সফল হয়েছে, তা প্রমাণ করে `conflict`, এবং `requireModern()` এটিকে প্রত্যাখ্যান করে। | অনুশীলন: ল্যাবের ট্রেস গার্ড |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` প্রোবের ক্ষেত্রে (`--guard-discover`) নিক্ষেপ করে `PermissionDenied`, লিগ্যাসি অনুমোদিত থাকলেও। | স্পেসিফিকেশনের আক্ষরিক নির্দেশ থেকে ল্যাবের ইচ্ছাকৃত বিচ্যুতি; দেখুন [কখন ফলব্যাক করবেন তা নির্ধারণ করুন](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | টোকেন ছাড়া যুগটি আধুনিকই থাকে এবং `get_forecast` হলো `failed` “JSON-RPC ত্রুটি -32010: অনুমতি প্রত্যাখ্যাত: সেট করুন WEATHER_TOKEN". `requireModern()` তবুও উত্তীর্ণ হয়। | অনুশীলন: পরিচয়পত্র ঠিক করুন, কখনো ডাউনগ্রেড করবেন না |
| `PermissionTest.http401And403NeverTriggerDowngrade` | প্রোবের HTTP 401 এবং 403 নিক্ষেপ করে `PermissionDenied`, এবং শুধু `server/discover` পাঠানো হয়েছিল। SDK-র `McpHttpStatusException` চ্যালেঞ্জটি `WWW-Authenticate` অক্ষুণ্ণ রাখে (`resource_metadata=` অথবা `insufficient_scope`). | অনুশীলন: 401 এবং 403 আসে [অনুমোদন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)থেকে, ভার্সনিং থেকে নয় |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ফাঁকা 400-এর কারণে strict client একটি exception ছোড়ে `DowngradeRefused`. Legacy অনুমোদিত হলে, legacy HTTP client একই URL-এ fallback করে, এবং `get_forecast` কোনো credentials ছাড়াই কাজ করে। এ কারণেই fallback opt-in। | " `400 Bad Request`-এ, client-টির **SHOULD** fallback করার আগে response body পরীক্ষা করা"; "body ফাঁকা হলে বা স্বীকৃত আধুনিক JSON-RPC error না হলে, fallback করুন `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | বৈধ `structuredContent` হয় `ok` উভয় যুগেই। | "Servers **MUST** এই schema মেনে structured result দিতে হবে" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | এর ক্ষেত্রে `--bad-output`-এ, আধুনিক client খারাপ content-টি যাচাই না করেই ফেরত দেয়, তাই `Exercise` এটি যাচাই করে এবং রিপোর্ট করে `failed` ("Invalid structured content: ...")। Legacy client নিজেই এটি প্রত্যাখ্যান করে ("Tool call result validation failed")। খারাপ content wire-এ আছে, তাই tool-টি চালানো হয়েছিল। | "Clients **SHOULD** এই schema অনুযায়ী structured result যাচাই করতে হবে" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | উভয় যুগেই, `resources` এবং `get_alerts` tool হলো `unsupported`। সংযোগের পর, পাঠানো একমাত্র request হলো `tools/list`; কোনোটিই `resources/list` বা `tools/call` পাঠানো হয় না। | করণীয়: unsupported আর failed-এর জন্য আলাদা সমাধান দরকার; দেখুন [Unsupported মানেই failed নয়](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java trace guard, `../python/traces`: `before` -এর transcript-গুলোর ক্ষেত্রে Python trace guard-এর সঙ্গে একমত; `legacy` হয় `2025-11-25`, `after` কোনো `requireModern()` ছাড়াই পাস করে, এবং `initialize`হলো `fallback` একটি `legacy` probe reply-এর পরে। `-32601` probe reply-এর পরে। | করণীয়: প্রতিটি ভাষাকে একই transcript দিয়ে পরীক্ষা করুন |
<!-- markdownlint-enable MD013 -->

## পর্যবেক্ষিত SDK আচরণ

এগুলো 2026-12-05 তারিখে Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, এবং Windows-এ Python 3.13.14 দিয়ে চালানো পরীক্ষার ফল।

- **স্বয়ংক্রিয় fallback নেই.** আধুনিক client কখনো পাঠায় না `initialize`, এবং এর version তালিকা বদলানো যায় না:
  builder method-টি `protocolVersions()` হলো
  package-private (`McpClient.java` L165), এবং তালিকাটি default-এ
  `[2026-07-28]` (L91)। Legacy client সবসময় পাঠায় `initialize`। উভয় যুগ সমর্থন
  করতে, আপনার কোড client বেছে নেয়, যেমন `Negotiator` করে।
- **স্বয়ংক্রিয় probe নেই.** আধুনিক client কল করে `server/discover` শুধু তখনই,
  যখন আপনি কল করেন `discover()`। এটি না থাকলে, পুরোনো peer-এ একটি call নীরবে সফল হতে পারে, যেমন
  নীরবে `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` দেখায়।
- **একটি অনুপস্থিত `resultType` হিসেবে গণ্য হয় `complete`.** 2025 reply-তে
  `resultType`নেই, এবং আধুনিক client এটি গ্রহণ করে।
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  একই ফাঁকের কথা বলেছে।
- **একটি `{}` reply ডিকোড হয়ে হয় `DiscoverResult`.** SDK default মান বসিয়ে দেয়
  এবং একটি warning লগ করে। `Negotiator` raw reply-এ পরীক্ষা করে
  `supportedVersions`, তাই `{}` legacy হিসেবে গণ্য হয়।
- **আধুনিক client পরীক্ষা করে না `outputSchema`.** `Exercise` যাচাই করে
  `structuredContent` SDK-র নিজস্ব `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy client পরীক্ষা করে `outputSchema`** যখন আপনি চালু করেন
  `enableCallToolSchemaCaching(true)`। এরপর এটি ছুড়ে দেয়
  `IllegalArgumentException` ("Tool call result validation failed")।
  caching চালু থাকলে, এটিও পাঠায় `tools/list` -এর ভেতরে `initialize()`, যে কারণে
  fallback trace-এর শেষ হয় `tools/list`.
- **`-32022` একবার পুনরায় চেষ্টা করা হয়** client-এর version-গুলোর মধ্যে প্রথমটি দিয়ে, যার
  error-এর `supported` তালিকায় আছে। অন্যথায় client ছুড়ে দেয়
  `McpException`. `-32021` হিসেবে আসে `McpMissingClientCapabilityException`,
  -এর একটি subclass `McpException`.
- **HTTP error-এ বিস্তারিত তথ্য থাকে.** `McpHttpStatusException` আছে
  `statusCode()`, `headers()`, এবং `body()`, তাই আপনি পড়তে পারেন
  `WWW-Authenticate` challenge-টি এবং auth flow শুরু করতে পারেন।
- **আধুনিক stdio transport, JSON-RPC নয় এমন লাইন বাদ দেয়**, তাই একটি
  garbage peer-কে নীরব peer-এর মতো মনে হয়: probe শেষ হয়
  `McpTimeoutException`.
- **stdio fallback peer-কে পুনরায় চালু করে.** দুটি client-এর transport
  এক নয়, তাই legacy client একটি নতুন process শুরু করে। HTTP-তে এটি
  একই URL পুনর্ব্যবহার করে।

## প্রত্যাশিতভাবে unsupported

এগুলো Java SDK 2.2.0-এ নেই। পরীক্ষাগুলো এগুলোকে
ব্যর্থতা নয়, প্রত্যাশিত আচরণ হিসেবে ধরে:

- **স্বয়ংক্রিয় dual-era mode.** Python-এর `mode="auto"` এবং TypeScript-এর
  `versionNegotiation: { mode: 'auto' }` কোনোটিরই Java সমতুল্য নেই;
  প্রমাণ রয়েছে [পর্যবেক্ষিত SDK আচরণ](#observed-sdk-behavior)-এ। তাই
  Python-এর `test_sdk_auto_mode_downgrades_on_a_bare_401` -এর Java
  সমতুল্য নেই: downgrade করার কোনো auto mode নেই।
- **আধুনিক client-এ protocol version নির্বাচন.**
- **আধুনিক client-এ output-schema validation.** `Exercise` এটি করে।
- **অনুপস্থিত `resultType`.** ডিকোড করা result-এ বলা থাকে না
  field-টি অনুপস্থিত ছিল কি না, তাই trace guard-ই একমাত্র পরীক্ষা।
- **Tasks-সহ extension.** দেখুন
  [কার্ডটি](../../cards/java.md#tier-and-extensions).

## LangChain4j নয়, অফিসিয়াল SDK

এই suite ব্যবহার করে `io.modelcontextprotocol.sdk:mcp`-কে, যা
-এর অফিসিয়াল Java SDK [SDK তালিকা](https://modelcontextprotocol.io/docs/sdk)-এ। LangChain4j
অফিসিয়াল MCP SDK নয়, এবং LangChain4j-এর কোনো sample 2026-07-28-এর conformance দেখায় না।
Spring AI 2.1.0 অফিসিয়াল SDK-র ওপর তৈরি, তবে এটি
সেট না করলে legacy protocol-এই থাকে `protocol: MODERN`; দেখুন
[কার্ডটি](../../cards/java.md#choose-the-library).

## যাচাই করা হয়নি

- **নমুনা CI.** ফোল্ডারটি নিবন্ধিত আছে `.github/samples.json`-এ, এবং
  `python .github/scripts/samples_ci.py --run` স্থানীয়ভাবে পাস করেছে (১৯টি পরীক্ষা).
  এটি এখনো GitHub Actions-এ চালানো হয়নি। peer-গুলো চালু করতে Maven job-এ
  runner-এ Python দরকার।
- **macOS এবং Linux.** শুধু Windows-এ চালানো হয়েছে। peer এবং timeout
  OS-এর ওপর নির্ভর করে না, তবে log-এর লাইন আলাদা হতে পারে।
- **Spring AI `protocol: MODERN`.** এই suite সরাসরি SDK ব্যবহার করে।
- **`-32022`, `-32020`, এবং `-32021` একটি বাস্তব peer থেকে.** কোনো স্থির peer
  এগুলো পাঠায় না, তাই এই পরীক্ষাগুলো stub transport ব্যবহার করে।
- **HTTP 5xx, 405, 3xx, এবং HTTP timeout.** `Negotiator` এগুলোকে
  বিভ্রাট (`PeerUnavailable`)হিসেবে ধরে, কিন্তু কোনো স্থির peer এগুলো পাঠায় না, তাই কোনো পরীক্ষাই
  এগুলো কভার করে না।
- **trace-এর garbage line.** আধুনিক stdio transport সেটি বাদ দেয়
  এটি `RecordingTransport` দেখার আগেই, তাই trace-এ এটি দেখা যায় না।
- **`modern_peer.py`.** এর জন্য Python SDK দরকার। এই suite ব্যবহার করে
  standard-library `auth_error_peer.py` আধুনিক peer হিসেবে token-সহ, তাই
  Python-এর জন্য কিছু ইনস্টল করতে হয় না।
- **Python-এর অন্যান্য পরীক্ষা.** `RegistrationTests` একটি Python server-এর
  `x-mcp-header` registration পরীক্ষা করে, এবং
  `test_fresh_captures_match_the_committed_traces` transcript-গুলো Python SDK দিয়ে আবার রেকর্ড করে
  । এই suite শুধু client পরীক্ষা করে, তাই এতে কোনোটিই নেই।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->