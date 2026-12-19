# নভেম্বরের কোনো পিয়ারের সাথে সংযোগ স্থানান্তর করুন এবং কোন প্রোটোকল চলেছে তা প্রমাণ করুন

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

একটি SDK আপগ্রেড করলেই আপনার সংযোগে কোন প্রোটোকল ব্যবহৃত হচ্ছে তা জানা যায় না। একটি
2026-07-28-এর জন্য তৈরি ক্লায়েন্টও পুরোনো
সার্ভারের সাথে 2025-11-25 ব্যবহার করতে পারে, আর কিছুই বিফল হয় না। এই ল্যাবে আপনি পুরোনো ও নতুন পিয়ার পরীক্ষা করবেন, কেবল অনুমতি দেওয়া থাকলেই
নভেম্বরের সংশোধিত সংস্করণে ফিরে যাবেন, এবং একটি ওয়্যার ট্রেস রেকর্ড করবেন
যা প্রমাণ করবে কোন সংশোধিত সংস্করণটি চলেছে।

এটিকে এমন একটি ফোনকল হিসেবে ভাবুন, যেখানে শুরুতেই জিজ্ঞাসা করেন, “আপনি কি নতুন
উপভাষায় কথা বলেন?” তারা সেই উপভাষায় উত্তর দিলে, আপনি কথা চালিয়ে যান। তারা যদি বলে, “হ্যাঁ, তবে শুধু
এই সংস্করণগুলোতে,” তাহলে সেগুলোর একটি বেছে নিয়ে নতুন উপভাষাতেই কথা চালিয়ে যান। তারা যদি
বিভ্রান্ত হয় বা উত্তর না দেয়, তাহলে পুরোনো উপভাষায় চলে যান—তবে কেবল অনুমতি
থাকলেই। আর তারা যদি বলে, “এই নম্বরে কল করার অনুমতি আপনার নেই,” তাহলে
উপভাষা বদলাবেন না। অনুমতি সংগ্রহ করতে যান।

## শেখার লক্ষ্য

- ওয়্যারে 2025-11-25 সংযোগের সাথে 2026-07-28 সংযোগের তুলনা করুন।
- পরীক্ষা করুন `server/discover` এবং স্পেসিফিকেশনে নির্ধারিত প্রতিটি ফলাফল সামলান।
- এমন একটি ক্লায়েন্ট তৈরি করুন, যার জন্য 2026-07-28 আবশ্যক; সেটি যেন নিচের সংস্করণে নেমে না গিয়ে স্পষ্টভাবে ব্যর্থ হয়।
- অনুমতি-সংক্রান্ত ত্রুটিগুলোকে আপনার ফলব্যাক লজিকের বাইরে রাখুন।
- অসমর্থিত বৈশিষ্ট্যকে ব্যর্থ বৈশিষ্ট্য থেকে আলাদাভাবে জানান।
- Python, TypeScript, C##, Java, এবং Rust-এর স্থানান্তর-সংক্রান্ত পার্থক্য খুঁজে বের করুন, এবং
  প্রতিটিকে একই ওয়্যার ট্রান্সক্রিপ্টের সাথে মিলিয়ে দেখুন।

## পূর্বশর্ত

আগে সম্পন্ন করুন [স্টেটলেস অনুরোধ ও সুস্পষ্ট হ্যান্ডেল](../17-stateless-core/README.md)
। এতে পরিচয় করানো হয়েছে `server/discover`, প্রতি-অনুরোধের `_meta`, এবং এই ল্যাবে পুনর্ব্যবহৃত অভিন্ন
ওয়্যার ট্রান্সক্রিপ্টের সাথে।

