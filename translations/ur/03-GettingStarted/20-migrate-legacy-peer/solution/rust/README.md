# Rust میں پرانے peer کی مشق

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ Cargo project سبق کی پرانے peer والی/جدید peer کی مشق
سرکاری Rust SDK، `rmcp` 3.12.1 چلاتا ہے۔ ٹیسٹ منجمد Python peers کو
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)کے ساتھ جوڑتے ہیں، ہر rmcp lifecycle mode آزماتے ہیں، اور درج کرتے ہیں
ہر JSON-RPC پیغام۔ یہ ثابت کرتے ہیں کہ کون سا revision چلا، خاموشی سے
پرانے ورژن پر جانے کی صورت میں ناکام ہوتے ہیں، اور غیر معاون feature کو ناکامی سے الگ بتاتے ہیں۔
پہلے پڑھیں [سبق](../../README.md) اور
[Rust migration card](../../cards/rust.md) ۔

## پیشگی تقاضے

- Rust 1.100.1 (edition 2024، `rust-version = "1.100"`)۔ crate میں یہ مقرر ہے
  `rmcp = "=3.12.1"`، اور `Cargo.lock` commit کیا گیا ہے، اس لیے ہمیشہ پاس کریں
  `--locked`.
- Python 3.13 کو `PATH` کے طور پر `python`۔ peers صرف standard library استعمال کرتے ہیں،
  اس لیے انسٹال کرنے کے لیے کچھ نہیں۔ دوسرا interpreter استعمال کرنے کے لیے، `PYTHON`
  environment variable کو اس کے path پر سیٹ کریں۔

