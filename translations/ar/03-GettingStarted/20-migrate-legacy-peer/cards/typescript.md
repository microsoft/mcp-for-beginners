# بطاقة ترحيل TypeScript

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استخدم هذه البطاقة لنقل خادم وعميل MCP مكتوبين بـ TypeScript من
`@modelcontextprotocol/sdk` الحزمة (وما قبل 2025-11-25) إلى الإصدار 2.4.0 من
الحزم المعيارية (2026-07-28). تم التحقق من كل اسم API هنا مقابل
[الوسم 2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
من مصدر SDK.

> [!IMPORTANT]
> نُفذت الخطوة 5 باستخدام Node.js 26.14.0 وPython 3.13.14 (2026-12-04). أما
> المقتطفات الأخرى فلم تُشغّل على حدة. أسماء API والسلوك المقتبس فيها
> مأخوذان من المصدر الموسوم والوثائق المرتبطة في كل قسم.

الدليلان الرسميان هما:

- [الترقية من v1.x إلى v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  نقل الحزمة.
- [دعم مراجعة 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  نقل البروتوكول. تشير أرقام الأسطر أدناه إلى هذا الملف ما لم يُذكر خلاف ذلك.

## الخطوة 1: مغادرة البنية المتكاملة لـ v1

كان v1 يضم كل شيء في `@modelcontextprotocol/sdk`. أما v2 فيقسمه:

| الحزمة | الإصدار | ما تستورده منها |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. يوجد Stdio في المسار الفرعي `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. يوجد Stdio في المسار الفرعي `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | ثوابت Zod `*Schema` . |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. للمحول الخاص بـ Node تسلسل إصدارات مستقل. |

شغّل أداة تحويل الشيفرة عند جذر الحزمة، وليس `./src`، لأنها تعيد كتابة
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

تعالج أداة تحويل الشيفرة معظم إعادة التسمية. وهذه أبرز التغييرات التي ستلاحظها:

- **انتقلت عمليات استيراد Stdio إلى مسار فرعي**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` يصبح
  `@modelcontextprotocol/client/stdio`.
- **لم يعد الشكل متغير الوسائط `server.tool()` موجودًا**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). استخدم `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` أصبح الآن `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). حالات الفشل المحلية هي `SdkError`، وحالات فشل HTTP هي
  `SdkHttpError` مع نوع محدد `.status`.

## الخطوة 2: الترقية وحدها لا تزال تتحدث بإصدار 2025-11-25

لا يؤدي نقل الحزم إلى تغيير البروتوكول السلكي. يوضح دليل الترقية ذلك في الخطوة 7
(`SKILL.md` L38-44): فالخادم الذي لا يزال يستدعي
`server.connect(new StdioServerTransport())` لا يخدم إلا عملاء حقبة 2025، و
«لا يمكن لعميل مثبت على 2026-07-28 الاتصال به». أما من جهة العميل،
«افتراضيًا، `Client.connect()` ينفّذ المصافحة نفسها لعام 2025 `initialize` بايتًا ببايت
كما في v1.x» (L43-44).

إذًا، يظل العميل الافتراضي المُنشأ يدويًا عميلًا قديمًا:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## الخطوة 3: تفعيل الخيار لدى العميل

أضف `versionNegotiation` إلى خيارات العميل (L47-58؛
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` موجود في `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
و `getNegotiatedProtocolVersion()` موجودان عند `client.ts` L1397 وL1386.

| `mode` | ما يحدث عند الاتصال بنظير لا يدعم إلا إصدار 2025 |
| --- | --- |
| غائب أو `'legacy'` (افتراضي) | لا يجري أي فحص استكشافي. `initialize`، كما في v1. |
| `'auto'` | يجري فحوصًا استكشافية `server/discover`، ثم يعود إلى `initialize`. `getProtocolEra()` يعيد `'legacy'`. |
| `{ pin: '2026-07-28' }` | لا يوجد رجوع إلى إصدار أقدم. `connect()` يرفض مع `SdkError(EraNegotiationFailed)` (L57-58؛ «لا رجوع إلى إصدار أقدم في وضع التثبيت» عند `versionNegotiation.ts` L528-530). |

قاعدة الصف الخاص بالتثبيت هي قاعدة هذا المختبر: «يفشل الرجوع الصامت إلى إصدار أقدم»، وهي مدمجة في SDK.

### ما الذي `'auto'` يعدّه دليلًا على الحقبة

تتوافق سياسة الفحص الاستكشافي في الدليل (L68-89) مع قواعد المواصفة الخاصة بـ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
و
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
للتوافق مع الإصدارات السابقة، وهي أكثر تشددًا من Python SDK 2.3.0 فيما يتعلق بالمصادقة:

- **المصادقة لا تحدد الحقبة مطلقًا.** «إن استجابة HTTP `401` أو `403` رفض الفحص الاستكشافي
  لا يشكلان مطلقًا دليلًا على الحقبة». `connect()` يرفض مع `SdkHttpError` يكون رمزه
  `ClientHttpAuthentication` أو `ClientHttpForbidden`، ولا يعود إلى إصدار أقدم
  (L75-82). في المصدر، يصنف الفحص الاستكشافي هذه الحالة على أنها `'auth-required'`
  (`versionNegotiation.ts` L410).
- **استجابة 5xx ليست دليلًا على الحقبة أيضًا.** يرفض مع
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **تعتمد المهلات على وسيلة النقل.** في stdio، يعني عدم تلقي إجابة خلال `timeoutMs`
  أن الإصدار قديم، لذا يعود العميل إلى إصدار أقدم. أما عبر HTTP، فيرفض مع
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` موجود عند
  `versionNegotiation.ts` L53.
- **يعمل فحص stdio الاستكشافي في عملية شقيقة.** على `StdioClientTransport`يجري SDK الفحص الاستكشافي من عملية ثانية قصيرة العمر. ولا ترى عملية جلستك نفسها
  التي أُنشئت لفترة وجيزة
  مطلقًا `server/discover` (L91-98). والسبب الذي يذكره الدليل هو أن خوادم rmcp تنتهي
  عند وصول أي طلب قبل `initialize`. لذلك، لن يُظهر تسجيل TypeScript لحركة البيانات السلكية عند
  الرجوع إلى إصدار أقدم الفحص الاستكشافي كما يظهره تتبع Python في هذا المختبر
  . سجّل العملية الشقيقة، أو تحقّق من `getProtocolEra()`.

ويذكر الدليل أيضًا من لا ينبغي له استخدام `'auto'`افتراضيًا: أدوات CLI التي تُنشئ عملية لكل استدعاء
وأدوات تصحيح الأخطاء، لأن الفحص الاستكشافي يغيّر النصوص المسجلة (L118-123).

## الخطوة 4: تقديم الخدمة للحقبتين على الخادم

لا يتغير الخادم المبني على `McpServer` . الذي يتغير هو نقطة دخوله.

**Stdio.** استبدل `await server.connect(new StdioServerTransport())` بـ
`serveStdio(() => buildServer())` من `@modelcontextprotocol/server/stdio`
(L197-213). مرّر `{ legacy: 'reject' }` لرفض الاتصالات الواردة من حقبة 2025. وقد عُرّف الخيار
على أنه `legacy?: 'serve' | 'reject'` في
`packages/server/src/server/serveStdio.ts` L98، و `serveStdio` موجود عند L375.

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
(L138-155؛ `createMcpHandler.ts` L682). يعالج الإعداد الافتراضي `legacy: 'stateless'`
طلبات حقبة 2025 دون جلسات، و `'reject'` يرفضها
(`createMcpHandler.ts` L168). في Node، لفّه مرة واحدة باستخدام `toNodeHandler(handler)`
من `@modelcontextprotocol/node` (L176؛ `packages/middleware/node/src/toNodeHandler.ts`
L129). إذا كان لديك خادم HTTP قديم من v1 يستخدم الجلسات، فحوّل حركة مرور 2025 إليه باستخدام
`isLegacyRequest(request)` أمام معالج `{ legacy: 'reject' }` الجلسات
(L157-174).

يوضح مثال SDK نفسه الخاص بـ
[الحقبتين](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
كليهما: `serveStdio(buildServer)` (`server.ts` L47) و
`createMcpHandler(buildServer)` (`server.ts` L50)، باستخدام عميل يتصل
مرة واحدة باستخدام `mode: 'legacy'` ومرة باستخدام `mode: 'auto'` (`client.ts` L24-43).

## الخطوة 5: تشغيل نص الحوار المشترك

يستخدم حل TypeScript الخاص بدرس [النواة عديمة الحالة](../../17-stateless-core/solution/typescript/README.md)
بالفعل `serveStdio(..., { legacy: 'reject' })` و
`createMcpHandler(..., { legacy: 'reject' })` مع تثبيت الحزم على الإصدار 2.4.0
ومحول Node على الإصدار 2.1.2. استخدم Node.js 26.14.0 وPython 3.13.17. من
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

توقع أن `Ran 1 test` و `OK`. `npm test` يشغّل هذا النص الحواري بعد
الدرس نفسه `test_protocol.py`، كما تشغّله عينات CI `npm test`. ويعيد الاختبار
تشغيل نص الحوار المشترك الخاص بـ
[حركة البيانات السلكية](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)، وهو النص نفسه
الذي تعيد كل اللغات الأخرى تشغيله.

### مشكلة معروفة: يتحقق stdio في SDK 2.4.0 من الإصدار عند فتح الاتصال فقط

تنص المواصفة على أنه إذا لم ينفذ الخادم الإصدار المطلوب، فعليه
**وجوبًا** الرد بـ `UnsupportedProtocolVersionError`، وأن «الخادم
يقبل كل طلب أو يرفضه على نحو مستقل»
([التفاوض على إصدار البروتوكول](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

في SDK 2.4.0، يصنّف `serveStdio` رسائل بدء الاتصال فقط. بعد
أول طلب حديث لا يكون `server/discover`، يُثبّت الاتصال على الإصدار
وتُمرر الطلبات اللاحقة مباشرةً إلى الخادم من دون التحقق من الإصدار. وقد كشف
في النص الحواري `unsupported-version` عن هذه المشكلة: بعد `tools/list` عند
`2026-07-28`، أعاد `tools/list` الذي يدّعي `1900-01-01` نتيجةً بدلًا
من `-32022`. لا يتأثر معالج HTTP، لأنه يتحقق من كل طلب.

يعالج خادم الدرس المشكلة باستخدام وسيلة نقل صغيرة `VersionCheckedStdio`
تُمرر عبر `serveStdio`خيار `transport` . وتجيب وسيلة النقل
عن أي طلب يدّعي إصدارًا غير مدعوم بـ `-32022` وقيمتي
`supported` و `requested` ، وتمرر كل ما عدا ذلك. أزل
هذا الحل عندما يتحقق إصدار من SDK من كل طلبات stdio. **غير متحقق منه:** ما إذا كان
إصدار لاحق من SDK سيعالج هذه المشكلة. لم يُقدّم أي بلاغ إلى المشروع الأصلي انطلاقًا من هذا
المقرر.

## الخطوة 6: تشغيل تمرين النظير القديم

يشغّل حل TypeScript الخاص بـ [النظير القديم](../solution/typescript/README.md) الإصدار
`@modelcontextprotocol/client` 2.4.0 مقابل نظائر Python المجمدة نفسها المستخدمة في
حل Python، ويسجل كل رسالة على السلك. استخدم Node.js
26.14.0 وPython 3.10 أو أحدث. من
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

توقع أن `tests 30` و `pass 30`. تؤكد الاختبارات جدول الأوضاع في الخطوة 3:
`'auto'` يظل حديثًا مع نظير بإصدار 2026-07-28، ويعود إلى `initialize`
مع كل إجابة قديمة للفحص الاستكشافي، و `{ pin: '2026-07-28' }` يرفض مع
`EraNegotiationFailed` قبل `initialize`. كما رصدت هذه التفاصيل،
التي لا توضحها النقاط في الخطوة 3:

- **يخفي الفحص الاستكشافي للعملية الشقيقة الحقبة عن تتبعك.** مع
  `StdioClientTransport`، لا يتضمن تتبع الجلسة `server/discover`، لذا فهو
  لا يستطيع إثبات `2026-07-28` أيٍّ منهما. أما الفئة الفرعية الفارغة من
  `StdioClientTransport` فتجري الفحص الاستكشافي في عملية الجلسة نفسها، حيث يمكنك
  تسجيله.
- **قد تظهر استجابة 403 على هيئة `InsufficientScopeError`.** تعطي استجابة 403 مجردة
  `SdkHttpError(ClientHttpForbidden)`، لكن استجابة 403 مع
  `error="insufficient_scope"` ومن دون موفر OAuth تعطي
  `InsufficientScopeError`، وهذا ليس `SdkError`. ولا يرسل أيٌّ منهما شيئًا
  `initialize`.
- **في stdio، يختار خطأ أذونات في الفحص حقبةً بالفعل.** إذا
  تلقّى الفحص `-32010`, `'auto'` يتعامل معه باعتباره إصدارًا قديمًا ويرسل `initialize`.
  استخدم وضع التثبيت، أو ارفض بنفسك الرجوع الاحتياطي، كما يفعل الحلّ
  `refusePermissionFallback()` يفعل. هذا الحارس ممارسة هذا المختبر، وليس
  قاعدة في المواصفات.
- **يتطلب التحقق من المخرجات `listTools()` أولًا.** `callTool()` يرفض
  المحتوى المنظّم الذي يخالف `outputSchema`، في كلتا الحقبتين، لكن
  فقط عندما يكون شيء سابق قد `listTools()` خزّن المخطط.

عُد إلى [نظرة عامة على الدرس](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->