# مهاجرت یک همتای نوامبر و اثبات پروتکلی که اجرا شده است

> این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ارتقای SDK به شما نمی‌گوید اتصال‌تان از کدام پروتکل استفاده می‌کند. یک
کلاینت ساخته‌شده برای 2026-07-28 همچنان ممکن است با یک سرور قدیمی با نسخهٔ 2025-11-25
ارتباط برقرار کند و هیچ خطایی هم رخ ندهد. در این آزمایشگاه، همتاهای قدیمی و جدید را بررسی می‌کنید، فقط وقتی مجاز باشید
به نسخهٔ نوامبر برمی‌گردید و ردّی از تبادل روی سیم ثبت می‌کنید
که ثابت می‌کند کدام نسخه اجرا شده است.

مثل یک تماس تلفنی است که با این پرسش شروع می‌کنید: «با گویش جدید آشنایی دارید؟» اگر با آن پاسخ دهند، ادامه می‌دهید. اگر بگویند «بله، اما فقط
این نسخه‌ها را داریم»، یکی از آن‌ها را انتخاب می‌کنید و به استفاده از گویش جدید ادامه می‌دهید. اگر گیج شوند یا پاسخی ندهند، به گویش قدیمی
برمی‌گردید، اما فقط در صورتی که اجازه داشته باشید. و اگر بگویند «اجازه ندارید با این شماره تماس بگیرید»،
گویش را عوض نمی‌کنید. می‌روید و اجازه می‌گیرید.
و اگر بگویند: «اجازه ندارید با این شماره تماس بگیرید»،
گویش را عوض نمی‌کنید. می‌روید و اجازه می‌گیرید.

## اهداف یادگیری

- اتصال 2025-11-25 را با اتصال 2026-07-28 روی سیم مقایسه کنید.
- با `server/discover` کاوش کنید و همهٔ حالت‌هایی را که مشخصات تعریف کرده مدیریت کنید.
- کلاینتی بسازید که به 2026-07-28 نیاز دارد و به‌جای تنزل نسخه، خطای آشکار بدهد.
- خطاهای مجوز را از منطق بازگشت به نسخهٔ قبلی دور نگه دارید.
- یک قابلیت پشتیبانی‌نشده را متفاوت از یک قابلیت ناموفق گزارش کنید.
- اختلاف‌های مهاجرت را برای Python، TypeScript، C#، Java و Rust پیدا کنید و
  هرکدام را با یک ردّ مشترک از تبادل روی سیم بررسی کنید.

## پیش‌نیازها

ابتدا درس [درخواست‌های بدون حالت و شناسه‌های صریح](../17-stateless-core/README.md)
را کامل کنید. این درس `server/discover`، در هر درخواست `_meta`و ردّ مشترک
تبادل روی سیم را معرفی می‌کند که این آزمایشگاه دوباره از آن استفاده می‌کند.