HTTP ٹیسٹ TLS کے بغیر rmcp کا reqwest transport استعمال کرتے ہیں، اس لیے build کے لیے
C compiler کی
[ضرورت نہیں۔ Windows GNU toolchain پر، سبق 17 کے](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
Windows GNU toolchain کے نوٹس

## پر عمل کریں۔

ٹیسٹ چلائیں

```powershell
cargo test --locked
```

اس فولڈر سے:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ہر test binary کے لیے ایک، چار نتیجے کی سطروں کی توقع کریں: `Auto` اس میں تقریباً 13 سیکنڈ لگتے ہیں، کیونکہ
خاموش peer پر fallback کرنے سے پہلے 10 سیکنڈ انتظار کرتا ہے۔ ہر startup وقت کی حد کے اندر چلتا ہے،
لہٰذا خراب peer اسے اٹکانے کے بجائے test کو ناکام کرتا ہے۔

## project میں کیا ہے

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) میں مددگار اجزا ہیں۔ یہ نقل کرتے ہیں
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` کسی بھی rmcp client transport کو wrap کرتا ہے اور ہر پیغام کو ایک
    `Trace`میں لکھتا ہے، اسی `{"dir", "message"}` شکل میں جس میں Python traces ہوتے ہیں۔
  - `connect` اندر `serve_with_lifecycle` کو چلاتا ہے `tokio::time::timeout`.
  - `refuse_downgrade` جب تک rmcp نے 2026-07-28 منتخب نہ کیا ہو، ناکام ہوتا ہے۔
  - `prove_revision` اور `require_modern` صرف trace سے طے کرتے ہیں کہ کون سا
    revision چلا۔
  - `try_tool` اور `try_resources` واپس کرتے ہیں `ok`, `unsupported`، یا `failed`.
  - `check_output` جانچتا ہے `structuredContent` tool کے
    `outputSchema`کے مطابق۔ یہ `type`, `properties`, `required`کا احاطہ کرتا ہے، اور `items`,
    جو اس سبق کے tool کے لیے کافی ہے۔ production میں مکمل JSON Schema validator
    استعمال کریں۔
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) اس بات کا احاطہ کرتا ہے کہ `Discover` اور `Auto`
  revision منتخب کرتے ہیں۔
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP جوابات کا احاطہ کرتا ہے۔
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) غیر معاون اور ناکام
  نتائج اور output schema کا احاطہ کرتا ہے۔

peers یہ ہیں:

| Peer | رویہ |
| --- | --- |
| `auth_error_peer.py` کے ساتھ `WEATHER_TOKEN=let-me-in` | سخت 2026-07-28 server۔ یہ انکار کرتا ہے `initialize` کے ساتھ `-32022`۔ token کے بغیر، `get_forecast` واپس کرتا ہے `-32010`. |
| `legacy_peer.py --discover-error <reply>` | منجمد 2025-11-25 server، جس میں صرف `tools` صلاحیت ہے۔ `<reply>` طے کرتا ہے کہ یہ کیسے جواب دیتا ہے `server/discover`. |
| `broken_peer.py --mode silent` | درخواستیں پڑھتا ہے اور کبھی جواب نہیں دیتا۔ |
| `http_peer.py --discover-status <status>` | منجمد 2025-11-25 Streamable HTTP server جو جواب دیتا ہے `server/discover` کے ساتھ `<status>`. |

## ہر test کیا ثابت کرتا ہے

| ٹیسٹ | یہ کیا ثابت کرتا ہے | Spec کا اصول |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 منتخب کرتا ہے۔ wire `server/discover`, `tools/list`, `tools/call`ہے، جس میں کوئی `initialize`. `get_forecast` واپس کرتا ہے `structuredContent` جو اس کے `outputSchema`سے مطابقت رکھتا ہے، اور `require_modern` trace قبول کرتا ہے۔ | دو دور کے ورژنز کو سپورٹ کرنے والا client "**کو چاہیے** کے ذریعے probe کرے `server/discover` کوئی دوسری درخواست بھیجنے سے پہلے" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | کے مقابلے میں `-32601`, `-32602`، اور `-32000`, `Discover` صرف بھیجنے کے بعد peer کی error واپس کرتا ہے `server/discover`. `Auto` بھیجتا ہے `initialize` 2025-11-25 پر اور 2025-11-25 منتخب کرتا ہے، اور `refuse_downgrade` اسے پکڑتا ہے۔ ایک `{}` نتیجہ دونوں modes کو اس کے ساتھ روک دیتا ہے `ExpectedInitResult`۔ جدید peer کے مقابلے میں، `Auto` 2026-07-28 بھی منتخب کرتا ہے۔ | "fallback **نہیں ہونا چاہیے** کہ اسے کسی ایک مخصوص error code سے مشروط کیا جائے" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))۔ پرانے server کے مقابلے میں صرف جدید ورژن والا client ناکام ہوتا ہے: "stdio پر، clients **کو چاہیے** بھیجیں `server/discover` تاکہ ناکامی یقینی ہو؛ پھر client صارف کو قابلِ عمل error دکھاتا ہے" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | کے بغیر `legacy_version`fallback `initialize` 2026-07-28 مانگتا ہے، جو `ClientConfig` ورژن ہے۔ پرانا peer پھر بھی 2025-11-25 کا جواب دیتا ہے۔ | SDK کا رویہ۔ دیکھیں [کارڈ](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | trace guard، 2025-11-25 trace کو رد کرتا ہے، اگرچہ tool call کامیاب ہوئی۔ ناکام `Discover` ایک غیر ثابت شدہ trace چھوڑتا ہے، جسے guard بھی رد کرتا ہے۔ | versioning کا وہی اصول: قابلِ عمل error دکھائیں، خاموشی سے نہ چلائیں۔ |
| `silent_peers_are_bounded` | `Auto` 10 سیکنڈ خاموشی کے بعد fallback کرتا ہے۔ `Discover` اپنے طور پر کبھی واپس نہیں کرتا، اس لیے caller کی حد (یہاں 3 سیکنڈ) اسے روکتی ہے۔ اس کے بعد `Auto` fallback کرتا ہے، تو یہ انتظار کرتا ہے `initialize` جس کی اپنی کوئی حد نہیں، اس لیے مردہ peer صرف caller کی حد سے روکا جاتا ہے (یہاں 13 سیکنڈ). | جو peer "معقول وقت کے اندر جواب نہیں دیتا" وہ پرانا ہے ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ایک 401 یا 403 `server/discover` دونوں modes کو روک دیتا ہے، ساتھ ہی `WWW-Authenticate` کی challenge `auth_challenge()`۔ کوئی بھی نہیں بھیجتا `initialize`. | 401 اور 403 آتے ہیں [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)سے، versioning سے نہیں، اس لیے یہ دور کے ورژن کا ثبوت نہیں (سبق کی پالیسی). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp خالی 400 کو `-32600`. `Discover` واپس کرتا ہے؛ `Auto` 2025-11-25 پر fallback کرتا ہے۔ | دو دور کے ورژنز کو سپورٹ کرنے والا client "**کر سکتا ہے** پہلے جدید درخواست بھیج کر معلوم کر سکتا ہے کہ server کون سا دور نافذ کرتا ہے۔ `400 Bad Request`پر، client **کو چاہیے** fallback کرنے سے پہلے response body کا جائزہ لے" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | پرانے peer میں `resources` صلاحیت نہیں اور `get_alerts` tool بھی نہیں۔ دونوں `unsupported`ہیں، اور wire میں کوئی `resources/list` نہیں اور صرف ایک `tools/call`ہے، `get_forecast`. | دونوں فریقوں کو **لازماً** "صرف وہی صلاحیتیں استعمال کرنی چاہییں جن پر کامیابی سے گفت و شنید ہوئی ہو" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token کے بغیر، `get_forecast` واپس کرتا ہے `-32010`۔ نتیجہ `failed`ہے، client 2026-07-28 پر رہتا ہے، اور کچھ بھی نہیں بھیجتا `initialize`، دونوں modes میں۔ | صرف probe دور کا فیصلہ کرتا ہے۔ ناکام call، جانچ پڑتال میں ناکامی ہے (سبق کی پالیسی). |
| `a_guarded_discover_fails_both_modes` | جب peer انکار کرتا ہے `server/discover` کے ساتھ `-32010`, `Discover` واپس کرتا ہے `-32010`. `Auto` اسے پرانا سمجھتا ہے، بھیجتا ہے `initialize`، اور واپس کرتا ہے `LegacyFallbackFailed` کے ساتھ `-32010` اور سخت peer کا `-32022`. | کوئی بھی غیر تسلیم شدہ جدید error "پرانے server کی شناخت کرتا ہے" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))۔ سبق کی پالیسی اجازت سے متعلق error پر fallback نہیں کرتی؛ Rust میں، اس کے لیے استعمال کریں `Discover` ۔ |
| `output_that_breaks_the_schema_is_a_failure` | کے ساتھ `--bad-output`، rmcp کا `call_tool` خراب واپس کرتا ہے `structuredContent` کو کامیابی کے طور پر۔ `try_tool` رپورٹ کرتا ہے `failed`، دونوں دور کے ورژنز میں۔ | "Servers کو **لازماً** ایسے structured results فراہم کرنے چاہییں جو اس schema سے مطابقت رکھتے ہوں۔ Clients کو **چاہیے** کہ structured results کی اس schema کے مطابق توثیق کریں" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

کے دو unit tests `src/lib.rs` جانچتے ہیں `check_output` اور یہ کہ
`prove_revision` 2026-07-28 `_meta` ورژن کے بغیر درخواست کو نشان زد کرتا ہے۔

## rmcp کیا کرتا ہے اور کیا نہیں

ہم نے یہ رویے rmcp 3.12.1 میں دیکھے۔ source کی سطریں یہاں ہیں
[Rust migration card](../../cards/rust.md).

- `Discover` کبھی fallback نہیں کرتا۔ یہ peer کی error واپس کرتا ہے، اور اس کی اپنی کوئی
  timeout نہیں ہے۔
- `Auto` probe کے جواب میں کسی بھی JSON-RPC error پر fallback کرتا ہے، سوائے جدید
  errors `-32022`, `-32021`، اور `-32020`کے۔ ٹیسٹ یہ رویہ دکھاتے ہیں `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)، اور `-32010`۔ یہ بھی fallback کرتا ہے
  10 سیکنڈ کی خاموشی کے بعد۔ یہ timeout قابلِ ترتیب نہیں۔
