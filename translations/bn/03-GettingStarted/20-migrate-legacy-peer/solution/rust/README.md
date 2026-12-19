# Rust-এ পুরোনো-পিয়ার অনুশীলন

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

এই Cargo প্রজেক্টে পাঠের পুরোনো-পিয়ার/আধুনিক-পিয়ার অনুশীলনটি চালানো হয়
অফিশিয়াল Rust SDK `rmcp` 3.12.1 দিয়ে। পরীক্ষাগুলোতে স্থির Python পিয়ারগুলো চালু হয়
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)-এর সঙ্গে সংযোগ স্থাপন করে, প্রতিটি rmcp lifecycle mode ব্যবহার করে, এবং রেকর্ড করে
প্রতিটি JSON-RPC বার্তা। এগুলো প্রমাণ করে কোন revision ব্যবহৃত হয়েছে, নীরবে
downgrade হলে ব্যর্থ হয়, এবং অসমর্থিত feature-কে ব্যর্থ feature থেকে আলাদাভাবে জানায়।
আগে পড়ুন [পাঠটি](../../README.md) এবং
[Rust migration card](../../cards/rust.md) ।

## পূর্বশর্ত

- Rust 1.100.1 (edition 2024 `rust-version = "1.100"`)। ক্রেটে নির্দিষ্টভাবে ব্যবহৃত হয়েছে
  `rmcp = "=3.12.1"`এবং `Cargo.lock` কমিট করা আছে, তাই সব সময় পাস করুন
  `--locked`.
- Python 3.13 `PATH` সংস্করণটি `python`হিসেবে। পিয়ারগুলোতে শুধু স্ট্যান্ডার্ড লাইব্রেরি ব্যবহার করা হয়েছে,
  তাই কিছু ইনস্টল করতে হবে না। অন্য interpreter ব্যবহার করতে চাইলে, `PYTHON`
  environment variable-এ তার পাথ সেট করুন।

HTTP পরীক্ষাগুলোতে TLS ছাড়া rmcp-এর reqwest transport ব্যবহৃত হয়, তাই build-এর
জন্য C compiler
[Windows GNU toolchain notes](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
পাঠ 17 থেকে অনুসরণ করুন।

## পরীক্ষাগুলো চালান

এই ফোল্ডার থেকে:

```powershell
cargo test --locked
```

প্রতিটি test binary-র জন্য একটি করে মোট চারটি ফলাফলের লাইন দেখতে পাবেন:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` চালাতে প্রায় ১৩ সেকেন্ড লাগে, কারণ `Auto` ১০ সেকেন্ড অপেক্ষা করে
নীরব পিয়ারের জন্য, তারপর fallback করে। প্রতিটি startup-এ সময়সীমা আছে,
তাই কোনো পিয়ার ত্রুটিপূর্ণ হলে পরীক্ষা আটকে না থেকে ব্যর্থ হয়।

## প্রজেক্টে কী আছে

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) -এ সহায়ক ফাংশনগুলো আছে। এগুলো অনুকরণ করে
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` যেকোনো rmcp client transport-কে মোড়ায় এবং প্রতিটি বার্তা লেখে একটি
    `Trace`ফাইলে, `{"dir", "message"}` Python trace-এর মতো একই বিন্যাসে।
  - `connect` কল করে `serve_with_lifecycle` এর ভেতরে `tokio::time::timeout`.
  - `refuse_downgrade` ব্যর্থ হয়, যদি rmcp 2026-07-28 নির্বাচন না করে।
  - `prove_revision` এবং `require_modern` শুধু trace দেখে নির্ধারণ করে
    কোন revision ব্যবহৃত হয়েছে।
  - `try_tool` এবং `try_resources` ফেরত দেয় `ok`, `unsupported`, অথবা `failed`.
  - `check_output` যাচাই করে `structuredContent` tool-এর
    `outputSchema`সঙ্গে। এতে অন্তর্ভুক্ত রয়েছে `type`, `properties`, `required`, এবং `items`,
    যা এই পাঠের tool-এর জন্য যথেষ্ট। production-এ সম্পূর্ণ JSON Schema validator
    ব্যবহার করুন।
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) কীভাবে `Discover` এবং `Auto`
  একটি revision নির্বাচন করে, তা দেখায়।
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP reply-গুলো দেখায়।
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) অসমর্থিত ও ব্যর্থ
  ফলাফল এবং output schema দেখায়।

পিয়ারগুলো হলো:

