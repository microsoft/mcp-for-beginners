# Rust منتقلی کارڈ

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس کارڈ کو استعمال کرتے ہوئے 2025-11-25 ریویژن سے Rust MCP peer کو منتقل کریں
سرکاری SDK کے ساتھ 2026-07-28 پر، `rmcp` 3.12.1۔ اس میں بتایا گیا ہے کہ کلائنٹ کس طرح
ریویژن منتخب کرتا ہے، MRTR سے باخبر response types کون سی ہیں، اور server state کہاں
رہتی ہے۔ اس میں توسیعی مشقیں شامل نہیں ہیں۔

ماخذ کے لنکس اس
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
کے اندر موجود راستوں کی طرف اشارہ کرتے ہیں `crates/rmcp/src`.

## داخلے کا نقطۂ آغاز منتخب کریں

- **کلائنٹ.** `ServiceExt::serve` اب بھی پرانا `initialize`
  handshake (`service/client.rs`، سطر 746)چلاتا ہے۔ 2026-07-28 پر بات کرنے کے لیے، کال کریں
  `ClientServiceExt::serve_with_lifecycle` (سطر 768) کو
  `ClientLifecycleMode` (سطریں 749–762)۔
  [rmcp-v3.0.0 کی ریلیز نوٹس](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  میں کہا گیا ہے کہ کلائنٹس اس لائف سائیکل میں شامل ہونے کے لیے `serve_with_lifecycle` اور
  `ClientLifecycleMode::Discover` یا `Auto`".
- **سرور.** اپنے تعاون یافتہ ورژنز یہاں سے واپس کریں
  `ServerHandler::supported_protocol_versions`۔ اگر فہرست میں کوئی ورژن نہ ہو
  handshake کے ساتھ، تو rmcp مسترد کرتا ہے `initialize` کو `-32022`
  (`service/server.rs`, `negotiate_protocol_version`، سطریں 478–505)۔
  HTTP پر، استعمال کریں `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (کا نیا نام `with_stateful_mode` میں
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover اور Auto کس طرح ریویژن منتخب کرتے ہیں

دونوں طریقے پہلے `server/discover` بھیجتے ہیں، بذریعہ `discover_startup`
(`service/client.rs`، سطریں 1070–1190):

- درخواست کا `_meta` ہر اندراج کا نام بتاتا ہے `preferred_versions` باری باری۔
  میں موجود ورژن `ClientConfig::with_protocol_version` یہاں استعمال نہیں ہوتا۔
- ایک `DiscoverResult`پر، rmcp پہلا ترجیحی ورژن منتخب کرتا ہے جسے
  سرور فہرست میں رکھتا ہے (`select_protocol_version`، سطر 326)۔ اگر کوئی مطابقت نہ ہو تو یہ
  واپس کرتا ہے `NoCompatibleProtocolVersion` (سطر 1126)۔ ایک خالی
  `preferred_versions` واپس کرتا ہے `NoPreferredProtocolVersion` (سطر 1083).
- ایک `-32022`پر، rmcp اگلے ترجیحی ورژن کے ساتھ دوبارہ کوشش کرتا ہے جسے error
  `data.supported` فہرست میں رکھتا ہے، یا واپس کرتا ہے `NoCompatibleProtocolVersion`
  (سطر 1169).
- ایسی کامیابی جو `DiscoverResult`نہ ہو، مثلاً `{}`، واپس کرتی ہے
  `ExpectedInitResult` (سطر 1143)۔ دونوں طریقوں میں کوئی متبادل اختیار نہیں کیا جاتا۔
- کوئی بھی دوسرا متعلقہ JSON-RPC error peer کو legacy قرار دیتا ہے (سطر 1187),
  سوائے `-32021` اور `-32020`کے، جو جدید مستردیاں ہیں
  (`is_modern_rejection_code`، سطر 973)۔ ٹرانسپورٹ errors واپس کیے جاتے ہیں، انہیں
  legacy نہیں سمجھا جاتا۔
- Streamable HTTP پر، `server/discover` کے جواب میں 4xx ایک متعلقہ
  JSON-RPC error بن جاتا ہے۔ rmcp سرور کا اپنا error برقرار رکھتا ہے، یا خالی یا سادہ متن کے body کے لیے `-32600`
  بناتا ہے۔ 401 اور 403 ٹرانسپورٹ errors ہی رہتے ہیں
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ، سطریں 412–454).

اگلے مرحلے میں کیا ہوتا ہے، بس یہی فرق ہے دونوں طریقوں میں (`service/client.rs`,
سطریں 886–964):

- **`Initialize`** کبھی نہیں بھیجتا `server/discover`۔ یہ `initialize`
  کے ساتھ `ClientConfig` ورژن والا handshake چلاتا ہے۔
- **`Discover { preferred_versions }`** legacy peer کا error واپس کرتا ہے:
  "Discover mode متبادل طریقہ اختیار نہیں کرتا" (سطر 902)۔ اس میں پہلے سے مقررہ timeout نہیں ہے،
  اس لیے خاموش peer کے جواب کا انتظار جاری رکھتا ہے۔
- **`Auto { preferred_versions, legacy_version }`** چلاتا ہے `initialize` ایک
  legacy جواب کے بعد۔ اگر یہ ناکام ہو تو، یہ واپس کرتا ہے `LegacyFallbackFailed` دونوں
  errors کے ساتھ (سطریں 924–937)۔ اگر peer جواب نہ دے تو بھی یہ متبادل طریقہ اختیار کرتا ہے
  10 سیکنڈ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`، سطر 764)، اور پھر نظرانداز کرتا ہے
  دیر سے آنے والے Discover جواب کو (سطریں 939–951)۔ متبادل طریقہ `initialize` استعمال کرتا ہے
  `legacy_version` اگر یہ `Some`ہو، ورنہ `ClientConfig` ورژن
  (سطریں 926–928 اور 941–943).

