# راهنمای مهاجرت Rust

> این درس مربوط به [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از این راهنما برای انتقال یک همتای Rust MCP از بازبینی 2025-11-25 به
نسخهٔ 2026-07-28 با SDK رسمی استفاده کنید؛ `rmcp` 3.12.1. این راهنما توضیح می‌دهد که کلاینت چگونه
یک بازبینی را انتخاب می‌کند، انواع پاسخ آگاه از MRTR چگونه‌اند و وضعیت سرور کجا
نگهداری می‌شود. این راهنما تمرین‌های افزونه ندارد.

پیوندهای منبع به
[`rmcp-v3.12.1` برچسب](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
مسیرها نسبت به `crates/rmcp/src`.

## نقطهٔ ورود را انتخاب کنید

- **کلاینت.** `ServiceExt::serve` همچنان از نسخهٔ قدیمی `initialize`
  مذاکرهٔ اولیه (`service/client.rs`، خط 746)استفاده می‌کند. برای ارتباط با نسخهٔ 2026-07-28، فراخوانی کنید
  `ClientServiceExt::serve_with_lifecycle` (خط 768) با
  `ClientLifecycleMode` (خطوط 749–762). یادداشت‌های انتشار
  [نسخهٔ rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  می‌گویند کلاینت‌ها «برای استفاده از این چرخهٔ عمر، باید انتخاب کنند `serve_with_lifecycle` و
  `ClientLifecycleMode::Discover` یا `Auto`".
- **سرور.** نسخه‌های پشتیبانی‌شده را از
  `ServerHandler::supported_protocol_versions`برگرداند. اگر فهرست هیچ نسخه‌ای نداشته باشد
  در مذاکرهٔ اولیه، rmcp درخواست را رد می‌کند `initialize` با `-32022`
  (`service/server.rs`, `negotiate_protocol_version`، خطوط 478–505). از طریق
  HTTP، از `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (که نامش از `with_stateful_mode` تغییر کرده است، استفاده کنید
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## نحوهٔ انتخاب بازبینی توسط Discover و Auto

هر دو حالت ابتدا `server/discover` را از طریق `discover_startup`
(`service/client.rs`، خطوط 1070–1190، ارسال می‌کنند):

- مقدار `_meta` درخواست نام هر ورودی از `preferred_versions` را به‌ترتیب مشخص می‌کند.
  نسخهٔ موجود در `ClientConfig::with_protocol_version` در اینجا استفاده نمی‌شود.
- در حالت `DiscoverResult`، rmcp نخستین نسخهٔ ترجیحی را که
  سرور فهرست کرده است (`select_protocol_version`انتخاب می‌کند، خط 326). اگر هیچ‌کدام مطابقت نداشته باشند،
  برمی‌گرداند `NoCompatibleProtocolVersion` (خط 1126). مقدار خالی
  `preferred_versions` برمی‌گرداند `NoPreferredProtocolVersion` (خط 1083).
- در حالت `-32022`، rmcp با نسخهٔ ترجیحی بعدی که در
  `data.supported` خطا فهرست شده است، دوباره تلاش می‌کند یا مقدار زیر را برمی‌گرداند `NoCompatibleProtocolVersion`
  (خط 1169).
- پاسخی موفق که از نوع `DiscoverResult`نباشد، مانند `{}`، مقدار زیر را برمی‌گرداند
  `ExpectedInitResult` (خط 1143). هیچ‌یک از دو حالت به نسخهٔ قدیمی برنمی‌گردد.
- هر خطای مرتبطِ دیگر در JSON-RPC، همتا را قدیمی تشخیص می‌دهد (خط 1187),
  به‌جز `-32021` و `-32020`که ردهای مدرن هستند
  (`is_modern_rejection_code`، خط 973). خطاهای انتقال بازگردانده می‌شوند، نه اینکه
  به‌عنوان نسخهٔ قدیمی در نظر گرفته شوند.
- در Streamable HTTP، پاسخ 4xx به `server/discover` به یک خطای مرتبطِ
  JSON-RPC تبدیل می‌شود. rmcp خطای خود سرور را حفظ می‌کند یا برای بدنهٔ خالی یا متنی ساده، خطای زیر را می‌سازد `-32600`
  . پاسخ‌های 401 و 403 همچنان خطاهای انتقال هستند
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  خطوط 412–454).

تفاوت حالت‌ها فقط در مرحلهٔ بعدی است (`service/client.rs`,
خطوط 886–964):

- **`Initialize`** هرگز ارسال نمی‌کند `server/discover`. این حالت `initialize`
  را با نسخهٔ `ClientConfig` اجرا می‌کند.
- **`Discover { preferred_versions }`** خطای همتای قدیمی را برمی‌گرداند:
  «حالت Discover به نسخهٔ قدیمی برنمی‌گردد» (خط 902). مهلت زمانی داخلی ندارد،
  پس منتظر همتای بی‌پاسخ می‌ماند.
- **`Auto { preferred_versions, legacy_version }`** را اجرا می‌کند `initialize` پس از دریافت پاسخ
  قدیمی. اگر آن هم شکست بخورد، مقدار زیر را به‌همراه `LegacyFallbackFailed` هر دو
  خطا برمی‌گرداند (خطوط 924–937). همچنین اگر همتا ظرف
  ۱۰ ثانیه (`DEFAULT_AUTO_DISCOVER_TIMEOUT`پاسخ ندهد، به نسخهٔ قدیمی برمی‌گردد، خط 764)و سپس پاسخ دیرهنگام Discover را نادیده می‌گیرد
  پاسخ (خطوط 939–951). در بازگشت به نسخهٔ قدیمی، `initialize` از
  `legacy_version` استفاده می‌شود، اگر `Some`باشد؛ در غیر این صورت از `ClientConfig` نسخه
  (خطوط 926–928 و 941–943).

نسخهٔ `ClientConfig` پیش‌فرض برابر است با `ProtocolVersion::LATEST`، یعنی
2026-07-28 (`model.rs`، خطوط 156–159 و 176). آن بازبینی فاقد
مذاکرهٔ اولیه است؛ بنابراین بازگشت به نسخهٔ قدیمی بدون نسخهٔ تثبیت‌شده، `Auto` را با `initialize` می‌فرستد
`"protocolVersion": "2026-07-28"`. آن را با
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`تثبیت کنید، خط 201). مهلت ۱۰ثانیه‌ای از طریق
`serve_with_lifecycle` (خط 862).

### انتخاب اندازه‌گیری‌شده

هر حالت را در برابر همتاهای ثابت‌شدهٔ درس و با `lifecycle`
نمونهٔ موجود در
[راهکار هستهٔ بدون‌حالت Rust](../../17-stateless-core/solution/rust/README.md).
اجرا کردیم. پنج ردیف نخست از `legacy_peer.py --discover-error <reply>`استفاده می‌کنند. ردیف‌های HTTP
از `http_peer.py --discover-status <status>`استفاده می‌کنند. یک تاریخ، بازبینی‌ای است که
آن را `peer_info().protocol_version` گزارش کرده است؛ هر چیز دیگری،
خطای راه‌اندازی است. `Auto` با نسخهٔ تثبیت‌شده و بدون آن، نتیجهٔ یکسانی داد
`legacy_version`.

| پاسخ همتا | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | پس از ۲۰ ثانیه پاسخی دریافت نشد | پس از ۱۰ ثانیه: 2025-11-25 |
| HTTP 400، بدنهٔ خالی | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| سرور Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

تثبیت نسخه روی سیم اهمیت دارد، نه در این جدول. هنگام بازگشت به نسخهٔ قدیمی، بدون تثبیت نسخه `Auto`
ارسال می‌کند `initialize` با `"protocolVersion": "2026-07-28"`، و با نسخهٔ تثبیت‌شده `Auto`
2025-11-25 را ارسال می‌کند.

این موضوع برای کلاینت شما چه معنایی دارد:

- `Auto` با هر خطایی که شبیه خطای نسخهٔ قدیمی باشد، از جمله `-32602` و
  `-32000`، و همچنین در برابر همتای کند، به نسخهٔ پایین‌تر می‌رود. پس از راه‌اندازی، بررسی کنید
  `peer_info().protocol_version` و بازگشت به نسخهٔ پایین‌تر را ثبت کنید یا رد کنید.
- `Auto` در پاسخ به HTTP 401 یا 403 به نسخهٔ پایین‌تر نمی‌رود؛ بنابراین یک درگاه احراز هویت نمی‌تواند آن را وادار کند
  که از مذاکرهٔ اولیهٔ قدیمی استفاده کند.
- `Discover` هرگز به نسخهٔ پایین‌تر نمی‌رود، اما برای همتای بی‌پاسخ هم مهلت زمانی ندارد.
  را در `serve_with_lifecycle` بپیچید `tokio::time::timeout`.
- کلاینت `Initialize` نمی‌تواند به سروری که فقط نسخهٔ 2026-07-28 را پشتیبانی می‌کند دسترسی پیدا کند.

## کلاینت HTTP موجود در Rust از Discover استفاده می‌کند

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
در درس 06، فراخوانی می‌کند `serve_with_lifecycle` با
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
از طریق `StreamableHttpClientTransport` (خطوط 20–27). نسخهٔ انتخاب‌شده را چاپ می‌کند
از `peer_info()` (خطوط 32 و 40). فراخوانی
`with_protocol_version(V_2026_07_28)` آن (خطوط 14–18) بر انتخاب Discover تأثیری ندارد
از آنجا که این کلاینت بازگشت به نسخهٔ قدیمی ندارد، در برابر همهٔ همتاهای قدیمی شکست می‌خورد. در برابر

، با
`http_peer.py`برای بدنهٔ خالی 400، `-32600` خارج می‌شود؛ برای `AuthRequired` 401، و
برای 403. آزمون دود آن بررسی می‌کند که درخواست‌های `InsufficientScope` را
، سپس `server/discover`, `tools/list`با `tools/call`، به‌ازای هر درخواست
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`، و بدون `_meta`ارسال می‌کنند
`Mcp-Session-Id`.

## انواع پاسخ آگاه از MRTR

- **سرور.** `ServerHandler::call_tool` برمی‌گرداند `CallToolResponse`، نه
  `CallToolResult` (`handler/server.rs`، خط 639). `get_prompt` و
  `read_resource` را برمی‌گردانند `GetPromptResponse` و `ReadResourceResponse`
  (خطوط 511 و 553). `CallToolResponse` است `Complete`, `InputRequired`، یا
  `Task` (`model/mrtr.rs`، خطوط 105–113)، و `CallToolResult` با استفاده از
  `.into()` (خط 115)تبدیل می‌کند. rmcp، `input_required` را فقط برای همتاهای نسخهٔ 2026-07-28 ارسال می‌کند
  (`handler/server.rs`، خطوط 86–113).
- **کلاینت.** `RunningService::call_tool` پاسخ می‌دهد `input_required` دور
  از طریق `ClientHandler`، حداکثر تا `DEFAULT_MRTR_MAX_ROUNDS` (10)، و
  یک پاسخ نهایی برمی‌گرداند `CallToolResult` (`service/client.rs`، خط 2417؛
  `model/mrtr.rs`، خط 53). `Peer::call_tool` یک دور ارسال می‌کند و یک پاسخ
  از نوع MRTR یا task را غیرمنتظره می‌داند (خط 1832). برای بررسی پاسخ خام، از
  `call_tool_once` (خط 1583).

سرور درس 17 فقط نتایج `Complete` را برمی‌گرداند. این سرور
`InputRequired` یا `Task`.

## وضعیت را بیرون از گردانندهٔ هر درخواست نگه دارید

یادداشت‌های انتشار rmcp-v3.0.0 می‌گویند: «RMCP برای هر
درخواست، یک گردانندهٔ تازه می‌سازد؛ بنابراین وضعیت پایدار باید بیرون از گرداننده نگهداری شود.»
`StreamableHttpServerConfig` مستندات اضافه می‌کنند که درخواست‌های نسخهٔ 2026-07-28 «همیشه به‌صورت
بدون‌حالت سرویس‌دهی می‌شوند»، فارغ از تنظیم نشست قدیمی
(`transport/streamable_http_server/tower.rs`، خطوط 227–230).

سرور درس 17 سبدهای خود را در یک `Store` (نگه می‌دارد؛ یک
`Arc<Mutex<HashMap>>`) و آن را در کارخانهٔ سرویس به هر گرداننده کپی می‌کند
(`replica_app` در
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

هر دستگیره به فراخواننده‌ای که آن را ایجاد کرده است مقید است؛ بنابراین کلاینتی که میان نسخه‌های مختلف جابه‌جا می‌شود، سبد خود را حفظ می‌کند و فراخواننده‌های دیگر نمی‌توانند از آن استفاده کنند.
سطح و افزونه‌ها

## Rust در فهرست

در سطح 1 قرار دارد [SDK](https://modelcontextprotocol.io/docs/sdk).
صفحهٔ [سطوح SDK](https://modelcontextprotocol.io/community/sdk-tiers)
می‌گوید SDKهای سطح 1 «همهٔ قابلیت‌های غیرآزمایشی را پیاده‌سازی می‌کنند» و اینکه
«افزونه‌های پروتکل (مانند Tasks و MCP Apps،) برای هیچ سطحی الزامی نیستند». rmcp 3.12.1 انواع مربوط به افزونهٔ
را دارد، اما این درس آن‌ها را آزمایش نمی‌کند. بر پایهٔ این راهنما، دربارهٔ پشتیبانی Rust از افزونه‌ها `io.modelcontextprotocol/tasks`
ادعایی نکنید.
تمرین همتای قدیمی را اجرا کنید

## تمرین همتای قدیمی Rust

با همتاهای ثابت‌شدهٔ Python، آزمون‌های [درس را اجرا می‌کند. از](../solution/rust/README.md) آزمون‌های همتای قدیمی
و همتای مدرن/اجرا کنید؛
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`و انتظار داشته باشید ۱۳ آزمون در چهار باینری با موفقیت بگذرد.
`cargo test --locked` آزمون‌ها جدول انتخاب اندازه‌گیری‌شده را تأیید می‌کنند و این موارد را نیز نشان می‌دهند:

پس از ارسال فقط

- **`Discover`** ، خطای همتای قدیمی را برمی‌گرداند؛ بنابراین هرگز بی‌سروصدا به نسخهٔ پایین‌تر نمی‌رود.
  `server/discover`درخواست‌های 2026-07-28
- **`Auto`** ارسال می‌کند `initialize` و برایِ 2025-11-25 انتخاب می‌کند `-32601`,
  `-32602`, `-32000`، یک پاسخ خالی HTTP 400 و ۱۰ ثانیه سکوت. همچنین
  به `-32010` از کاوشگر بازمی‌گردد. در برابر یک همتای مدرنِ سخت‌گیر، این
  به `LegacyFallbackFailed` با هر دو خطا ختم می‌شود.
- پس از آنکه `Auto` بازمی‌گردد، `initialize` مهلت زمانی ندارد، پس راه‌اندازی را درونِ
  `tokio::time::timeout` در هر دو حالت بپیچانید.
- rmcp اعتبارسنجی نمی‌کند `structuredContent` در برابر `outputSchema` روی
  کارخواه، بنابراین `try_tool` تمرین این کار را انجام می‌دهد.

## بررسی هم‌ارزی را اجرا کنید

از Rust 1.100.1 و Python 3.13.17 به‌همراهِ `mcp==2.3.0`. از
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

انتظار می‌رود:

- **Cargo:** `4 passed` (آزمون‌های واحد) و `2 passed` (`tests/wire.rs`).
- **آزمون پروتکل:** `Ran 5 tests` و `OK`.
- **آزمون رونوشت:** `Ran 1 test` و `OK`. این آزمون هر ۹ گامِ
  رونوشت سیمیِ مشترک را دوباره اجرا می‌کند.

برای بازتولید یک ردیف از جدول انتخاب، `lifecycle` نمونه را با یک حالتِ
حالت (`initialize`, `discover`, `auto`، یا `auto-pinned`) و یک همتا اجرا کنید:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

انتظار می‌رود `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. با
`discover`انتظار می‌رود `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` و کد خروجی ۱ باشد. زمان‌بندی‌ها متفاوت‌اند.

برای یک همتای HTTP، در یک ترمینال اجرا کنید `http_peer.py` در یک ترمینال. این دستور
`Serving http://127.0.0.1:<port>/mcp`را چاپ می‌کند. در ترمینال دوم، آن نشانی اینترنتی را بدهید:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

برای اجرای آزمون دودِ کارخواه درس ۰۶، از
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

انتظار می‌رود `1 passed` از `tests/smoke.rs`.

این بررسی‌ها کشف، پوشش هر درخواست و خطاهای نسخه را بررسی می‌کنند،
راهنمایی‌های حافظهٔ نهان با ترتیب ثابت ابزارها، یک شناسهٔ وابسته به فراخواننده در دو
نسخهٔ همتا و انتخاب چرخهٔ عمر در برابر همتاهای ثابت را نیز بررسی می‌کنند. این بررسی‌ها شاملِ
MRTR `input_required` دورها، `subscriptions/listen`منابع یا هیچ‌گونه
افزونه‌ای نمی‌شوند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->