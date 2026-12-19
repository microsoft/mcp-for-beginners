# هستهٔ بدون حالت در Rust

> این درس بر اساس [مشخصات MCP، نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

کشف، فرادادهٔ هر فراخوانی، شناسه‌های صریح و مجوزدهی میان نمونه‌ها را
با SDK رسمی Rust بیاموزید (`rmcp`). پیش از اجرای حالت HTTP،
[درس و هشدار دربارهٔ هویتِ فقط محلی](../../README.md) را بخوانید
. این پورت همان ابزارها، رفتار سیمی و آزمون‌های نسخه‌های Python،
TypeScript و C# را دارد.

## پیش‌نیازها و راه‌اندازی

از Rust 1.100.1 (با ویرایش 2024 `rust-version = "1.100"`)استفاده کنید. مخزن، crate را
`rmcp = "=3.12.1"`; `Cargo.lock` ثبت کرده است؛ بنابراین همیشه `--locked`را ارسال کنید. در
این پوشه:

```powershell
cargo build --locked
```

پیش از اجرای کلاینت بسازید: این کار فایل اجراییِ هم‌سطح را اجرا می‌کند `server` که فایل اجرایی از
همان `target` پوشه اجرا می‌شود. Python 3.13.17 به‌همراه `mcp==2.3.0` فقط برای
آزمون‌های مشترک پروتکل در [Verify](#verify).

## اجرا کنید

```powershell
cargo run --locked --quiet --bin client
```

خروجی مورد انتظار:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

برای HTTP، این سرور را روشن نگه دارید. سرور
`{"url":"http://127.0.0.1:8017/mcp"}`را چاپ می‌کند؛ برای درگاه موقتی، `--port 0` را ارسال کنید.

```powershell
cargo run --locked --quiet --bin server -- --http
```

در یک پایانهٔ دیگر:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

انتظار می‌رود همان خطوط را ببینید، با این تفاوت که `Created on A; continued on B` (ترتیب ممکن است
معکوس باشد). سرور را با Ctrl+C متوقف کنید.

## Verify

پس از `cargo build --locked`این فرمان‌ها را از این پوشه اجرا کنید. در macOS یا Linux،
از `target/debug/server`.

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

انتظار می‌رود `4 passed` (آزمون واحد) و `2 passed` (`tests/wire.rs`) از Cargo، پنج آزمون پروتکل موفق، یک آزمون رونوشت موفق،
نه گام سیمی (و دو)ابزار فهرست‌شده را ببینید. نتیجه
شامل `tools/call` است و `basket_id` را در بر دارد.
`"replica": "stdio"`.

مجموعه‌آزمون‌های Python را به فایل اجرایی ساخته‌شده، نه `cargo run`، نشانه‌گیری کنید. هر مجموعه‌آزمون
برای هر پاسخ ۱۵ ثانیه منتظر می‌ماند و کامپایل سرد `cargo run` از این مهلت کم می‌کند؛
پس آن را در نظر بگیرید.

## rmcp در اینجا چه می‌کند و چه نمی‌کند

rmcp 3.12.1، بدون نیاز به کد اضافه در این نمونه، موارد زیر را فراهم می‌کند:

- `server/discover` و بررسی‌های `_meta` هر درخواست. نسخهٔ پشتیبانی‌نشده
  برمی‌گرداند `-32022`؛ فرادادهٔ مفقود، `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`، فیلدهای راهنمای حافظهٔ نهان و `Mcp-Method`/`Mcp-Name`
  اعتبارسنجی سرآیند را برمی‌گرداند. (`-32020`).
- چرخهٔ عمر کلاینت، فرادادهٔ هر درخواست، دورهای MRTR در
  `RunningService::call_tool`، و سرآیندهای استاندارد HTTP.
- نشانی‌های loopback `Host` و `Origin` را بررسی می‌کند؛ فقط `localhost` و `127.0.0.1` مبدأهایی که
  از HTTP استفاده می‌کنند پذیرفته می‌شوند.

این نمونه موارد زیر را پیاده‌سازی می‌کند:

- **ترتیب ابزارها.** `ToolRouter::list_all()` ابزارها را بر اساس نام مرتب می‌کند
  (`handler/server/router/tool.rs`)؛ بنابراین `list_tools` برای حفظ ترتیب، به‌صورت دستی نوشته شده است تا
  `create_basket` پیش از `add_document`قرار بگیرد. این کد تنظیم می‌کند `ttlMs: 0` و
  `cacheScope: "private"`.
- **آزمونگرِ عمدی `1900-01-01` آزمایشی.** در STDIO، کلاینت برای یک درخواست مقدار
  `_meta` را با `PeerRequestOptions::with_meta`جایگزین می‌کند. در HTTP،
  یک POST خام می‌فرستد: لایهٔ انتقال SDK اضافه می‌کند `Mcp-Method` فقط برای
  2026-07-28 یا نسخه‌های جدیدتر (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **هویت، نمونه‌ها و درگاه.** میان‌افزار axum،
  توکن‌های آموزشی را اعمال می‌کند و فقط مبدأهای loopback را می‌پذیرد. rmcp درخواست HTTP را در بافت درخواست کپی می‌کند؛ به این ترتیب گرداننده می‌تواند فراخواننده را بخواند.
  `Parts` دو نمونه و درگاه چرخشی با axum پیاده‌سازی شده‌اند، نه rmcp.
  گردانندهٔ axum است، نه rmcp.
- **شناسه‌ها.** مخزن، شناسه‌های تصادفی ۲۴‌بایتی، انقضای پنج‌دقیقه‌ای و
  محدودیت ۱۰۰ سبد در `Store`قرار دارند و از طریق یک `Arc`.

این نمونه منابع را آشکار نمی‌کند؛ بنابراین بررسی نمی‌کند که `resources/read`
برای منبع مفقود، `-32602` برمی‌گرداند. همچنین نتایج MRTR،
`input_required` ، `subscriptions/listen`یا افزونهٔ Tasks را آزمایش نمی‌کند. rmcp
برای همهٔ آن‌ها نوع‌هایی دارد، اما این درس آن‌ها را بررسی نمی‌کند.

### نکته‌هایی دربارهٔ زنجیره‌ابزار GNU در Windows

ما این مورد را با `x86_64-pc-windows-gnu`اعتبارسنجی کردیم، زیرا زنجیره‌ابزار MSVC به
Visual Studio Build Tools نیاز دارد. با زنجیره‌ابزار GNU:

- وابستگی `windows-link` به `dlltool`نیاز دارد که آن هم به یک اسمبلر
  (`as.exe`) احتیاج دارد که زنجیره‌ابزار GNU مربوط به Rust آن را همراه خود ندارد. ابزار
  `dlltool` از `as` پوشهٔ خودش اجرا می‌شود، نه از `PATH`؛ بنابراین یک نسخه از MinGW-w64
  binutils `as.exe` (و فایل‌های DLL را در کنار آن) کپی کنید.
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`اجرای دوباره‌ای
  که `as.exe` را فقط در `PATH` قرار داد، با خطای `CreateProcess`.
- MinGW `dlltool` برای مسیرهای بلندتر از ۲۶۰ نویسه شکست می‌خورد. اگر ساخت
  گزارش می‌کند، `Can't open def file`یک `CARGO_TARGET_DIR`کوتاه تعیین کنید، مثلاً
  `C:\t`. سپس فایل‌های اجرایی به‌جای `target\debug`.

این مراحل فقط برای زنجیره‌ابزار GNU در Windows کاربرد دارند. ساخت‌های Linux، macOS و MSVC
برای این نمونه اجرا نشده‌اند.

## تفاوت‌های مهاجرت

این‌ها تغییرات میان سرور و کلاینت rmcp نسخهٔ 2.x متعلق به حوالی 2025-11-25 و این نمونهٔ
2026-07-28 هستند. rmcp 3.0.0 نخستین نسخه‌ای بود که از 2026-07-28 پشتیبانی کرد.

- **آغاز کلاینت.** در rmcp 2.x، `client_config.serve(transport)` اجرا می‌شود،
  `initialize`و سپس `notifications/initialized`. این کلاینت فراخوانی می‌کند
  `serve_with_lifecycle` با
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  آن را می‌فرستد `server/discover` و نخستین نسخهٔ ترجیحیِ فهرست‌شده توسط
  سرور را انتخاب می‌کند.
- **دست‌دهی.** نشست 2025-11-25 یک‌بار مذاکره می‌شود. در 2026-07-28 دست‌دهی وجود ندارد. این سرور فقط 2026-07-28 را فهرست می‌کند؛ بنابراین rmcp یک
  قدیمی را رد می‌کند
  `initialize` با `-32022`.
- **فرادادهٔ درخواست.** در 2025-11-25، نشست نسخه و
  قابلیت‌ها را در بر دارد. اکنون هر درخواست شامل `_meta` نسخهٔ پروتکل،
  اطلاعات کلاینت و قابلیت‌های کلاینت است. سرور نسخهٔ
  پشتیبانی‌نشده (`-32022`) یا فیلدهای مفقود را رد می‌کند (`-32602`).
- **HTTP.** سرورهای 2025-11-25 از `Mcp-Session-Id`، یک جریان GET و
  `with_stateful_mode`استفاده می‌کنند. این سرور هیچ سرآیند نشستی نمی‌فرستد. از
  `with_legacy_session_mode(false)` (که نامش از `with_stateful_mode`) تغییر کرده و
  `with_stateless_protocol_metadata_required(true)`.
- **وضعیت سرور.** وضعیت گرداننده پیش‌تر برای یک نشست باقی می‌ماند. اکنون rmcp در HTTP
  برای هر درخواست یک گردانندهٔ تازه می‌سازد؛ بنابراین مخزن سبد بیرون از
  آن قرار دارد.
- **نتایج ابزار.** `call_tool` قبلاً `CallToolResult`را برمی‌گرداندند. اکنون
  نتیجهٔ آگاه از MRTR را برمی‌گرداند و `CallToolResponse`; `.into()` را تبدیل می‌کند
  `CallToolResult`.
- **سیاست نسخه.** نسخه قبلاً ضمنی بود. اکنون
  `supported_protocol_versions()` و `get_info().with_protocol_version(...)`
  نسخهٔ 2026-07-28 را مشخص می‌کنند. کلاینت از `Discover`استفاده می‌کند، نه از `Auto`؛ بنابراین همتای قدیمی
  به‌جای تنزل بی‌سروصدا، خطا محسوب می‌شود.

برای آگاهی از اینکه `Discover` و `Auto` چگونه پروتکل را انتخاب می‌کنند، به
[کارت مهاجرت Rust](../../../20-migrate-legacy-peer/cards/rust.md)مراجعه کنید. برای
مقایسهٔ شخصی حالت‌ها، `lifecycle` نمونه را در برابر یک همتا اجرا کنید:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

انتظار می‌رود `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`را ببینید. این
حالت‌ها عبارت‌اند از `initialize`, `discover`, `auto`و `auto-pinned`. برای یک همتای HTTP،
را به‌جای یک فرمان `http <url>` ارسال کنید.

منابع:

- [یادداشت‌های انتشار rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  و [راهنمای مهاجرت RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [نسخهٔ rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  و [گزارش تغییرات آن](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- گزارش تغییرات [مشخصات](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [چرخهٔ عمر](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  و [انتقال Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->