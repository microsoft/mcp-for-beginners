# التخزين المؤقت لفهرس في TypeScript

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هذا النقل من [درس التخزين المؤقت](../README.md) يقدّم الفهرس نفسه باستخدام
حزمة TypeScript SDK. وتعدّ اختباراته الطلبات التي تصل إلى الخادم في كل
سيناريو من
[جدول عدد عمليات الجلب](../README.md#count-the-requests-that-reach-the-server),
لذا أكمل درس Python أولًا.

## المتطلبات الأساسية والإعداد

استخدم Node.js 26.14.0. في هذا المجلد:

```powershell
npm ci
npm run build
```

حزم العميل والخادم والأساس المعيارية مثبتة على 2.4.0، وZod على
4.6.7, `@types/node` وTypeScript على 6.0.3.

الـ `cross-spawn` يثبّت التجاوز التزام إصدار 7.1.1 من upstream
`f408280b07671b1c24d22c7282259016da80403a`، وفقًا لاصطلاح المستودع
لتبعية إنشاء العمليات المعدّلة في Windows. يتحقق npm من سلامة أرشيف
ملف القفل؛ ولا حاجة إلى تجاوز TLS.

## شغّل

```powershell
npm run client
```

يشغّل العميل الخادم عبر stdio ويطبع ما أعادته كل قراءة.
كما في درس Python، يعني تكرار رقم الاستجابة أن العميل قدّم
تلك القراءة من ذاكرته المؤقتة:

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

يمتد الناتج الفعلي على أسطر أكثر مع مسافة بادئة. وتتطلب كل قراءة للتقرير طلبين:
جولة `input_required` ثم إعادة محاولة تحمل الإجابة.
لا يتم تخزين أي منهما مؤقتًا، لذا تتخطى الأرقام.

`npm start` يقدّم الفهرس نفسه عبر stdio لأي عميل MCP.

## فهم الملفات

| الملف | وظيفته |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | خادم الفهرس، وعدادًا `RequestLog` لكل طلب يصل إليه، ونقطة نهاية Streamable HTTP داخل العملية خلف رموز bearer مخصصة للاختبار. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` لسياق تفويض، `createCatalogClient()`، و `readWithInput()` لجولات MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) و [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | العرض التوضيحي عبر stdio أعلاه. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | اختبار واحد لكل سيناريو من سيناريوهات عدد عمليات الجلب. |

يستخدم الخادم واجهة `Server` من المستوى المنخفض لأن الفهرس يتحكم في
الصفحات. ويضبط تلميح القائمة على مستوى الخادم باستخدام `cacheHints` ويعيد
`ttlMs` و `cacheScope` عند كل قراءة، كما في خادم Python.

`createCatalogClient()` يثبّت `2026-07-28`، ويمرر `cachePartition` و
مشتركًا اختياريًا `responseCacheStore`، ويعطّل الإكمال التلقائي لـ MRTR.
يشرح القسم التالي السبب.

## كيف يخزّن عميل TypeScript مؤقتًا

يخزّن عميل TypeScript مؤقتًا افتراضيًا، مع مخزن خاص في الذاكرة لكل
عميل. ويختلف عن عميل Python بطرق تُظهرها الاختبارات:

| السلوك | Python `mcp` 2.3.0 | عميل TypeScript 2.4.0 |
| --- | --- | --- |
| القائمة بلا مؤشر | يخزّن الصفحة الأولى فقط. | يتصفح جميع الصفحات ويخزّن مجموعة مجمّعة واحدة تحت تلميحات الصفحة الأولى. وترسل القائمة الباردة طلبين هنا. |
| القائمة بمؤشر، بما في ذلك `""` | يصل دائمًا إلى الخادم. ويؤدي خطأ `-32602` إلى إخلاء الصفحة الأولى المخزنة مؤقتًا. | يصل دائمًا إلى الخادم. ولا يؤدي خطأ `-32602` إلى إخلاء أي شيء، لذا يمرر المختبر `cacheMode: 'refresh'` للبدء من جديد. |
| تقسيم خاص | `CacheConfig(partition=...)` | الخيار `cachePartition` . |
| الساعة | `CacheConfig(clock=...)` | `Date.now`، وتُقرأ عند إنشاء العميل. وتحاكي الاختبارات `Date` أولًا. |
| تغيير القائمة أو تحديث المورد على `subscriptions/listen` تدفق | يُخلي SDK الإدخال تلقائيًا. | يُخلي SDK الإدخال تلقائيًا. |
| نتيجة تم الوصول إليها عبر `input_required`، أو إعادة محاولة مزروعة | لا تُخزّن مؤقتًا مطلقًا. | `readResource()` يخزّن النتيجة النهائية لتبادل مكتمل تلقائيًا، ويعنونها بعنوان URI وحده، ثم يقدّم ذلك الإدخال لإعادة محاولة مزروعة لاحقة. |

تنص المواصفة على أن النتائج من إعادة محاولة تحمل `inputResponses` أو
`requestState` **يجب ألا** تُخزّن مؤقتًا. وتنص أيضًا على أن العملاء **يجب ألا** يقدّموا
استجابة مخزنة مؤقتًا لطلب تختلف طريقته أو معلماته عن
الطلب الذي أنتجها. والصف الأخير يخالف القاعدتين. ويثبت ذلك اختبار
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` ذلك: فإعادة محاولة مزروعة `json` تحصل على التقرير المخزن مؤقتًا `csv` .

لذا يضبط عميل المختبر `inputRequired: { autoFulfill: false }`. ثم
`readResource()` يرفض نتيجة `input_required` مع
`UNSUPPORTED_RESULT_TYPE`، ويقود كل جولة عبر `readWithInput()` ، الذي لا يقرأ ذاكرة الاستجابات المؤقتة ولا يكتب فيها. إذا بدأ
`client.request()`بالفشل بعد ترقية SDK، فتحقق من ملاحظات الإصدار قبل أن
تزيل هذا الحارس.
تزيل هذا الحارس.

تصف المواصفة كل صفحة بأنها استجابة مستقلة قابلة للتخزين المؤقت.
المجموعة المجمّعة هي خيار التصميم الخاص بـ SDK؛ وتظل آمنة هنا لأن
الخادم يطبّق `cacheScope` واحدًا على كل صفحة، كما
تقتضي المواصفة.

## التحقق

```powershell
npm test
```

توقّع `pass 8` و `fail 0`. تشغّل الاختبارات الخادم داخل العملية عبر
Streamable HTTP مع `fetch`مخصص، لذا لا يستمع أي شيء على منفذ. إن
رموز الاختبار `Bearer local-alice` و `Bearer local-bob` تحل محل
بيانات اعتماد تم التحقق منها؛ فهي ليست مصادقة حقيقية.

كتدريب، اجعل `cachePartition()` يعيد قيمة ثابتة ثم شغّل
الاختبارات مجددًا. يفشل اختبار تبديل المتصل لأن بوب يتلقى ملف أليس الشخصي
المخزن مؤقتًا:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

أعد التجزئة قبل المتابعة.

## مصدر المعلومات

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` و
  `ClientResponseCache` في الحزمة المنشورة `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` و `acceptedContent()`.
- [مواصفة التخزين المؤقت](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  و [مواصفة تقسيم الصفحات](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->