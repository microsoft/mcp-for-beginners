# Java میں پرانے peer کی مشق

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ سبق کے پرانے peer والے/جدید peer کی مشق کا Java ورژن ہے۔ آپ
سرکاری
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
کو انہی منجمد peers سے جوڑتے ہیں جنہیں [Python حل](../python/README.md) استعمال کرتا ہے،
پھر wire سے ثابت کرتے ہیں کہ کون سا protocol revision چلا۔ اس میں صرف بنیادی خصوصیات شامل ہیں
۔ Java کے لیے توسیعی مشقیں نہیں ہیں۔

Java SDK 2.2.0 میں خودکار fallback نہیں ہے۔ اس کا جدید client
(`io.modelcontextprotocol.modern.client`) صرف 2026-07-28 بولتا ہے اور کبھی
نہیں بھیجتا `initialize`۔ اس کا legacy client (`io.modelcontextprotocol.client`)
2025 کے revisions بولتا ہے اور ہمیشہ اس سے آغاز کرتا ہے `initialize`۔ ان میں سے کوئی بھی
دوسرے پر منتقل نہیں ہوتا۔ اس لیے یہ حل downgrade کو واضح
اختیاری انتخاب بناتا ہے، اور ٹیسٹ دکھاتے ہیں کہ 2026-07-28 کا تقاضا کرنے والا client
2025-11-25 پر خاموشی سے چلنے کے بجائے پرانے peer پر واضح طور پر ناکام ہوتا ہے۔

پہلے [سبق](../../README.md) اور
[Java migration card](../../cards/java.md) پڑھیں۔ ان میں ان اصولوں کی وضاحت ہے جنہیں یہ
suite جانچتی ہے۔

## ضروریات

- Temurin JDK 25 (25.0.5.1+2 کے ساتھ جانچا گیا) اور Maven 3.9.x (کے ساتھ جانچا گیا
  3.9.11).
- آپ کے سسٹم پر Python 3.10 یا اس کے بعد کا ورژن `PATH` کے طور پر `python`۔ peers صرف
  Python کی معیاری لائبریری استعمال کرتے ہیں، اس لیے انہیں چلانے کے لیے آپ کو کچھ انسٹال نہیں کرنا پڑتا۔ اگر آپ کے
  interpreter کا نام کچھ اور ہے تو `PYTHON` ماحولیاتی متغیر مقرر کریں، مثلاً
  مثال کے طور پر `$env:PYTHON = "python3"`.

پروجیکٹ میں `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
لاگز کے لیے 2.0.20 اور JUnit 6.1.3 مقرر ہیں۔

## ٹیسٹ چلائیں

اس فولڈر سے:

```powershell
mvn -B -ntp verify
```

توقع کریں کہ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` اور
`BUILD SUCCESS` تقریباً 20 سیکنڈ میں چلیں گے۔ ہر ٹیسٹ اپنا peer process شروع کرتا ہے
اور ٹیسٹ ختم ہونے پر اسے بند کر دیتا ہے۔ ایک کلاس چلانے کے لیے شامل کریں
`-Dtest=SilentDowngradeTest`.

یہ run جان بوجھ کر SDK کی کچھ log lines بھی دکھاتا ہے۔ یہ متوقع ہیں:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ایک legacy peer نے probe کا جواب دیا `{}`.
- `Ignoring a malformed message from the server` اور
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage peer، جیسا کہ پہلے modern اور پھر legacy transport نے دیکھا۔
- `Tool call result validation failed`: legacy client نے مسترد کیا
  `--bad-output`.
- `MCP server process failed with code 1`: Windows یہ exit code رپورٹ کرتا ہے
  جب legacy client کسی peer کو بند کرتا ہے۔

## suite کیسے کام کرتی ہے

اس suite میں MCP server شامل نہیں ہے۔ ٹیسٹ Python peers شروع کرتے ہیں
یہاں سے `../python` کے ساتھ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | اس کی نوعیت |
| --- | --- |
| `auth_error_peer.py` | ایک سخت گیر 2026-07-28 stdio server۔ `get_forecast` اسے درکار ہے `WEATHER_TOKEN=let-me-in`، ورنہ یہ واپس کرتا ہے `-32010`۔ یہ جواب دیتا ہے `initialize` کے ساتھ `-32022`۔ token کے ساتھ، یہ جدید peer ہے۔ |
| `legacy_peer.py` | ایک منجمد 2025-11-25 stdio server۔ `--discover-error` یہ طے کرتا ہے کہ جواب کیسے دینا ہے `server/discover`: `-32601`, `-32602`, `-32000`, `{}`، یا خاموش رہنا ہے۔ |
| `broken_peer.py` | ایک مردہ peer جو خاموش رہتا ہے یا garbage لکھتا ہے۔ |
| `http_peer.py` | ایک منجمد 2025-11-25 Streamable HTTP server جو جواب دیتا ہے `server/discover` 400، 401، یا 403 کے ساتھ۔ |
<!-- markdownlint-enable MD013 -->

