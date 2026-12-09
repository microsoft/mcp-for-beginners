# بطاقة ترحيل TypeScript

> يستهدف هذا الدرس [مواصفة MCP لعام 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل خادم وعميل MCP مكتوبين بـ TypeScript من
`@modelcontextprotocol/sdk` الحزمة (وما قبل 2025-11-25) إلى
الحزم المعيارية (2026-07-28). تم التحقق من كل اسم API هنا بمطابقته مع
[وسم v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
من مصدر SDK.

> [!IMPORTANT]
> نُفذت الخطوة 5 باستخدام Node.js 26.14.0 وPython 3.13.14 (2026-12-04). أما
> المقتطفات الأخرى فلم تُشغّل كلٌّ على حدة. تستند أسماء API والسلوكيات المقتبسة فيها
> إلى المصدر الموسوم والوثائق المرتبطة في كل قسم.

الدليلان الرسميان هما:

- [الترقية من v1.x إلى v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  نقل الحزم.
- [دعم مراجعة 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  نقل البروتوكول. تشير أرقام الأسطر أدناه إلى هذا الملف ما لم يُذكر خلاف ذلك.

## الخطوة 1: اترك الحزمة الأحادية v1

كانت v1 تشحن كل شيء في `@modelcontextprotocol/sdk`. تقسمه v2 إلى أجزاء:

| الحزمة | الإصدار | ما تستورده منها |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. يوجد Stdio في `./stdio` المسار الفرعي: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. يوجد Stdio في `./stdio` المسار الفرعي: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` الثوابت. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. ولملحق Node تسلسل إصدارات خاص به. |

شغّل أداة تحويل الشيفرة في جذر الحزمة، وليس `./src`، لأنها تعيد كتابة أيضًا
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` الأسطر 21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

تعالج أداة تحويل الشيفرة معظم عمليات إعادة التسمية. ومن التغييرات التي ستلاحظها:

- **تنتقل واردات Stdio إلى مسار فرعي**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  الأسطر 14-30). `@modelcontextprotocol/sdk/client/stdio.js` تصبح
  `@modelcontextprotocol/client/stdio`.
- **الصيغة `server.tool()` متغيرة الوسائط محذوفة**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  الأسطر 3-17). استخدم `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` أصبحت الآن `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  الأسطر 5-9، 33-35). أما الإخفاقات المحلية فهي `SdkError`، وإخفاقات HTTP هي
  `SdkHttpError` مع نوع محدد `.status`.

## الخطوة 2: الترقية وحدها ما زالت تتحدث بإصدار 2025-11-25

لا يغيّر نقل الحزم ما يُنقل عبر السلك. يوضح دليل الترقية ذلك في الخطوة 7
(`SKILL.md` الأسطر 38-44): الخادم الذي لا يزال يستدعي
`server.connect(new StdioServerTransport())` يخدم عملاء حقبة 2025 فقط، و
«لا يستطيع عميل مثبت على 2026-07-28 الاتصال به». وعلى جانب العميل،
«افتراضيًا `Client.connect()` ينفذ المصافحة نفسها لعام 2025 `initialize` مصافحة
مثل v1.x، بايتًا ببايت» (الأسطر 43-44).

لذا يظل العميل الافتراضي المُنشأ يدويًا عميلًا قديمًا:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## الخطوة 3: فعّل ذلك على العميل

أضف `versionNegotiation` إلى خيارات العميل (الأسطر 47-58؛
`packages/client/src/client/client.ts` الأسطر 234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` هو `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` الأسطر 90). `getProtocolEra()`
و `getNegotiatedProtocolVersion()` موجودان في `client.ts` الأسطر 1397 و1386.

| `mode` | ما يحدث عند الاتصال بنظير لا يدعم إلا 2025 |
| --- | --- |
| غائب أو `'legacy'` (افتراضي) | لا يجري أي استكشاف. `initialize`، كما في v1. |
| `'auto'` | يجري استكشافًا `server/discover`، ثم يعود إلى `initialize`. `getProtocolEra()` يُرجع `'legacy'`. |
| `{ pin: '2026-07-28' }` | لا يوجد رجوع. `connect()` يرفض مع `SdkError(EraNegotiationFailed)` (الأسطر 57-58؛ «لا رجوع في وضع التثبيت» عند `versionNegotiation.ts` الأسطر 528-530). |

قاعدة الصف الخاص بالتثبيت في هذا المختبر هي «فشل الخفض الصامت»، وهي مدمجة في SDK.

### ما الذي `'auto'` يعتبره دليلًا على الحقبة

سياسة الاستكشاف في الدليل (الأسطر 68-89) تطابق قواعد المواصفة الخاصة بـ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
و
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
التوافق العكسي، وهي أشد من SDK Python 2.3.0 فيما يتعلق بالمصادقة:

- **المصادقة لا تحدد الحقبة أبدًا.** «إنّ طلب HTTP `401` أو `403` رفض الاستكشاف ليس
  دليلًا أبدًا على الحقبة». `connect()` يرفض مع استجابة `SdkHttpError` رمزها
  `ClientHttpAuthentication` أو `ClientHttpForbidden`ولا يعود إلى البديل
  (الأسطر 75-82). في المصدر، يصنّف الاستكشاف ذلك على أنه `'auth-required'`
  (`versionNegotiation.ts` الأسطر 410).
- **لا يُعدّ الخطأ 5xx دليلًا على الحقبة أيضًا.** يرفض مع
  `SdkHttpError(EraNegotiationFailed)` (الأسطر 82-83).
- **تعتمد المهلات على وسيلة النقل.** في stdio، يعني عدم تلقي رد خلال `timeoutMs`
  أنه إصدار قديم، لذا يعود العميل إلى البديل. أما عبر HTTP، فيرفض مع
  `SdkError(RequestTimeout)` (الأسطر 83-87). `timeoutMs` موجود في
  `versionNegotiation.ts` الأسطر 53.
- **يجري استكشاف stdio في عملية شقيقة.** على `StdioClientTransport`، يجري
  SDK الاستكشاف من عملية ثانية قصيرة العمر. ولا ترى عملية جلستك نفسها
  مطلقًا `server/discover` (الأسطر 91-98). وسبب ذلك، وفقًا للدليل، أن خوادم rmcp تنتهي
  عند أي طلب يصل قبل `initialize`. لذلك لن يُظهر تسجيل TypeScript لحركة البيانات الاحتياطية عملية الاستكشاف كما يُظهرها تتبع Python في هذا المختبر. سجّل العملية الشقيقة، أو تحقّق من
  يفعل.
  تحقّق من `getProtocolEra()`.

ويذكر الدليل أيضًا من لا ينبغي له تعيين القيمة الافتراضية إلى `'auto'`: أدوات CLI التي تُنشئ عملية لكل استدعاء
وأدوات تصحيح الأخطاء، لأن الاستكشاف يغيّر النصوص المسجلة (الأسطر 118-123).

## الخطوة 4: قدّم الدعم لكلا الحقبتين على الخادم

المبني على `McpServer` لا يتغير. لكن نقطة دخوله تتغير.

**Stdio.** استبدل `await server.connect(new StdioServerTransport())` بـ
`serveStdio(() => buildServer())` من `@modelcontextprotocol/server/stdio`
(الأسطر 197-213). مرّر `{ legacy: 'reject' }` لرفض الاتصالات من حقبة 2025. خيار
مُعرّف على أنه `legacy?: 'serve' | 'reject'` في
`packages/server/src/server/serveStdio.ts` الأسطر 98، و `serveStdio` موجود في الأسطر 375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** استخدم `createMcpHandler(factory)` من `@modelcontextprotocol/server`
(الأسطر 138-155؛ `createMcpHandler.ts` الأسطر 682)الافتراضي الخاص به `legacy: 'stateless'`
يخدم طلبات حقبة 2025 من دون جلسات، و `'reject'` يرفضها
(`createMcpHandler.ts` L168). في Node، غلّفه مرة واحدة باستخدام `toNodeHandler(handler)`
من `@modelcontextprotocol/node` (L176؛ `packages/middleware/node/src/toNodeHandler.ts`
L129). إذا كان لديك خادم HTTP للإصدار v1 يحتفظ بحالة الجلسة، فوجّه حركة 2025 إليه باستخدام
`isLegacyRequest(request)` أمام معالج `{ legacy: 'reject' }` من النوع
(L157-174).

يوضح
[مثال SDK للعصرين](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
كلا الأمرين: `serveStdio(buildServer)` (`server.ts` L47) و
`createMcpHandler(buildServer)` (`server.ts` L50)، مع عميل يتصل
مرة باستخدام `mode: 'legacy'` ومرة باستخدام `mode: 'auto'` (`client.ts` L24-43).

## الخطوة 5: شغّل سجل المحادثة المشترك

يستخدم [حل TypeScript لدرس الأساس عديم الحالة](../../17-stateless-core/solution/typescript/README.md)
بالفعل `serveStdio(..., { legacy: 'reject' })` و
`createMcpHandler(..., { legacy: 'reject' })` مع حزم مثبّتة على الإصدار 2.4.0
ومحوّل Node بالإصدار 2.1.2. استخدم Node.js 26.14.0 وPython 3.13.17. من
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

توقّع `Ran 1 test` و `OK`. `npm test` يشغّل سجل المحادثة هذا بعد
الخاص بالدرس `test_protocol.py`، وتشغّل CI النموذجية `npm test`. ويعيد الاختبار
تشغيل
[سجل المحادثة المشترك على الشبكة](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)، وهو نفسه
الذي تعيد كل لغة أخرى تشغيله.

### مشكلة معروفة: يتحقق stdio في SDK 2.4.0 من الإصدار عند الفتح فقط

تنص المواصفة على أنه إذا لم ينفّذ الخادم الإصدار المطلوب،
**فيجب عليه** الرد بـ `UnsupportedProtocolVersionError`، وأن «الخادم
يقبل كل طلب أو يرفضه بصورة مستقلة»
([التفاوض على إصدار البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

في SDK 2.4.0، يصنّف `serveStdio` رسائل الافتتاح فقط. بعد
أول طلب حديث ليس `server/discover`، يُثبّت الاتصال على ذلك الوضع
وتمر الطلبات اللاحقة مباشرة إلى الخادم دون التحقق من الإصدار. وقد كشفت
خطوة `unsupported-version` في سجل المحادثة هذا: بعد `tools/list` عند
`2026-07-28`، أعاد `tools/list` الذي يعلن عن `1900-01-01` نتيجة بدلاً
من `-32022`. لا يتأثر معالج HTTP بذلك، لأنه يتحقق من كل طلب.

يتجاوز خادم الدرس هذه المشكلة باستخدام ناقل صغير من نوع `VersionCheckedStdio`
يُمرَّر عبر خيار `serveStdio`في `transport` . ويرد الناقل
على أي طلب يعلن عن إصدار غير مدعوم بـ `-32022` وقيمتي
`supported` و `requested` ، ويمرر كل ما عدا ذلك. أزِل
هذا الحل المؤقت عندما يتحقق أحد إصدارات SDK من كل طلب stdio. **غير مؤكد:** ما إذا كان
إصدار لاحق من SDK يصلح هذا الخلل. لم تُقدَّم أي بلاغات إلى المشروع الأصلي من هذه
الدورة.

## الخطوة 6: شغّل تمرين الطرف القديم

يشغّل [حل الطرف القديم بلغة TypeScript](../solution/typescript/README.md) الإصدار
`@modelcontextprotocol/client` 2.4.0 مقابل أطراف Python المجمدة نفسها التي يستخدمها
حل Python، ويسجّل كل رسالة متبادلة على الشبكة. استخدم Node.js
26.14.0 وPython 3.10 أو أحدث. من
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

توقّع `tests 30` و `pass 30`. تؤكد الاختبارات جدول الأوضاع في الخطوة 3:
`'auto'` يبقى في الوضع الحديث مع طرف بإصدار 2026-07-28، ويرجع إلى `initialize`
لكل إجابة على استقصاء قديم، و `{ pin: '2026-07-28' }` يرفض باستخدام
`EraNegotiationFailed` قبل `initialize`. كما رصدت الاختبارات هذه التفاصيل،
التي لا توضحها نقاط الخطوة 3 صراحةً:

- **يخفي الاستقصاء الشقيق الحقبة من سجل التتبع الخاص بك.** عند استخدام
  `StdioClientTransport`، لا يحتوي سجل تتبع الجلسة على `server/discover`، لذا
  لا يمكنه إثبات `2026-07-28` أيضًا. يُجري صنف فرعي فارغ من
  `StdioClientTransport` الاستقصاء على عملية الجلسة نفسها، حيث يمكنك
  تسجيله.
- **قد يظهر الخطأ 403 على هيئة `InsufficientScopeError`.** يعطي الخطأ 403 المجرد
  `SdkHttpError(ClientHttpForbidden)`، لكن الخطأ 403 المصحوب بـ
  `error="insufficient_scope"` ومن دون موفّر OAuth يعطي
  `InsufficientScopeError`، وهو ليس من نوع `SdkError`. ولا يرسل أي منهما
  `initialize`.
- **في stdio، يختار خطأ الصلاحيات أثناء الاستقصاء حقبة بالفعل.** إذا تلقّى
  الاستقصاء `-32010`, `'auto'` يتعامل معه على أنه قديم ويرسل `initialize`.
  استخدم وضع التثبيت، أو ارفض الرجوع بنفسك كما يفعل
  `refusePermissionFallback()` في الحل. هذا الإجراء الوقائي من ممارسات هذا المختبر، وليس
  قاعدة في المواصفة.
- **يتطلب التحقق من المخرجات وجود `listTools()` أولاً.** `callTool()` يرفض
  المحتوى المنظّم الذي يخالف `outputSchema`الخاص بالأداة، في كلا العصرين، ولكن
  فقط عندما يكون `listTools()` سابق قد خزّن المخطط مؤقتًا.

ارجع إلى [نظرة عامة على الدرس](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->