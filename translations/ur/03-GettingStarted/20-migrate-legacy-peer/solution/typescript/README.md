# TypeScript میں پرانے peer کے ساتھ مشق

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ سبق کی پرانے peer کے ساتھ مشق کا/جدید peer والا TypeScript ورژن ہے۔
آپ آفیشل TypeScript کلائنٹ کو انہی منجمد peers سے جوڑتے ہیں جنہیں
[Python حل](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) استعمال کرتا ہے، پھر wire سے ثابت کرتے ہیں کہ کون سا پروٹوکول
ورژن چلا۔ ٹیسٹ دکھاتے ہیں کہ SDK 2.4.0 کہاں 2025-11-25 پر واپس جاتا ہے، کہاں
انکار کرتا ہے، اور خاموشی سے downgrade ہونے کو ناکام کیسے بناتے ہیں۔

پہلے [سبق](../../README.md) اور
[TypeScript migration card](../../cards/typescript.md) پڑھیں۔ ان میں وضاحت ہے کہ
یہ ٹیسٹ کن قواعد کی جانچ کرتا ہے۔

## آپ کو کیا درکار ہے

- Node.js 26.14.0۔
- آپ کے `PATH` پر `python`Python معیاری لائبریری ہی استعمال کرتے ہیں، اس لیے انہیں چلانے کے لیے کچھ انسٹال نہیں کرنا پڑتا۔ اگر آپ کے
  انٹرپریٹر کا نام
  ہے تو `python3`کو مقرر کریں `PYTHON=python3` ٹیسٹ
  چلانے سے پہلے۔

کلائنٹ `@modelcontextprotocol/client` 2.4.0 پر مقفل ہے۔ TypeScript
6.0.3 پر مقفل ہے اور `@types/node` 26.0.0 پر۔ `cross-spawn` override
اپ اسٹریم 7.1.1 ریلیز کے commit کو پن کرتا ہے `f408280b07671b1c24d22c7282259016da80403a`,
اسی repository convention کے مطابق جو [stateless core حل](../../../17-stateless-core/solution/typescript/README.md)
استعمال کرتا ہے۔ npm لاک فائل کے آرکائیو کی سالمیت کی جانچ کرتا ہے۔

## ٹیسٹ چلائیں

اس فولڈر سے:

```powershell
npm ci
npm run build
npm test
```

توقع کریں کہ `tests 30`, `pass 30` اور `fail 0` 15 سیکنڈ سے کم میں مکمل ہوں گے۔ ہر ٹیسٹ
اپنا peer process شروع کرتا ہے اور ٹیسٹ ختم ہونے پر اسے بند کر دیتا ہے۔

## ٹیسٹ کیسے کام کرتا ہے

ٹیسٹ میں MCP سرور شامل نہیں ہے۔ یہ Python peers شروع کرتے ہیں، جو
`../python` سے ہیں، `python <peer>.py`:

| Peer | یہ کیا ہے |
| --- | --- |
| `auth_error_peer.py` | ایک سخت گیر 2026-07-28 stdio سرور۔ `get_forecast` اسے درکار ہے `WEATHER_TOKEN=let-me-in`، ورنہ یہ `-32010`لوٹاتا ہے۔ یہ جواب دیتا ہے `initialize` کے ساتھ `-32022`. |
| `legacy_peer.py` | ایک منجمد 2025-11-25 stdio سرور۔ `--discover-error` جواب دینے کا طریقہ منتخب کرتا ہے `server/discover`. |
| `broken_peer.py` | ایک بند peer جو خاموش رہتا ہے یا بے معنی ڈیٹا لکھتا ہے۔ |
| `http_peer.py` | ایک منجمد 2025-11-25 Streamable HTTP سرور جو جواب دیتا ہے `server/discover` 400، 401 یا 403 کے ساتھ۔ |

مددگار افعال `src` لیب کا کام کرتے ہیں:

- `trace.ts` ہر JSON-RPC پیغام ریکارڈ کرتا ہے، stdio پر (`recordTransport`) یا
  HTTP پر (`recordingFetch`). `proveRevision()` صرف ٹریس سے فیصلہ کرتا ہے
  کہ کون سا ورژن چلا۔ `requireModern()` غلطی دیتا ہے `SilentDowngradeError` جب تک
  ٹریس میں کامیاب `server/discover` اور اس کے بعد کی ہر درخواست میں
  نہ ہو `2026-07-28` ۔ `_meta`اسے CI guard کے طور پر استعمال کریں۔
- `peers.ts` peers شروع کرتا ہے۔ `InPlaceStdioClientTransport` ایک خالی
  ذیلی کلاس ہے `StdioClientTransport`کا۔ SDK 2.4.0 صرف بنیادی کلاس کے لیے stdio probe کو
  مختصر مدت کے الگ process میں چلاتا ہے، اس لیے ذیلی کلاس
  probe کو session کے process میں رکھتی ہے، جہاں ٹریس اسے دیکھ سکتی ہے۔
- `outcomes.ts` رپورٹ کرتا ہے `unsupported` جب peer کسی
  صلاحیت یا tool کی فہرست کا اعلان نہ کرے، اور درخواست بھیجے بغیر۔ یہ رپورٹ کرتا ہے
  `failed` جب درخواست بھیجی گئی اور ناکام ہوئی۔