میں موجود classes `src/main/java/com/microsoft/mcp/sample/migration` لیب کا
کام انجام دیتی ہیں:

- `Negotiator` رابطے کی پالیسی ہے۔ یہ `server/discover`
  جدید client کے ذریعے probe کرتا ہے اور جواب سے دور کا تعین کرتا ہے۔ یہ صرف اسی وقت
  legacy client پر واپس جاتا ہے جب `Options.allowLegacy()` سچ ہو۔
  `Options.strict()` کبھی واپس نہیں جاتا۔
- `RecordingTransport` اور `RecordingLegacyTransport` SDK کے اپنے
  transports کو wrap کرتے ہیں اور ہر JSON-RPC پیغام ایک ہی میں ریکارڈ کرتے ہیں `WireTrace`.
- `RevisionProof.prove()` صرف trace سے طے کرتا ہے کہ کون سا revision چلا۔
  `requireModern()` خرابی دیتا ہے `SilentDowngrade` جب تک trace یہ نہ دکھائے کہ
  کامیاب `server/discover` اور بعد کی ہر درخواست میں `2026-07-28`
  موجود تھا `_meta`۔ اسے CI guard کے طور پر استعمال کریں۔
- `Exercise.tryTool()` اور `tryResources()` واپس کرتے ہیں `Outcome`:
  `unsupported` جب peer کسی capability کا اعلان نہ کرے یا کوئی tool فہرست میں نہ دے
  (تو کچھ نہیں بھیجا جاتا), `failed` جب درخواست بھیجی گئی ہو اور ناکام ہوئی ہو، یا `ok`.
