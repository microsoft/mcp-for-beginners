# Rust-এ স্টেটলেস কোর

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

আবিষ্কার, প্রতি-কলের মেটাডেটা, সুস্পষ্ট হ্যান্ডেল এবং ক্রস-রেপ্লিকা
অনুমোদনের জন্য অফিসিয়াল Rust SDK (`rmcp`)। পড়ুন
[পাঠটি এবং শুধু-স্থানীয় পরিচয়সংক্রান্ত সতর্কতা](../../README.md) HTTP
মোড চালানোর আগে। এই পোর্টে Python,
TypeScript এবং C# সমাধানগুলোর মতোই টুল, ওয়্যার আচরণ এবং পরীক্ষা রয়েছে।

## পূর্বশর্ত ও সেটআপ

Rust 1.100.1 ব্যবহার করুন (এডিশন ২০২৪, `rust-version = "1.100"`)। ক্রেটটি পিন করে
`rmcp = "=3.12.1"`; `Cargo.lock` কমিট করা আছে, তাই সব সময় পাস করুন `--locked`।
এই ডিরেক্টরিতে:

```powershell
cargo build --locked
```

ক্লায়েন্ট চালানোর আগে বিল্ড করুন: এটি পাশের `server` বাইনারিটি চালায়
একই `target` ফোল্ডার থেকে। Python 3.13.17 এবং `mcp==2.3.0` শুধু
ভাগ করা প্রোটোকল পরীক্ষাগুলোর জন্য প্রয়োজন [যাচাই করুন](#verify).

## চালান

```powershell
cargo run --locked --quiet --bin client
```

প্রত্যাশিত আউটপুট:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP-এর জন্য, এই সার্ভারটি চালু রাখুন। এটি প্রিন্ট করে
`{"url":"http://127.0.0.1:8017/mcp"}`; পাস করুন `--port 0` একটি ক্ষণস্থায়ী পোর্টের জন্য।

```powershell
cargo run --locked --quiet --bin server -- --http
```

অন্য একটি টার্মিনালে:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

একই লাইনগুলো প্রত্যাশা করুন, তবে `Created on A; continued on B` (ক্রমটি
উল্টো হতে পারে)। Ctrl+C দিয়ে সার্ভার বন্ধ করুন।

## যাচাই করুন

এই ফোল্ডার থেকে চালান `cargo build --locked`। macOS বা Linux-এ,
ব্যবহার করুন `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

প্রত্যাশা করুন `4 passed` (ইউনিট) এবং `2 passed` (`tests/wire.rs`) Cargo থেকে, পাঁচটি
সফল প্রোটোকল পরীক্ষা, একটি সফল ট্রান্সক্রিপ্ট পরীক্ষা (টি ওয়্যার ধাপ)এবং দুটি
তালিকাভুক্ত টুল। `tools/call` ফলাফলে রয়েছে একটি `basket_id` এবং
`"replica": "stdio"`.

Python harness-গুলোকে বিল্ড করা বাইনারিটির দিকে নির্দেশ করুন, `cargo run`-এর দিকে নয়। প্রতিটি harness
প্রতি উত্তরের জন্য ১৫ সেকেন্ড অপেক্ষা করে, আর ঠান্ডা `cargo run` কম্পাইল সেই সময়সীমার
মধ্যেই গণনা হয়।

## এখানে rmcp কী করে আর কী করে না

এই নমুনায় অতিরিক্ত কোড ছাড়াই rmcp 3.12.1 যা দেয়:

- `server/discover` এবং প্রতি-অনুরোধ `_meta` যাচাই। অসমর্থিত সংস্করণ
  ফেরত দেয় `-32022`; অনুপস্থিত মেটাডেটা ফেরত দেয় `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, ক্যাশ-ইঙ্গিত ক্ষেত্র এবং `Mcp-Method`/`Mcp-Name`
  হেডার যাচাই (`-32020`).
- ক্লায়েন্টের জীবনচক্র, প্রতি-অনুরোধের মেটাডেটা,
  `RunningService::call_tool`-এ MRTR রাউন্ড এবং স্ট্যান্ডার্ড HTTP হেডার।
- লুপব্যাক `Host` এবং `Origin` যাচাই; শুধু `localhost` এবং `127.0.0.1` অরিজিন
  HTTP ব্যবহার করে এমনগুলোই গ্রহণ করা হয়।

এই নমুনাটি যা বাস্তবায়ন করে:

- **টুলের ক্রম.** `ToolRouter::list_all()` টুলগুলোকে নাম অনুসারে সাজায়
  (`handler/server/router/tool.rs`), তাই `list_tools` হাতে লিখে রাখা হয়েছে, যাতে
  `create_basket` -এর আগে থাকে `add_document`। এটি সেট করে `ttlMs: 0` এবং
  `cacheScope: "private"`.
- **ইচ্ছাকৃত `1900-01-01` প্রোব.** STDIO-তে, ক্লায়েন্ট একটি অনুরোধের জন্য
  `_meta` ওভাররাইড করে `PeerRequestOptions::with_meta`। HTTP-তে, এটি
  একটি কাঁচা POST পাঠায়: SDK ট্রান্সপোর্ট যোগ করে `Mcp-Method` শুধু
  2026-07-28 বা তার পরের সংস্করণে (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **পরিচয়, রেপ্লিকা এবং গেটওয়ে.** axum মিডলওয়্যারটি প্রয়োগ করে
  শিক্ষামূলক টোকেন এবং শুধু লুপব্যাক Origins গ্রহণ করে। rmcp HTTP অনুরোধটি
  `Parts` অনুরোধের কনটেক্সটে কপি করে, যেখান থেকে হ্যান্ডলার কলকারীর তথ্য পড়ে।
  দুটি রেপ্লিকা এবং রাউন্ড-রবিন গেটওয়ে axum-এর, rmcp-এর নয়।
- **হ্যান্ডেল.** স্টোর, ২৪-বাইটের র‍্যান্ডম হ্যান্ডেল, পাঁচ মিনিটের মেয়াদোত্তীর্ণ সময় এবং
  ১০০-ঝুড়ির সীমা রয়েছে `Store`-এ, যা একটি `Arc`.

এই নমুনাটি রিসোর্স প্রকাশ করে না, তাই এটি যাচাই করে না যে `resources/read`
ফেরত দেয় `-32602` অনুপস্থিত রিসোর্সের ক্ষেত্রে। এটি MRTR
`input_required` ফলাফল, `subscriptions/listen`, বা Tasks এক্সটেনশনও পরীক্ষা করে না। rmcp
এগুলোর সবকটির জন্য টাইপ রয়েছে, কিন্তু এই পাঠে সেগুলো যাচাই করা হয় না।

### Windows GNU টুলচেইন সংক্রান্ত নোট

আমরা যাচাই করেছি `x86_64-pc-windows-gnu`দিয়ে, কারণ MSVC টুলচেইনের জন্য প্রয়োজন
Visual Studio Build Tools। GNU টুলচেইন ব্যবহার করলে:

- নির্ভরতা `windows-link` প্রয়োজন `dlltool`, যার জন্য একটি অ্যাসেম্বলার দরকার
  (`as.exe`) যা Rust GNU টুলচেইনের সঙ্গে আসে না। টুলচেইনের
  `dlltool` চলে `as` নিজস্ব ফোল্ডার থেকে, `PATH`থেকে নয়, তাই একটি MinGW-w64 কপি করুন
  binutils `as.exe` (এবং DLL-গুলো এর পাশে) -এ। আবার চালালে
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`।
  যা রেখেছিল `as.exe` শুধু `PATH` ব্যর্থ হয়েছিল `CreateProcess`.
- MinGW `dlltool` ২৬০ অক্ষরের বেশি দৈর্ঘ্যের পাথে ব্যর্থ হয়। বিল্ড
  যদি জানায় `Can't open def file`, একটি ছোট `CARGO_TARGET_DIR`সেট করুন, যেমন
  `C:\t`। বাইনারিগুলো তখন `target\debug`.

এর বদলে সেখানেই থাকে।
এই ধাপগুলো শুধু Windows GNU টুলচেইনের ক্ষেত্রে প্রযোজ্য। Linux, macOS এবং MSVC

## বিল্ড এই নমুনার জন্য চালানো হয়নি।

স্থানান্তরের পার্থক্য
এগুলো হলো ২০২৫-১১-২৫-সময়ের rmcp 2.x সার্ভার ও ক্লায়েন্ট থেকে এই

- **২০২৬-০৭-২৮ নমুনায় করা পরিবর্তন। 2026-07-28 সমর্থনসহ প্রথম রিলিজ ছিল rmcp 3.0.0।.** ক্লায়েন্ট চালু করা `client_config.serve(transport)` rmcp 2.x-এ,
  `initialize`চলে `notifications/initialized`, তারপর
  `serve_with_lifecycle` । এই ক্লায়েন্ট কল করে
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  দিয়ে `server/discover` । এটি
  সার্ভার তালিকাভুক্ত করে, সেখান থেকে প্রথম পছন্দের সংস্করণটি বেছে নেয়।
- **হ্যান্ডশেক.** ২০২৫-১১-২৫ সেশন একবার সমঝোতার মাধ্যমে নির্ধারিত হয়। 2026-07-28-এ কোনো
  হ্যান্ডশেক নেই। এই সার্ভার শুধু 2026-07-28 তালিকাভুক্ত করে, তাই rmcp পুরোনো
  `initialize` সংস্করণকে `-32022`.
- **দিয়ে প্রত্যাখ্যান করে.** অনুরোধের মেটাডেটা
  ২০২৫-১১-২৫-এ, সেশনে সংস্করণ ও `_meta` সক্ষমতা থাকত। এখন প্রতিটি অনুরোধে থাকে
  প্রোটোকল সংস্করণসহ,
  ক্লায়েন্টের তথ্য এবং ক্লায়েন্টের সক্ষমতা। সার্ভার অসমর্থিত (`-32022`) সংস্করণ (`-32602`).
- **অথবা অনুপস্থিত ক্ষেত্র.** প্রত্যাখ্যান করে `Mcp-Session-Id`HTTP
  `with_stateful_mode`২০২৫-১১-২৫ সার্ভারগুলো ব্যবহার করে
  `with_legacy_session_mode(false)` (, একটি GET স্ট্রিম এবং `with_stateful_mode`) । এই সার্ভার কোনো সেশন হেডার পাঠায় না। এটি ব্যবহার করে
  `with_stateless_protocol_metadata_required(true)`.
- **নাম পরিবর্তন করে.** এবং
  সার্ভারের অবস্থা
  হ্যান্ডলারের অবস্থা আগে একটি সেশনের জন্য স্থায়ী থাকত। HTTP-তে, rmcp
- **এখন প্রতি অনুরোধে নতুন হ্যান্ডলার তৈরি করে, তাই ঝুড়ির স্টোরটি এর বাইরে থাকে.** `call_tool` । `CallToolResult`টুলের ফলাফল
  আগে ফেরত দিত `CallToolResponse`; `.into()` । এখন এটি
  `CallToolResult`.
- **MRTR-সচেতন ফলাফল ফেরত দেয়.** একটি
  `supported_protocol_versions()` -কে রূপান্তর করে `get_info().with_protocol_version(...)`
  সংস্করণ নীতি `Discover`সংস্করণ আগে অনির্দিষ্ট থাকত। এখন `Auto`এবং
  2026-07-28 নির্দেশ করে। ক্লায়েন্ট ব্যবহার করে

, `Discover` -এর বদলে `Auto` , তাই পুরোনো কোনো পিয়ার
[ত্রুটি হিসেবে গণ্য হয়, নীরবে নিম্নতর সংস্করণে নামিয়ে আনা হয় না।](../../../20-migrate-legacy-peer/cards/rust.md)কীভাবে
এবং `lifecycle` প্রোটোকল বেছে নেয়, তা জানতে দেখুন

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Rust স্থানান্তর কার্ড `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`। নিজে
মোডগুলোর তুলনা করতে, `initialize`, `discover`, `auto`চালান `auto-pinned`পিয়ারের বিপরীতে উদাহরণটি:
প্রত্যাশিত `http <url>` ।

মোডগুলো হলো

- [, এবং](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  । HTTP [পিয়ারের জন্য, কমান্ডের বদলে](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [পাস করুন।](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  সূত্র: [rmcp-v3.0.0 রিলিজ নোট](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- এবং [RMCP 3.0 স্থানান্তর নির্দেশিকা](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [rmcp-v3.12.1 রিলিজ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  এবং এর [চেঞ্জলগ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->