کا `ClientConfig` ورژن طے شدہ طور پر `ProtocolVersion::LATEST`ہوتا ہے، جو
2026-07-28 (`model.rs`ہے، سطریں 156–159 اور 176)۔ اس ریویژن میں
handshake نہیں ہے، اس لیے غیر مقید `Auto` متبادل طریقہ بھیجتا ہے `initialize` کے ساتھ
`"protocolVersion": "2026-07-28"`اسے مقید کریں
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`، سطر 201)۔ 10 سیکنڈ کا timeout،
`serve_with_lifecycle` (سطر 862).

### کے ذریعے قابلِ ترتیب نہیں ہے

ہم نے سبق کے منجمد peers کے مقابلے میں ہر طریقے کو `lifecycle`
کی مثال کے ساتھ چلایا
[Rust stateless core کے حل](../../17-stateless-core/solution/rust/README.md).
پہلی پانچ قطاریں استعمال کرتی ہیں `legacy_peer.py --discover-error <reply>`۔ HTTP
قطاریں استعمال کرتی ہیں `http_peer.py --discover-status <status>`۔ تاریخ وہ ریویژن ہے جس کی
نے اطلاع دی؛ اس کے علاوہ کوئی بھی قدر startup `peer_info().protocol_version` error ہے۔
نے مقید ورژن کے ساتھ اور اس کے بغیر ایک ہی نتیجہ دیا `Auto` پیئر کا جواب
`legacy_version`.

| 20 سیکنڈ بعد کوئی نتیجہ نہیں | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 10 سیکنڈ بعد 2025-11-25 | HTTP 400، خالی body |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust 17 سرور | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| اس جدول میں نہیں، بلکہ wire پر ورژن مقید کرنے سے فرق پڑتا ہے۔ متبادل طریقے میں، غیر مقید | `-32022` | 2026-07-28 | 2026-07-28 |

بھیجتا ہے `Auto`
کے ساتھ `initialize` ، جبکہ مقید `"protocolVersion": "2026-07-28"`2025-11-25 بھیجتا ہے۔ `Auto`
آپ کے کلائنٹ کے لیے اس کا مطلب:

کسی بھی legacy جیسے error پر، بشمول

- `Auto` اور `-32602` ، نیز سست peer پر بھی، پچھلے ورژن پر آ جاتا ہے۔ startup کے بعد، جانچیں
  `-32000`اور پچھلے ورژن پر جانے کو log کریں یا مسترد کریں۔
  `peer_info().protocol_version` HTTP 401 یا 403 پر پچھلے ورژن پر نہیں جاتا، اس لیے auth front اسے
- `Auto` legacy handshake کی طرف نہیں دھکیل سکتا۔
  کبھی پچھلے ورژن پر نہیں جاتا، مگر خاموش peer پر timeout بھی نہیں ہوتا۔
- `Discover` کو
  میں لپیٹیں `serve_with_lifecycle` ایک `tokio::time::timeout`.
- کلائنٹ 2026-07-28-only سرور تک نہیں پہنچ سکتا۔ `Initialize` موجودہ Rust HTTP کلائنٹ Discover استعمال کرتا ہے

## سبق 06 میں

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
کو `serve_with_lifecycle` کے ساتھ
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
کے ذریعے `StreamableHttpClientTransport` (سطریں 20–27)۔ یہ منتخب کردہ
ریویژن دکھاتا ہے `peer_info()` (سطریں 32 اور 40)۔ اس کی
`with_protocol_version(V_2026_07_28)` کال (سطریں 14–18) پر اثر انداز نہیں ہوتی
Discover کے انتخاب پر۔

چونکہ اس میں متبادل طریقہ نہیں ہے، یہ ہر legacy peer کے مقابلے میں ناکام ہوتا ہے۔
`http_peer.py`کے مقابلے میں، یہ `-32600` خالی 400 پر `AuthRequired` ،
401 پر، اور `InsufficientScope` 403 پر کے ساتھ بند ہو جاتا ہے۔ اس کا smoke test جانچتا ہے کہ
درخواستیں `server/discover`, `tools/list`ہیں، پھر `tools/call`، ساتھ
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`، ہر درخواست کے لیے `_meta`، اور کوئی
`Mcp-Session-Id`.

