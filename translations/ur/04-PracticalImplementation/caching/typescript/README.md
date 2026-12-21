# TypeScript میں کیٹلاگ کو کیش کرنا

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ پورٹ [کیشنگ کے سبق](../README.md) اسی کیٹلاگ کو فراہم کرتا ہے، جس میں استعمال ہوتا ہے
TypeScript SDK۔ اس کے ٹیسٹ ہر منظرنامے میں سرور تک پہنچنے والی درخواستوں کی تعداد گنتے ہیں
کے منظرنامے میں
[درخواستوں کی گنتی کا جدول](../README.md#count-the-requests-that-reach-the-server),
اس لیے پہلے Python کا سبق مکمل کریں۔

## ضروریات اور سیٹ اپ

Node.js 26.14.0 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
npm ci
npm run build
```

ماڈیولر client، server اور core packages کو 2.4.0 پر، جبکہ Zod کو
4.6.7, `@types/node` اور TypeScript کو 6.0.3 پر pin کیا گیا ہے۔

یہ `cross-spawn` override upstream 7.1.1 ریلیز کے commit کو pin کرتا ہے
`f408280b07671b1c24d22c7282259016da80403a`, repository کی روایت کے مطابق
patched Windows process-spawning dependency کے لیے۔ npm
lockfile کی archive integrity کی تصدیق کرتا ہے؛ TLS bypass کی ضرورت نہیں۔

## چلائیں

```powershell
npm run client
```

client سرور کو stdio کے ذریعے شروع کرتا ہے اور دکھاتا ہے کہ ہر read نے کیا واپس کیا۔
Python کے سبق کی طرح، اگر ایک ہی response number دوبارہ آئے تو اس کا مطلب ہے کہ client نے
وہ read اپنے cache سے فراہم کیا:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

اصل آؤٹ پٹ کئی مزید سطروں میں پھیلا ہوتا ہے۔ ہر report read کے لیے دو
درخواستیں درکار ہیں: ایک `input_required` round، پھر جواب ساتھ لے جانے والی retry۔
دونوں cache نہیں ہوتے، اس لیے نمبر آگے چھلانگ لگاتے ہیں۔

`npm start` کسی بھی MCP client کے لیے stdio پر یہی کیٹلاگ فراہم کرتا ہے۔

## فائلوں کو سمجھیں

| فائل | اس کا کام |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | کیٹلاگ سرور، ایک `RequestLog` اس تک پہنچنے والی ہر درخواست کی، اور fixture bearer tokens کے پیچھے ایک in-process Streamable HTTP endpoint۔ |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` authorization context کے لیے، `createCatalogClient()`, اور `readWithInput()` MRTR rounds کے لیے۔ |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) اور [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | اوپر دکھایا گیا stdio demo۔ |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | درخواستوں کی گنتی کے ہر منظرنامے کے لیے ایک ٹیسٹ۔ |

سرور low-level `Server` استعمال کرتا ہے، کیونکہ کیٹلاگ اپنے
pages کو خود کنٹرول کرتا ہے۔ یہ list hint کو پورے سرور کے لیے `cacheHints` کے ذریعے سیٹ کرتا ہے اور واپس کرتا ہے
`ttlMs` اور `cacheScope` ہر read پر، بالکل Python server کی طرح۔

`createCatalogClient()` pin کرتا ہے `2026-07-28`, فراہم کرتا ہے `cachePartition` اور ایک
اختیاری مشترکہ `responseCacheStore`, اور MRTR auto-fulfilment کو بند کرتا ہے۔
اگلا حصہ بتاتا ہے کہ کیوں۔

## TypeScript client کیش کیسے کرتا ہے

TypeScript client بطورِ طے شدہ کیش کرتا ہے، ہر
client کے لیے ایک نجی in-memory store کے ساتھ۔ یہ Python client سے ان طریقوں میں مختلف ہے جو ٹیسٹوں میں نظر آتے ہیں:

| رویہ | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| cursor کے بغیر list | صرف پہلے صفحے کو cache کرتا ہے۔ | تمام صفحات دیکھتا ہے اور پہلے صفحے کے hints کے تحت ایک مجموعی نتیجہ cache کرتا ہے۔ یہاں خالی cache سے list کرنے پر دو درخواستیں بھیجی جاتی ہیں۔ |
| cursor کے ساتھ list، بشمول `""` | ہمیشہ سرور تک پہنچتا ہے۔ ایک `-32602` error سے cache کیا گیا پہلا صفحہ خارج ہو جاتا ہے۔ | ہمیشہ سرور تک پہنچتا ہے۔ ایک `-32602` error سے کچھ بھی خارج نہیں ہوتا، اس لیے لیب `cacheMode: 'refresh'` دوبارہ شروع کر سکتی ہے۔ |
| نجی partition | `CacheConfig(partition=...)` | اختیار۔ `cachePartition` اختیار۔ |
| گھڑی | `CacheConfig(clock=...)` | `Date.now`, جو client بناتے وقت پڑھی جاتی ہے۔ ٹیسٹ اس کا mock بناتے ہیں `Date` پہلے۔ |
| کسی `subscriptions/listen` stream پر list میں تبدیلی یا resource update | SDK خود بخود اندراج خارج کر دیتا ہے۔ | SDK خود بخود اندراج خارج کر دیتا ہے۔ |
| کے ذریعے حاصل کیا گیا نتیجہ `input_required`, یا پہلے سے بھری ہوئی retry | کبھی cache نہیں ہوتا۔ | `readResource()` auto-fulfilled تبادلے کا آخری نتیجہ cache کرتا ہے، جس کی کلید صرف URI ہوتی ہے، اور بعد کی seeded retry کو وہ اندراج فراہم کرتا ہے۔ |

specification کہتی ہے کہ ایسی retry سے ملنے والے نتائج جو ساتھ لے کر آتی ہو `inputResponses` یا
`requestState` **ہرگز نہیں** cache کیے جانے چاہییں۔ یہ بھی کہتی ہے کہ clients **ہرگز نہیں** فراہم کر سکتے
کسی ایسی درخواست کے لیے cache کیا ہوا response جس کا method یا parameters اس
درخواست سے مختلف ہوں جس نے اسے پیدا کیا تھا۔ آخری قطار دونوں قواعد کی خلاف ورزی کرتی ہے۔ canary test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` یہ ثابت کرتا ہے: پہلے سے بھری ہوئی `json` retry کو cache کیا ہوا `csv` report ملتا ہے۔

لہٰذا لیب کا client سیٹ کرتا ہے `inputRequired: { autoFulfill: false }`. پھر
`readResource()` ایک `input_required` نتیجے کو
`UNSUPPORTED_RESULT_TYPE`کے ساتھ مسترد کرتا ہے، اور `readWithInput()` ہر round کو اس کے ذریعے چلاتا ہے
`client.request()`, جو response cache کو نہ پڑھتا ہے نہ اس میں لکھتا ہے۔ اگر
SDK upgrade کے بعد canary ناکام ہونے لگے، تو یہ guard ہٹانے سے پہلے
release notes دیکھیں۔

specification ہر صفحے کو الگ سے cache کیے جانے کے قابل response قرار دیتی ہے۔
مجموعی نتیجہ SDK کا design choice ہے؛ یہاں یہ محفوظ رہتا ہے کیونکہ
سرور ہر صفحے پر ایک ہی `cacheScope` لاگو کرتا ہے، جیسا کہ specification
تقاضا کرتی ہے۔

## تصدیق کریں

```powershell
npm test
```

توقع کریں `pass 8` اور `fail 0`. ٹیسٹ سرور کو in-process طور پر
ایک custom `fetch`کے ساتھ Streamable HTTP پر چلاتے ہیں، اس لیے کوئی چیز کسی port پر listen نہیں کرتی۔
fixture tokens `Bearer local-alice` اور `Bearer local-bob` کی جگہ استعمال ہوتے ہیں
تصدیق شدہ credentials؛ یہ حقیقی authentication نہیں ہیں۔

مشق کے طور پر، `cachePartition()` کو ایک مستقل قدر واپس کرنے پر مجبور کریں اور
ٹیسٹ دوبارہ چلائیں۔ caller-switch ٹیسٹ ناکام ہو جاتا ہے کیونکہ Bob کو Alice کا
cache کیا ہوا profile فراہم کیا جاتا ہے:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

آگے بڑھنے سے پہلے hash بحال کریں۔

## ماخذ کی provenance

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` اور
  `ClientResponseCache` شائع شدہ `dist` bundle میں۔
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` اور `acceptedContent()`.
- [کیشنگ کی specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  اور [صفحات بندی کی specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->