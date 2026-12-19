# Rust মাইগ্রেশন কার্ড

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই কার্ডটি ব্যবহার করে 2025-11-25 সংস্করণ থেকে Rust MCP পিয়ারকে
অফিশিয়াল SDK দিয়ে 2026-07-28-এ নিয়ে যান, `rmcp` 3.12.1। এতে রয়েছে কীভাবে একটি ক্লায়েন্ট
একটি সংস্করণ বেছে নেয়, MRTR-সচেতন প্রতিক্রিয়ার ধরন এবং সার্ভারের অবস্থা
কোথায় থাকে। এতে কোনো এক্সটেনশন অনুশীলনী নেই।

উৎসের লিংকগুলো নির্দেশ করে
[`rmcp-v3.12.1` ট্যাগে](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
পাথগুলো আপেক্ষিক `crates/rmcp/src`.

## এন্ট্রি পয়েন্ট বেছে নিন

- **ক্লায়েন্ট.** `ServiceExt::serve` এখনো পুরোনো `initialize`
  হ্যান্ডশেক (`service/client.rs`চালায়, লাইন 746)। 2026-07-28-এ কথা বলতে, কল করুন
  `ClientServiceExt::serve_with_lifecycle` (লাইন 768) দিয়ে
  `ClientLifecycleMode` (লাইন 749–762)।
  [rmcp-v3.0.0 রিলিজ নোট](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  বলছে, ক্লায়েন্টরা "এই লাইফসাইকেলে যোগ দেয় `serve_with_lifecycle` এবং
  `ClientLifecycleMode::Discover` অথবা `Auto`".
- **সার্ভার.** আপনি যে সংস্করণগুলো সমর্থন করেন, সেগুলো ফেরত দিন
  `ServerHandler::supported_protocol_versions`। তালিকায় কোনো সংস্করণ না থাকলে
  হ্যান্ডশেকের সময় `initialize` দিয়ে, rmcp প্রত্যাখ্যান করে `-32022`
  (`service/server.rs`, `negotiate_protocol_version`লাইন 478–505)।
  HTTP-তে, ব্যবহার করুন `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (যার নাম বদলে হয়েছে `with_stateful_mode` থেকে
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover এবং Auto কীভাবে সংস্করণ বেছে নেয়

উভয় মোডই প্রথমে পাঠায় `server/discover` দিয়ে `discover_startup`
(`service/client.rs`লাইন 1070–1190):

- অনুরোধের `_meta` প্রতিটি এন্ট্রির নাম দেয় `preferred_versions` এক এক করে।
  এর সংস্করণটি `ClientConfig::with_protocol_version` এখানে ব্যবহৃত হয় না।
- একটি `DiscoverResult`এ, rmcp প্রথম পছন্দের সংস্করণটি বেছে নেয় যা
  সার্ভার তালিকাভুক্ত করে (`select_protocol_version`লাইন 326)। কোনোটি না মিললে, এটি
  ফেরত দেয় `NoCompatibleProtocolVersion` (লাইন 1126)একটি খালি
  `preferred_versions` ফেরত দেয় `NoPreferredProtocolVersion` (লাইন 1083).
- এ `-32022`এ, rmcp ত্রুটির
  `data.supported` তালিকাভুক্ত পরবর্তী পছন্দের সংস্করণ দিয়ে আবার চেষ্টা করে, অথবা ফেরত দেয় `NoCompatibleProtocolVersion`
  (লাইন 1169).
- একটি সফল প্রতিক্রিয়া যদি `DiscoverResult`না হয়, যেমন `{}`তাহলে ফেরত দেয়
  `ExpectedInitResult` (লাইন 1143)। কোনো মোডই ফলব্যাক করে না।
- অন্য যেকোনো সম্পর্কিত JSON-RPC ত্রুটি পিয়ারকে পুরোনো হিসেবে চিহ্নিত করে (লাইন 1187),
  ছাড়া `-32021` এবং `-32020`যেগুলো আধুনিক প্রত্যাখ্যান
  (`is_modern_rejection_code`লাইন 973)। ট্রান্সপোর্ট ত্রুটিগুলো ফেরত দেওয়া হয়,
  পুরোনো হিসেবে গণ্য করা হয় না।
- Streamable HTTP-তে, `server/discover` এর 4xx উত্তরটি একটি সম্পর্কিত
  JSON-RPC ত্রুটিতে পরিণত হয়। rmcp সার্ভারের নিজস্ব ত্রুটি রাখে, অথবা খালি বা সাধারণ-টেক্সট বডির জন্য `-32600`
  তৈরি করে। 401 এবং 403 ট্রান্সপোর্ট ত্রুটিই থাকে
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  লাইন 412–454).

এরপর কী ঘটে, শুধু তাতেই মোড দুটির পার্থক্য (`service/client.rs`,
লাইন 886–964):

- **`Initialize`** কখনো পাঠায় না `server/discover`। এটি `initialize`
  হ্যান্ডশেক চালায় `ClientConfig` সংস্করণ দিয়ে।
- **`Discover { preferred_versions }`** একটি পুরোনো পিয়ারের ত্রুটি ফেরত দেয়:
  "Discover মোড ফলব্যাক করে না" (লাইন 902)। এতে কোনো বিল্ট-ইন টাইমআউট নেই,
  তাই নীরব পিয়ারের অপেক্ষায় থাকে।
- **`Auto { preferred_versions, legacy_version }`** চালায় `initialize` পুরোনো উত্তর পাওয়ার পর।
  এটি ব্যর্থ হলে, ফেরত দেয় `LegacyFallbackFailed` উভয়
  ত্রুটিসহ (লাইন 924–937)। পিয়ার উত্তর না দিলেও এটি ফলব্যাক করে
  10 সেকেন্ডের (`DEFAULT_AUTO_DISCOVER_TIMEOUT`মধ্যে, লাইন 764)এ, এবং এরপর উপেক্ষা করে
  দেরিতে আসা Discover উত্তর (লাইন 939–951)। ফলব্যাক `initialize` ব্যবহার করে
  `legacy_version` যদি এটি `Some`হয়, অন্যথায় `ClientConfig` সংস্করণ
  (লাইন 926–928 এবং 941–943).

এর `ClientConfig` সংস্করণটি ডিফল্টভাবে `ProtocolVersion::LATEST`হয়, যা হলো
2026-07-28 (`model.rs`লাইন 156–159 এবং 176)। ওই সংস্করণে কোনো
হ্যান্ডশেক নেই, তাই সংস্করণ নির্দিষ্ট না করা `Auto` ফলব্যাক পাঠায় `initialize` দিয়ে
`"protocolVersion": "2026-07-28"`এটি নির্দিষ্ট করুন
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`লাইন 201)। 10-সেকেন্ডের টাইমআউটটি
`serve_with_lifecycle` (লাইন 862).

### দিয়ে কনফিগার করা যায় না

পরিমাপ করা নির্বাচন `lifecycle`
আমরা পাঠের স্থির করা পিয়ারগুলোর সঙ্গে প্রতিটি মোড পরীক্ষা করেছি, ব্যবহার করে
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
প্রথম পাঁচটি সারিতে ব্যবহৃত হয়েছে `legacy_peer.py --discover-error <reply>`। HTTP
সারিগুলোতে ব্যবহৃত হয়েছে `http_peer.py --discover-status <status>`। তারিখটি হলো সেই সংস্করণ, যা
জানিয়েছে; অন্য যেকোনো কিছু হলো স্টার্টআপ `peer_info().protocol_version` ত্রুটি।
পিন করা বা না-পিন করা—উভয় অবস্থায় একই ফল দিয়েছে `Auto` পিয়ার উত্তর
`legacy_version`.

| 20 সেকেন্ড পরও কোনো ফল নেই | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10 সেকেন্ড পর 2025-11-25 | HTTP 400, খালি বডি |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 সার্ভার | `-32022` | 2026-07-28 | 2026-07-28 |

পিন করা ওয়্যার-পর্যায়ে গুরুত্বপূর্ণ, এই টেবিলে নয়। ফলব্যাকের সময়, সংস্করণ পিন না করা থাকলে `Auto`
পাঠায় `initialize` দিয়ে `"protocolVersion": "2026-07-28"`এবং পিন করা থাকলে `Auto`
2025-11-25 পাঠায়।

আপনার ক্লায়েন্টের জন্য এর অর্থ:

- `Auto` যেকোনো পুরোনো-সদৃশ ত্রুটিতে ডাউনগ্রেড করে, যার মধ্যে রয়েছে `-32602` এবং
  `-32000`এবং ধীর পিয়ারও। স্টার্টআপের পর, পরীক্ষা করুন
  `peer_info().protocol_version` এবং ডাউনগ্রেডের তথ্য লগ করুন, অথবা ডাউনগ্রেড প্রত্যাখ্যান করুন।
- `Auto` HTTP 401 বা 403-এ ডাউনগ্রেড করে না, তাই একটি অথেনটিকেশন ফ্রন্ট একে
  পুরোনো হ্যান্ডশেকে ঠেলে দিতে পারে না।
- `Discover` কখনো ডাউনগ্রেড করে না, তবে নীরব পিয়ারের ক্ষেত্রে টাইমআউট হয় না।
  মুড়ে দিন `serve_with_lifecycle` এর মধ্যে `tokio::time::timeout`.
- একটি `Initialize` ক্লায়েন্ট 2026-07-28-কেবল-সমর্থিত সার্ভারে পৌঁছাতে পারে না।

## বিদ্যমান Rust HTTP ক্লায়েন্টটি Discover ব্যবহার করে

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
পাঠ 06-এ কল করে `serve_with_lifecycle` দিয়ে
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ব্যবহার করে `StreamableHttpClientTransport` (লাইন 20–27)। এটি নির্বাচিত
সংস্করণটি `peer_info()` (লাইন 32 এবং 40 থেকে ছাপে)। এর
`with_protocol_version(V_2026_07_28)` কলটি (লাইন 14–18) Discover নির্বাচনকে প্রভাবিত করে না।
যেহেতু এতে ফলব্যাক নেই, তাই প্রতিটি পুরোনো পিয়ারের সঙ্গে এটি ব্যর্থ হয়।

এর ক্ষেত্রে
`http_peer.py`এটি প্রস্থান করে `-32600` খালি 400-এর জন্য `AuthRequired` এর জন্য
401, এবং `InsufficientScope` 403-এর জন্য। এর স্মোক টেস্ট যাচাই করে যে
অনুরোধগুলো `server/discover`, `tools/list`হয়, তারপর `tools/call`হয়, এবং
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`প্রতি-অনুরোধ `_meta`হয়, কোনো
`Mcp-Session-Id`.

## MRTR-সচেতন প্রতিক্রিয়ার ধরন

- **সার্ভার.** `ServerHandler::call_tool` ফেরত দেয় `CallToolResponse`নয়
  `CallToolResult` (`handler/server.rs`লাইন 639). `get_prompt` এবং
  `read_resource` ফেরত দেয় `GetPromptResponse` এবং `ReadResourceResponse`
  (লাইন 511 এবং 553). `CallToolResponse` হয় `Complete`, `InputRequired`অথবা
  `Task` (`model/mrtr.rs`লাইন 105–113)এবং `CallToolResult` দিয়ে রূপান্তর করে
  `.into()` (লাইন 115)। rmcp পাঠায় `input_required` শুধু 2026-07-28 পিয়ারদের কাছে
  (`handler/server.rs`লাইন 86–113).
- **ক্লায়েন্ট.** `RunningService::call_tool` উত্তর দেয় `input_required` রাউন্ড
  এর মধ্য দিয়ে `ClientHandler`পর্যন্ত `DEFAULT_MRTR_MAX_ROUNDS` (10)এবং
  চূড়ান্ত একটি `CallToolResult` (`service/client.rs`ফেরত দেয়, লাইন 2417;
  `model/mrtr.rs`লাইন 53). `Peer::call_tool` একটি রাউন্ড পাঠায় এবং
  MRTR বা টাস্কের উত্তরকে অপ্রত্যাশিত হিসেবে গণ্য করে (লাইন 1832)। কাঁচা উত্তর দেখতে, ব্যবহার করুন
  `call_tool_once` (লাইন 1583).

পাঠ 17-এর সার্ভার ফেরত দেয় `Complete` শুধু ফলাফল। এটি পরীক্ষা করে না
`InputRequired` অথবা `Task`.

## প্রতি-অনুরোধ হ্যান্ডলারের বাইরে অবস্থা রাখুন

rmcp-v3.0.0 রিলিজ নোটে বলা হয়েছে: "RMCP প্রতিটি
অনুরোধের জন্য নতুন হ্যান্ডলার তৈরি করে, তাই স্থায়ী অবস্থা হ্যান্ডলারের বাইরে রাখতে হবে।"
`StreamableHttpServerConfig` ডকুমেন্টেশনে আরও বলা হয়েছে, 2026-07-28-এর অনুরোধগুলো
পুরোনো সেশন সেটিং যা-ই হোক, "সবসময় স্টেটলেসভাবে পরিবেশিত হয়"
(`transport/streamable_http_server/tower.rs`লাইন 227–230).

পাঠ 17-এর সার্ভার তার ঝুড়িগুলো রাখে একটি `Store` (একটি
`Arc<Mutex<HashMap>>`) এবং সার্ভিস ফ্যাক্টরিতে প্রতিটি হ্যান্ডলারে এর কপি দেয়
(`replica_app` এর মধ্যে
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

প্রতিটি হ্যান্ডেল এটি তৈরি করা কলারের সঙ্গে আবদ্ধ থাকে, তাই যে ক্লায়েন্ট
একাধিক রেপ্লিকার মধ্যে যায়, সে নিজের ঝুড়ি ধরে রাখতে পারে এবং অন্য কলাররা সেটি ব্যবহার করতে পারে না।

## টিয়ার ও এক্সটেনশন

Rust হলো Tier 1, [SDK তালিকায়](https://modelcontextprotocol.io/docs/sdk).
এ [SDK tiers পেজে](https://modelcontextprotocol.io/community/sdk-tiers)
বলা হয়েছে, Tier 1 SDK-গুলো "প্রতিটি পরীক্ষামূলক নয় এমন ফিচার বাস্তবায়ন করে" এবং
"প্রোটোকল এক্সটেনশন (যেমন Tasks এবং MCP Apps) কোনো
টিয়ারের জন্য বাধ্যতামূলক নয়"। rmcp 3.12.1-এ `io.modelcontextprotocol/tasks`
এক্সটেনশনের ধরন রয়েছে, কিন্তু এই পাঠে সেগুলো পরীক্ষা করা হয়নি। এই কার্ড থেকে Rust-এর এক্সটেনশন
সমর্থন আছে বলে দাবি করবেন না।

## পুরোনো-পিয়ার অনুশীলনী চালান

এই [Rust পুরোনো-পিয়ার অনুশীলনী](../solution/rust/README.md) পাঠের
পুরোনো-পিয়ার/পরীক্ষাগুলো স্থির করা Python পিয়ারগুলোর সঙ্গে চালায়।
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`থেকে
`cargo test --locked` চালান এবং চারটি বাইনারিতে 13টি পরীক্ষা পাস হবে বলে আশা করুন।

পরীক্ষাগুলো পরিমাপ করা নির্বাচনের টেবিল নিশ্চিত করে এবং আরও যোগ করে:

- **`Discover`** শুধু
  `server/discover`পাঠানোর পর পুরোনো পিয়ারের ত্রুটি ফেরত দেয়, তাই এটি কখনো নীরবে ডাউনগ্রেড করে না।
- **`Auto`** পাঠায় `initialize` এবং 2025-11-25 নির্বাচন করে `-32601`,
  `-32602`, `-32000`, একটি খালি HTTP 400 এবং ১০ সেকেন্ড নীরবতা। এটি আরও
  প্রোব থেকে পাওয়া `-32010` ব্যবহার করে। কঠোর আধুনিক পিয়ারের ক্ষেত্রে, সেটি
  শেষ হয় `LegacyFallbackFailed` উভয় ত্রুটিসহ।
- এর পরে `Auto` ফিরে এলে, `initialize` এর কোনো টাইমআউট নেই, তাই স্টার্টআপকে
  `tokio::time::timeout` দিয়ে চালু করুন, উভয় মোডেই।
- rmcp যাচাই করে না `structuredContent` এর বিরুদ্ধে `outputSchema` এ
  ক্লায়েন্টে, তাই অনুশীলনটির `try_tool` যাচাই করে।

## সমতা যাচাই চালান

Rust 1.100.1 এবং Python 3.13.17 ব্যবহার করুন, সঙ্গে `mcp==2.3.0`.
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

প্রত্যাশিত ফলাফল:

- **Cargo:** `4 passed` (ইউনিট পরীক্ষা) এবং `2 passed` (`tests/wire.rs`).
- **প্রোটোকল পরীক্ষা:** `Ran 5 tests` এবং `OK`.
- **ট্রান্সক্রিপ্ট পরীক্ষা:** `Ran 1 test` এবং `OK`। পরীক্ষাটি পুনরায় চালায় সব নয়টি ধাপ
  যৌথ ওয়্যার ট্রান্সক্রিপ্টের।

নির্বাচন সারণির একটি সারি পুনরুৎপাদন করতে, চালান `lifecycle` উদাহরণটি একটি
মোডে (`initialize`, `discover`, `auto`অথবা `auto-pinned`) এবং একটি পিয়ারসহ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

প্রত্যাশিত ফলাফল `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`।
`discover`প্রত্যাশা করুন `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` এবং এক্সিট কোড 1। সময়ের তারতম্য হতে পারে।

একটি HTTP পিয়ারের জন্য, চালু করুন `http_peer.py` একটি টার্মিনালে। এটি দেখায়
`Serving http://127.0.0.1:<port>/mcp`। দ্বিতীয় টার্মিনালে, সেই URL দিন:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

লেসন 06 ক্লায়েন্টের স্মোক টেস্ট চালাতে, এখান থেকে
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

প্রত্যাশিত ফলাফল `1 passed` থেকে `tests/smoke.rs`.

এই পরীক্ষাগুলো আবিষ্কার, প্রতিটি অনুরোধের এনভেলপ ও সংস্করণ-সংক্রান্ত ত্রুটি,
নির্দিষ্ট টুল-ক্রমসহ ক্যাশে-সংকেত, দুই প্রতিলিপি জুড়ে কলকারীর সঙ্গে আবদ্ধ একটি হ্যান্ডেল,
এবং স্থির পিয়ারগুলোর বিপরীতে জীবনচক্র নির্বাচন পরীক্ষা করে। এগুলো অন্তর্ভুক্ত করে না
MRTR `input_required` রাউন্ড, `subscriptions/listen`রিসোর্স, অথবা কোনো
এক্সটেনশন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->