- `policy.ts` لیب کا اجازت نامہ رکھنے والا اصول رکھتا ہے، جس کی وضاحت
  [میں ہے](#observed-sdk-behavior).

## ہر ٹیسٹ کیا ثابت کرتا ہے

ٹیسٹ کے نام بطور `suite > test`.

| ٹیسٹ | یہ کیا ثابت کرتا ہے | قاعدہ |
| --- | --- | --- |
| خودکار موڈ میں 2026-07-28 peer > 2026-07-28 دریافت کرتا ہے، initialize کبھی نہیں بھیجتا، اور اسکیمے کے مطابق درست structured content حاصل کرتا ہے | `mode: 'auto'` دیتا ہے `getProtocolEra() === 'modern'` اور `2026-07-28`۔ ٹریس `server/discover`, `tools/list`, `tools/call`ہے، ہر درخواست میں `2026-07-28` ہوتا ہے `_meta`اور `requireModern()` کامیاب ہوتا ہے۔ | stdio: دو دور کے موافق کلائنٹ "**چاہیے کہ** جانچ کرے، `server/discover` اس سے پہلے کہ کوئی اور درخواست بھیجے" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| خودکار موڈ میں 2026-07-28 peer > بنیادی StdioClientTransport کے ساتھ الگ process میں probe کرتا ہے، اس لیے session trace دور کی تصدیق نہیں کر سکتی | بنیادی `StdioClientTransport`کے ساتھ، session trace کا آغاز `tools/list`سے ہوتا ہے، لہٰذا `proveRevision()` کہتا ہے `unproven` اور `requireModern()` غلطی دیتا ہے، حالانکہ `getProtocolEra()` کہتا ہے `modern`. | عملی مشق: اپنے ریکارڈ کردہ wire سے دور ثابت کریں |
| خودکار موڈ میں 2025-11-25 peer > initialize پر واپس جاتا ہے، جب server/discover کو method-not-found، invalid-params، implementation-defined یا خالی نتیجہ ملے (4 ٹیسٹ) | `-32601`, `-32602`, `-32000` اور خالی نتیجہ سبھی پر واپس جاتے ہیں `initialize` پر `2025-11-25`۔ کال پھر بھی کام کرتی ہے، اور `requireModern()` غلطی دیتا ہے۔ | stdio: "واپسی **نہیں** کسی ایک مخصوص error code سے مشروط ہونی چاہیے" |
| خودکار موڈ میں 2025-11-25 peer > initialize دکھاتا ہے، مگر probe نہیں، جب بنیادی StdioClientTransport الگ process میں probe کرتا ہے | الگ process والے probe کے ساتھ، session trace میں `initialize` اور `notifications/initialized` دکھائی دیتا ہے اور کوئی `server/discover`. | نہیں؛ اوپر والی عملی مشق کی طرح |
| خاموش downgrade ناکام ہوتا ہے > pin موڈ initialize سے پہلے 2025-11-25 peer سے انکار کرتا ہے | `{ pin: '2026-07-28' }` اس کے ساتھ مسترد کرتا ہے `SdkError` code `EraNegotiationFailed`۔ صرف `server/discover` بھیجا گیا۔ | [ورژن بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)، جدید کلائنٹ بمقابلہ پرانا سرور: "stdio پر، کلائنٹس **چاہیے کہ** بھیجیں `server/discover` تاکہ ناکامی کا نتیجہ قطعی ہو" |
| خاموش downgrade ناکام ہوتا ہے > الگ process والے probe کے ساتھ pin موڈ session کا اپنا process شروع ہی نہیں کرتا | الگ process والے probe کے ساتھ، pin موڈ اس سے پہلے ناکام ہو جاتا ہے کہ session process کچھ بھی بھیجے۔ | ورژن بندی، اوپر کی طرح |
| خاموش downgrade ناکام ہوتا ہے > ڈیفالٹ موڈ بغیر probe کے 2025-11-25 بولتا ہے، اور trace guard اسے پکڑ لیتا ہے | ڈیفالٹ موڈ (`'legacy'`) بھیجتا ہے `initialize` پہلے، اور رابطہ قائم ہوتا ہے `2025-11-25`پر، اور کال کام کرتی ہے۔ صرف `requireModern()` نوٹس کرتا ہے۔ | عملی مشق: لیب کا trace guard |
| خاموش downgrade ناکام ہوتا ہے > ڈیفالٹ موڈ صرف 2026-07-28 قبول کرنے والے peer کے خلاف واضح طور پر ناکام ہوتا ہے | سخت گیر peer انکار کرتا ہے `initialize` کے ساتھ `UnsupportedProtocolVersionError` (`-32022`) اور `supported: ['2026-07-28']`، اس لیے `connect()` مسترد کرتا ہے۔ | [ورژن بندی](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): جدید سرور کے خلاف پرانا کلائنٹ ناکام ہوتا ہے، اور error code implementation-defined ہوتا ہے۔ صرف جدید ورژن والا سرور "**چاہیے کہ** اپنے لوٹائے گئے کسی بھی error میں معاون پروٹوکول ورژنز کے نام بتائے، اگر اسے کسی `initialize` درخواست کا جواب دینا ہو" |
| ایسا peer جو probe کا کبھی جواب نہیں دیتا > خودکار موڈ میں 500 ms کے probe timeout کے بعد stdio پر پرانا شمار ہوتا ہے | جواب نہ ملنے پر `probe.timeoutMs` واپس جاتا ہے `initialize`. | stdio: "مناسب timeout کے اندر جواب نہیں دیتا: سرور پرانا ہے" |
| ایسا peer جو probe کا کبھی جواب نہیں دیتا > واپس جانے کے بجائے pin موڈ میں ناکام ہوتا ہے | اتنی ہی خاموشی pin موڈ میں مسترد ہوتی ہے، اور error code `EraNegotiationFailed` ہوتا ہے۔ | ورژن بندی، اوپر کی طرح: ناکامی کا نتیجہ قطعی بنائیں |
| ایسا peer جو probe کا کبھی جواب نہیں دیتا > peer بند ہونے پر مقررہ حد کے اندر ناکام ہوتا ہے (خاموش یا بے معنی ڈیٹا والا) | بند peer مسترد کرتا ہے، اس کے ساتھ `SdkError` code `RequestTimeout` probe اور request timeout کے اندر۔ ٹریس `unproven`. | رہتی ہے۔ عملی مشق: ہر انتظار کی حد مقرر کریں |
| auth، Streamable HTTP پر کبھی کسی دور کا انتخاب نہیں کرتا > probe پر 401 آنے سے connect مسترد ہوتا ہے() اور initialize کبھی نہیں بھیجا جاتا | 401 مسترد کرتا ہے، اس کے ساتھ `SdkHttpError` code `ClientHttpAuthentication`، status 401۔ HTTP پر واحد تبادلہ probe ہے۔ | عملی مشق: 401 اور 403 آتے ہیں [اختیار دینے](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)سے، ورژن بندی سے نہیں |
| auth، Streamable HTTP پر کبھی کسی دور کا انتخاب نہیں کرتا > probe پر insufficient_scope کے ساتھ 403، InsufficientScopeError کی صورت میں سامنے آتا ہے اور initialize کبھی نہیں بھیجتا | 403، `WWW-Authenticate: Bearer error="insufficient_scope"` کے ساتھ مسترد کرتا ہے `InsufficientScopeError`، جو `SdkError`نہیں ہے۔ کوئی `initialize`. | اوپر کی طرح |
| auth، Streamable HTTP پر کبھی کسی دور کا انتخاب نہیں کرتا > probe پر بغیر اضافی header کے 403، ClientHttpForbidden کے ساتھ مسترد ہوتا ہے | اس header کے بغیر 403، اس کے ساتھ مسترد ہوتا ہے `SdkHttpError` code `ClientHttpForbidden`۔ ٹیسٹ probe کا جواب مقامی `fetch` stub | سے دیتا ہے۔ اوپر کی طرح |
| Streamable HTTP پر سروس کی بندش دور کا ثبوت نہیں ہوتی > probe پر 500، EraNegotiationFailed کے ساتھ مسترد ہوتا ہے | 500 مسترد کرتا ہے، اس کے ساتھ `SdkHttpError` code `EraNegotiationFailed`، status 500۔ stub استعمال کرتا ہے۔ | عملی مشق: سروس کی بندش دور کا ثبوت نہیں |
| Streamable HTTP پر سروس کی بندش دور کا ثبوت نہیں ہوتی > probe timeout کے اندر جواب نہ ملنے پر RequestTimeout کے ساتھ مسترد ہوتا ہے | رکا ہوا probe مسترد کرتا ہے، اس کے ساتھ `SdkError` code `RequestTimeout` HTTP پر۔ یہ واپس نہیں جاتا۔ stub استعمال کرتا ہے۔ | اوپر کی طرح |
| probe پر خالی 400 > خودکار موڈ میں 2025-11-25 پر واپس جاتا ہے | خالی 400 واپس جاتا ہے `initialize`پر، پھر `tools/list` اور `tools/call` کام کرتے ہیں۔ | Streamable HTTP: 400 پر، کلائنٹ کو "**چاہیے کہ** جواب کے متن کا جائزہ لے"؛ خالی متن کا مطلب ہے "واپس جائیں `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| probe پر خالی 400 > واپس جانے کے بجائے pin موڈ میں ناکام ہوتا ہے | وہی 400 مسترد کرتا ہے، اس کے ساتھ `EraNegotiationFailed` pin موڈ میں۔ | اوپر کی طرح |
| unsupported ہونا ناکامی نہیں > درخواستیں بھیجے بغیر، غائب capability اور غائب tool کو unsupported بتاتا ہے | `resources` اور `get_alerts` ہیں `unsupported`۔ نہ `resources/list` اور نہ `tools/call` بھیجا جاتا ہے۔ | عملی مشق: unsupported اور failed کے لیے الگ الگ اصلاحات درکار ہیں |
| اجازت کی خرابی ناکامی ہے، کبھی downgrade نہیں > tools کی مسترد شدہ/کال ناکام ہوتی ہے، اور session 2026-07-28 پر برقرار رہتا ہے | `-32010` پر `tools/call` ہے `failed`، دور برقرار رہتا ہے `modern`، اور کوئی `initialize` بھیجا نہیں جاتا۔ ٹوکن کے ساتھ، کال `ok`. | ہے۔ عملی مشق: اسناد درست کریں، کبھی downgrade نہ کریں |
| اجازت کی خرابی ناکامی ہے، کبھی downgrade نہیں > SDK 2.4.0 کا خودکار موڈ مسترد شدہ stdio probe کو پرانا سمجھتا ہے اور initialize بھیجتا ہے | کے ساتھ `--guard-discover`، probe کو ملتا ہے `-32010`، اور `'auto'` پھر بھی بھیجتا ہے۔ `initialize` SDK کا رویہ ریکارڈ کرتا ہے۔ | stdio، لفظی مفہوم کے مطابق: "کوئی بھی دوسری خرابی ... سرور پرانا ہے" |
| اجازت کی خرابی ناکامی ہے، کبھی downgrade نہیں > لیب guard مسترد شدہ stdio probe کو initialize سے پہلے روک دیتا ہے | `refusePermissionFallback()` مسترد کرتا ہے `connect()` کے ساتھ `PermissionDeniedError` اس سے پہلے کہ `initialize` بھیجا جائے۔ | عملی مشق: لیب کا لفظی قاعدے سے دانستہ انحراف |
| اجازت کی خرابی ناکامی ہے، کبھی downgrade نہیں > pin موڈ بھی مسترد شدہ stdio probe کو initialize سے پہلے روک دیتا ہے | Pin موڈ مسترد کرتا ہے، اس کے ساتھ `EraNegotiationFailed`، اور صرف `server/discover` بھیجا گیا۔ | ورژن بندی، اوپر کی طرح: ناکامی کا نتیجہ قطعی بنائیں |
| ساختہ مواد جو آؤٹ پٹ اسکیما کے مطابق نہیں ہوتا > کلائنٹ اسے مسترد کر دیتا ہے اور ناکامی کی اطلاع دیتا ہے (جدید، پرانا) | کے ساتھ `--bad-output`, `callTool()` خرابی دیتا ہے `ProtocolError` `-32602` دونوں ادوار میں، "ساختہ مواد ٹول کے آؤٹ پٹ اسکیما سے مطابقت نہیں رکھتا"۔ خراب مواد نیٹ ورک پر موجود ہے، اس لیے ٹول چلا تھا۔ | [ٹولز](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): سرورز **لازماً** ساختہ نتائج فراہم کریں جو اس اسکیما کے مطابق ہوں" اور "کلائنٹس **کو چاہیے کہ** ساختہ نتائج کی اس اسکیما کے مطابق توثیق کریں" |
| ساختہ مواد جو آؤٹ پٹ اسکیما کے مطابق نہیں ہوتا > SDK 2.4.0 میں جانچا نہیں جاتا، جب callTool() listTools سے پہلے() | پہلے سے موجود `listTools()`, `callTool()` خرابی کے بغیر خراب مواد واپس کرتا ہے۔ SDK کے رویے کو ریکارڈ کرتا ہے۔ | اوپر جیسا ہی |

## دیکھا گیا SDK رویہ

یہ نتائج 2026-12-05 کو SDK 2.4.0، Node.js 26.14.0
اور Windows پر Python 3.13.14 کے ساتھ کیے گئے ٹیسٹ رنز سے حاصل ہوئے ہیں۔

- **stdio پروب ایک ساتھی عمل میں چلتا ہے.** بنیادی
  `StdioClientTransport` مختصر مدت تک چلنے والے دوسرے عمل میں پروب کرتا ہے، لہٰذا آپ کے
  سیشن کا ٹریس کبھی نہیں دکھاتا `server/discover`۔ اگر آپ کو پروب اسی ٹریس میں چاہیے تو
  `InPlaceStdioClientTransport`جیسی ذیلی کلاس استعمال کریں۔
- **HTTP پر توثیق کبھی کسی دور کا انتخاب نہیں کرتی.** 401 سے
  `SdkHttpError(ClientHttpAuthentication)` اور سادہ 403 سے
  `SdkHttpError(ClientHttpForbidden)`۔ 403 کے ساتھ
  `error="insufficient_scope"` ملتا ہے `InsufficientScopeError` اس کے بجائے:
  جب آپ نے OAuth فراہم کنندہ ترتیب نہ دیا ہو تو ٹرانسپورٹ کا اسکوپ بڑھانے والا راستہ یہ خرابی دیتا ہے، اور خرابی
  بغیر تبدیلی کے پہنچتی ہے۔ `connect()` دونوں کو پکڑیں، اگر
  آپ 403 کو سنبھالتے ہیں۔ Python SDK 2.3.0 سادہ 401 پر متبادل طریقہ اختیار کرتا ہے؛ TypeScript SDK
  2.4.0 ایسا نہیں کرتا۔
- **stdio پروب پر اجازت کی خرابی کسی دور کا انتخاب کرتی ہے.** `'auto'`
  کو `-32010` کسی بھی دوسری غیر شناخت شدہ خرابی کی طرح لیتا ہے اور بھیجتا ہے `initialize`.
  یہ stdio کے قاعدے کی لفظی پیروی کرتا ہے، لیکن اصل مسئلہ چھپا دیتا ہے۔
  pin موڈ یا اس جیسا حفاظتی چیک استعمال کریں `refusePermissionFallback()`.
- **آؤٹ پٹ کی توثیق کے لیے کیش پہلے سے گرم ہونا ضروری ہے.** `callTool()` جانچتا ہے
  `structuredContent` اس کے خلاف `outputSchema` کسی پہلے کے ذریعے کیش کیا گیا
  `listTools()`، دونوں ادوار میں۔ اس کال کے بغیر یہ توثیق نہیں کرتا۔ اسی لیے
  یہ `tryTool()` پہلے ٹولز کی فہرست حاصل کرتا ہے۔
- **stdio کا غیر فعال ساتھی اس تک پہنچتا ہے `initialize`.** stdio پروب پر خاموشی
  کا مطلب پرانا دور ہے، لہٰذا `'auto'` بھیجتا ہے `initialize` اور پھر اس کے بعد وقت ختم ہو جاتا ہے
  `RequestTimeout`۔ انتظار کی حد مقرر کرنے کے لیے `{ timeout }` کو `connect()` منتقل کریں۔

## شامل نہیں

**غیر مصدقہ:**

- **Linux اور macOS.** ٹیسٹ سوٹ صرف Windows پر چلا۔ نمونہ CI اسے
  Linux پر چلاتا ہے، اور ابھی تک کسی CI رن نے اسے چلایا نہیں ہے۔
- **متعلقہ `-32022` درست کرنے کی دوبارہ کوشش.** Python ٹیسٹ سوٹ جانچتا ہے کہ کلائنٹ
  ایک بار مشترکہ ورژن پر دوبارہ کوشش کرتا ہے، بعد ازاں `-32022`۔ یہ پورٹ ایسا نہیں کرتا، کیونکہ
  اس کے لیے ایسے کلائنٹ کی ضرورت ہوگی جو پہلے کوئی نامعلوم ورژن پیش کرے۔ SDK کا
  `supportedProtocolVersions` اختیار شاید اس کی اجازت دے، لیکن اسے آزمایا نہیں گیا۔
- **`-32020` اور `-32021` پروب پر.** کوئی منجمد ساتھی انہیں نہیں بھیجتا، اس لیے
  SDK کے ان سے نمٹنے کے طریقے کو آزمایا نہیں گیا۔
- **عوامی `npm ci`.** لاک فائل میں اندرونی npm پراکسی درج ہے جسے
  دیگر کمیٹ شدہ لاک فائلیں استعمال کرتی ہیں۔ `npm ci` عوامی رجسٹری سے
  نہیں چلایا گیا۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->