## MRTR سے باخبر response types

- **سرور.** `ServerHandler::call_tool` واپس کرتا ہے `CallToolResponse`نہ کہ
  `CallToolResult` (`handler/server.rs`، سطر 639). `get_prompt` اور
  `read_resource` واپس کرتے ہیں `GetPromptResponse` اور `ReadResourceResponse`
  (سطریں 511 اور 553). `CallToolResponse` ہے `Complete`, `InputRequired`، یا
  `Task` (`model/mrtr.rs`، سطریں 105–113)، اور `CallToolResult` کے ساتھ تبدیل کرتا ہے
  `.into()` (سطر 115)۔ rmcp بھیجتا ہے `input_required` صرف 2026-07-28 peers کو
  (`handler/server.rs`، سطریں 86–113).
- **کلائنٹ.** `RunningService::call_tool` جواب دیتا ہے `input_required` rounds
  کے ذریعے `ClientHandler`، زیادہ سے زیادہ `DEFAULT_MRTR_MAX_ROUNDS` (10)، اور
  آخری `CallToolResult` (`service/client.rs`واپس کرتا ہے، سطر 2417؛
  `model/mrtr.rs`، سطر 53). `Peer::call_tool` ایک round بھیجتا ہے اور
  MRTR یا task جواب کو غیر متوقع سمجھتا ہے (سطر 1832)۔ خام جواب دیکھنے کے لیے استعمال کریں
  `call_tool_once` (سطر 1583).

سبق 17 کا سرور صرف `Complete` نتائج واپس کرتا ہے۔ یہ
`InputRequired` یا `Task`.

## کی مشق نہیں کرتا۔

فی درخواست
درخواست کے لیے نیا handler بناتا ہے، اس لیے مستقل state کو handler سے باہر رکھنا ضروری ہے۔"
`StreamableHttpServerConfig` دستاویزات میں مزید کہا گیا ہے کہ 2026-07-28 کی درخواستیں "ہمیشہ
stateless طریقے سے پیش کی جاتی ہیں"، خواہ legacy session کی ترتیب کچھ بھی ہو
(`transport/streamable_http_server/tower.rs`، سطریں 227–230).

