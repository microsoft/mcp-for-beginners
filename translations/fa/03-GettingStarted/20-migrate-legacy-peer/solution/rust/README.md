# تمرین همتای قدیمی در Rust

> این درس برای [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

این پروژهٔ Cargo تمرین همتای قدیمیِ درس را اجرا می‌کند؛/تمرین همتای جدید با
SDK رسمی Rust، `rmcp` نسخهٔ 3.12.1. آزمون‌ها همتاهای ثابت Python را در
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)اجرا می‌کنند، با هر حالت چرخهٔ عمر rmcp متصل می‌شوند و
تمام پیام‌های JSON-RPC را ثبت می‌کنند. آن‌ها ثابت می‌کنند کدام بازبینی اجرا شده، در صورت تنزل بی‌سروصدا شکست می‌خورند، و یک قابلیت پشتیبانی‌نشده را متفاوت از یک قابلیت ناموفق گزارش می‌کنند.
و یک قابلیت پشتیبانی‌نشده را متفاوت از یک قابلیت ناموفق گزارش می‌کنند.
ابتدا [درس](../../README.md) و
[کارت مهاجرت Rust](../../cards/rust.md) را بخوانید.

## پیش‌نیازها

- Rust 1.100.1 (ویرایش 2024، `rust-version = "1.100"`)است. crate نسخهٔ
  `rmcp = "=3.12.1"`را قفل می‌کند و `Cargo.lock` ثبت شده است؛ بنابراین همیشه آن را به‌عنوان آرگومان بدهید.
  `--locked`.
- Python 3.13 روی `PATH` به‌عنوان `python`است. همتاها فقط از کتابخانهٔ استاندارد استفاده می‌کنند،
  پس چیزی برای نصب نیست. برای استفاده از مفسر دیگری، متغیر `PYTHON`
  محیطی را روی مسیر آن تنظیم کنید.

آزمون‌های HTTP از انتقال reqwest متعلق به rmcp بدون TLS استفاده می‌کنند؛ بنابراین ساخت به کامپایلر C
نیازی ندارد. در زنجیرهٔ ابزار Windows GNU، از
[یادداشت‌های زنجیرهٔ ابزار Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
درس ۱۷ پیروی کنید.

## اجرای آزمون‌ها

از این پوشه:

```powershell
cargo test --locked
```

انتظار می‌رود چهار خط نتیجه، یکی برای هر فایل اجرایی آزمون، ببینید:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` حدود ۱۳ ثانیه طول می‌کشد، چون `Auto` ۱۰ ثانیه منتظر می‌ماند
تا همتای بی‌پاسخ به مرحلهٔ جایگزین برود. هر بار اجرا با محدودیت زمانی انجام می‌شود،
پس همتای خراب باعث شکست آزمون می‌شود، نه معطل‌ماندن آن.

## محتویات پروژه

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) شامل توابع کمکی است. آن‌ها از
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` هر انتقال کلاینت rmcp را می‌پیچد و هر پیام را در یک
    `Trace`ثبت می‌کند، با همان `{"dir", "message"}` ساختار ردپاهای Python.
  - `connect` فراخوانی می‌کند `serve_with_lifecycle` درون `tokio::time::timeout`.
  - `refuse_downgrade` شکست می‌خورد، مگر آنکه rmcp نسخهٔ 2026-07-28 را انتخاب کرده باشد.
  - `prove_revision` و `require_modern` فقط از روی ردپا تعیین می‌کنند که کدام
    بازبینی اجرا شده است.
  - `try_tool` و `try_resources` برمی‌گردانند `ok`, `unsupported`، یا `failed`.
  - `check_output` بررسی می‌کند `structuredContent` در برابر
    `outputSchema`ابزار. این بررسی `type`, `properties`, `required`را پوشش می‌دهد و `items`,
    که برای ابزار این درس کافی است. در محیط عملیاتی از اعتبارسنج کامل JSON Schema
    استفاده کنید.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) پوشش می‌دهد که چطور `Discover` یک نسخه را انتخاب می‌کنند. `Auto`
  انتخاب یک نسخه را پوشش می‌دهد.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) پاسخ‌های Streamable HTTP را پوشش می‌دهد.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) نتایج پشتیبانی‌نشده و ناموفق را
  و طرح‌وارهٔ خروجی را پوشش می‌دهد.

همتاها عبارت‌اند از:

| همتا | رفتار |
| --- | --- |
| `auth_error_peer.py` با `WEATHER_TOKEN=let-me-in` | سرور سخت‌گیر نسخهٔ 2026-07-28. این سرور از `initialize` با `-32022`خودداری می‌کند. بدون توکن، `get_forecast` برمی‌گرداند `-32010`. |
| `legacy_peer.py --discover-error <reply>` | سرور ثابت نسخهٔ 2025-11-25 که فقط قابلیت `tools` را دارد. `<reply>` نحوهٔ پاسخ‌گویی خود را تعیین می‌کند `server/discover`. |
| `broken_peer.py --mode silent` | درخواست‌ها را می‌خواند و هرگز پاسخ نمی‌دهد. |
| `http_peer.py --discover-status <status>` | سرور ثابت Streamable HTTP نسخهٔ 2025-11-25 که به `server/discover` پاسخ می‌دهد `<status>`. |

