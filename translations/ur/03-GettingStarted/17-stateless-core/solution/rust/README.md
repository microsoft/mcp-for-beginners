# Rust میں اسٹیٹ لیس کور

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

دریافت، فی کال میٹا ڈیٹا، واضح ہینڈلز، اور مختلف ریپلیکس کے درمیان
سرکاری Rust SDK کے ذریعے اجازت دہی (`rmcp`)۔
[سبق اور صرف مقامی شناخت سے متعلق تنبیہ](../../README.md) چلانے سے پہلے HTTP
موڈ۔ HTTP
TypeScript، اور C# حل۔

## پیشگی تقاضے اور سیٹ اپ

Rust 1.100.1 استعمال کریں (ایڈیشن 2024، `rust-version = "1.100"`)۔ کریٹ میں
`rmcp = "=3.12.1"`; `Cargo.lock` جمع کرایا گیا ہے، اس لیے ہمیشہ یہ فراہم کریں `--locked`۔
اس ڈائریکٹری میں:

```powershell
cargo build --locked
```

کلائنٹ چلانے سے پہلے اسے بنائیں: یہ ساتھ والی `server` بائنری کو
اسی `target` فولڈر سے چلاتا ہے۔ Python 3.13.17 مع `mcp==2.3.0` صرف
مشترکہ پروٹوکول ٹیسٹس کے لیے درکار ہے، جو [تصدیق کریں](#verify).

## چلائیں

```powershell
cargo run --locked --quiet --bin client
```

متوقع آؤٹ پٹ:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP کے لیے، اس سرور کو چلتا رہنے دیں۔ یہ پرنٹ کرتا ہے
`{"url":"http://127.0.0.1:8017/mcp"}`؛ عارضی پورٹ کے لیے `--port 0` فراہم کریں۔

```powershell
cargo run --locked --quiet --bin server -- --http
```

دوسرے ٹرمینل میں:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

یہی سطریں متوقع ہیں، سوائے اس کے کہ `Created on A; continued on B` (ترتیب
الٹ سکتی ہے)۔ Ctrl+C سے سرور روکیں۔

## تصدیق کریں

اس فولڈر سے یہ چلائیں، اس کے بعد `cargo build --locked`۔ macOS یا Linux پر،
استعمال کریں `target/debug/server`.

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

متوقع ہے `4 passed` (یونٹ) اور `2 passed` (`tests/wire.rs`) Cargo کی طرف سے، پانچ
پاس ہونے والے پروٹوکول ٹیسٹس، ایک پاس ہونے والا ٹرانسکرپٹ ٹیسٹ (نو وائر مراحل)، اور دو
درج شدہ ٹولز۔ `tools/call` نتیجے میں `basket_id` اور
`"replica": "stdio"`.

Python ہارنیسز کو بنی ہوئی بائنری کی طرف بھیجیں، نہ کہ `cargo run`۔ ہر ہارنیس
ہر جواب کے لیے 15 سیکنڈ انتظار کرتا ہے، اور سرد `cargo run` کمپائلیشن اس مدت میں شمار ہوتی ہے
۔

## یہاں rmcp کیا کرتا ہے اور کیا نہیں کرتا

rmcp 3.12.1 اس نمونے میں کسی اضافی کوڈ کے بغیر یہ سہولتیں فراہم کرتا ہے:

- `server/discover` اور ہر درخواست کے لیے `_meta` جانچیں۔ غیر معاون ورژن
  لوٹاتا ہے `-32022`؛ میٹا ڈیٹا غائب ہو تو یہ لوٹاتا ہے `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`، کیش ہِنٹ فیلڈز، اور `Mcp-Method`/`Mcp-Name`
  ہیڈر کی توثیق (`-32020`).
- کلائنٹ کا لائف سائیکل، فی درخواست میٹا ڈیٹا، میں MRTR کے مراحل
  `RunningService::call_tool`، اور معیاری HTTP ہیڈرز۔
- لوپ بیک `Host` اور `Origin` جانچیں؛ صرف `localhost` اور `127.0.0.1` اصل ماخذ
  جو HTTP استعمال کرتے ہیں، قبول کیے جاتے ہیں۔

یہ نمونہ یہ چیزیں نافذ کرتا ہے:

- **ٹولز کی ترتیب.** `ToolRouter::list_all()` ٹولز کو نام کے لحاظ سے ترتیب دیتا ہے
  (`handler/server/router/tool.rs`)، اس لیے `list_tools` کو دستی طور پر لکھا گیا ہے تاکہ اسے
  `create_basket` سے پہلے رکھا جائے `add_document`۔ یہ مقرر کرتا ہے `ttlMs: 0` اور
  `cacheScope: "private"`.
- **دانستہ `1900-01-01` جانچ.** STDIO پر، کلائنٹ ایک درخواست کے لیے
  `_meta` کو `PeerRequestOptions::with_meta`سے بدل دیتا ہے۔ HTTP پر، یہ
  ایک خام POST بھیجتا ہے: SDK ٹرانسپورٹ شامل کرتا ہے `Mcp-Method` صرف
  2026-07-28 یا اس کے بعد کے لیے (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **شناخت، ریپلیکس، اور گیٹ وے.** axum مڈل ویئر نافذ کرتا ہے
  تدریسی ٹوکنز اور صرف لوپ بیک Origins قبول کرتا ہے۔ rmcp HTTP درخواست کو درخواست کے سیاق و سباق میں نقل کرتا ہے، جس کے ذریعے ہینڈلر درخواست گزار کو پڑھتا ہے۔
  `Parts` درخواست گزار کو پڑھتا ہے۔
  دو ریپلیکس اور راؤنڈ رابن گیٹ وے axum ہیں، rmcp نہیں۔
- **ہینڈلز.** اسٹور، 24 بائٹ کے بے ترتیب ہینڈلز، پانچ منٹ کی میعاد، اور
  100 باسکٹ کی حد یہاں موجود ہیں `Store`، اور ایک کے ذریعے مشترک ہیں `Arc`.

یہ نمونہ وسائل ظاہر نہیں کرتا، اس لیے یہ یہ جانچتا بھی نہیں کہ `resources/read`
لوٹاتا ہے `-32602` غائب وسائل کے لیے۔ یہ MRTR
`input_required` نتائج، `subscriptions/listen`، یا Tasks ایکسٹینشن کو بھی نہیں آزماتا۔ rmcp
ان سب کے لیے اقسام رکھتا ہے، لیکن یہ سبق ان کی توثیق نہیں کرتا۔

### Windows GNU ٹول چین کے نوٹس

ہم نے اس کی توثیق `x86_64-pc-windows-gnu`کے ساتھ کی، کیونکہ MSVC ٹول چین کو
Visual Studio Build Tools درکار ہیں۔ GNU ٹول چین کے ساتھ:

- اس `windows-link` انحصار کو درکار ہے `dlltool`، جس کے لیے ایک اسمبلر درکار ہے
  (`as.exe`) جو Rust GNU ٹول چین میں شامل نہیں۔ ٹول چین کا
  `dlltool` چلاتا ہے `as` اپنے فولڈر سے، نہ کہ `PATH`سے، اس لیے MinGW-w64
  binutils `as.exe` (اور اس کے DLLs اس کے ساتھ والے فولڈر میں نقل کریں) ۔
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`دوبارہ چلانے پر
  جو `as.exe` کو صرف `PATH` پر رکھنے سے ناکام ہوا `CreateProcess`.
- MinGW `dlltool` 260 حروف سے لمبے پاتھز پر ناکام ہوتا ہے۔ اگر بلڈ
  یہ رپورٹ کرے `Can't open def file`، تو ایک مختصر `CARGO_TARGET_DIR`مقرر کریں، مثلاً
  `C:\t`۔ اس کے بعد بائنریز یہاں کے بجائے اسی جگہ موجود ہوں گی `target\debug`.

یہ اقدامات صرف Windows GNU ٹول چین پر لاگو ہوتے ہیں۔ Linux، macOS، اور MSVC
کی بلڈز اس نمونے کے لیے نہیں چلائی گئیں۔

## مائیگریشن میں تبدیلیاں

یہ 2025-11-25 کے آس پاس کے rmcp 2.x سرور اور کلائنٹ سے اس
2026-07-28 کے نمونے تک کی تبدیلیاں ہیں۔ rmcp 3.0.0 پہلی ریلیز تھی جس میں 2026-07-28 کی معاونت شامل تھی۔

- **کلائنٹ کا آغاز.** rmcp 2.x میں، `client_config.serve(transport)` چلتا ہے
  `initialize`، پھر `notifications/initialized`۔ یہ کلائنٹ
  `serve_with_lifecycle` کو
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  بھیجتا ہے `server/discover` اور سرور کی جانب سے درج کردہ پہلی ترجیحی ورژن منتخب کرتا ہے
  ۔
- **ہینڈشیک.** 2025-11-25 کا سیشن ایک بار طے پاتا ہے۔ 2026-07-28 میں کوئی
  ہینڈشیک نہیں ہوتا۔ یہ سرور صرف 2026-07-28 درج کرتا ہے، اس لیے rmcp پرانے
  `initialize` کو `-32022`.
- **درخواست کا میٹا ڈیٹا.** 2025-11-25 میں، سیشن ورژن اور
  صلاحیتیں رکھتا ہے۔ اب ہر درخواست میں `_meta` پروٹوکول ورژن کے ساتھ،
  کلائنٹ کی معلومات، اور کلائنٹ کی صلاحیتیں شامل ہوتی ہیں۔ سرور مسترد کرتا ہے
  ورژن (`-32022`) یا غائب فیلڈز کو (`-32602`).
- **HTTP.** 2025-11-25 کے سرورز استعمال کرتے ہیں `Mcp-Session-Id`، ایک GET اسٹریم، اور
  `with_stateful_mode`۔ یہ سرور کوئی سیشن ہیڈر نہیں بھیجتا۔ یہ استعمال کرتا ہے
  `with_legacy_session_mode(false)` (کا نیا نام `with_stateful_mode`) اور
  `with_stateless_protocol_metadata_required(true)`.
- **سرور کی حالت.** ہینڈلر کی حالت پہلے ایک سیشن تک برقرار رہتی تھی۔ HTTP پر، rmcp
  اب ہر درخواست کے لیے نیا ہینڈلر بناتا ہے، اس لیے باسکٹ اسٹور اس کے باہر رہتا ہے
  ۔
- **ٹول کے نتائج.** `call_tool` پہلے لوٹاتے تھے `CallToolResult`۔ اب یہ
  MRTR سے آگاہ `CallToolResponse`; `.into()` لوٹاتا ہے، اور ایک کو تبدیل کرتا ہے
  `CallToolResult`.
- **ورژن کی پالیسی.** ورژن پہلے ضمنی طور پر متعین ہوتا تھا۔ اب
  `supported_protocol_versions()` اور `get_info().with_protocol_version(...)`
  2026-07-28 بیان کرتے ہیں۔ کلائنٹ استعمال کرتا ہے `Discover`، نہ کہ `Auto`، اس لیے پرانا ہم مرتبہ
  خاموشی سے پرانے ورژن پر جانے کے بجائے ایک خرابی ہے۔

اس بارے میں کہ `Discover` اور `Auto` پروٹوکول کیسے منتخب کرتے ہیں، یہ دیکھیں
[Rust مائیگریشن کارڈ](../../../20-migrate-legacy-peer/cards/rust.md)۔
طریقوں کا خود موازنہ کرنے کے لیے، `lifecycle` مثال کو ایک ہم مرتبہ کے ساتھ چلائیں:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

متوقع ہے `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`۔
طریقے ہیں `initialize`, `discover`, `auto`، اور `auto-pinned`۔ HTTP
ہم مرتبہ کے لیے، فراہم کریں `http <url>` کمانڈ کے بجائے۔

ماخذ:

- [rmcp-v3.0.0 ریلیز نوٹس](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  اور [RMCP 3.0 مائیگریشن گائیڈ](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 ریلیز](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  اور اس کا [تبدیلیوں کا لاگ](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- تفصیلات [تبدیلیوں کا لاگ](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [لائف سائیکل](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  اور [Streamable HTTP ٹرانسپورٹ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->