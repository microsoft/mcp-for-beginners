# Python میں نومبر کے پیئر کو منتقل کریں

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

منجمد پرانے اور نئے MCP پیئرز کو آزمائیں، اور 2025-11-25 پر صرف اسی وقت واپس جائیں جب آپ اس کی اجازت دیں
اور وائر سے ثابت کریں کہ کون سا ریویژن چلا۔ پہلے
[سبق کا جائزہ](../../README.md) پڑھیں۔

## ضروریات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر، فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے استعمال کریں۔ صرف
MCP SDK 2.3.0 پن ہے۔ ٹیسٹ یہ بھی استعمال کرتے ہیں `jsonschema`، جس پر SDK پہلے ہی
انحصار کرتا ہے۔ انہیں pytest کے ساتھ چلانے کے لیے `"pytest>=9.2.0,<10"` بھی انسٹال کریں۔

## اس فولڈر میں کیا ہے

| فائل | کردار |
| --- | --- |
| `modern_peer.py` | منتقل کردہ سرور۔ `MCPServer` SDK 2.3.0 سے 2026-07-28 پیش کرتا ہے اور پھر بھی ایک `initialize` ہینڈشیک قبول کرتا ہے۔ |
| `legacy_peer.py` | ایک منجمد 2025-11-25 سرور۔ `--discover-error` منتخب کرتا ہے کہ یہ کیسے جواب دے `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`، یا `silent`. |
| `broken_peer.py` | ایک ایسا پیئر جو کبھی جواب نہیں دیتا (`--mode silent`) یا غیر JSON لکھتا ہے (`--mode garbage`). |
| `auth_error_peer.py` | ایک سخت گیر 2026-07-28 پیئر جو کالز کو -32010 کے ساتھ مسترد کرتا ہے، الا یہ کہ `WEATHER_TOKEN=let-me-in` سیٹ ہو۔ `--guard-discover` پروب کو بھی مسترد کرتا ہے۔ |
| `http_peer.py` | ایک مقامی Streamable HTTP پیئر جو پروب کا جواب 401، 403 یا خالی 400 سے دیتا ہے۔ صرف ٹیسٹ کے لیے۔ |
| `frozen_wire.py` | منجمد پیئرز کے لیے معیاری لائبریری کے JSON-RPC مددگار۔ یہ SDK درآمد نہیں کرتے، اس لیے اپ گریڈ ان کے بائٹس تبدیل نہیں کر سکتا۔ |
| `probe_client.py` | کلائنٹ: ریکارڈنگ ٹرانسپورٹ، فال بیک پالیسی، اور `prove_revision`. |
| `observe_learn.py` | اختیاری، واضح `--live` عوامی Learn اینڈپوائنٹ کا مشاہدہ: دریافت یا آزادانہ طور پر منتخب کردہ لیگیسی کیٹلاگ کی فہرست، کبھی ٹول کال نہیں۔ |
| `traces/*.jsonl` | پہلے، بعد، اور فال بیک کے محفوظ شدہ ٹریس۔ |
| `test_migration.py` | تاریخ والے ریموٹ شواہد کی تشریح سمیت 25 آف لائن ٹیسٹ۔ |

## چلائیں

ہر پیئر آزمائیں۔ ڈیفالٹ پروب ٹائم آؤٹ 10 سیکنڈ ہے، کیونکہ ٹھنڈا
`MCPServer` شروع ہونے میں چند سیکنڈ لے سکتا ہے۔

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

متوقع آؤٹ پٹ، ترتیب وار:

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

دوسری اور چوتھی کمانڈز کوڈ 1 کے ساتھ خارج ہوتی ہیں۔ شامل کریں `--trace my-run.jsonl` کو
کوئی بھی کمانڈ، تاکہ اس کا JSON Lines ٹریس محفوظ رہے۔

محفوظ شدہ ٹریس دوبارہ لکھنے کے لیے چلائیں `python -W error probe_client.py --record-traces`.
آؤٹ پٹ بائٹ بہ بائٹ مستحکم ہے، اس لیے `git diff traces` خالی رہتا ہے، الا یہ کہ SDK یا کوئی
پیئر وائر پر بھیجی جانے والی چیز تبدیل کرے۔

اختیاری [ریموٹ مشاہدہ](../../remote-observations/README.md) کا تقابل کرتا ہے
منجمد پیئرز کا تاریخ والے عوامی اینڈپوائنٹ سے۔ اس کے نیٹ ورک کمانڈز کے لیے درکار ہے
`--live`؛ ذیل کا کوئی ٹیسٹ اس سروس سے رابطہ نہیں کرتا۔

## تصدیق کریں

```powershell
python -W error -m unittest -v test_migration
```

یا، اگر pytest انسٹال ہو، `python -m pytest -q`۔ توقع کریں
`Ran 25 tests` اور `OK`۔
ٹیسٹ سوٹ میں تقریباً 20–60 سیکنڈ لگتے ہیں، جن میں زیادہ تر وقت پیئر کے عمل شروع ہونے میں صرف ہوتا ہے۔ ہر پیئر
مقامی طور پر چلتا ہے، اس لیے نیٹ ورک درکار نہیں۔ خاموش پیئر کے انتظار والے ٹیسٹ
0.5 سیکنڈ کا ٹائم آؤٹ استعمال کرتے ہیں جو ٹیسٹ میں دیا جاتا ہے، اور کوئی وقفہ نہیں کیا جاتا۔