| পিয়ার | আচরণ |
| --- | --- |
| `auth_error_peer.py` সহ `WEATHER_TOKEN=let-me-in` | কঠোর 2026-07-28 server। এটি প্রত্যাখ্যান করে `initialize` সহ `-32022`। token না থাকলে, `get_forecast` ফেরত দেয় `-32010`. |
| `legacy_peer.py --discover-error <reply>` | স্থির 2025-11-25 server, যাতে শুধু `tools` capability রয়েছে। `<reply>` উত্তর দেওয়ার ধরন নির্ধারণ করে `server/discover`. |
| `broken_peer.py --mode silent` | request পড়ে, কিন্তু কখনো উত্তর দেয় না। |
| `http_peer.py --discover-status <status>` | স্থির 2025-11-25 Streamable HTTP server, যা উত্তর দেয় `server/discover` সহ `<status>`. |

## প্রতিটি পরীক্ষা কী প্রমাণ করে

| পরীক্ষা | যা প্রমাণ করে | স্পেসিফিকেশনের নিয়ম |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 নির্বাচন করে। wire-এ থাকে `server/discover`, `tools/list`, `tools/call`, কিন্তু কোনো `initialize`. `get_forecast` ফেরত দেয় `structuredContent` যা তার `outputSchema`এর সঙ্গে মেলে, এবং `require_modern` trace গ্রহণ করে। | দুই যুগের client "**করা উচিত** দিয়ে probe করা `server/discover` অন্য কোনো request পাঠানোর আগে" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | এর বিপরীতে `-32601`, `-32602`, এবং `-32000`, `Discover` শুধু `server/discover`. `Auto` পাঠানোর পর পিয়ারের error ফেরত দেয় `initialize` 2025-11-25-এ পাঠায় এবং 2025-11-25 নির্বাচন করে, এবং `refuse_downgrade` এটি ধরে ফেলে। একটি `{}` ফলাফল উভয় mode থামায়, যাতে থাকে `ExpectedInitResult`। আধুনিক পিয়ারের বিপরীতে, `Auto` এটিও 2026-07-28 নির্বাচন করে। | "fallback **অবশ্যই নয়** একটি নির্দিষ্ট error code-এর ওপর নির্ভরশীল" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। আধুনিক-only client পুরোনো server-এর বিপরীতে ব্যর্থ হয়: "stdio-তে, client-দের **করা উচিত** আগে `server/discover` পাঠিয়ে নিশ্চিতভাবে ব্যর্থ হতে; এরপর client ব্যবহারকারীকে করণীয়সহ একটি error দেখায়" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ছাড়া `legacy_version`, fallback `initialize` 2026-07-28 চায়, যা `ClientConfig` version। পুরোনো পিয়ার তবুও 2025-11-25-এ উত্তর দেয়। | SDK-এর আচরণ। দেখুন [কার্ডটি](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | trace guard 2025-11-25 trace প্রত্যাখ্যান করে, যদিও tool call সফল হয়েছে। ব্যর্থ `Discover` একটি অপ্রমাণিত trace রেখে যায়, guard সেটিও প্রত্যাখ্যান করে। | একই versioning নিয়ম: করণীয়সহ error দেখান, নীরবে চালাবেন না। |
| `silent_peers_are_bounded` | `Auto` ১০ সেকেন্ড নীরবতার পর fallback করে। `Discover` নিজে থেকে কখনো ফেরত আসে না, তাই caller-এর সীমা (এখানে ৩ সেকেন্ড) এটিকে থামায়। fallback করার `Auto` পর, এটি অপেক্ষা করে `initialize` যার নিজস্ব কোনো সীমা নেই, তাই মৃত পিয়ারকে শুধু caller-এর সীমাই থামায় (এখানে ১৩ সেকেন্ড). | যে পিয়ার "যুক্তিসংগত সময়সীমার মধ্যে সাড়া দেয় না", সেটি পুরোনো ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | এর ক্ষেত্রে 401 বা 403 `server/discover` উভয় mode থামায়, এবং `WWW-Authenticate` এর challenge `auth_challenge()`। কোনোটিই পাঠায় না `initialize`. | 401 ও 403 আসে [অনুমোদন](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)থেকে, versioning থেকে নয়; তাই এগুলো যুগের প্রমাণ নয় (পাঠের নীতি). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp খালি 400-কে `-32600`. `Discover` এ রূপান্তর করে; `Auto` 2025-11-25-এ fallback করে। | দুই যুগের client "**পারতে পারে** আগে আধুনিক request পাঠিয়ে server কোন যুগের তা শনাক্ত করতে। `400 Bad Request`-এ, client **করা উচিত** fallback করার আগে response body পরীক্ষা করা" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | পুরোনো পিয়ারের নেই `resources` capability এবং নেই `get_alerts` tool। দুটিই `unsupported`এবং wire-এ নেই `resources/list` এবং আছে মাত্র একটি `tools/call`, এর জন্য `get_forecast`. | উভয় পক্ষ **অবশ্যই** "শুধু সফলভাবে আলোচিত capability-ই ব্যবহার করতে হবে" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token ছাড়া, `get_forecast` ফেরত দেয় `-32010`। ফলাফলটি `failed`, client 2026-07-28-এই থাকে, এবং কোনো কিছুই পাঠায় না `initialize`, উভয় mode-এই। | কোন যুগ তা শুধু probe-ই নির্ধারণ করে। ব্যর্থ call হলো অনুসন্ধানে ব্যর্থতা (পাঠের নীতি). |
| `a_guarded_discover_fails_both_modes` | পিয়ার যখন প্রত্যাখ্যান করে `server/discover` সহ `-32010`, `Discover` ফেরত দেয় `-32010`. `Auto` তখন এটিকে পুরোনো হিসেবে ধরে, পাঠায় `initialize`, এবং ফেরত দেয় `LegacyFallbackFailed` সহ `-32010` এবং কঠোর পিয়ারের `-32022`. | স্বীকৃত আধুনিক error ছাড়া অন্য যেকোনো কিছুই "একটি পুরোনো server শনাক্ত করে" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))। পাঠের নীতি permission error-এ fallback করে না; Rust-এ, এর জন্য ব্যবহার করুন `Discover` । |
| `output_that_breaks_the_schema_is_a_failure` | সহ `--bad-output`, rmcp-এর `call_tool` ত্রুটিপূর্ণ `structuredContent` সফলতা হিসেবে ফেরত দেয়। `try_tool` জানায় `failed`, উভয় যুগেই। | "Server-গুলো **অবশ্যই** এই schema-র সঙ্গে সামঞ্জস্যপূর্ণ structured result দিতে হবে। Client-দের **করা উচিত** এই schema অনুযায়ী structured result যাচাই করা" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

