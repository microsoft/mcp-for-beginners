# ملاحظات مرجعية لـ Go وRuby

> يستهدف هذا الدرس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هذه ملاحظات مرجعية وليست مسارًا. لا تتضمن الدورة حلًا بلغة Go أو Ruby
لذا لا يوجد ما يمكن تشغيله مقابل النص المشترك. تجيب كل
ملاحظة عن سؤال واحد تميل فرق الترحيل إلى طرحه، مع رابط إلى
الإصدار الذي يجيب عنه.

> [!NOTE]
> **غير مُتحقَّق منه:** لم تُثبَّت Go ولا Ruby ولم تُشغَّلا في هذا المختبر. كل
> عبارة أدناه مقتبسة أو معاد صياغتها من المصدر الموسوم وملاحظات
> الإصدارات المرتبطة به.

## Go 1.9.0: يتفاوض HTTP ذو الحالة بصمت على إصدار أدنى

إصدار Go SDK 1.9.0 إصدار لإصلاحات وتعزيزات. وتقول ملاحظات
[الإصدار](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
إنه «لا يضيف مراجعة بروتوكول جديدة: `2026-07-28` ما يزال أحدث إصدار
يتفاوض عليه SDK». وصل الدعم لـ 2026-07-28 في
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
ويسمي ذلك الإصدار الإعداد الذي ينبغي التحقق منه:

> يقبل نقل HTTP القابل للبث الطلبات بإصدار البروتوكول
> `2026-07-28` فقط عندما يكون `StreamableHTTPOptions.Stateless = true`. إذا أردت
> إتاحة البروتوكول الجديد عبر HTTP، فاضبط `Stateless = true`؛ وإذا أردت
> الإبقاء على الجلسات ذات الحالة، فستتفاوض برامجك العميلة نزولًا إلى `2025-11-25`.

الحقل هو `Stateless bool` على `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 في v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
يربط تعليقه ذلك بـ MCP عديم الجلسات
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). في
الوضع عديم الحالة، لا يقبل المعالج إلا `POST`، و `GET` و `DELETE` يحصلان على
`405 Method Not Allowed` (L157, L414-423).

**أهميته لهذا المختبر.** لا يفشل خادم Go ذو الحالة مع عميل حديث. بل يجيب، ويصل العميل إلى 2025-11-25. حتى إن
يتضمن Python SDK 2.3.0 تعليقًا لهذه الحالة: خادم يجيب
لكن `server/discover` لا يعلن عن إصدار حديث
«الإعداد الافتراضي للبث القابل للتدفق ذي الحالة في go-sdk يفعل (ذلك»
يحصل على) التراجع `initialize` L104-111 (`mcp/client/_probe.py` . وهذا هو)الخفض الصامت للإصدار الذي
يرصده حارس هذا المختبر. إذا `require_modern()` رحّلت خادم Go عبر HTTP، فاضبط
وتحقق من سجل التتبع، لا من `Stateless = true` البناء فحسب.
البناء.

## Ruby 1.13.0: ناقل اشتراكات لأكثر من عملية واحدة

يضيف Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ناقل اشتراكات قابلًا للتوصيل
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). والمشكلة
التي يحلها تتعلق بالتوسّع: إذ `subscriptions/listen` يعيش التدفق في
العملية التي قبلته، لذا لا يصل إليه تغييرٌ نشره عامل أو نسخة متماثلة أخرى. وتصف PR هذا بأنه «الجزء الوحيد المتبقي من
الحالة العابرة للعمليات في دورة الحياة الحديثة».
الحالة العابرة للعمليات في دورة الحياة الحديثة».

- مرّر ناقلًا إلى نقل HTTP القابل للبث باستخدام `subscription_bus:`
  الكلمة المفتاحية
  ([`streamable_http_transport.rb` L262 في v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  ويجب أن يستجيب لـ `publish` و `subscribe`، وإلا فسيطلق النقل
  `ArgumentError` (L380-382).
- الإعداد الافتراضي `MCP::Server::SubscriptionBus` يعمل داخل العملية
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- يوضح [دليل الاشتراكات](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  كيفية استخدام ناقل مدعوم بـ Redis. لا تتضمن SDK أي موائم وسيط.

**قارنه بـ Python.** يستخدم
[درس الاشتراكات](../../19-subscriptions/README.md) الخاص بـ Python
`InMemorySubscriptionBus` ويسجل أن النسخ المتماثلة خلف موازن تحميل تحتاج إلى
واحد `SubscriptionBus` مدعوم بخدمة نشر واشتراك مشتركة. وتقول PR الخاصة بـ Ruby
إنها تنقل نقطة الربط نفسها الموجودة في Python `SubscriptionBus` وTypeScript
`ServerEventBus`. وسؤال التصميم واحد في الثلاثة: أي
عملية تحتفظ بالتدفق، وكيف يصل إليها تغيير أُجري في مكان آخر؟

## المستويات ليست وعودًا بالميزات

في [قائمة SDK](https://modelcontextprotocol.io/docs/sdk)، كل من Go وRuby ضمن
المستوى 1. وتقول صفحة [مستويات SDK](https://modelcontextprotocol.io/community/sdk-tiers)
إن امتدادات البروتوكول مثل Tasks «ليست مطلوبة لأي مستوى». تحقّق
من ملاحظات كل إصدار بحثًا عن الميزة التي تحتاج إليها.

عُد إلى [نظرة عامة على الدرس](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->