| ভাষা | রানটাইম | নির্দিষ্ট SDK | নির্দেশনা |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python সমাধান](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript সমাধান](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# সমাধান](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust সমাধান](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java সমাধান](solution/java/README.md) |

ল্যাবটি অফলাইনে চলে। প্রতিটি পিয়ার একটি স্থানীয় প্রক্রিয়া, এবং কোনো ক্লাউড রিসোর্স বা
পরিচয়পত্রের প্রয়োজন নেই। মূল ধারা Python-ভিত্তিক, এবং স্থির Python পিয়ারগুলো
এর [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) সব ভাষায় সেবা দেয়। TypeScript,
C#, Rust, এবং Java সমাধানগুলো নিজ নিজ SDK দিয়ে সেই পিয়ারগুলোই চালায় এবং
নিজেদের ট্রেস রেকর্ড করে। Java SDK 2.2.0-তে স্বয়ংক্রিয় ফলব্যাক নেই, তাই Java
সমাধানে নিচের সংস্করণে যাওয়াটা স্পষ্টভাবে বেছে নিতে হয়। প্রতিটি ভাষার জন্য একটি
[স্থানান্তর কার্ড](#language-deltas)ও রয়েছে। Go কেবল একটি রেফারেন্স নোট।

## সংশোধিত সংস্করণগুলোর মধ্যে কী বদলেছে

এই [2026-07-28-এর পরিবর্তন-তালিকা](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
অপসারণ করেছে `initialize` হ্যান্ডশেক ও সেশন (SEP-2575, SEP-2567)। এই
সারিগুলোতে ওয়্যারে দেখা যায় এমন পরিবর্তনগুলো রয়েছে:

| | 2025-11-25 (আগে) | 2026-07-28 (পরে) |
| --- | --- | --- |
| শুরু করা | `initialize`, তারপর `notifications/initialized` | ঐচ্ছিক `server/discover` পরীক্ষা |
| সংস্করণটি কোথায় থাকে | হ্যান্ডশেকে, প্রতি সংযোগে একবার | প্রতিটি অনুরোধে `_meta` -এ |
| সার্ভারের পরিচয় | `serverInfo` -এ `initialize` ফলাফলে | `io.modelcontextprotocol/serverInfo` ফলাফলে `_meta` |
| অবস্থা | প্রতি সংযোগে একটি সেশন (`Mcp-Session-Id` HTTP-তে) | কিছুই নয়; প্রতিটি অনুরোধ স্বতন্ত্র ([জীবনচক্র](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ফলাফল | সাধারণ ফলাফল অবজেক্ট | বহন করে `resultType`, যেমন `"complete"` (SEP-2322); তালিকার ফলাফলও বহন করে `ttlMs` এবং `cacheScope` (SEP-2549) |
| সংস্করণের অমিল | সার্ভার তার উত্তরে একটি সংস্করণ বেছে নেয় | `-32022` `UnsupportedProtocolVersionError` সহ `data.supported` ([সংস্করণ নির্ধারণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python-এ, সার্ভারের পরিবর্তন সামান্য। `MCPServer` প্রতিস্থাপন করে `FastMCP`, এবং
একই প্রক্রিয়া এখনও পুরোনো ক্লায়েন্টের হ্যান্ডশেক গ্রহণ করে। এ কারণেই একটি সার্ভারই
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)-এর মাধ্যমে আগে ও পরের
ট্রেস তৈরি করেছে:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ক্লায়েন্টের পরিবর্তনেই নিচের সংস্করণে যাওয়ার বিষয়টি লুকিয়ে থাকে। হাতে তৈরি লেয়ারগুলো এখনও
SDK 2.3.0-তে 2025-11-25 ব্যবহার করে। `Client` ডিফল্টভাবেই পরীক্ষা করে:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

এই [Python কার্ডে](cards/python.md) সম্পূর্ণ আগের ও পরের অবস্থা,
মোডের সারণি এবং ধারণ করা ট্রেস রয়েছে।

## ওয়্যার পড়ুন: আগের অবস্থা, পরের অবস্থা এবং ফলব্যাক

এটি ল্যাবের টীকা-সহ ট্রান্সক্রিপ্ট। এটি কমিট করা তিনটি
ট্রেস থেকে তৈরি [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)। প্রতিটি `→` অথবা `←`
লাইন একটি JSON-RPC বার্তা, সংক্ষিপ্ত আকারে; `…` যেখানে ক্ষেত্রগুলো ছেঁটে দেওয়া হয়েছে।
`→` ক্লায়েন্ট থেকে সার্ভারে যায় এবং `←` সার্ভার থেকে ক্লায়েন্টে যায়।

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ট্রেস ফাইলগুলোতে আরও রয়েছে `event` এর মতো রেকর্ড `probe` এবং `negotiated`.
সেগুলো ক্লায়েন্টের নোট, ওয়্যার বার্তা নয়। `prove_revision()` সেগুলো উপেক্ষা করে
এবং শুধু বার্তাগুলো দেখে সময়কাল নির্ধারণ করে।

> [!TIP]
> এই ট্রান্সক্রিপ্টটি পড়ার জন্য। যন্ত্রে যাচাইকৃত সংস্করণটি রয়েছে
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) এখানে
> স্টেটলেস কোর পাঠে। [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> যেকোনো ভাষার সার্ভারের সাথে এটি পুনরায় চালায়, যেমন দেখানো হয়েছে
> [একটি ট্রান্সক্রিপ্টের সাথে প্রতিটি ভাষা যাচাই করুন](#check-every-language-against-one-transcript).

## কখন ফলব্যাক করবেন তা নির্ধারণ করুন

এই [stdio পশ্চাৎ-সামঞ্জস্যের নিয়মগুলোতে](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
বলা হয়েছে, উভয় যুগ সমর্থনকারী ক্লায়েন্টের **উচিত** অন্য কোনো অনুরোধের আগে `server/discover`
দিয়ে পরীক্ষা করা। ফলাফলই যুগ নির্ধারণ করে:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

ফলব্যাক **করা উচিত নয়** একটি নির্দিষ্ট ত্রুটি কোডের ওপর নির্ভর করে, কারণ পুরোনো
সার্ভার অজানা প্রাক-`initialize` অনুরোধের জবাবে দিতে পারে “ইমপ্লিমেন্টেশন-নির্ধারিত
ত্রুটি (সাধারণত `-32601` অথবা `-32602`) একেবারেই উত্তর না-ও দিতে পারে”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### -এর ফলাফল

| পরীক্ষার ফল | স্পেসিফিকেশনের বিধান | এই ল্যাবের `negotiate()` | SDK 2.3.0 `mode="auto"` | পরীক্ষা |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | আধুনিক। থেকে একটি সংস্করণ বেছে নিন `supportedVersions`. | আধুনিক | আধুনিক | `test_discover_success_runs_modern` |
| (b) `-32022` যৌথভাবে সমর্থিত সংস্করণে | আধুনিক। তালিকাভুক্ত সংস্করণ ব্যবহার করুন; নিচের সংস্করণে যাবেন না। | সেই সংস্করণে একবার পুনরায় চেষ্টা করে | একবার পুনরায় চেষ্টা করে | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, যৌথ সংস্করণ নেই | আধুনিক। নিচের সংস্করণে যাবেন না। | `NoMutualVersionError` | উত্থাপন করে যদি `supported` শুধু আধুনিক সংস্করণ তালিকাভুক্ত করে; অন্যথায় নিচের সংস্করণে যায় | `test_no_mutual_version_never_falls_back` |
| `-32020` অথবা `-32021` | স্বীকৃত আধুনিক ত্রুটিগুলো আধুনিক সার্ভার শনাক্ত করে | `ModernPeerError` | নিচের সংস্করণে যায় | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, অন্য কোনো ত্রুটি, অথবা এমন ফলাফল যা `DiscoverResult` | পুরোনো। নিচের সংস্করণে যান। | শুধু অনুমতি থাকলে নিচের সংস্করণে যায় | নিচের সংস্করণে যায় | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) টাইমআউটের মধ্যে কোনো উত্তর নেই | পুরোনো। নিচের সংস্করণে যান। | শুধু অনুমতি থাকলে নিচের সংস্করণে যায়; টাইমআউটের মান ইনজেক্ট করা যায় | 10 সেকেন্ড পর নিচের সংস্করণে যায় | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| অনুমতি-সংক্রান্ত ত্রুটি (`-32010`, এই ল্যাবে ব্যবহৃত একটি ইমপ্লিমেন্টেশন-নির্ধারিত কোড) | আক্ষরিক অর্থে, “অন্য যেকোনো ত্রুটি”; তাই পুরোনো | `PermissionDeniedError`; কখনোই নিচের সংস্করণে যায় না | নিচের সংস্করণে যায় | `test_permission_error_on_the_probe_never_falls_back` |

SDK কলামের তথ্য নেওয়া হয়েছে `negotiate_auto` থেকে
`mcp/client/_probe.py` (L52-114)। SDK যৌথভাবে সমর্থিত `-32022` (L72-77)
সংস্করণে পুনরায় চেষ্টা করে এবং পাঠায় `initialize` অন্য সব JSON-RPC ত্রুটির জন্য (L80-81)। এর পরীক্ষার
টাইমআউট `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

অনুমতি-সংক্রান্ত সারিটি স্পেসিফিকেশনের আক্ষরিক বিধান থেকে ল্যাবের একমাত্র ইচ্ছাকৃত বিচ্যুতি।
এর
[সংস্করণ নির্ধারণ পৃষ্ঠা](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
বলে, স্বীকৃত আধুনিক ত্রুটি ছাড়া অন্য যেকোনো কিছু “একটি পুরোনো
সার্ভার শনাক্ত করে।” ল্যাব অনুমতি-সংক্রান্ত ত্রুটিকে কোনো দিকেরই প্রমাণ হিসেবে ধরে না এবং
থেমে যায়। ক্লায়েন্ট চাইলে সব সময় এটি করতে পারে: শুধু আধুনিক সংস্করণ-সমর্থিত ক্লায়েন্ট এখানে
যাই হোক ব্যর্থ হবে, আর অনুমতি ছাড়া পাঠানো `initialize` সমাধান করবে না
অনুমতির সমস্যাটি।

### স্ট্রিমেবল HTTP-এর ফলাফল

HTTP-তে, উভয় যুগ সমর্থনকারী ক্লায়েন্ট **পারে** আগে একটি আধুনিক অনুরোধ চেষ্টা করতে।
`400 Bad Request`-এ, এটি **উচিত** বডি পরীক্ষা করা: স্বীকৃত আধুনিক ত্রুটি
মানে অনুরোধটি আবার চেষ্টা করা বা সংশোধন করা, আর খালি বা অচেনা বডি মানে
নিচের সংস্করণে যাওয়া
([স্ট্রিমেবল HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| প্রতিক্রিয়া | এই ল্যাব | পরীক্ষা |
| --- | --- | --- |
| খালি বডিসহ 400 | পুরোনো হওয়ার সম্ভাবনা। শুধু অনুমতি থাকলেই নিচের সংস্করণে যায়। | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 বা 403 | `PermissionDeniedError`, পুরোনো সংস্করণের অনুমতি থাকলেও | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, অথবা টাইমআউট | `PeerUnavailableError`। সেবা-বিভ্রাট যুগের প্রমাণ নয়। | নীতি কোডে অন্তর্ভুক্ত; কোনো স্থির পিয়ার নেই |

HTTP নিয়মটি `400` বডি নিয়ে। একটি `401` অথবা `403` আসে
[অনুমোদন থেকে](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
সংস্করণ নির্ধারণ থেকে নয়, তাই ল্যাব কখনো এটিকে যুগের প্রমাণ হিসেবে ধরে না। TypeScript SDK-এর
পরীক্ষার নীতিও একই সিদ্ধান্ত নেয়। SDK 2.3.0-এর `mode="auto"` তা করে না: HTTP-তে,
একটি সাধারণ 401-কে JSON-RPC ত্রুটিতে পরিণত করে এবং ক্লায়েন্ট নিচের সংস্করণে চলে যায়।
`test_sdk_auto_mode_downgrades_on_a_bare_401` এই আচরণটি রেকর্ড করে, যাতে আপনি
বুঝতে পারেন কেন ল্যাব এটিকে মোড়ক দিয়ে ঘিরে রাখে।

> [!IMPORTANT]
> অনুপস্থিত টোকেনের কারণে নিচের সংস্করণে যাওয়া আসল সমস্যাটি আড়াল করে। ক্লায়েন্ট
> 2025-11-25-এ সংযোগ করে, তারপর পরে ব্যর্থ হয়, অথবা কম বৈশিষ্ট্য নিয়ে কাজ করে, অথচ
> কেউ পরিচয়পত্রের খোঁজ করে না। যুগ বিবেচনা করার আগে অনুমতি-সংক্রান্ত ত্রুটি উত্থাপন করুন।
> ।

## নীরবে নিচের সংস্করণে যাওয়া ব্যর্থ করুন

স্পেসিফিকেশনের সামঞ্জস্য-সারণি অনুযায়ী, পুরোনো সার্ভারের সাথে আধুনিক সংস্করণ-সমর্থিত ক্লায়েন্ট
ব্যর্থ হয়, এবং ক্লায়েন্টের **উচিত** আগে পরীক্ষা করা, যাতে সেটি
নির্ভরযোগ্যভাবে ব্যর্থ হয় এবং “ব্যবহারকারীর কাছে করণীয় স্পষ্ট করে এমন ত্রুটি দেখায়”
([সংস্করণ নির্ধারণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ল্যাবটি এটি দুবার নিশ্চিত করে:

1. **সংযোগের সময়.** `negotiate(allow_legacy=False)` উত্থাপন করে
   `DowngradeRefusedError` যখন পরীক্ষায় পুরোনো সংস্করণ পাওয়া যায়।
2. **ট্রেস থেকে.** `require_modern(records)` উত্থাপন করে `SilentDowngradeError`
   যদি না ওয়্যারে সফল `server/discover` এবং পরবর্তী প্রতিটি
   অনুরোধে `2026-07-28` দেখা যায় `_meta`-এ। CI গার্ড হিসেবে এটি ব্যবহার করুন।

`test_client_requiring_modern_fails_loudly_on_old_peer` দুটিই কভার করে।
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` দেখায়
কেন দ্বিতীয় গার্ডটি গুরুত্বপূর্ণ: `Client(mode="2026-07-28")` কোনো পরীক্ষা পাঠায় না, তাই
পুরোনো পিয়ারটি চালায় `tools/call` SDK উত্তর প্রত্যাখ্যান করার আগে। ট্রেস
দেখায় যে কলটি চলেছে, এবং `require_modern` সেটিকে শনাক্ত করে।

## অসমর্থিত মানেই ব্যর্থ নয়

যখন কোনো পিয়ার কোনো সক্ষমতার কথা জানায় না, অথবা কোনো টুলের তালিকা দেয় না, তখন ল্যাবটি
প্রতিবেদন `unsupported` এবং কিছুই পাঠায় না। একটি `failed` ব্যর্থ ফলাফল মানে অনুরোধটি
পাঠানো হয়েছে, কিন্তু কিছু একটা ভেঙেছে: একটি JSON-RPC ত্রুটি, `isError`অথবা এমন একটি ফলাফল যা
টুলের `outputSchema`আউটপুট স্কিমা ভঙ্গ করে। দুটির জন্য আলাদা সমাধান দরকার। অসমর্থিত
মানে আপনাকে অন্য পথ বেছে নিতে হবে। ব্যর্থ মানে বিষয়টি খতিয়ে দেখতে হবে।

tools [টুল স্পেসিফিকেশন](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
বলে যে সার্ভারগুলো **অবশ্যই** আউটপুট
স্কিমার সঙ্গে সামঞ্জস্যপূর্ণ কাঠামোবদ্ধ ফলাফল ফেরত দেবে, এবং ক্লায়েন্টগুলো **উচিত** সেগুলো যাচাই করা। SDK 2.3.0-এ যাচাই হয়
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) এবং "Invalid structured content returned by tool" ত্রুটি দেখায় (L1154)।
ল্যাব এটিকে `failed`হিসেবে প্রতিবেদন করে, দুই সময়কালেই।

| পরিস্থিতি | ফলাফল | পরীক্ষা |
| --- | --- | --- |
| `structuredContent` মিলে যায় `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ভঙ্গ করে `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources capability-হীন লেগ্যাসি পিয়ার | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ভাষাভিত্তিক পার্থক্য

প্রতিটি SDK কোথাও না কোথাও 2025-11-25-কে ডিফল্ট হিসেবে রাখে, তাই শুধু আপগ্রেড করলেই
আপনি পুরোনো রিভিশনেই থেকে যেতে পারেন। এই সারণিতে কী পরিবর্তন করতে হবে তা দেখানো হয়েছে। প্রতিটি কার্ডে রয়েছে
বিস্তারিত তথ্য ও সোর্স লাইন।

| ভাষা | আগে (2025-11-25 ধাঁচ) | পরে (2026-07-28) | ডাউনগ্রেডের ফাঁদ | সোর্স | কার্ড |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` সহ `mode="auto"` অথবা `mode="2026-07-28"` | HTTP-র মাধ্যমে, `mode="auto"` খালি 401 এলে ডাউনগ্রেড হয়; পিন করলে কোনো প্রোব পাঠানো হয় না | [v2-এ মাইগ্রেট করা](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, এবং core 2.4.0 বা `@modelcontextprotocol/node` 2.1.2; `serveStdio()` অথবা `createMcpHandler()` সহ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | একটি ডিফল্ট `connect()` এখনও 2025 হ্যান্ডশেক ব্যবহার করে | [2026-07-28 সমর্থন](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | স্টেটফুল HTTP; `ProtocolVersion` আগের রিভিশনেই রেখে দেওয়া হয়েছে | `ProtocolVersion = "2026-07-28"` সার্ভার ও ক্লায়েন্টের অপশনে; `WithHttpTransport(o => o.Stateless = true)` | পিন না করা ক্লায়েন্ট 5-সেকেন্ডের `DiscoverProbeTimeout`পরে ফলব্যাক করে, যা কোল্ড স্টার্টে এড়িয়ে যেতে পারে | [v2.0.0 রিলিজ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` এবং `.client`লেগ্যাসি স্টেটলেস সার্ভারসহ | `io.modelcontextprotocol.modern.server.McpServer` এবং `.modern.client.McpClient`; Spring AI `protocol=MODERN` | লেগ্যাসি স্টেটলেস মানে 2026-07-28 নয়; সেটিং না দিলে Spring AI লেগ্যাসিতেই থাকে | [v2.2.0 রিলিজ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` সহ `ClientLifecycleMode::Discover` অথবা `Auto`; `with_legacy_session_mode(false)` | `serve()` এখনও চলে `initialize` | [rmcp-v3.0.0 রিলিজ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

এই কোর্সে Go ও Ruby-র ট্র্যাক নেই।
[Go ও Ruby-র রেফারেন্স নোটে](cards/reference-go-ruby.md) Go 1.9.0-এর
`StreamableHTTPOptions.Stateless` এবং Ruby 1.13.0-এর সাবস্ক্রিপশন বাসের আলোচনা রয়েছে।

> [!NOTE]
> পার্থক্যের সারিগুলো প্রতিটি SDK-র ট্যাগ করা রিলিজ নোট ও সোর্স থেকে নেওয়া। নিচের
> যৌথ ট্রান্সক্রিপ্টটি 2026-12-04 তারিখে প্রতিটি ভাষায় চালানো হয়েছিল। প্রতিটি কার্ডে
> উল্লেখ করা হয়েছে, এর অন্য কোন স্নিপেটগুলো লেখক চালিয়েছেন।

### একটি ট্রান্সক্রিপ্ট দিয়ে প্রতিটি ভাষা যাচাই করুন

প্রতিটি ভাষার স্টেটলেস কোর সার্ভার একই নয়-ধাপের
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) প্রোটোকল
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)পুনরায় চালায়। প্রতিটি চালান
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ভাষা | ফোল্ডার | বিল্ড | ট্রান্সক্রিপ্ট পরীক্ষা | এখানে চালান |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | হ্যাঁ: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` তারপর `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | হ্যাঁ, stdio-র জন্য একটি বিকল্প পদ্ধতিসহ (নিচে দেখুন) |
| C# | `dotnet` | `dotnet restore` তারপর `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | হ্যাঁ: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | হ্যাঁ: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | হ্যাঁ: `Ran 1 test`, `OK` |

কমান্ডগুলোতে Windows পাথ ব্যবহার করা হয়েছে। macOS বা Linux-এ ফরোয়ার্ড স্ল্যাশ ব্যবহার করুন।
নমুনা CI-তে পাঁচটি ভাষার জন্য একই ট্রান্সক্রিপ্ট চালানো হয়।

ট্রান্সক্রিপ্টে SDK-র একটি বিচ্যুতি ধরা পড়েছে। TypeScript SDK 2.4.0-এর `serveStdio`
প্রথম আধুনিক অনুরোধের পর প্রোটোকল সংস্করণ যাচাই বন্ধ হয়ে যায়, ফলে একটি
অসমর্থিত সংস্করণ সার্ভারে পৌঁছে যায়, ফেরত দেওয়ার বদলে `-32022`।
TypeScript সমাধানে প্রতি-অনুরোধে লেবেলযুক্ত যাচাই যোগ করা হয়েছে।
[TypeScript কার্ডে](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
এর ব্যাখ্যা রয়েছে।

এ [সামর্থ্য ম্যাট্রিক্সে](capability-matrix.md) প্রতিটি ফিচার ও
ভাষার জন্য কোন পরীক্ষাটি সেটি প্রমাণ করে, কোন পরিস্থিতিগুলো প্রত্যাশিতভাবে
অসমর্থিত, এবং কোনো ঘর UNVERIFIED হওয়ার কারণ দেওয়া আছে।

ঐচ্ছিক [তারিখ-উল্লেখিত দূরবর্তী পর্যবেক্ষণে](remote-observations/README.md) দেখানো হয়েছে
কেন এই পার্থক্য গুরুত্বপূর্ণ: 5 ডিসেম্বর Microsoft Learn আধুনিক
ডিসকভারি প্রত্যাখ্যান করেছিল, অন্যদিকে আলাদাভাবে নির্বাচিত একটি লেগ্যাসি সংযোগ 2025-06-18 নিয়ে সমঝোতায় পৌঁছেছিল।
এই ক্যাপচারগুলো কোর্সের জুলাইয়ের লক্ষ্য বদলায় না। সাধারণ ল্যাব অফলাইনেই থাকে।

## টিয়ার ও টুল আলাদা প্রশ্নের উত্তর দেয়

- **SDK-র টিয়ার.** SDK-র [তালিকায়](https://modelcontextprotocol.io/docs/sdk),
  Rust ও Ruby Tier 1 এবং Java Tier 2। কোনো টিয়ারই
  এক্সটেনশন সমর্থনের নিশ্চয়তা দেয় না: [SDK tiers পৃষ্ঠায়](https://modelcontextprotocol.io/community/sdk-tiers)
  বলা হয়েছে, Tasks-এর মতো এক্সটেনশন "কোনো টিয়ারের জন্য বাধ্যতামূলক নয়।"
- **তিনটি যাচাই, তিনটি প্রশ্ন.** প্যাকেজ রিস্টোরের উত্তর হলো: “পিন করা
  সংস্করণগুলো সমাধানযোগ্য?” [Inspector 2.18.0-এ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  সাফল্যের উত্তর হলো: “এই সার্ভার কি এই একটি ক্লায়েন্টকে উত্তর দিয়েছে?” সফল
  [আপস্ট্রিম কনফরম্যান্স](https://github.com/modelcontextprotocol/conformance)
  পরিস্থিতির উত্তর হলো: “সার্ভার কি সেই পরিস্থিতির প্রত্যাশা অনুযায়ী আচরণ করে?”
  Conformance v0.1.16 প্রকাশিত হয়েছিল 2026-03-27 তারিখে, 2026-07-28
  রিভিশনের আগে; তাই নিশ্চিত করুন, কোনো পরিস্থিতি আপনার লক্ষ্য করা রিভিশনটি অন্তর্ভুক্ত করে কি না। এই তিনটির কোনোটিই
  বলে না যে কোনো নির্দিষ্ট সংযোগে কোন রিভিশন চালানো হয়েছিল। ট্রেস
  তা বলে।

## ল্যাব চালান

থেকে [`solution/python`](solution/python/README.md)পিন করা SDK ইনস্টল করুন
এবং প্রথমে একটি আধুনিক পিয়ার, তারপর একটি লেগ্যাসি পিয়ার পরীক্ষা করুন:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

প্রত্যাশিত আউটপুট:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

দ্বিতীয় কমান্ডটি ইচ্ছাকৃতভাবে কোড 1 দিয়ে শেষ হয়।
[Python সমাধানে](solution/python/README.md) অন্য পিয়ারগুলোর তালিকা রয়েছে: একটি নীরব
পিয়ার, একটি গার্বেজ পিয়ার, এবং একটি যা অনুমতি ত্রুটি দিয়ে প্রত্যাখ্যান করে।

## যাচাই করুন

থেকে `solution/python`চালান:

```powershell
python -W error -m unittest -v test_migration
```

প্রত্যাশা করুন `Ran 25 tests` এবং `OK`। টেস্ট স্যুটের কোনো নেটওয়ার্ক দরকার নেই, আর পরীক্ষাগুলো
নীরব পিয়ারের জন্য অপেক্ষা করে, সেগুলো ঘুমিয়ে থাকার বদলে 0.5-সেকেন্ডের টাইমআউটে উত্তীর্ণ হয়। এটি
এছাড়াও যাচাই করে যে:

- কমিট করা আগের, পরের এবং ফলব্যাক ট্রেসগুলো 2025-11-25,
  2026-07-28 ও একটি ইচ্ছাকৃত ফলব্যাক প্রমাণ করে, আর নতুন ক্যাপচার সেগুলোর সঙ্গে মেলে
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 একটি `x-mcp-header` অ্যানোটেশন প্রত্যাখ্যান করে, যদি তা কোনো `float` প্যারামিটারে থাকে
  যখন আপনি টুলটি নিবন্ধন করেন (`test_x_mcp_header_is_validated_at_registration`).
  টুল [স্পেসিফিকেশনে](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  অ্যানোটেশনটি কেবল integer, string এবং boolean প্যারামিটারে ব্যবহারের অনুমতি রয়েছে।

Python [সমাধানের README-তে](solution/python/README.md#verify) সব 25টি
পরীক্ষা কী প্রমাণ করে তার মানচিত্র দেওয়া আছে।

## সোর্সের উৎস-তথ্য

- স্পেসিফিকেশন 2026-07-28:
  [stdio পশ্চাৎ-সামঞ্জস্য](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP পশ্চাৎ-সামঞ্জস্য](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [সংস্করণ নির্ধারণ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [লাইফসাইকেল](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [টুল](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  এবং [চেঞ্জলগ।](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`এবং
  `src/mcp/server/mcpserver/tools/base.py`।
  [v2.3.0 রিলিজ নোটে](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  নিবন্ধনের সময়কার `x-mcp-header` যাচাইয়ের বর্ণনা রয়েছে (#3620).
- TypeScript, C#, Java, Rust, Go ও Ruby-র সোর্স প্রতিটি
  [কার্ডে](#language-deltas).
- এর হিমায়িত পিয়ারগুলো `solution/python` তাদের ওয়্যার বাইটের জন্য কেবল স্ট্যান্ডার্ড লাইব্রেরি
  ব্যবহার করে, তাই SDK আপগ্রেড করলে তারা কী পাঠায় তা বদলাতে পারে না।

ফিরে যান [মডিউল শেখার পথে](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->