- `NegotiationException` میں پالیسی کے ہر نتیجے کے لیے ایک subclass ہے:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`، اور `SilentDowngrade`۔ ٹیسٹ صرف یہ نہیں، بلکہ type کی تصدیق کرتے ہیں
  کہ کچھ ناکام ہوا تھا۔

### wire کیسے ریکارڈ کیا جاتا ہے

دونوں SDK clients ایسا transport لیتے ہیں جسے آپ بناتے اور انہیں فراہم کرتے ہیں۔ جدید client
`McpClientTransport` کا صرف ایک method ہے، `exchange()`لہٰذا `RecordingTransport`
ہر درخواست کو حقیقی transport کے حوالے کرنے سے پہلے ریکارڈ کرتا ہے، اور
واپس آنے والے ہر پیغام کو ریکارڈ کرتا ہے۔ `RecordingLegacyTransport` یہی کام
legacy کے لیے بھی کرتا ہے `sendMessage()` اور `connect()` methods کے لیے بھی۔

client کے بھیجے ہوئے ہر پیغام کو wrapper سے گزرنا پڑتا ہے، اس لیے بھیجے گئے
methods کی فہرست مکمل ہے۔ جب کوئی ٹیسٹ یہ تصدیق کرتا ہے کہ client نے بالکل
`server/discover`, `tools/list`، اور `tools/call`بھیجے، تو یہ ثابت ہوتا ہے کہ کوئی
`initialize` بھیجا نہیں گیا۔ peer کو تعاون کرنے کی ضرورت نہیں۔

## ہر ٹیسٹ کیا ثابت کرتا ہے

ٹیسٹ کے نام بطور `Class.method`دکھائے گئے ہیں۔ ہر کلاس Python کی کلاس کی عکاسی کرتی ہے
میں [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) جس کے نام کا اختتام
`Tests` کے بجائے `Test`پر ہوتا ہے۔ مثال کے طور پر، `StdioCompatibilityTest` کی عکاسی کرتا ہے
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| ٹیسٹ | یہ کیا ثابت کرتا ہے | قاعدہ |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | جدید peer کے خلاف، سخت گیر client مذاکرات کرتا ہے `2026-07-28`۔ client عین `server/discover`, `tools/list`, `tools/call`بھیجتا ہے، لہٰذا کوئی `initialize`. `structuredContent` اس سے مطابقت رکھتا ہے `outputSchema`، اور `requireModern()` کامیاب ہوتا ہے۔ | دو ادوار کے ساتھ کام کرنے والا client "**چاہیے** کے ساتھ probe کرے `server/discover` کوئی دوسری درخواست بھیجنے سے پہلے" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ایک `-32022` جو فہرست دیتا ہے `2026-07-28` SDK سے دوبارہ کوشش کرواتا ہے `server/discover` ایک بار۔ نتیجہ جدید ہوتا ہے، اور کوئی fallback نہیں ہوتا، خواہ legacy کی اجازت ہو۔ یہ stub transport استعمال کرتا ہے۔ | "client کو **چاہیے** میں سے باہمی طور پر معاون ورژن منتخب کرے `supported` فہرست اور درخواست دوبارہ آزمائے" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ایک `-32022` جو صرف فہرست دیتا ہے `2099-01-01` خرابی دیتا ہے `NoMutualVersion`، خواہ legacy کی اجازت ہو۔ یہ stub استعمال کرتا ہے۔ | Versioning: "اگر کوئی موافق ورژن موجود نہ ہو تو صارف کو خرابی دکھائیں"؛ stdio: " **نہیں** پر واپس جائیں `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` اور `-32021` خرابی دیں `ModernPeer`۔ یہ stub استعمال کرتا ہے۔ | "ایک تسلیم شدہ جدید JSON-RPC error ... جدید server کی شناخت کرتی ہے" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`، اور `{}` سب واپس جاتے ہیں `initialize` اس وقت `2025-11-25` جب legacy کی اجازت ہو۔ trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ہے، اور `requireModern()` اسے مسترد کرتا ہے `legacy`. | "fallback **لازم نہیں** کہ صرف ایک مخصوص error code سے مشروط ہو" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | ایک سیکنڈ کے probe timeout کے اندر جواب نہ ملنے پر، اجازت ہونے کی صورت میں fallback ہوتا ہے۔ سخت گیر client خرابی دیتا ہے `DowngradeRefused` ("server/کی دریافت کا 1s میں کوئی جواب نہیں ملا") اس کے بجائے۔ | "معقول timeout کے اندر جواب نہیں دیتا: server پرانا ہے" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | خاموش یا garbage بھیجنے والا peer خرابی دیتا ہے `PeerUnavailable` سات سیکنڈ کے اندر، حتیٰ کہ fallback کے بعد بھی۔ trace برقرار رہتا ہے `unproven`. | مشق: ہر انتظار کی حد مقرر کریں |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | کے خلاف سخت گیر client `legacy_peer` (`-32601` اور `-32000`) خرابی دیتا ہے `DowngradeRefused` اس پیغام کے ساتھ "server/کی دریافت -32601 کے ساتھ ناکام ہوئی (Method not found)۔ peer ممکن ہے 2025-11-25 server ہو، لیکن اس client کو 2026-07-28 درکار ہے اور یہ initialize پر واپس نہیں جائے گا۔" صرف `server/discover` بھیجا گیا۔ | جدید client کا legacy server کے خلاف: "stdio پر، clients کو **چاہیے** بھیجیں `server/discover` تاکہ یقینی طور پر ناکام ہو؛ اس کے بعد client صارف کو قابلِ عمل خرابی دکھاتا ہے" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | ایک سادہ جدید client، بغیر probe کے، بھیجتا ہے `tools/call` کو `legacy_peer`۔ peer اسے 2025 کے قواعد کے تحت چلاتا ہے، اور SDK بغیر کسی خرابی کے موسم کی پیش گوئی واپس کرتا ہے۔ صرف `requireModern()` یہ نوٹ کرتا ہے: "trace غیر ثابت شدہ دکھاتا ہے: درخواستوں کے جواب ملے، لیکن handshake یا discovery کامیاب نہیں ہوئی"۔ | "probe کرنا اب بھی **تجویز کردہ ہے**: کچھ legacy servers ... دور سے مبہم method پر کارروائی کریں گے (مثلاً `tools/call`) legacy semantics کے تحت" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK کا legacy client بھیجتا ہے `initialize` اور `notifications/initialized` اور اسے ملتا ہے `2025-11-25`۔ 2025 صرف اسی وقت ملتا ہے جب آپ اس package کا انتخاب کرتے ہیں۔ `requireModern()` پھر بھی trace کو مسترد کرتا ہے `legacy`. | مشق: downgrade کو واضح انتخاب بنائیں |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ایسا trace جس میں دونوں `server/discover` اور `initialize` کامیاب ہوئے ہوں، ثابت کرتا ہے `conflict`، اور `requireModern()` اسے مسترد کرتا ہے۔ | مشق: لیب کا trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe پر (`--guard-discover`) خرابی دیتا ہے `PermissionDenied`خواہ legacy کی اجازت ہو۔ | spec کے لفظی متن سے لیب کا دانستہ انحراف؛ دیکھیے [fallback کب کرنا ہے، اس کا فیصلہ کریں](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token کے بغیر دور جدید ہی رہتا ہے اور `get_forecast` ہے `failed` اس کے ساتھ "JSON-RPC error -32010: Permission denied: مقرر کریں WEATHER_TOKEN". `requireModern()` پھر بھی کامیاب ہوتا ہے۔ | مشق: credentials درست کریں، کبھی downgrade نہ کریں |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe پر HTTP 401 اور 403 خرابی دیتے ہیں `PermissionDenied`، اور صرف `server/discover` بھیجا گیا۔ SDK کا `McpHttpStatusException` برقرار رکھتا ہے `WWW-Authenticate` challenge (`resource_metadata=` یا `insufficient_scope`). | مشق: 401 اور 403 آتے ہیں [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)سے، versioning سے نہیں |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | خالی 400 کی وجہ سے سخت کلائنٹ ایک استثنا پھینکتا ہے `DowngradeRefused`جب لیگیسی کی اجازت ہو، تو لیگیسی HTTP کلائنٹ اسی URL پر واپس چلا جاتا ہے، اور `get_forecast` بغیر کسی اسناد کے بھی کام کرتا ہے۔ اسی لیے واپسی کا یہ طریقہ بطورِ ڈیفالٹ بند ہے۔ | ”پر `400 Bad Request`، کلائنٹ **لازم ہے کہ** واپس جانے سے پہلے جوابی باڈی کا جائزہ لے“؛ ”اگر باڈی خالی ہو یا قابلِ شناخت جدید JSON-RPC خرابی نہ ہو، تو واپس جائیں `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | درست `structuredContent` ہوتا ہے `ok` دونوں ادوار میں۔ | سرورز **لازم ہے کہ** اس اسکیما کے مطابق ساختہ نتائج فراہم کریں“ ([ٹولز](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | کے ساتھ `--bad-output`جدید کلائنٹ خراب مواد کو جانچ کے بغیر واپس کرتا ہے، اس لیے `Exercise` اس کی توثیق کرتا ہے اور یہ اطلاع دیتا ہے `failed` (”ساختہ مواد غیر درست ہے: ...“)۔ لیگیسی کلائنٹ اسے خود مسترد کر دیتا ہے (”Tool call result validation failed“)۔ خراب مواد نیٹ ورک پر موجود ہے، اس لیے ٹول چلا تھا۔ | کلائنٹس **کو چاہیے کہ** ساختہ نتائج کی اس اسکیما کے مطابق توثیق کریں“ (ٹولز) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | دونوں ادوار میں، `resources` اور `get_alerts` ٹول `unsupported`ہیں۔ کنکشن قائم ہونے کے بعد، بھیجی جانے والی واحد درخواست `tools/list`ہے؛ نہ ہی `resources/list` اور نہ ہی `tools/call` بھیجا جاتا ہے۔ | عملی نکتہ: غیر معاون اور ناکام کے لیے الگ الگ اصلاحات درکار ہیں؛ ملاحظہ کریں [غیر معاون کا مطلب ناکام نہیں](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | جاوا کا ٹریس گارڈ، `../python/traces`: `before` میں `legacy` پر `2025-11-25`, `after` پاس ہوتا ہے `requireModern()` کے بغیر `initialize`، اور `fallback` ہے `legacy` ایک `-32601` جانچ کے جواب کے بعد۔ | عملی نکتہ: ہر زبان کو ایک ہی ٹرانسکرپٹ کے ساتھ جانچیں |
<!-- markdownlint-enable MD013 -->

## مشاہدہ کردہ SDK کا برتاؤ

یہ نتائج 2026-12-05 کو Java SDK 2.2.0، JDK
25.0.5.1+2، Maven 3.9.11، اور Python 3.13.14 کے ساتھ Windows پر ٹیسٹ چلانے سے حاصل ہوئے۔

- **خودکار واپسی نہیں.** جدید کلائنٹ کبھی بھی `initialize`نہیں بھیجتا، اور
  آپ اس کی ورژن فہرست تبدیل نہیں کر سکتے: `protocolVersions()` بلڈر میتھڈ
  پیکیج کے اندر نجی ہے (`McpClient.java` L165)، اور فہرست کی طے شدہ قدر
  `[2026-07-28]` (L91)ہے۔ لیگیسی کلائنٹ ہمیشہ `initialize`بھیجتا ہے۔
  دونوں ادوار کی معاونت کے لیے، آپ کا کوڈ کلائنٹ منتخب کرتا ہے، جیسا کہ `Negotiator` بھی کرتا ہے۔
- **خودکار جانچ نہیں.** جدید کلائنٹ صرف اسی وقت `server/discover` کو کال کرتا ہے جب
  آپ کال کرتے ہیں `discover()`۔ اس کے بغیر، کسی پرانے ساتھی کو کی گئی کال کامیاب ہو سکتی ہے
  خاموشی سے، جیسا کہ `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` دکھاتا ہے۔
- **غیر موجود `resultType` کے طور پر شمار ہوتا ہے `complete`.** 2025 کے جواب میں
  `resultType`موجود نہیں، اور جدید کلائنٹ اسے قبول کر لیتا ہے۔
  [سبق 18 کی Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  اسی خلا کو بیان کرتی ہے۔
- **ایک `{}` جواب کو بطور `DiscoverResult`.** ڈی کوڈ کیا جاتا ہے۔ SDK طے شدہ قدریں شامل کرتا ہے
  اور تنبیہ درج کرتا ہے۔ `Negotiator` اصل جواب کو
  `supportedVersions`کے لیے جانچتا ہے، اس لیے `{}` کو لیگیسی شمار کیا جاتا ہے۔
- **جدید کلائنٹ جانچ نہیں کرتا `outputSchema`.** `Exercise` توثیق کرتا ہے
  `structuredContent` SDK کے اپنے `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **لیگیسی کلائنٹ جانچتا ہے `outputSchema`** جب آپ فعال کرتے ہیں
  `enableCallToolSchemaCaching(true)`۔ پھر یہ پھینکتا ہے
  `IllegalArgumentException` (”Tool call result validation failed“)۔
  کیشنگ فعال ہونے پر، یہ `tools/list` کے اندر `initialize()`بھی بھیجتا ہے، اسی لیے
  واپسی کا ٹریس اس پر ختم ہوتا ہے `tools/list`.
- **`-32022` ایک بار دوبارہ کوشش کی جاتی ہے** کلائنٹ کے ورژنز میں سے پہلے ورژن کے ساتھ جو
  خرابی کی `supported` فہرست میں شامل ہو۔ ورنہ کلائنٹ یہ استثنا پھینکتا ہے
  `McpException`. `-32021` بطور `McpMissingClientCapabilityException`,
  کی ذیلی کلاس `McpException`.
- **HTTP کی خرابیوں کی تفصیلات برقرار رہتی ہیں.** `McpHttpStatusException` کے پاس
  `statusCode()`, `headers()`، اور `body()`، اس لیے آپ پڑھ سکتے ہیں
  `WWW-Authenticate` چیلنج اور توثیق کا عمل شروع کر سکتے ہیں۔
- **جدید stdio ٹرانسپورٹ ایسی سطریں چھوڑ دیتا ہے جو JSON-RPC نہیں ہوتیں**, لہٰذا ایک
  خراب ساتھی خاموش ساتھی جیسا دکھائی دیتا ہے: جانچ اس پر ختم ہوتی ہے
  `McpTimeoutException`.
- **stdio کی واپسی ساتھی کو دوبارہ شروع کرتی ہے.** دونوں کلائنٹس ایک ہی
  ٹرانسپورٹ استعمال نہیں کرتے، اس لیے لیگیسی کلائنٹ ایک نیا عمل شروع کرتا ہے۔ HTTP پر، یہ
  اسی URL کو دوبارہ استعمال کرتا ہے۔

## متوقع طور پر غیر معاون

یہ وہ سہولتیں ہیں جو Java SDK 2.2.0 فراہم نہیں کرتا۔ ٹیسٹ انہیں
ناکامیوں کے بجائے متوقع نتائج سمجھتے ہیں:

- **خودکار دو ادوار کا موڈ.** Python کا `mode="auto"` اور TypeScript کا
  `versionNegotiation: { mode: 'auto' }` Java میں مساوی چیز نہیں رکھتے؛
  شواہد یہاں ہیں [مشاہدہ کردہ SDK کا برتاؤ](#observed-sdk-behavior)۔ لہٰذا
  Python کا `test_sdk_auto_mode_downgrades_on_a_bare_401` Java میں
  مساوی نہیں ہے: خودکار طور پر نیچے والے ورژن پر جانے کا کوئی موڈ نہیں۔
- **جدید کلائنٹ پر پروٹوکول ورژن منتخب کرنا.**
- **جدید کلائنٹ پر آؤٹ پٹ اسکیما کی توثیق.** `Exercise` یہ کام کرتا ہے۔
- **غیر موجود `resultType`.** ڈی کوڈ شدہ نتیجہ یہ نہیں بتاتا
  کہ فیلڈ غیر موجود تھی یا نہیں، اس لیے ٹریس گارڈ ہی واحد جانچ ہے۔
- **ایکسٹینشنز، بشمول Tasks.** دیکھیں
  [کارڈ](../../cards/java.md#tier-and-extensions).

## آفیشل SDK، LangChain4j نہیں

یہ ٹیسٹ سوٹ استعمال کرتا ہے `io.modelcontextprotocol.sdk:mcp`، جو
پر آفیشل Java SDK ہے [SDK کی فہرست](https://modelcontextprotocol.io/docs/sdk)۔ LangChain4j
آفیشل MCP SDK نہیں ہے، اور LangChain4j کا نمونہ 2026-07-28 کی مطابقت نہیں دکھاتا
۔ Spring AI 2.1.0 آفیشل SDK پر مبنی ہے، لیکن یہ لیگیسی پروٹوکول ہی استعمال کرتا ہے، جب تک آپ
متعین نہ کریں؛ ملاحظہ کریں `protocol: MODERN`؛ دیکھیں
[کارڈ](../../cards/java.md#choose-the-library).

## غیر تصدیق شدہ

- **نمونہ CI.** فولڈر درج ہے `.github/samples.json`میں، اور
  `python .github/scripts/samples_ci.py --run` مقامی طور پر پاس ہوا (19 ٹیسٹ).
  ابھی تک اسے GitHub Actions میں نہیں چلایا گیا۔ Maven جاب کو ساتھیوں کو شروع کرنے کے لیے
  رنر پر Python درکار ہے۔
- **macOS اور Linux.** صرف Windows پر چلایا گیا۔ ساتھی اور ٹائم آؤٹس
  آپریٹنگ سسٹم پر منحصر نہیں، لیکن لاگ کی سطریں مختلف ہو سکتی ہیں۔
- **Spring AI `protocol: MODERN`.** یہ ٹیسٹ سوٹ براہِ راست SDK استعمال کرتا ہے۔
- **`-32022`, `-32020`، اور `-32021` ایک حقیقی ساتھی سے.** کوئی محفوظ شدہ ساتھی انہیں نہیں بھیجتا
  ، اس لیے یہ ٹیسٹ ایک اسٹب ٹرانسپورٹ استعمال کرتے ہیں۔
- **HTTP 5xx، 405، 3xx، اور HTTP ٹائم آؤٹس.** `Negotiator` انہیں بندش
  سمجھتا ہے (`PeerUnavailable`)، لیکن کوئی محفوظ شدہ ساتھی انہیں نہیں بھیجتا، اس لیے کوئی ٹیسٹ
  ان کا احاطہ نہیں کرتا۔
- **ٹریس میں خراب سطر.** جدید stdio ٹرانسپورٹ اسے حذف کر دیتا ہے
  اس سے پہلے کہ `RecordingTransport` اسے دیکھے، اس لیے ٹریس اسے نہیں دکھا سکتا۔
- **`modern_peer.py`.** اس کے لیے Python SDK درکار ہے۔ یہ ٹیسٹ سوٹ
  معیاری لائبریری `auth_error_peer.py` کو جدید ساتھی کے طور پر، ٹوکن کے ساتھ، استعمال کرتا ہے، اس لیے
  آپ کو Python کے لیے کچھ انسٹال نہیں کرنا پڑتا۔
- **Python کی دیگر جانچیں.** `RegistrationTests` Python سرور کی
  `x-mcp-header` رجسٹریشن جانچتی ہے، اور
  `test_fresh_captures_match_the_committed_traces` ٹرانسکرپٹس کو دوبارہ ریکارڈ کرتی ہے
  Python SDK کے ساتھ۔ یہ ٹیسٹ سوٹ صرف کلائنٹ کی جانچ کرتا ہے اور اس میں ان میں سے کوئی بھی شامل نہیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->