- اس کے بعد `Auto` fallback کرتا ہے، تو `initialize` درخواست کی کوئی timeout نہیں۔
  startup کو `tokio::time::timeout` دونوں modes میں لپیٹیں۔
- ایسی کامیابی جو `DiscoverResult`نہ ہو، مثلاً `{}`، دونوں modes کو روک دیتی ہے
  کے ساتھ `ExpectedInitResult`۔ سبق کی stdio جدول اس جواب کو
  پرانا قرار دیتی ہے، لہٰذا `Auto` وہاں fallback نہیں کرتا جہاں سبق کے مطابق کر سکتا ہے۔
- HTTP پر، 401 یا 403 transport error ہی رہتا ہے، اس لیے `Auto` نہیں کرتا
  ورژن نیچے۔ `auth_challenge()` واپس کرتا ہے `WWW-Authenticate` قدر دونوں کے لیے،
  لیکن `is_authorization_required()` صرف 401 کے لیے `true` ہے۔
- rmcp جانچ نہیں کرتا `structuredContent` کو `outputSchema` پر
  client۔ خود اس کی توثیق کریں، جیسے `try_tool` کرتا ہے۔

## غیر مصدقہ

- **دیگر پلیٹ فارمز.** ہم نے ٹیسٹ صرف Windows پر چلائے،
  `x86_64-pc-windows-gnu` toolchain کے ساتھ۔ Linux، macOS، اور MSVC builds نہیں
  چلائے گئے۔
- **Formatting اور lints.** `rustfmt` اور `clippy` validation toolchain میں انسٹال نہیں تھے، اس لیے
  اور `cargo fmt --check` کو `cargo clippy` نہیں
  چلایا گیا۔
- **شامل نہیں.** ٹیسٹ کسی `-32022` retry،
  `-32020` یا `-32021` probe پر، MRTR `input_required` rounds، یا
  Tasks extension کو آزماتے ہیں۔ اس سبق میں کوئی منجمد peer ایسے جوابات پیدا نہیں کرتا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->