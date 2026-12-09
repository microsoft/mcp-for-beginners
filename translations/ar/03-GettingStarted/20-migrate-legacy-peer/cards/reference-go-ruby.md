# ملاحظات مرجعية لـ Go وRuby

> يستهدف هذا الدرس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هذه ملاحظات مرجعية وليست مسارًا تعليميًا. لا تتضمن الدورة حلًا لـ Go أو Ruby
لذا لا يوجد ما يمكن تشغيله مقابل النص المشترك. تجيب كل
ملاحظة عن سؤال واحد غالبًا ما يطرحه فريق الترحيل، مع رابط إلى الإصدار
الذي يجيب عنه.

> [!NOTE]
> **غير متحقق منه:** لم يُثبّت Go أو Ruby أو يُشغّل أيٌّ منهما لهذا المختبر. كل
> عبارة أدناه مقتبسة أو معاد صياغتها من المصدر الموسوم وملاحظات
> الإصدارات المرتبطة به.

## Go 1.9.0: تفاوض HTTP ذو الحالة يتراجع بهدوء

إصدار Go SDK 1.9.0 هو إصدار إصلاحات وتعزيز للمتانة. وتقول ملاحظات
[الإصدار](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
إنه «لا يضيف مراجعة بروتوكول جديدة: `2026-07-28` يظل أحدث إصدار
يتفاوض عليه SDK». وصل دعم 2026-07-28 في
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
ويسمي ذلك الإصدار الإعداد الذي ينبغي التحقق منه:

> يقبل نقل HTTP القابل للبث الطلبات بإصدار البروتوكول
> `2026-07-28` فقط عندما `StreamableHTTPOptions.Stateless = true`. إذا أردت
> إتاحة البروتوكول الجديد عبر HTTP، فاضبط `Stateless = true`؛ وإذا أردت
> الإبقاء على الجلسات ذات الحالة، فسيتفاوض عملاؤك على إصدار أقدم وصولًا إلى `2025-11-25`.

الحقل هو `Stateless bool` في `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 عند v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
يربط تعليقه ذلك بـ MCP عديم الجلسات
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). في
الوضع عديم الحالة، لا يقبل المعالج إلا `POST`، و `GET` و `DELETE` تحصل على
`405 Method Not Allowed` (L157, L414-423).

**سبب أهمية ذلك لهذا المختبر.** لا يفشل خادم Go ذو الحالة مع
عميل حديث. بل يجيب، وينتهي العميل باستخدام 2025-11-25. حتى إن Python SDK 2.3.0 يتضمن
تعليقًا عن هذه الحالة: خادم يجيب `server/discover` لكن
لا يعلن عن إصدار حديث («الإعداد الافتراضي لبث Go SDK ذي الحالة يفعل
هذا») يحصل على `initialize` الإصدار الاحتياطي (`mcp/client/_probe.py` L104-111). وهذا هو
الرجوع الصامت إلى إصدار أقدم الذي يرصدُه `require_modern()` حاجز هذا المختبر. إذا
رحّلت خادم Go عبر HTTP، فاضبط `Stateless = true` وتحقق من أثر التتبع، لا من نجاح
البناء فحسب.

## Ruby 1.13.0: ناقل اشتراكات لأكثر من عملية واحدة

يضيف Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ناقل اشتراكات قابلًا للتوصيل
([طلب السحب #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). والمشكلة التي
يعالجها مشكلة تتعلق بالتوسع: فـ `subscriptions/listen` التدفق موجود في
العملية التي قبلته، لذا لا يصل التغيير الذي ينشره عامل آخر أو
نسخة متماثلة إليه أبدًا. ويسمي طلب السحب ذلك «الجزء الوحيد المتبقي من
الحالة العابرة للعمليات في دورة الحياة الحديثة».

- مرّر ناقلًا إلى نقل HTTP القابل للبث باستخدام `subscription_bus:`
  الكلمة المفتاحية
  ([`streamable_http_transport.rb` L262 عند v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  يجب أن يستجيب لـ `publish` و `subscribe`، وإلا فسيصدر النقل
  `ArgumentError` (L380-382).
- الإعداد الافتراضي `MCP::Server::SubscriptionBus` يعمل داخل العملية
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- ويوضح دليل [الاشتراكات](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  تصورًا لناقل مدعوم بـ Redis. لا تتضمن SDK محوّلًا لوسيط رسائل.

**قارنه بـ Python.** درس
[الاشتراكات](../../19-subscriptions/README.md) يستخدم في Python
`InMemorySubscriptionBus` ويشير إلى أن النسخ المتماثلة خلف موازن تحميل تحتاج إلى
ناقل `SubscriptionBus` مدعوم بخدمة نشر واشتراك مشتركة. ويقول طلب السحب الخاص بـ Ruby
إنه ينقل نقطة التوسعة نفسها الموجودة في Python's `SubscriptionBus` وTypeScript's
`ServerEventBus`. سؤال التصميم واحد في الثلاثة: أي
عملية تحتفظ بالتدفق، وكيف يصل إليها تغيير أُجري في مكان آخر؟

## مستويات الدعم ليست وعودًا بالميزات

في [قائمة SDKs](https://modelcontextprotocol.io/docs/sdk)، يُصنّف Go وRuby
كلاهما ضمن المستوى 1. وتقول [صفحة مستويات SDK](https://modelcontextprotocol.io/community/sdk-tiers)
إن امتدادات البروتوكول مثل Tasks «ليست مطلوبة لأي مستوى». تحقّق
من ملاحظات كل إصدار للعثور على الميزة التي تحتاج إليها.

عُد إلى [نظرة عامة على الدرس](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->