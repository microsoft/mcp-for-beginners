# انتقال همتای نوامبر در Python

> این درس برای [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

همتاهای قدیمی و جدیدِ ثابت را بررسی کنید، فقط وقتی اجازه می‌دهید به 2025-11-25 برگردید،
و از روی سیم ثابت کنید کدام بازبینی اجرا شده است. ابتدا
[نمای کلی درس](../../README.md) را بخوانید.

## پیش‌نیازها و راه‌اندازی

از Python 3.13.17 استفاده کنید. در این پوشه:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS/Linux، با این دستور فعال کنید `source .venv/bin/activate` در عوض. تنها
نسخهٔ ثابت MCP SDK 2.3.0 است. آزمون‌ها همچنین از `jsonschema`استفاده می‌کنند که SDK از پیش به آن
وابسته است. برای اجرای آن‌ها با pytest، `"pytest>=9.2.0,<10"` را هم نصب کنید.

## محتویات این پوشه

| فایل | نقش |
| --- | --- |
| `modern_peer.py` | سرور منتقل‌شده. `MCPServer` در SDK 2.3.0 نسخهٔ 2026-07-28 را ارائه می‌کند و همچنان یک `initialize` دست‌دهی را می‌پذیرد. |
| `legacy_peer.py` | یک سرور ثابتِ 2025-11-25. `--discover-error` نحوهٔ پاسخ‌گویی‌اش را تعیین می‌کند `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`، یا `silent`. |
| `broken_peer.py` | همتایی که هرگز پاسخ نمی‌دهد (`--mode silent`) یا دادهٔ غیر JSON می‌نویسد (`--mode garbage`). |
| `auth_error_peer.py` | یک همتای سخت‌گیرِ 2026-07-28 که تماس‌ها را با -32010 رد می‌کند، مگر اینکه `WEATHER_TOKEN=let-me-in` تنظیم شده باشد. `--guard-discover` همچنین کاوش را رد می‌کند. |
| `http_peer.py` | یک همتای محلی Streamable HTTP که به کاوش با 401، 403 یا پاسخ خالی 400 جواب می‌دهد. فقط برای آزمون‌ها. |
| `frozen_wire.py` | توابع کمکی JSON-RPC از کتابخانهٔ استاندارد برای همتاهای ثابت. آن‌ها SDK را وارد نمی‌کنند، بنابراین ارتقا نمی‌تواند بایت‌هایشان را تغییر دهد. |
| `probe_client.py` | کلاینت: یک انتقال ثبت‌کننده، سیاست بازگشت و `prove_revision`. |
| `observe_learn.py` | مشاهدهٔ اختیاری و صریح `--live` از نقطهٔ پایانی عمومی Learn: کاوش یا فهرست مستقلِ کاتالوگ قدیمی؛ هرگز فراخوانی ابزار. |
| `traces/*.jsonl` | ردیابی‌های ثبت‌شدهٔ پیش از اجرا، پس از اجرا و بازگشت. |
| `test_migration.py` | ۲۵ آزمون آفلاین، از جمله تفسیر شواهد دوردستِ تاریخ‌دار. |

## اجرا

هر همتا را امتحان کنید. مهلت پیش‌فرض کاوش ۱۰ ثانیه است، چون راه‌اندازی سردِ
`MCPServer` ممکن است چند ثانیه طول بکشد.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

خروجی مورد انتظار، به‌ترتیب:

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

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

دستور دوم و چهارم با کد خروج 1 خاتمه می‌یابند. برای نگه‌داشتن ردگیری JSON Lines آن را به `--trace my-run.jsonl` اضافه کنید
به هر دستوری اضافه کنید.

برای بازنویسی ردگیری‌های ثبت‌شده، اجرا کنید `python -W error probe_client.py --record-traces`.
خروجی از نظر بایتی ثابت است، بنابراین `git diff traces` خالی می‌ماند، مگر اینکه SDK یا یک
همتا چیزی را که روی سیم می‌فرستد تغییر دهد.

اختیاریِ [مشاهدهٔ دوردست](../../remote-observations/README.md) همتاهای ثابت را با
یک نقطهٔ پایانی عمومیِ تاریخ‌دار مقایسه می‌کند. دستورهای شبکه‌ای آن به
`--live`نیاز دارند؛ هیچ‌یک از آزمون‌های زیر با آن سرویس تماس نمی‌گیرند.

## راستی‌آزمایی

```powershell
python -W error -m unittest -v test_migration
```

یا اگر pytest نصب است، `python -m pytest -q`را اجرا کنید. انتظار می‌رود
`Ran 25 tests` و `OK`را ببینید. این
مجموعه حدود ۲۰ تا ۶۰ ثانیه طول می‌کشد؛ بیشتر زمان صرف راه‌اندازی فرایندهای همتا می‌شود. هر همتا
به‌صورت محلی اجرا می‌شود، پس به شبکه نیاز ندارد. آزمون‌هایی که منتظر همتای بی‌پاسخ می‌مانند از
مهلت ۰٫۵ ثانیه‌ای استفاده می‌کنند که آزمون آن را تزریق می‌کند؛ هیچ‌جا هم مکثی انجام نمی‌شود.

| آزمون | آنچه راستی‌آزمایی می‌کند |
| --- | --- |
| `test_discover_success_runs_modern` | (الف) یک `DiscoverResult` نسخهٔ 2026-07-28 را انتخاب می‌کند و تنها درخواست پیش از استفاده از ابزار، `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ب) یک `-32022` شناخته‌شده با `data.supported` یک‌بار دوباره تلاش می‌کند و هرگز `initialize`را نمی‌فرستد. این آزمون روی همتای SDK و همتای سخت‌گیر اجرا می‌شود. |
| `test_no_mutual_version_never_falls_back` | (ب) یک `-32022` بدون نسخهٔ مشترک، خطای `NoMutualVersionError`ایجاد می‌کند، نه بازگشت. |
| `test_other_modern_errors_never_fall_back` | `-32020` و `-32021` ثابت می‌کنند همتا جدید است، بنابراین هرگز بازگشت را فعال نمی‌کنند. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (ج) -32601، -32602، -32000 و نتیجهٔ غیرقابل‌کشف، همگی باعث بازگشت می‌شوند؛ بنابراین بازگشت به یک کد خطای خاص وابسته نیست. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (د) اگر در مهلت تزریق‌شده پاسخی دریافت نشود، در صورت مجاز بودن بازگشت انجام می‌شود و در غیر این صورت رد می‌شود. |
| `test_dead_peer_fails_within_the_bound` | همتایی که نه به کاوش و نه به `initialize` پاسخ می‌دهد، در محدودهٔ زمانی تعیین‌شده ناموفق می‌شود و ردگیری همچنان اثبات‌نشده می‌ماند. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | تنزل پنهانی ناموفق است: کلاینتی که به 2026-07-28 نیاز دارد خطای `DowngradeRefusedError`ایجاد می‌کند و `require_modern` خطای `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` هیچ کاوشی نمی‌فرستد. همتای قدیمی اجرا می‌شود، `tools/call`سپس SDK پاسخ را رد می‌کند و محافظ ردگیری این وضعیت را گزارش می‌دهد. |
| `test_permission_error_on_the_probe_never_falls_back` | خطای مجوز -32010 هنگام کاوش هرگز باعث `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | نمی‌شود. رد شدن یک فراخوانی در دورهٔ جدید خطاست، نه دلیلی برای تنزل. با توکن، همان فراخوانی موفق می‌شود. |
| `test_http_401_and_403_never_trigger_downgrade` | خطاهای HTTP 401 و 403 هنگام کاوش، `PermissionDeniedError` ایجاد می‌کنند، حتی اگر استفاده از نسخهٔ قدیمی مجاز باشد. |
| `test_http_empty_400_falls_back_only_when_allowed` | پاسخ خالی HTTP 400 مدرکی از نسخهٔ قدیمی است، بنابراین فقط در صورت مجاز بودن باعث بازگشت می‌شود. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | توضیح می‌دهد چرا سیاست این آزمایشگاه سخت‌گیرانه‌تر است: SDK 2.3.0 `mode="auto"` با دریافت 401 ساده به نسخهٔ قدیمی تنزل می‌کند. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` با `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | اعلام‌شده اعتبارسنجی می‌کند. |
| `test_unsupported_feature_is_reported_not_failed` | مورد منفی. محتوایی که ساختار را نقض کند، در هر دو دوره رد می‌شود. `unsupported` قابلیت یا ابزارِ موجودنبودن را به‌صورت |
| `test_committed_traces_prove_old_and_new` | گزارش می‌کند و هیچ چیزی نمی‌فرستد. (ردگیری‌های ثبت‌شده ثابت می‌کنند 2025-11-25), 2026-07-28 (پیش از)پس از آن |
| `test_fresh_captures_match_the_committed_traces` | و یک بازگشت عمدی استفاده شده است. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` یک ثبت تازه با ردگیری ثبت‌شده مطابقت دارد، بنابراین تغییر پنهان در داده‌های روی سیم، CI را ناموفق می‌کند. `float` در یک `InvalidSignature` باعث خطا می‌شود |
| `test_observer_refuses_legacy_without_sending_initialize` | هنگام ثبت ابزار. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | مشاهدهٔ ناموفقِ نسخهٔ جدید، بی‌سروصدا دست‌دهی قدیمی را آغاز نمی‌کند. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | گزینهٔ جداگانهٔ فعال‌سازی نسخهٔ قدیمی، نسخهٔ توافق‌شده را ثبت می‌کند و صفحه‌ای از کاتالوگ را بدون اجرای ابزار فهرست می‌کند. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | خطاهای HTTP 401 و 403 همچنان خطا هستند، نه مشاهده‌های موفقِ سازگاری. `--live` حذف |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | باعث خطا پیش از هرگونه اتصال شبکه یا ایجاد فایل خروجی می‌شود. |

ثبت‌های تاریخ‌دار Learn نمی‌توانند از دروازهٔ شواهد سیمیِ ژوئیه عبور کنند. `python -m compileall -q .`.

برای بررسی کامپایل این پوشه، اجرا کنید [بازگشت به نمای کلی درس](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->