## آنچه هر آزمون ثابت می‌کند

| آزمون | آنچه ثابت می‌کند | قاعدهٔ مشخصات |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` نسخهٔ 2026-07-28 را انتخاب می‌کند. دادهٔ روی سیم `server/discover`, `tools/list`, `tools/call`است، بدون `initialize`. `get_forecast` برمی‌گرداند `structuredContent` که با `outputSchema`آن مطابقت دارد، و `require_modern` ردپا را می‌پذیرد. | یک کلاینت دو‌دوره‌ای "**باید** با `server/discover` کاوش کند، پیش از آنکه درخواست دیگری بفرستد» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | در برابر `-32601`, `-32602`و `-32000`, `Discover` خطای همتا را پس از فرستادن فقط `server/discover`. `Auto` می‌فرستد `initialize` در نسخهٔ 2025-11-25 و نسخهٔ 2025-11-25 را انتخاب می‌کند، و `refuse_downgrade` آن را می‌گیرد. نتیجهٔ `{}` هر دو حالت را با `ExpectedInitResult`متوقف می‌کند. در برابر همتای جدید، `Auto` هم نسخهٔ 2026-07-28 را انتخاب می‌کند. | «بازگشت به نسخهٔ قبلی **نباید** به یک کد خطای مشخص وابسته باشد» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))». کلاینتی که فقط نسخهٔ جدید را پشتیبانی می‌کند، در برابر سرور قدیمی شکست می‌خورد: «در stdio، کلاینت‌ها **باید** ابتدا `server/discover` را بفرستند تا شکست قطعی رخ دهد؛ سپس کلاینت خطایی راهگشا به کاربر نشان می‌دهد» ([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | بدون `legacy_version`، مرحلهٔ بازگشت `initialize` نسخهٔ 2026-07-28 را درخواست می‌کند، یعنی `ClientConfig` نسخه. همتای قدیمی همچنان نسخهٔ 2025-11-25 را پاسخ می‌دهد. | رفتار SDK. ببینید [کارت را](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | محافظ ردپا، ردپای نسخهٔ 2025-11-25 را رد می‌کند، حتی اگر فراخوانی ابزار موفق بوده باشد. یک فراخوانی ناموفق `Discover` ردپایی اثبات‌نشده بر جای می‌گذارد که محافظ آن را هم رد می‌کند. | همان قاعدهٔ نسخه‌بندی: خطایی راهگشا نشان دهید و بی‌سروصدا اجرا نکنید. |
| `silent_peers_are_bounded` | `Auto` پس از ۱۰ ثانیه بی‌پاسخی، به نسخهٔ قبلی برمی‌گردد. `Discover` به‌خودی‌خود برنمی‌گردد؛ بنابراین محدودیت زمانی فراخواننده، (که اینجا ۳ ثانیه است،) آن را متوقف می‌کند. پس از آنکه `Auto` به نسخهٔ قبلی برمی‌گردد، منتظر `initialize` می‌ماند و محدودیت زمانی مستقلی ندارد؛ بنابراین همتای ازکارافتاده فقط با محدودیت زمانی فراخواننده متوقف می‌شود، (که اینجا ۱۳ ثانیه است). | همتایی که «در یک مهلت زمانی معقول پاسخ نمی‌دهد» قدیمی است ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | یک خطای 401 یا 403 در `server/discover` هر دو حالت را متوقف می‌کند و `WWW-Authenticate` چالش را از `auth_challenge()`می‌گیرد. هیچ‌کدام `initialize`. | خطاهای 401 و 403 از [مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)می‌آیند، نه از نسخه‌بندی؛ پس نشانه‌ای از دورهٔ مشخصات نیستند (سیاست درس). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp یک پاسخ 400 خالی را به `-32600`. `Discover` تبدیل می‌کند و آن را برمی‌گرداند؛ `Auto` به نسخهٔ 2025-11-25 برمی‌گردد. | یک کلاینت دو‌دوره‌ای "**می‌تواند** با تلاش برای ارسال نخستین درخواست جدید، تشخیص دهد سرور کدام دوره را پیاده‌سازی کرده است. در `400 Bad Request`، کلاینت **باید** متن پاسخ را پیش از بازگشت به نسخهٔ قبلی بررسی کند» ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | همتای قدیمی قابلیت `resources` و ابزار `get_alerts` را ندارد. هر دو `unsupported`نیستند و دادهٔ روی سیم فاقد `resources/list` است و فقط یک `tools/call`دارد، برای `get_forecast`. | هر دو طرف **باید** «فقط از قابلیت‌هایی استفاده کنند که با موفقیت مذاکره شده‌اند» ([چرخهٔ عمر نسخهٔ 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | بدون توکن، `get_forecast` برمی‌گرداند `-32010`. نتیجه `failed`است؛ کلاینت روی نسخهٔ 2026-07-28 می‌ماند و هیچ‌چیز `initialize`را در هیچ‌یک از دو حالت ارسال نمی‌کند. | فقط کاوش، دورهٔ مشخصات را تعیین می‌کند. فراخوانی ناموفق، شکست در بررسی است (سیاست درس). |
| `a_guarded_discover_fails_both_modes` | وقتی همتا `server/discover` را رد می‌کند، `-32010`, `Discover` برمی‌گرداند `-32010`. `Auto` آن را قدیمی تلقی می‌کند، `initialize`را می‌فرستد و برمی‌گرداند `LegacyFallbackFailed` با `-32010` و `-32022`. | «هر چیزی جز خطای جدیدِ شناخته‌شده، سرور قدیمی را مشخص می‌کند» ([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). سیاست درس در صورت خطای مجوزدهی به نسخهٔ قبلی برنمی‌گردد؛ در Rust برای این مورد از `Discover` استفاده کنید. |
| `output_that_breaks_the_schema_is_a_failure` | با `--bad-output`، `call_tool` مقدار نادرست را `structuredContent` به‌عنوان موفقیت برمی‌گرداند. `try_tool` گزارش می‌کند `failed`در هر دو دوره. | «سرورها **باید** نتایج ساختاریافته‌ای ارائه دهند که با این طرح‌واره مطابقت داشته باشند. کلاینت‌ها **باید** نتایج ساختاریافته را با این طرح‌واره اعتبارسنجی کنند» ([ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

دو آزمون واحد در `src/lib.rs` بررسی می‌کنند `check_output` و اینکه
`prove_revision` درخواستی را که فاقد نسخهٔ 2026-07-28 است، مشخص می‌کند `_meta` نسخه.

## کارهایی که rmcp انجام می‌دهد و نمی‌دهد

این رفتارها را در rmcp 3.12.1 مشاهده کردیم. شماره‌خط‌های کد منبع در
[کارت مهاجرت Rust](../../cards/rust.md).

- `Discover` هرگز به نسخهٔ قبلی برنمی‌گردد. خطای همتا را برمی‌گرداند و محدودیت زمانی مستقلی
  ندارد.
- `Auto` در صورت هر خطای JSON-RPC در پاسخ به کاوش، به نسخهٔ قبلی برمی‌گردد، به‌جز خطاهای جدید
  ، و `-32022`, `-32021`. آزمون‌ها این رفتار را برای `-32020`نشان می‌دهند `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)و `-32010`. همچنین پس از
  ۱۰ ثانیه بی‌پاسخی به نسخهٔ قبلی برمی‌گردد. این مهلت زمانی قابل پیکربندی نیست.
