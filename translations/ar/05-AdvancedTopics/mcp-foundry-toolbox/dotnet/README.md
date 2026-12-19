# .NET: وكيل مستضاف باستخدام Foundry Toolbox

**اختياري – يتطلب السحابة.** ينتمي هذا النموذج إلى
[الدرس 5.18](../README.md)، وهو خارج المسار المجاني للمبتدئين.

> [!WARNING]
> **يتطلب Azure (موارد مدفوعة).** تحتاج إلى اشتراك Azure، و
> مشروع Microsoft Foundry مزود بصندوق أدوات، ونموذج منشور. قد
> تترتب تكاليف على هذه الموارد ما دامت موجودة. اتبع تعليمات
> [التنظيف](#clean-up) عند الانتهاء.

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنبيه بشأن نقطة النهاية المستضافة:** ينطبق هذا الاستهداف على الشيفرة المحلية لهذه الدورة
وأدواتها، وليس على نقطة النهاية المستضافة في Foundry Toolbox. لا يؤكد هذا النموذج
إصدار MCP الذي تستخدمه نقطة النهاية هذه. اقرأ التنبيه في
[الدرس 5.18](../README.md) قبل الاعتماد على أي `2026-07-28` سلوك، وتابع
التقدم في [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## محتويات هذا الدليل

| المشروع | الغرض |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | وكيل مستضاف على `http://localhost:8088`. يستمد أدواته من صندوق أدوات مزود بـ `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | يرسل سؤالًا إلى الوكيل ويطلب موافقتك قبل تشغيل أي أداة تتطلب الموافقة. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | التحقق من الموافقة. لا توجد تبعيات للحزم، لذا يسهل اختباره. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | اختبارات سريعة للتحقق من الموافقة دون اتصال. لا حاجة إلى Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | قالب لإعداداتك. انسخه إلى `.env`؛ ولا تودعه أبدًا في المستودع `.env`. |

`HostedAgent` يستخدم `Microsoft.Agents.AI.Foundry` و
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`، وهي
حزم إصدار أولي.

## المتطلبات الأساسية

- [مجموعة تطوير البرامج .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- اشتراك Azure، ومشروع Foundry، ونموذج محادثة منشور، و
  صندوق أدوات. لعرض الموافقة التوضيحي، عيّن لأداة واحدة في صندوق الأدوات
  `require_approval=always`. راجع
  [الحصول على نقطة نهاية صندوق الأدوات](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- يجب أن يكون [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  مسجلًا الدخول إلى `az login`، مع صلاحية الوصول إلى المشروع.

## الإعداد

شغّل هذه الأوامر من هذا `dotnet` المجلد:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

عدّل `.env` وعيّن ما يلي:

- `FOUNDRY_PROJECT_ENDPOINT`: نقطة نهاية مشروعك،
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: اسم نشر النموذج لديك.
- `TOOLBOX_NAME`: اسم صندوق الأدوات لديك.

يتوقف الوكيل مع ظهور خطأ إذا كان أيّ من هذه الإعدادات مفقودًا. `AddFoundryToolboxes`
يتصل بنقطة نهاية المستهلك لصندوق الأدوات، لذا يستخدم هذا النموذج دائمًا
الإصدار الافتراضي لصندوق الأدوات. لاستخدام إصدار جديد، قم بترقيته؛ راجع
[تثبيت إصدار لصندوق الأدوات](../README.md#pin-a-toolbox-version).

## تشغيل الاختبارات دون اتصال

```bash
dotnet run --project tests
```

يطبع التشغيل `PASS` لكل عملية تحقق، وينتهي برمز غير صفري إذا فشلت أي
عملية تحقق.

## تشغيل الوكيل والجهة المستدعية

1. ابدأ الوكيل المستضاف في نافذة طرفية:

   ```bash
   dotnet run --project HostedAgent
   ```

2. في نافذة طرفية ثانية، اطرح سؤالًا يتطلب موافقتك على استخدام الأداة:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. عندما يريد الوكيل استخدام أداة تتطلب الموافقة، تعرض الجهة المستدعية اسم الأداة
   ومعاملاتها، ثم تطلب منك `Approve this MCP tool call? (y/N):`. اكتب `n`
   (أو اضغط Enter) ثم أكّد أن الأداة لم تعمل. شغّل الجهة المستدعية
   مرة أخرى واكتب `y` للسماح بتشغيلها.

إذا أعدت توجيه الإدخال إلى الجهة المستدعية، فسترفض كل طلبات الموافقة
دون أن تسألك. ولا ترسل الجهة المستدعية أبدًا `"store": false`، لأن المضيف يحتاج إلى
حالة مخزنة لمطابقة إجابتك مع طلبه. راجع
[الموافقة مسؤولية شيفرتك](../README.md#approval-is-your-codes-job).

## التنظيف

1. أوقف الوكيل باستخدام Ctrl+C واحذف `.env`.
2. احذف صندوق الأدوات وأي موارد أخرى أنشأتها. اتبع تعليمات
   [التنظيف عند الانتهاء](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->