سبق 17 کا سرور اپنی باسکٹس کو ایک `Store` (میں رکھتا ہے، جو
`Arc<Mutex<HashMap>>`) ہے، اور service factory میں ہر handler کو اس کی نقل دیتا ہے
(`replica_app` میں
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ہر handle اسی caller سے منسلک ہوتا ہے جس نے اسے بنایا تھا، لہٰذا replicas کے درمیان منتقل ہونے والا کلائنٹ
اپنی باسکٹ برقرار رکھتا ہے اور دوسرے callers اسے استعمال نہیں کر سکتے۔

## درجہ اور توسیعات

Rust کو [SDK فہرست](https://modelcontextprotocol.io/docs/sdk).
میں Tier 1 کا درجہ حاصل ہے۔ [SDK tiers کا صفحہ](https://modelcontextprotocol.io/community/sdk-tiers)
کہتا ہے کہ Tier 1 SDKs "ہر غیر تجرباتی خصوصیت نافذ کرتے ہیں" اور
"پروٹوکول توسیعات (مثلاً Tasks اور MCP Apps) کسی بھی
درجے کے لیے ضروری نہیں"۔ rmcp 3.12.1 میں اس `io.modelcontextprotocol/tasks`
توسیع کی types ہیں، مگر یہ سبق انہیں نہیں آزماتا۔ اس کارڈ کی بنیاد پر Rust کی توسیع
کی معاونت کا دعویٰ نہ کریں۔

## پرانے peer کی مشق چلائیں

یہ [Rust کے پرانے peer کی مشق](../solution/rust/README.md) سبق کے
پرانے peer اور/جدید peer کے ٹیسٹ منجمد Python peers کے خلاف چلاتی ہے۔
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`سے چلائیں
`cargo test --locked` اور چار binaries میں 13 کامیاب ٹیسٹوں کی توقع رکھیں۔

یہ ٹیسٹ انتخاب کے ناپے گئے جدول کی تصدیق کرتے ہیں اور مزید یہ دکھاتے ہیں:

- **`Discover`** صرف
  `server/discover`بھیجنے کے بعد legacy peer کا error واپس کرتا ہے، اس لیے خاموشی سے کبھی پچھلے ورژن پر نہیں جاتا۔
- **`Auto`** بھیجتا ہے `initialize` اور منتخب کرتا ہے 2025-11-25 کو `-32601`,
  `-32602`, `-32000`، ایک خالی HTTP 400، اور 10 سیکنڈ کی خاموشی۔ یہ بھی
  واپس آتا ہے `-32010` پروب سے۔ ایک سخت جدید پیئر کے مقابلے میں، یہ
  اختتام پذیر ہوتا ہے `LegacyFallbackFailed` دونوں خرابیوں کے ساتھ۔
- بعد میں `Auto` واپس آنے پر، `initialize` کوئی ٹائم آؤٹ نہیں ہے، اس لیے آغاز کو اس میں لپیٹیں
  `tokio::time::timeout` دونوں موڈز میں۔
- rmcp توثیق نہیں کرتا `structuredContent` کے مقابلے میں `outputSchema` کلائنٹ پر
  اس لیے مشق کا `try_tool` کرتا ہے۔

## مطابقت کی جانچ چلائیں

Rust 1.100.1 اور Python 3.13.17 استعمال کریں، `mcp==2.3.0`. سے
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

توقع کریں:

- **Cargo:** `4 passed` (یونٹ ٹیسٹ) اور `2 passed` (`tests/wire.rs`).
- **پروٹوکول ٹیسٹ:** `Ran 5 tests` اور `OK`.
- **ٹرانسکرپٹ ٹیسٹ:** `Ran 1 test` اور `OK`۔ یہ ٹیسٹ مشترکہ وائر ٹرانسکرپٹ کے تمام نو مراحل دوبارہ چلاتا ہے
  ۔

انتخابی جدول کی کسی قطار کو دوبارہ پیدا کرنے کے لیے، `lifecycle` مثال کو اس کے ساتھ چلائیں
موڈ (`initialize`, `discover`, `auto`، یا `auto-pinned`) اور ایک پیئر کے ساتھ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

توقع کریں `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`۔
`discover`کی صورت میں، توقع کریں `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` اور ایگزٹ کوڈ 1۔ اوقات مختلف ہو سکتے ہیں۔

HTTP پیئر کے لیے، شروع کریں `http_peer.py` ایک ٹرمینل میں۔ یہ پرنٹ کرتا ہے
`Serving http://127.0.0.1:<port>/mcp`۔ دوسرے ٹرمینل میں، وہ URL دیں:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

سبق 06 کے کلائنٹ کا اسموک ٹیسٹ چلانے کے لیے،
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

توقع کریں `1 passed` سے `tests/smoke.rs`.

یہ جانچیں دریافت، ہر درخواست کے لفافے اور ورژن کی خرابیوں کا احاطہ کرتی ہیں،
مقررہ ٹول ترتیب کے ساتھ کیش کے اشارے، دو نقلوں میں کال کرنے والے سے منسلک ہینڈل،
اور منجمد پیئرز کے مقابلے میں لائف سائیکل کے انتخاب کا احاطہ کرتی ہیں۔ ان میں شامل نہیں
MRTR `input_required` راؤنڈز، `subscriptions/listen`، وسائل، یا کوئی
ایکسٹینشن۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->