| زبان | محیط اجرا | SDK نسخهٔ ثابت‌شده | دستورالعمل‌ها |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [راهکار Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [راهکار TypeScript](solution/typescript/README.md) |
| C## | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [راهکار# C#](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [راهکار Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2، Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [راهکار Java](solution/java/README.md) |

آزمایشگاه به‌صورت آفلاین اجرا می‌شود. همهٔ همتاها فرایندهای محلی هستند و به منابع ابری یا
اعتبارنامه نیازی نیست. مسیر اصلی با Python است و همتاهای ثابت‌شدهٔ Python
در [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) همهٔ زبان‌ها را پشتیبانی می‌کنند. راهکارهای TypeScript،
C#، Rust و Java، همان همتاها را با SDK خودشان اجرا می‌کنند و ردّ خودشان را
ثبت می‌کنند. SDK نسخهٔ 2.2.0 مربوط به Java بازگشت خودکار به نسخهٔ قبلی را ندارد؛ بنابراین راهکار Java
تنزل نسخه را به انتخابی صریح تبدیل می‌کند. برای هر زبان نیز یک
[کارت مهاجرت](#language-deltas)ارائه شده است. Go فقط یادداشتی مرجع است.

## تغییرات میان نسخه‌ها

تغییرنگار [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
حذف می‌کند `initialize` دست‌دهی و نشست‌ها را (SEP-2575، SEP-2567)این
ردیف‌ها تغییراتی هستند که می‌توانید روی سیم مشاهده کنید:

| | 2025-11-25 (پیش از آن) | 2026-07-28 (پس از آن) |
| --- | --- | --- |
| شروع ارتباط | `initialize`، سپس `notifications/initialized` | کاوش اختیاری `server/discover` کاوش |
| محل نگهداری نسخه | در دست‌دهی، یک‌بار برای هر اتصال | در `_meta` در هر درخواست |
| هویت سرور | `serverInfo` در `initialize` نتیجه | `io.modelcontextprotocol/serverInfo` در نتیجه `_meta` |
| وضعیت | یک نشست برای هر اتصال (`Mcp-Session-Id` در HTTP) | هیچ‌کدام؛ هر درخواست مستقل است ([چرخهٔ حیات](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| نتایج | اشیای نتیجهٔ ساده | شامل `resultType`، مانند `"complete"` (SEP-2322)؛ نتایج فهرستی نیز شامل `ttlMs` و `cacheScope` (SEP-2549) |
| ناسازگاری نسخه | سرور در پاسخ خود نسخه‌ای را انتخاب می‌کند | `-32022` `UnsupportedProtocolVersionError` با `data.supported` ([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

در Python، تغییر سرور کوچک است. `MCPServer` جایگزین `FastMCP`می‌شود و همان فرایند همچنان دست‌دهی یک کلاینت قدیمی را می‌پذیرد. به همین دلیل یک سرور،
هم ردّ پیشین
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)را تولید کرد
و هم ردهای پسین زیر را:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

تغییر کلاینت همان جایی است که تنزل نسخه پنهان می‌شود. لایه‌هایی که دستی ساخته شده‌اند همچنان
در SDK 2.3.0 از 2025-11-25 استفاده می‌کنند. `Client` به‌طور پیش‌فرض کاوش می‌کند:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

کارت [Python](cards/python.md) نسخهٔ کامل قبل و بعد را همراه با جدول
حالت‌ها و ردهای ثبت‌شده دارد.

## خواندن تبادل روی سیم: قبل، بعد و بازگشت به نسخهٔ قبلی

این، متن حاشیه‌نویسی‌شدهٔ آزمایشگاه است. این متن از سه ردّ ثبت‌شده در
ساخته شده است [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). هر `→` یا `←`
خط یک پیام JSON-RPC فشرده‌شده است، همراه با `…` مواردی که فیلدها کوتاه شده‌اند.
`→` یعنی از کلاینت به سرور و `←` یعنی از سرور به کلاینت.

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

فایل‌های ردّ همچنین شامل `event` رکوردهایی مانند `probe` و `negotiated`.
هستند. این‌ها یادداشت‌های کلاینت‌اند، نه پیام‌های روی سیم. `prove_revision()` آن‌ها را نادیده می‌گیرد
و دوره را فقط از روی پیام‌ها تعیین می‌کند.

> [!TIP]
> این متن برای خواندن است. نسخهٔ بررسی‌شده با ماشین
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) در
> درس هستهٔ بدون حالت قرار دارد. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> آن را در برابر سرور هر زبانی دوباره اجرا می‌کند، همان‌طور که در
> [بررسی هر زبان با یک ردّ مشترک](#check-every-language-against-one-transcript).

## زمان بازگشت به نسخهٔ قبلی را تعیین کنید

قواعد [سازگاری رو به عقب در stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
می‌گویند کلاینتی که از هر دو دوره پشتیبانی می‌کند **باید** پیش از هر درخواست دیگری با `server/discover`
کاوش کند. نتیجه، دوره را تعیین می‌کند:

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

بازگشت به نسخهٔ قبلی **نباید** به یک کد خطای خاص وابسته باشد، چون سرورهای قدیمی در پاسخ به یک درخواست پیش از
که برایشان ناشناخته است، خطاهای «تعریف‌شده توسط پیاده‌سازی»`initialize` را برمی‌گردانند؛ این خطاها معمولاً
خطاهای (یا `-32601` هستند `-32602`) یا اصلاً پاسخی نمی‌دهند»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### حالت‌های stdio

| نتیجهٔ کاوش | حکم مشخصات | SDK `negotiate()` | نسخهٔ 2.3.0 این آزمایشگاه `mode="auto"` | آزمایش |
| --- | --- | --- | --- | --- |
| (الف) `DiscoverResult` | مدرن. نسخه‌ای را از `supportedVersions`. | مدرن | مدرن | `test_discover_success_runs_modern` |
| (ب) `-32022` با نسخه‌ای مشترک | مدرن. از نسخه‌ای فهرست‌شده استفاده کنید؛ به نسخهٔ قبلی برنگردید. | یک‌بار در آن نسخه دوباره تلاش می‌کند | یک‌بار دیگر تلاش می‌کند | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`، نسخهٔ مشترکی وجود ندارد | مدرن. به نسخهٔ قبلی برنگردید. | `NoMutualVersionError` | اگر `supported` فقط نسخه‌های مدرن را فهرست کند، خطا می‌دهد؛ در غیر این صورت به نسخهٔ قبلی برمی‌گردد | `test_no_mutual_version_never_falls_back` |
| `-32020` یا `-32021` | خطاهای مدرنِ شناخته‌شده، سرور مدرن را مشخص می‌کنند | `ModernPeerError` | به نسخهٔ قبلی برمی‌گردد | `test_other_modern_errors_never_fall_back` |
| (پ) `-32601`, `-32602`، خطای دیگری یا نتیجه‌ای که `DiscoverResult` | قدیمی. به نسخهٔ قبلی برگردید. | فقط در صورت مجاز بودن به نسخهٔ قبلی برمی‌گردد | به نسخهٔ قبلی برمی‌گردد | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (ت) در مهلت تعیین‌شده پاسخی نمی‌رسد | قدیمی. به نسخهٔ قبلی برگردید. | فقط در صورت مجاز بودن به نسخهٔ قبلی برمی‌گردد؛ مهلت انتظار قابل تزریق است | پس از ۱۰ ثانیه به نسخهٔ قبلی برمی‌گردد | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| خطای مجوز (`-32010`، کدی تعریف‌شده توسط پیاده‌سازی که این آزمایشگاه از آن استفاده می‌کند) | طبق متن مشخصات، «هر خطای دیگری» محسوب می‌شود؛ بنابراین قدیمی است | `PermissionDeniedError`؛ هرگز به نسخهٔ قبلی برنمی‌گردد | به نسخهٔ قبلی برمی‌گردد | `test_permission_error_on_the_probe_never_falls_back` |

ستون SDK برگرفته از `negotiate_auto` در
`mcp/client/_probe.py` (L52-114)است. SDK در صورت وجود نسخهٔ مشترک دوباره تلاش می‌کند `-32022` (L72-77)
و برای هر خطای JSON-RPC دیگری `initialize` را می‌فرستد (L80-81). مهلت کاوش آن
برابر است با `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ردیف مجوز، تنها موردی است که این آزمایشگاه عمداً از متن مشخصات
فاصله می‌گیرد. صفحهٔ
[نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
می‌گوید هر چیزی جز خطای مدرنِ شناخته‌شده، «یک سرور قدیمی را
مشخص می‌کند». آزمایشگاه خطای مجوز را مدرکی برای هیچ‌یک از دو حالت نمی‌داند و
متوقف می‌شود. کلاینت همیشه می‌تواند چنین رفتاری داشته باشد: کلاینتی که فقط نسخهٔ مدرن را می‌پذیرد، در هر صورت اینجا
خطا می‌دهد، و `initialize` که بدون مجوز فرستاده شود، مشکل
مجوز را حل نمی‌کند.

### حالت‌های Streamable HTTP

در HTTP، کلاینتی که از هر دو دوره پشتیبانی می‌کند **می‌تواند** ابتدا یک درخواست مدرن را امتحان کند. در
`400 Bad Request`، **باید** بدنه را بررسی کند: خطای مدرنِ شناخته‌شده
یعنی درخواست را دوباره امتحان یا اصلاح کنید؛ بدنهٔ خالی یا ناشناخته یعنی
به نسخهٔ قبلی برگردید
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| پاسخ | این آزمایشگاه | آزمایش |
| --- | --- | --- |
| ۴۰۰ با بدنهٔ خالی | نامزدِ نسخهٔ قدیمی. فقط در صورت مجاز بودن به نسخهٔ قبلی برمی‌گردد. | `test_http_empty_400_falls_back_only_when_allowed` |
| ۴۰۱ یا ۴۰۳ | `PermissionDeniedError`، حتی اگر بازگشت به نسخهٔ قدیمی مجاز باشد | `test_http_401_and_403_never_trigger_downgrade` |
| ۵xx، ۴۰۵، ۳xx یا پایان مهلت انتظار | `PeerUnavailableError`. قطعی سرویس مدرکی دربارهٔ دوره نیست. | در کد سیاست پوشش داده شده است؛ همتای ثابتی ندارد |

قاعدهٔ HTTP دربارهٔ `400` بدنه‌هاست. یک `401` یا `403` از
[احراز هویت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
می‌آید، نه از نسخه‌بندی؛ بنابراین آزمایشگاه هرگز آن را نشانهٔ دوره در نظر نمی‌گیرد. سیاست کاوش SDK مربوط به TypeScript
همین تصمیم را می‌گیرد. اما SDK نسخهٔ 2.3.0 `mode="auto"` این کار را نمی‌کند: در HTTP،
یک 401 ساده به خطای JSON-RPC تبدیل می‌شود و کلاینت به نسخهٔ قبلی برمی‌گردد.
`test_sdk_auto_mode_downgrades_on_a_bare_401` این رفتار را ثبت می‌کند تا
ببینید چرا آزمایشگاه آن را پوشش می‌دهد.

> [!IMPORTANT]
> تنزل نسخه‌ای که نبود توکن باعث آن شده باشد، مشکل واقعی را پنهان می‌کند. کلاینت
> با نسخهٔ 2025-11-25 متصل می‌شود و بعدتر خطا می‌دهد، یا با قابلیت‌های کمتر کار می‌کند و
> هیچ‌کس سراغ اعتبارنامه‌ها نمی‌رود. پیش از بررسی دوره، خطاهای مجوز را
> گزارش کنید.

## کاری کنید تنزل بی‌صدای نسخه شکست بخورد

ماتریس سازگاری مشخصات می‌گوید کلاینتی که فقط نسخهٔ مدرن را می‌پذیرد، در برابر سروری قدیمی
شکست می‌خورد و کلاینت **باید** ابتدا کاوش کند تا شکست
قطعی باشد و «خطایی عملی و قابل‌اقدام به کاربر نشان دهد»
([نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
آزمایشگاه این الزام را دو بار اعمال می‌کند:

1. **هنگام اتصال.** `negotiate(allow_legacy=False)` در صورتی که کاوش نشان دهد سرور قدیمی است، خطا می‌دهد
   `DowngradeRefusedError` برمی‌گرداند.
2. **از روی ردّ.** `require_modern(records)` خطا می‌دهد `SilentDowngradeError`
   مگر اینکه تبادل روی سیم یک مورد موفق از `server/discover` و هر
   درخواست بعدی را نشان دهد که `2026-07-28` در `_meta`حمل شده است. از آن به‌عنوان محافظ CI استفاده کنید.

`test_client_requiring_modern_fails_loudly_on_old_peer` هر دو مورد را پوشش می‌دهد.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` نشان می‌دهد
چرا محافظ دوم اهمیت دارد: `Client(mode="2026-07-28")` کاوشی نمی‌فرستد، بنابراین
همتای قدیمی، `tools/call` را اجرا می‌کند و بعد SDK پاسخ را رد می‌کند. ردّ
نشان می‌دهد فراخوانی اجرا شده است و `require_modern` آن را علامت‌گذاری می‌کند.

## پشتیبانی‌نشده با ناموفق فرق دارد

وقتی همتایی قابلیتی را اعلام نمی‌کند یا ابزاری را در فهرستش نمی‌آورد، آزمایشگاه
گزارش می‌کند `unsupported` و چیزی ارسال نمی‌کند. یک `failed` نتیجه یعنی درخواست
ارسال شده و مشکلی پیش آمده است: خطای JSON-RPC، `isError`، یا نتیجه‌ای که
«ابزار» را `outputSchema`نقض می‌کند. این دو به اصلاح‌های متفاوتی نیاز دارند. پشتیبانی‌نشدن
یعنی مسیر دیگری انتخاب می‌کنید. شکست یعنی باید بررسی کنید.

مشخصات [ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
می‌گوید سرورها **باید** نتایج ساخت‌یافته‌ای برگردانند که با طرح‌وارهٔ خروجی مطابقت داشته باشند، و کلاینت‌ها
و کلاینت‌ها **بهتر است** آن‌ها را اعتبارسنجی کنند. SDK 2.3.0 در
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) اعتبارسنجی می‌کند و خطای «محتوای ساخت‌یافتهٔ نامعتبرِ بازگشتی از ابزار» را ایجاد می‌کند (L1154). آزمایشگاه در هر دو دوره این را به‌صورت
گزارش می‌کند `failed`،.

| مورد | نتیجه | آزمون |
| --- | --- | --- |
| `structuredContent` منطبق است `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ناسازگار است `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| همتای قدیمی بدون قابلیت resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## تفاوت‌های زبان‌ها

هر SDK جایی 2025-11-25 را به‌عنوان پیش‌فرض نگه می‌دارد؛ بنابراین صرفاً ارتقا دادن ممکن است
شما را روی بازبینی قدیمی نگه دارد. این جدول تغییرات لازم را نشان می‌دهد. هر کارت شامل
جزئیات و شماره‌خط‌های منبع است.

| زبان | پیش از آن (سبک 2025-11-25) | پس از آن (2026-07-28) | دامِ بازگشت به نسخهٔ پایین‌تر | منبع | کارت |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` با `mode="auto"` یا `mode="2026-07-28"` | از طریق HTTP، `mode="auto"` با 401 خالی به نسخهٔ پایین‌تر برمی‌گردد؛ تعیین نسخهٔ ثابت هیچ کاوشی نمی‌فرستد | [مهاجرت به v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` نسخهٔ 1.x؛ `server.connect(new StdioServerTransport())`; `client.connect(transport)` | کلاینت، سرور و هسته از نسخهٔ 2.4.0 به‌علاوهٔ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` یا `createMcpHandler()` با `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | پیش‌فرضی `connect()` که همچنان از دست‌دهی 2025 استفاده می‌کند | [پشتیبانی از 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP حالت‌مند؛ `ProtocolVersion` روی بازبینی قدیمی‌تری باقی مانده است | `ProtocolVersion = "2026-07-28"` در گزینه‌های سرور و کلاینت؛ `WithHttpTransport(o => o.Stateless = true)` | یک کلاینت بدون نسخهٔ ثابت پس از یک وقفهٔ ۵ ثانیه‌ای به نسخهٔ پایین‌تر برمی‌گردد `DiscoverProbeTimeout`، که ممکن است هنگام راه‌اندازی سرد از دست برود | [نسخهٔ v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` و `.client`، از جمله سرور قدیمیِ بدون حالت | `io.modelcontextprotocol.modern.server.McpServer` و `.modern.client.McpClient`؛ Spring AI `protocol=MODERN` | سرور قدیمیِ بدون حالت، 2026-07-28 نیست؛ Spring AI بدون این تنظیم همچنان از نسخهٔ قدیمی استفاده می‌کند | [نسخهٔ v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` با `ClientLifecycleMode::Discover` یا `Auto`; `with_legacy_session_mode(false)` | `serve()` همچنان اجرا می‌شود `initialize` | [نسخهٔ rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go و Ruby در این دوره بررسی نمی‌شوند. یادداشت‌های مرجع
[Go و Ruby](cards/reference-go-ruby.md) به اشتراک 1.9.0 در Go
`StreamableHTTPOptions.Stateless` و گذرگاه اشتراک 1.13.0 در Ruby می‌پردازند.

> [!NOTE]
> ردیف‌های تفاوت از یادداشت‌های انتشار نسخه‌دار و کد منبع هر SDK گرفته شده‌اند. متن پیاده‌سازی مشترک زیر در تاریخ 2026-12-04 در همهٔ زبان‌ها اجرا شد. هر کارت
> مشخص می‌کند نویسنده کدام قطعه‌کدهای دیگر آن را اجرا کرده است.
> هر کارت

### هر زبان را با یک متن پیاده‌سازی بررسی کنید

سرور هستهٔ بدون حالت هر زبان، همان متن پیاده‌سازیِ نه‌مرحله‌ای را بازپخش می‌کند
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) با
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). هرکدام را از
`03-GettingStarted/17-stateless-core/solution/<language>`:

| زبان | پوشه | ساخت | آزمون متن پیاده‌سازی | اجرا در اینجا |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | بله: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` سپس `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | بله، با راه‌حل موقت برای stdio (به بخش زیر مراجعه کنید) |
| C# | `dotnet` | `dotnet restore` سپس `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | بله: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | بله: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | بله: `Ran 1 test`, `OK` |

دستورها از مسیرهای Windows استفاده می‌کنند. در macOS یا Linux، از ممیزهای رو به جلو استفاده کنید.
اجرای نمونهٔ CI، همین متن پیاده‌سازی را برای هر پنج زبان اجرا می‌کند.

متن پیاده‌سازی یک انحراف در SDK پیدا کرد. در SDK 2.4.0 مربوط به TypeScript، `serveStdio`
پس از نخستین درخواست جدید، بررسی نسخهٔ پروتکل متوقف می‌شود؛ بنابراین یک نسخهٔ پشتیبانی‌نشده به سرور رسید، به‌جای آنکه
برگردانده شود `-32022`. راه‌حل
TypeScript یک بررسی برچسب‌دار برای هر درخواست اضافه می‌کند. کارت
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
این موضوع را توضیح می‌دهد.

ماتریس [قابلیت‌ها](capability-matrix.md) برای هر قابلیت و
زبان، آزمونی را که آن را اثبات می‌کند، مواردی را که انتظار می‌رود پشتیبانی نشوند، و دلیل UNVERIFIED بودن یک خانه
را فهرست می‌کند.

مشاهدهٔ دوردستِ اختیاری و [دارای تاریخ](remote-observations/README.md) نشان می‌دهد
چرا این تمایز اهمیت دارد: در ۵ دسامبر، Microsoft Learn از کشف جدید خودداری کرد، درحالی‌که یک اتصال قدیمی که جداگانه انتخاب شده بود، با 2025-06-18 مذاکره کرد.
این داده‌های ثبت‌شده هدف ژوئیهٔ دوره را تغییر نمی‌دهند. آزمایشگاه معمولی همچنان آفلاین است.
تفاوت‌ها

## رده‌ها و ابزارها به پرسش‌های متفاوتی پاسخ می‌دهند

- **رده‌های SDK.** در [فهرست SDK](https://modelcontextprotocol.io/docs/sdk),
  ، Rust و Ruby در ردهٔ 1 و Java در ردهٔ 2 هستند. رده، پشتیبانی از افزونه را تضمین نمی‌کند: صفحهٔ
  رده‌های [SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  می‌گوید افزونه‌هایی مانند Tasks «برای هیچ رده‌ای الزامی نیستند.»
- **سه بررسی، سه پرسش.** بازیابی بسته پاسخ می‌دهد: «آیا نسخه‌های تثبیت‌شده قابل حل هستند؟» پاسخ موفقِ
  Inspector [2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  به این پرسش پاسخ می‌دهد: «آیا این سرور به این کلاینت پاسخ داد؟» یک سناریوی موفقِ
  [انطباق بالادستی](https://github.com/modelcontextprotocol/conformance)
  پاسخ می‌دهد: «آیا سرور مطابق انتظار آن سناریو رفتار می‌کند؟»
  نسخهٔ انطباق v0.1.16 در 2026-03-27، پیش از بازبینی 2026-07-28 منتشر شد؛ بنابراین بررسی کنید که سناریو بازبینی موردنظر شما را پوشش می‌دهد. هیچ‌یک از این سه مورد نمی‌گوید یک اتصال مشخص از کدام بازبینی استفاده کرده است. ردگیری
  این کار را انجام می‌دهد.
  ردگیری
  این کار را انجام می‌دهد.

## آزمایشگاه را اجرا کنید

از [`solution/python`](solution/python/README.md)، SDK تثبیت‌شده را نصب کنید
و ابتدا یک همتای جدید و سپس یک همتای قدیمی را امتحان کنید:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

خروجی مورد انتظار:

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

دستور دوم عمداً با کد 1 خارج می‌شود. راه‌حل
[Python](solution/python/README.md) همتایان دیگر را فهرست می‌کند: یکی بی‌پاسخ، یکی با دادهٔ نامعتبر، و یکی که با خطای دسترسی رد می‌کند.
همچنین یک همتای بی‌پاسخ و یکی که با خطای دسترسی رد می‌کند.

## راستی‌آزمایی

از `solution/python`، اجرا کنید:

```powershell
python -W error -m unittest -v test_migration
```

انتظار می‌رود `Ran 25 tests` و `OK`. این مجموعه به شبکه نیاز ندارد و آزمون‌هایی
که منتظر همتای بی‌پاسخ می‌مانند، به‌جای خوابیدن، پس از مهلت 0.5 ثانیه‌ای موفق می‌شوند. همچنین
این موارد را بررسی می‌کند:

- ردگیری‌های ثبت‌شدهٔ پیش از تغییر، پس از تغییر و بازگشت، به‌ترتیب 2025-11-25،
  2026-07-28 و یک بازگشت عمدی را ثابت می‌کنند؛ و یک ضبط تازه با آن‌ها مطابقت دارد
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 یک حاشیه‌نویسی را روی `x-mcp-header` پارامتر `float` رد می‌کند، اگر
  ابزار را ثبت کنید (`test_x_mcp_header_is_validated_at_registration`).
  مشخصات [ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  اجازه می‌دهد حاشیه‌نویسی فقط روی پارامترهای عدد صحیح، رشته‌ای و بولی قرار گیرد.

فایل README راه‌حل [Python](solution/python/README.md#verify) هر 25
آزمون را به چیزی که اثبات می‌کنند پیوند می‌دهد.

## منشأ منابع

- مشخصات 2026-07-28:
  [سازگاری رو به عقب stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [سازگاری رو به عقب Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [نسخه‌بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [چرخهٔ حیات](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ابزارها](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  و [گزارش تغییرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`، و
  `src/mcp/server/mcpserver/tools/base.py`. یادداشت‌های انتشار
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  اعتبارسنجی هنگام ثبت را `x-mcp-header` توصیف می‌کنند (#3620).
- منابع TypeScript، C#، Java، Rust، Go و Ruby در هر
  [کارت](#language-deltas).
- همتاهای ثابت‌شده در `solution/python` برای بایت‌های روی سیم خود فقط از کتابخانهٔ استاندارد استفاده می‌کنند؛ بنابراین ارتقای SDK نمی‌تواند چیزی را که می‌فرستند تغییر دهد.
  همتاهای ثابت‌شده

بازگشت به مسیر یادگیری [ماژول](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->