এর দুটি unit test `src/lib.rs` যাচাই করে `check_output` এবং নিশ্চিত করে যে
`prove_revision` 2026-07-28 `_meta` version ছাড়া request শনাক্ত করে।

## rmcp কী করে এবং কী করে না

rmcp 3.12.1-এ আমরা এই আচরণগুলো পর্যবেক্ষণ করেছি। source line-গুলো আছে
[Rust migration card-এ](../../cards/rust.md).

- `Discover` কখনো fallback করে না। এটি পিয়ারের error ফেরত দেয়, এবং এর নিজস্ব
  কোনো timeout নেই।
- `Auto` probe-তে যেকোনো JSON-RPC error হলেই fallback করে, তবে আধুনিক
  error-গুলো `-32022`, `-32021`ও `-32020`বাদে। পরীক্ষাগুলোতে HTTP `-32601`,
  `-32602`, `-32000`, `-32600` (-এর ক্ষেত্রে)এবং `-32010`দেখানো হয়েছে। এটি
  ১০ সেকেন্ড নীরবতার পরও fallback করে। এই timeout কনফিগার করা যায় না।
- fallback করার `Auto` পর, `initialize` request-এর কোনো timeout নেই। মোড়ান
  startup-কে `tokio::time::timeout` উভয় mode-এই।
- এমন কোনো সফলতা যা `DiscoverResult`নয়, যেমন `{}`, উভয় mode থামায়
  সহ `ExpectedInitResult`। পাঠের stdio সারণি ওই reply-কে
  পুরোনো হিসেবে বিবেচনা করে, তাই `Auto` যেখানে পাঠ অনুযায়ী fallback করা যেতে পারে, সেখানে fallback করে না।
- HTTP-তে, 401 বা 403 transport error হিসেবেই থাকে, তাই `Auto` নিচে
  downgrade করে না। `auth_challenge()` ফেরত দেয় `WWW-Authenticate` উভয়ের জন্য মানটি,
  কিন্তু `is_authorization_required()` হয় `true` শুধু 401-এর ক্ষেত্রে।
- rmcp যাচাই করে না `structuredContent` এর বিপরীতে `outputSchema` -কে
  client-এ। নিজেই যাচাই করুন, যেমন `try_tool` করে।

## যাচাই করা হয়নি

- **অন্যান্য প্ল্যাটফর্ম.** আমরা পরীক্ষাগুলো শুধু Windows-এ
  `x86_64-pc-windows-gnu` toolchain দিয়ে চালিয়েছি। Linux, macOS এবং MSVC build
  চালানো হয়নি।
- **ফরম্যাটিং ও lint.** `rustfmt` এবং `clippy` validation toolchain-এ ইনস্টল করা ছিল না, তাই
  ও `cargo fmt --check` এবং `cargo clippy` চালানো
  হয়নি।
- **পরীক্ষার আওতার বাইরে.** পরীক্ষাগুলো যাচাই করে না `-32022` পুনঃচেষ্টা,
  `-32020` অথবা `-32021` probe-এ `input_required` round, কিংবা
  Tasks extension। এই পাঠে কোনো স্থির পিয়ার এসব reply তৈরি করে না।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->