| ٹیسٹ | یہ کیا ثابت کرتا ہے |
| --- | --- |
| `test_discover_success_runs_modern` | (الف) ایک `DiscoverResult` 2026-07-28 منتخب کرتا ہے، اور ٹول استعمال کرنے سے پہلے واحد درخواست یہ ہوتی ہے `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ب) ایک تسلیم شدہ `-32022` کے ساتھ `data.supported` ایک بار دوبارہ کوشش کرتا ہے، مشترکہ ورژن پر، اور کبھی نہیں بھیجتا `initialize`۔ یہ SDK پیئر اور سخت گیر پیئر دونوں پر چلتا ہے۔ |
| `test_no_mutual_version_never_falls_back` | (ب) ایک `-32022` جس کا کوئی مشترکہ ورژن نہ ہو، `NoMutualVersionError`اٹھاتا ہے، فال بیک نہیں کرتا۔ |
| `test_other_modern_errors_never_fall_back` | `-32020` اور `-32021` ثابت کرتے ہیں کہ پیئر جدید ہے، اس لیے یہ کبھی فال بیک شروع نہیں کرتے۔ |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (ج) -32601، -32602، -32000، اور دریافت کے علاوہ کوئی نتیجہ فال بیک پر لے جاتا ہے، اس لیے فال بیک صرف ایک ایرر کوڈ سے منسلک نہیں۔ |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (د) دیے گئے ٹائم آؤٹ کے اندر جواب نہ ملنے پر، اجازت ہو تو فال بیک ہوتا ہے، ورنہ اسے مسترد کر دیا جاتا ہے۔ |
| `test_dead_peer_fails_within_the_bound` | ایسا پیئر جو نہ پروب کا جواب دے اور نہ `initialize` مقررہ حد کے اندر ناکام ہوتا ہے، اور ٹریس غیر ثابت شدہ رہتا ہے۔ |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | خاموشی سے ڈاؤن گریڈ ہونا ناکام قرار پاتا ہے: 2026-07-28 کا تقاضا کرنے والا کلائنٹ `DowngradeRefusedError`اٹھاتا ہے، اور `require_modern` اٹھاتا ہے `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` کوئی پروب نہیں بھیجتا۔ پرانا پیئر چلتا ہے `tools/call`، پھر SDK جواب مسترد کرتا ہے، اور ٹریس گارڈ اسے نشان زد کرتا ہے۔ |
| `test_permission_error_on_the_probe_never_falls_back` | پروب پر -32010 کی اجازت سے متعلق خرابی کبھی بھی شروع نہیں کرتی `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | مسترد کی گئی کال جدید دور میں ناکامی ہے، ڈاؤن گریڈ کرنے کی وجہ نہیں۔ ٹوکن کے ساتھ وہی کال کامیاب ہو جاتی ہے۔ |
| `test_http_401_and_403_never_trigger_downgrade` | پروب پر HTTP 401 اور 403 `PermissionDeniedError` اٹھاتے ہیں، چاہے لیگیسی کی اجازت ہو۔ |
| `test_http_empty_400_falls_back_only_when_allowed` | خالی HTTP 400 لیگیسی کا ثبوت ہے، اس لیے فال بیک صرف اسی وقت ہوتا ہے جب اجازت ہو۔ |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | بتاتا ہے کہ لیب کی پالیسی زیادہ سخت کیوں ہے: SDK 2.3.0 `mode="auto"` صرف 401 پر ڈاؤن گریڈ ہو جاتا ہے۔ |
| `test_structured_content_matches_the_output_schema` | `structuredContent` اعلان کردہ کے خلاف توثیق کرتا ہے `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | منفی صورت۔ ایسا مواد جو اسکیما کو توڑتا ہے، دونوں ادوار میں مسترد کیا جاتا ہے۔ |
| `test_unsupported_feature_is_reported_not_failed` | غائب صلاحیت یا ٹول کی اطلاع بطور `unsupported` دی جاتی ہے اور کچھ نہیں بھیجا جاتا۔ |
| `test_committed_traces_prove_old_and_new` | محفوظ شدہ ٹریس 2025-11-25 کو ثابت کرتے ہیں (پہلے), 2026-07-28 (بعد)، اور ایک ارادی فال بیک۔ |
| `test_fresh_captures_match_the_committed_traces` | نیا کیپچر محفوظ شدہ ٹریس سے مطابقت رکھتا ہے، اس لیے وائر میں خاموش تبدیلی CI کو ناکام کر دیتی ہے۔ |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ایک `float` پیرامیٹر پر `InvalidSignature` اٹھاتا ہے، جب آپ ٹول رجسٹر کرتے ہیں۔ |
| `test_observer_refuses_legacy_without_sending_initialize` | جدید مشاہدے کی ناکامی کبھی بھی خاموشی سے لیگیسی ہینڈشیک شروع نہیں کرتی۔ |
| `test_explicit_legacy_observer_lists_without_calling_tools` | الگ لیگیسی آپٹ اِن طے شدہ ریویژن ریکارڈ کرتا ہے اور ٹول چلائے بغیر کیٹلاگ کا ایک صفحہ فہرست کرتا ہے۔ |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 اور 403 کامیاب مطابقتی مشاہدے نہیں، بلکہ ایرر ہی رہتے ہیں۔ |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | چھوڑنے سے `--live` کسی نیٹ ورک کنکشن یا آؤٹ پٹ فائل سے پہلے ناکامی ہوتی ہے۔ |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | تاریخ والے Learn کیپچرز جولائی کے وائر شواہد کی شرط پوری نہیں کر سکتے۔ |

فولڈر کو کمپائل کرکے جانچنے کے لیے چلائیں `python -m compileall -q .`.

واپس جائیں [سبق کے جائزے پر](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->