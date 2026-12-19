# یک همتای نوامبر را با# SDK

> این درس نسخهٔ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

همتای قدیمی و جدیدِ ثابت‌شدهٔ یکسانی را اجرا کنید که
[راهکار Python](../python/README.md) با C رسمی# SDK،
`ModelContextProtocol` نسخهٔ 2.4.1، و از روی سیم ثابت کنید کدام بازبینی اجرا شده است. ابتدا
این [نمای کلی درس](../../README.md) و [C# کارت](../../cards/csharp.md)
را بخوانید.

آزمون خودآزمایی برای C به همان پرسش‌هایی پاسخ می‌دهد# که آزمون‌های Python برای Python پاسخ می‌دهند:
برای Python:

- آیا کلاینت بدون `initialize` دست‌دهی اولیه به 2026-07-28 می‌رسد؟
- آیا فقط وقتی اجازه‌اش را بدهید، به 2025-11-25 برمی‌گردد؟
- آیا تنزل بی‌سروصدا با خطای آشکار مواجه می‌شود؟
- آیا «پشتیبانی‌نشده» و «ناموفق» از هم جدا نگه داشته می‌شوند؟

## پیش‌نیازها

- **.NET SDK 10.0.404.** پروژه از `net10.0`.
- **Python 3.10 یا جدیدتر** روی `PATH` خود استفاده می‌کند `python`. CI از 3.13.17 استفاده می‌کند. همتاها فقط از کتابخانهٔ استاندارد Python استفاده می‌کنند، بنابراین چیزی برای نصب
  با pip وجود ندارد. برای استفاده از مفسری دیگر، متغیر محیطی
  را تنظیم کنید؛ `PYTHON` برای نمونه
  تنها بستهٔ NuGet، `$env:PYTHON = "py"`.

2.4.1 است. پس از `ModelContextProtocol` اجرای خودآزمایی به شبکه نیازی نیست: همهٔ همتاها روی دستگاه شما اجرا می‌شوند و همتای HTTP روی `dotnet restore`,
گوش می‌دهد.
محتویات این پوشه `127.0.0.1`.

## پرونده

| نقش | برنامهٔ کنسولی. هشدارها را خطا در نظر می‌گیرد. |
| --- | --- |
| `MigrationLab.csproj` | نقطهٔ ورود. آزمون خودآزمایی را اجرا می‌کند. |
| `Program.cs` | همچنین برای هر سناریو یک ردگیری JSON Lines می‌نویسد. `--trace-dir <folder>` هفت بررسی. برای هرکدام |
| `SelfTest.cs` | یا `PASS` را چاپ می‌کند و اگر هر بررسی‌ای ناموفق باشد، با کد خروج 1 خارج می‌شود. `FAIL` قواعد آزمایشگاه بر پایهٔ SDK: |
| `LabPolicy.cs` | ، `ProveRevision`محافظ ردگیری، `RequireModern` و یک `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`بررسی‌کنندهٔ کوچک. `outputSchema` ثبت‌کننده‌ها و راه‌اندازهای همتا. |
| `Wire.cs` | همتاها کپی نشده‌اند. آزمون خودآزمایی همتاهای ثابت‌شده را از |

در
[`../python`](../python/README.md) راه می‌اندازد، بنابراین هر زبان با `python`همان بایت‌ها گفتگو می‌کند:
همتا

| کاربرد | همتای جدید: سرور سخت‌گیر 2026-07-28. با |
| --- | --- |
| `auth_error_peer.py` | کار می‌کند. بدون آن، فراخوانی با `WEATHER_TOKEN=let-me-in`, `get_forecast` ناموفق می‌شود؛ `-32010`. `--guard-discover` کاوش را هم رد می‌کند. |
| `legacy_peer.py` | سرور ثابت‌شدهٔ 2025-11-25. `--discover-error` انتخاب می‌کند که چگونه پاسخ دهد `server/discover`. |
| `broken_peer.py` | همتای ازکارافتاده‌ای که هرگز پاسخ نمی‌دهد (`--mode silent`) یا JSON نامعتبر می‌نویسد (`--mode garbage`). |
| `http_peer.py` | سرور HTTP جریان‌پذیرِ ثابت‌شدهٔ 2025-11-25 که با کد 400، 401 یا 403 پاسخ می‌دهد. `server/discover` اجرا |

## از ریشهٔ مخزن:

خروجی مورد انتظار. خط اول مسیر کامل دستگاه شما را نشان می‌دهد و زمان‌ها متفاوت‌اند:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

اجرای برنامه حدود 10 ثانیه طول می‌کشد که بیشترش صرف راه‌اندازی فرایندهای Python می‌شود. مدت هر انتظار
محدود است: مهلت کاوش برای همتاهای بی‌پاسخ 0.5 ثانیه است، همتاهای ازکارافتاده

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

ظرف 6 ثانیه شکست می‌خورند و برای هر سناریو مهلت 30 ثانیه‌ای در نظر گرفته شده است.
برای نگه‌داشتن ردگیری‌های سیم، یک پوشه به برنامه بدهید:
هر پرونده یک شیء JSON برای هر پیام دارد، به‌همراه

یا

```powershell
dotnet run --no-build -- --trace-dir traces
```

، وضعیت HTTP برای سناریوهای HTTP، `seq`, `dir`
(`client->server` و JSON-RPC `server->client`). ردگیری‌های C
ثبت نمی‌شوند، چون هر اجرا `message`همان واقعیت‌ها را بررسی می‌کند. پس از پایان کار پوشه را حذف کنید.# نحوهٔ ثبت ارتباط روی سیم
SDK خودش ارتباط روی سیم را ثبت نمی‌کند، بنابراین آزمایشگاه آن را زیرِ کلاینت ثبت می‌کند:

## stdio

را پوشش می‌دهد. این کار

- **هر.** `RecordingClientTransport` پیامی را که کلاینت می‌فرستد و هر پیامی را که SDK `StdioClientTransport`دریافت می‌کند ثبت می‌کند.
  HTTP `JsonRpcMessage` ، یک
  روی
- **استفاده می‌کند و بدنهٔ هر درخواست و پاسخ را ثبت می‌کند؛.** `RecordingHandler`وضعیت و بدنه. `DelegatingHandler` سپس فقط بر اساس همین پیام‌ها دوره را تعیین می‌کند. یک `HttpClient` موفقیت‌آمیز، میراثی بودن را ثابت می‌کند. یک
  `HttpClientTransport` موفقیت‌آمیز، که پس از آن فقط
  درخواست‌هایی با

`ProveRevision` در
`initialize` فرستاده می‌شوند، جدید بودن را ثابت می‌کند. هر حالت دیگری اثبات‌نشده است. `server/discover`ردگیری نسخهٔ جدید، به‌اختصار. هیچ
ارسال نمی‌شود و هر درخواست `io.modelcontextprotocol/protocolVersion` نسخه را در خود دارد: `_meta`,
ردگیری بازگشت به نسخهٔ قدیمی در برابر

آنچه هر بررسی ثابت می‌کند `initialize` قواعد در
پررنگ

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

نقل‌قول از مشخصات هستند. ردیف‌هایی که با `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## رویه

علامت‌گذاری شده‌اند، انتخاب‌های مهندسی این آزمایشگاه‌اند، نه الزام‌های مشخصات. **بررسی** آنچه ثابت می‌کند *قاعده* 1. همتای جدید، بدون
با

| باقی‌مانده، کلاینت با | نسخهٔ 2026-07-28 را مذاکره می‌کند. روی سیم دقیقاً | قرار دارد. هر درخواست نسخه را در |
| --- | --- | --- |
| دارد، با `initialize` | مطابقت می‌کند و `ProtocolVersion` موفق می‌شود. `null`کلاینتی که از هر دو دوره پشتیبانی می‌کند `auth_error_peer.py`باید `server/discover`, `tools/list`, `tools/call`با `_meta`. `structuredContent` کاوش کند، پیش از هر درخواست دیگری `outputSchema`stdio `RequireModern` 2. همتای قدیمی باعث بازگشت می‌شود | ، و **در پاسخ به کاوش هرکدام به** منجر می‌شوند؛ `server/discover` همچنان کار می‌کند، ([قدیمی بودن را گزارش می‌کند و](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| پرتاب می‌کند. نتیجهٔ خالیِ | `-32601`, `-32602`پرتاب می‌کند و هیچ `-32000` ارسال نمی‌کند. `initialize`. `NegotiatedProtocolVersion` بازگشت `2025-11-25`, `get_forecast` نباید `ProveRevision` به یک کد خطای مشخص وابسته باشد `RequireModern` stdio `SilentDowngradeException`3. کلاینت مقید، تنزل نسخه را نمی‌پذیرد `{}` با `JsonException` ، کلاینت پس از کاوش و پیش از `initialize`. | پرتاب می‌کند. سیم فقط شامل **است و اثبات، اثبات‌نشده است.** کلاینتی که فقط از نسخهٔ جدید پشتیبانی می‌کند ([باید](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| ابتدا کاوش کند تا شکست قابل‌پیش‌بینی باشد و «خطایی کاربردی و قابل‌اقدام را به کاربر نشان دهد» | نسخه‌بندی `ProtocolVersion = "2026-07-28"`4. برای همتاهای بی‌پاسخ و ازکارافتاده محدودیت زمانی وجود دارد `McpException` (همتایی که کاوش را نادیده می‌گیرد، پس از مهلت‌گذشتنِ 0.5 ثانیه‌ای) با `initialize`، سپس `server/discover`، و در 2025-11-25 پایان می‌یابد. در حالت مقید، همان همتا با | ناموفق می‌شود. همتای ازکارافتاده، چه بی‌پاسخ باشد و چه دادهٔ نامعتبر بنویسد، ظرف 6 ثانیه با **ناموفق می‌شود و ردگیری‌اش اثبات‌نشده باقی می‌ماند.** سرورهای قدیمی با «خطاهای تعریف‌شده توسط پیاده‌سازی پاسخ می‌دهند ([که معمولاً](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| هستند، | یا اصلاً پاسخی نمی‌دهند» `notifications/cancelled` stdio `DiscoverProbeTimeout`. محدودیت 6 ثانیه‌ای `initialize`رویهٔ آزمایشگاه است `McpException`5. احراز هویت هیچ‌گاه دوره را انتخاب نمی‌کند `TimeoutException` روی HTTP، پاسخ‌های 401 و 403 به کاوش باعث پرتاب | می‌شوند و فقط (ارسال می‌شود. پاسخ 400 خالی باعث بازگشت به 2025-11-25 می‌شود و کلاینت مقید آن را نمی‌پذیرد. روی stdio، SDK با پاسخ‌دادن به کاوش با ارسال `-32601` مانع از `-32602`) رسیدن آن به سیم می‌شود و همچنان به همتای ([اجازه می‌دهد به نسخهٔ قدیمی برگردد.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))کلاینتی که از هر دو دوره پشتیبانی می‌کند *می‌تواند*. |
| ابتدا درخواست جدیدی را امتحان کند و در صورت دریافت | آن `HttpRequestException`باید `server/discover` بدنه را بررسی کند `-32010` Streamable HTTP `initialize`. `LabPolicy.ConnectAsync` . پاسخ‌های 401 و 403 از `initialize` مجوزدهی `-32601` می‌آیند، نه از نسخه‌بندی. خودداری از بازگشت پس از | رویهٔ آزمایشگاه است؛ تصمیمی عمدی که از متن تحت‌اللفظی مشخصات فاصله می‌گیرد. **6. پشتیبانی‌نشده با ناموفق فرق دارد** در برابر همتای قدیمی، `400 Bad Request` پشتیبانی‌نشده است، چون **هست و هیچ** ارسال نمی‌شود. ([پشتیبانی‌نشده است، چون](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))آن را شامل نمی‌شود و هیچ [ارسال نمی‌شود. یک](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)فراخوانی بدون توکن با `-32010` ناموفق می‌شود و کلاینت بدون هیچ *در 2026-07-28 می‌ماند.*: رویه |
| «پشتیبانی‌نشده» یعنی مسیر دیگری را انتخاب کنید. «ناموفق» یعنی بررسی کنید. | 7. حالت منفیِ طرح‌وارهٔ خروجی `resources` با `ServerCapabilities.Resources` ، هر دو همتا `null`را برمی‌گردانند و هیچ `resources/list` برنمی‌گردانند. در هر دو دوره، `get_alerts` این نتیجه را بدون خطا برمی‌گرداند. `tools/list` آن را با `tools/call` بررسی می‌کند و `get_forecast` گزارش می‌دهد. `-32010`سرورها `initialize`. | *باید.* نتایج ساختاریافته‌ای برگردانند که با طرح‌وارهٔ خروجی مطابقت دارند و کلاینت‌ها |
| باید | آن‌ها را اعتبارسنجی کنند `--bad-output`tools `"temperature_c": "warm"` هر بررسی به دلیل درست شکست می‌خورد. وقتی بررسی مجوز در `conditions`. `CallToolAsync` و بررسی طرح‌واره غیرفعال شدند، بررسی‌های 5 و 7 `TryToolAsync` ناموفق شدند و اجرا با کد 1 خارج شد: `outputSchema` رفتار SDK 2.4.1 `failed`. | این رفتارها از اجراهای بالا و از **در نسخهٔ v2.4.1** به دست آمده‌اند. آزمون خودآزمایی هرکدام را بررسی می‌کند؛ بنابراین هر تغییری در SDK که این رفتارها را تغییر دهد، باعث شکست **اجرا می‌شود.** هر خطای JSON-RPC روی کاوش باعث بازگشت می‌شود، به‌جز ([و](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

این موارد شامل
`RefusePermissionDowngrade` می‌شود. SDK خطای مجوز را ویژه تلقی نمی‌کند،
برای همین آزمایشگاه

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## HTTP 400 و 404 باعث بازگشت می‌شوند؛ وضعیت‌های دیگر نه

L380-L392
[`McpClientImpl.cs` پاسخ 401 یا 403 به‌شکل](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
نمایان می‌شود؛ بنابراین SDK در HTTP از قبل از تعبیر خطای مجوز به‌عنوان دورهٔ نسخه جلوگیری می‌کند.
مهلت‌گذشتن کاوش باعث بازگشت می‌شود

- **L393-L408,** کلاینت برای کاوش، `-32020`, `-32021`,
  را هم می‌فرستد. `-32022`
  ([کلاینت مقید همچنان کاوش می‌کند](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  و سپس پیش از `-32010`پرتاب می‌کند
  L409-L414 `ConnectAsync`.
- **در پیام آمده است که سرور «ظاهراً به دست‌دهی اولیهٔ initialize نیاز دارد»،**
  ([حتی وقتی کاوش با](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  رد شده باشد. برای یافتن `HttpRequestException`دلیل واقعی، ردگیری را بخوانید.
  نتیجهٔ خالیِ discover نشانه‌ای برای بازگشت نیست
- **پرتاب می‌کند**
  ([چون اعضای الزامی](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  وجود ندارند. جدول stdio در درس، «نتیجه‌ای که `notifications/cancelled` نیست» را
- **قدیمی تلقی می‌کند و آزمایشگاه Python به نسخهٔ قدیمی برمی‌گردد. اما کلاینت C,** با صدای بلند شکست می‌خورد. `McpException` هر خطای JSON-RPC روی کاوش باعث بازگشت می‌شود، به‌جز
  `initialize`
  ([و](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  این موارد شامل
  می‌شود. SDK خطای مجوز را ویژه تلقی نمی‌کند، `-32010`برای همین آزمایشگاه
  HTTP 400 و 404 باعث بازگشت می‌شوند؛ وضعیت‌های دیگر نه
- **L380-L392.** `{}` پاسخ 401 یا 403 به‌شکل
  `JsonException` نمایان می‌شود؛ بنابراین SDK در HTTP از قبل از تعبیر خطای مجوز به‌عنوان دورهٔ نسخه جلوگیری می‌کند. `DiscoverResult` مهلت‌گذشتن کاوش باعث بازگشت می‌شود
  L393-L408 `DiscoverResult`کلاینت برای کاوش،
  را هم می‌فرستد.# کلاینت مقید همچنان کاوش می‌کند
- **کلاینت اعتبارسنجی نمی‌کند `structuredContent`.** `CallToolAsync`
  محتوایی برمی‌گرداند که ... را مختل می‌کند `outputSchema` بدون خطا. آن را اعتبارسنجی کنید
  خودتان، همان‌طور که `TryToolAsync` این کار را می‌کند.
- **خوانندهٔ stdio خط‌هایی را که JSON نیستند حذف می‌کند**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  همتایی که داده‌های نامفهوم می‌نویسد، درست مثل همتایی به نظر می‌رسد که سکوت کرده است؛ و ضبط‌کننده
  نمی‌تواند آن خط‌ها را ببیند، چون بالاتر از تجزیه‌گر قرار دارد.

`SchemaCheck` در `LabPolicy.cs` فقط کلیدواژه‌هایی را پوشش می‌دهد که طرح‌واره‌های آزمایشگاه استفاده می‌کنند:
`type`, `enum`, `required`, `properties`, `items`، و `false` طرح‌واره.
در محیط عملیاتی، از یک اعتبارسنج کامل JSON Schema 2020-12 استفاده کنید.

## تأییدنشده

این موارد آزمایش نشده‌اند، بنابراین این README دربارهٔ آن‌ها ادعایی نمی‌کند، جز آنچه
کد منبع SDK می‌گوید:

- **`-32022` با نسخهٔ مشترک، یا بدون نسخهٔ مشترک.** همتاهای ثابت‌شده
  فقط از یک نسخهٔ مدرن پشتیبانی می‌کنند، بنابراین نمی‌توانند مسیر تلاش مجدد SDK را فعال کنند
  مسیر تلاش مجدد
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` و `-32021` روی کاوشگر.** هیچ همتای ثابتی این موارد را ارسال نمی‌کند. کد منبع
  هر دو را بدون جایگزین دوباره پرتاب می‌کند
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **خطاهای HTTP 404، 405، 5xx، تغییرمسیرها و وقفه‌های زمانی HTTP.** `http_peer.py` فقط
  به 400، 401 و 403 پاسخ می‌دهد.
- **Linux و macOS.** خودآزمایی فقط در Windows موفق بود. CI آن را روی
  `ubuntu-24.04`اجرا می‌کند؛ این مورد هنوز برای این پروژه مشاهده نشده است.
- **شروع‌های سرد.** همتاهای پاسخ‌گو مهلت ۱۰ ثانیه‌ای دریافت می‌کنند
  `DiscoverProbeTimeout`، همان‌طور که کارت [C# #](../../cards/csharp.md) نشان می‌دهد.
  خودآزمایی روی عامل ساختِ پربار اندازه‌گیری نشده است.
- **OAuth و `subscriptions/listen`.** آزمایشگاه هیچ‌کدام را پوشش نمی‌دهد.

بازگشت به [نمای کلی درس](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->