- پس از آنکه `Auto` به نسخهٔ قبلی برمی‌گردد، درخواست `initialize` هیچ مهلت زمانی ندارد. اجرا را درون
  بپیچید `tokio::time::timeout` در هر دو حالت.
- یک موفقیت که پاسخ `DiscoverResult`نیست، مانند `{}`، هر دو حالت را
  با `ExpectedInitResult`متوقف می‌کند. جدول stdio درس، آن پاسخ را
  قدیمی می‌داند؛ بنابراین `Auto` در جایی که درس اجازه می‌دهد، به نسخهٔ قبلی برنمی‌گردد.
- در HTTP، خطای 401 یا 403 همچنان خطای انتقال است؛ بنابراین `Auto` تنزل نسخه
  نمی‌دهد. `auth_challenge()` مقدار `WWW-Authenticate` را برای هر دو برمی‌گرداند،
  اما `is_authorization_required()` فقط `true` برای 401 است.
- rmcp مقدار `structuredContent` را با `outputSchema` در سمت
  کلاینت بررسی نمی‌کند. خودتان آن را اعتبارسنجی کنید، همان‌طور که `try_tool` این کار را انجام می‌دهد.

## تأییدنشده

- **سایر پلتفرم‌ها.** آزمون‌ها را فقط در Windows با زنجیرهٔ ابزار
  `x86_64-pc-windows-gnu` اجرا کردیم. ساخت‌های Linux، macOS و MSVC
  اجرا نشدند.
- **قالب‌بندی و بررسی ایستا.** `rustfmt` و `clippy` در زنجیرهٔ ابزار اعتبارسنجی نصب نشده بودند؛ بنابراین
  و `cargo fmt --check` و `cargo clippy` اجرا
  نشدند.
- **موارد پوشش‌داده‌نشده.** آزمون‌ها یک مورد `-32022` تلاش مجدد،
  `-32020` یا `-32021` را در کاوش، دورهای MRTR، `input_required` یا افزونهٔ
  Tasks آزمایش نمی‌کنند. هیچ همتای ثابتی در این درس چنین پاسخ‌هایی تولید نمی‌کند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->