# دراسة حالة: إتاحة REST API في إدارة واجهات API كخادم MCP

يستهدف هذا الدرس [مواصفات MCP‏ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متوسط. **المدة:** 20–40 دقيقة، باستثناء إعداد الحساب و
تهيئة الموارد السحابية. أكمل [دراسة الحالة التوثيقية](./docs-mcp/README.md)
وراجع [الأمان](../02-Security/README.md) أولًا. لا يتطلب التمرين المجاني
أدناه سوى سيناريو المثال؛ أما الجولة الاختيارية في المدخل
فتتطلب اشتراكًا في Azure ومثيلًا لإدارة واجهات API وواجهة REST API مستوردة
وVS Code وإمكانية الوصول إلى Copilot. قد تترتب رسوم على موارد Azure.

نقطة نهاية API هي عنوان لعملية. وتقع البوابة أمام
واجهة API وتطبّق القواعد المهيأة على الطلبات. ويمكن أن يحمل رمز ويب JSON (JWT) مطالبات
تُستخدم للتخويل؛ ويحدّ حدّ المعدل من عدد الطلبات خلال فترة زمنية.

## أهداف التعلّم

- شرح كيفية تحويل عملية API إلى أداة MCP عبر بوابة.
- اختيار عملية للقراءة فقط وتحديد متطلبات الوصول إليها وحدود معدلها.

تضع إدارة واجهات API في Azure بوابة أمام واجهات API. وبحسب
تهيئتك، يمكنها التحقق من بيانات الاعتماد، والحد من معدلات الطلبات، وتوجيه
الطلبات إلى نقاط النهاية الخلفية. كما توفر
[إمكانات بوابة الذكاء الاصطناعي](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## لماذا MCP + إدارة واجهات API في Azure؟

يمكن لأداة MCP استخدام عملية API موجودة. وتتيح إدارة واجهات API عمليات محددة
عبر خادم MCP، مع تطبيق سياسات البوابة التي تهيئها.

## نظرة عامة

تستكشف دراسة الحالة هذه كيفية إتاحة عمليات API محددة كأدوات MCP.

يتبع سير العمل الاختياري في المدخل
[تعليمات إدارة واجهات API](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
يجب اختبار دعم عملية النشر للمراجعة المستهدفة بشكل منفصل.
للتحقق من دعم نقطة نهاية HTTP القابلة للبث لمواصفات MCP‏ 2026-07-28،
استخدم عميل SDK حديثًا وصارمًا
لإرسال `server/discover`، وفحص `supportedVersions`، واختبار
`tools/list` وعملية للقراءة فقط `tools/call`. أما
[عميل التوثيق](./docs-mcp/solution/python/README.md) فيوضح
حدود الاستكشاف؛ كما يتطلب نشر APIM إعداد المصادقة الخاص به.

## الميزات الرئيسية

- حدد العمليات التي ستُتاح كأدوات.
- هيّئ السياسات، مثل حدّ المعدل، لتلك العمليات.

## تدرّب دون نشر

تخيّل واجهة API تتضمن `GET /orders/{id}` و `DELETE /orders/{id}`. اختر العملية
للقراءة فقط `GET` لتكون أول أداة. دوّن رقم الطلب المطلوب،
والإذن المطلوب من المتصل، وما ينبغي أن يحدث إذا كان الطلب
غير موجود. يحمي حدّ المعدل السعة، لكنه لا يمنح صلاحية الوصول؛ فلا
تُتح عملية الحذف دون حاجة عمل وموافقة صريحتين.

## اختياري: استيراد واجهة API

إذا لم يتضمن مثيل إدارة واجهات API لديك واجهة API، فاتبع
[استيراد واجهة API خلفية ونشرها](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## اختياري: إتاحة واجهة API كخادم MCP

لإتاحة نقاط نهاية واجهة API، اتبع الخطوات التالية:

1. انتقل إلى مدخل Azure والعنوان التالي <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
انتقل إلى مثيل إدارة واجهات API لديك.

1. من القائمة اليمنى، حدد واجهات API > خوادم MCP > + إنشاء خادم MCP جديد.

1. ضمن واجهة API، حدد واجهة REST API لإتاحتها كخادم MCP.

1. حدد عملية واحدة أو أكثر من عمليات واجهة API لإتاحتها كأدوات. يمكنك تحديد جميع العمليات أو عمليات بعينها فقط.

    ![حدد الأساليب المراد إتاحتها](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. حدد **إنشاء**.

1. انتقل إلى خيار القائمة **واجهات API** و **خوادم MCP**, ينبغي أن ترى ما يلي:

    ![عرض خادم MCP في الجزء الرئيسي](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    تم إنشاء خادم MCP وإتاحة عمليات واجهة API كأدوات. يظهر خادم MCP في جزء خوادم MCP. ويعرض عمود URL نقطة نهاية خادم MCP التي يمكنك استدعاؤها للاختبار أو استخدامها ضمن تطبيق عميل.

## اختياري: تهيئة السياسات

السياسات قواعد XML تُطبّق على الطلبات. يحدّ المثال التالي من عدد الاستدعاءات
بحسب عنوان IP للعميل. ولا يغني حدّ المعدل عن المصادقة أو التخويل.

إليك كيفية إعداد سياسة لتحديد معدل خادم MCP:

1. في المدخل، ضمن واجهات API، حدد **خوادم MCP**.

1. حدد خادم MCP الذي أنشأته.

1. من القائمة اليمنى، ضمن MCP، حدد **السياسات**.

1. في محرر السياسات، أضف أو حرّر السياسات التي تريد تطبيقها على أدوات خادم MCP. تُعرّف السياسات بتنسيق XML. على سبيل المثال، يمكنك إضافة سياسة للحد من الاستدعاءات إلى أدوات خادم MCP (في هذا المثال، 5 استدعاءات لكل عنوان IP للعميل خلال 30 ثانية). إليك XML الذي سيُطبّق حدًا للمعدل:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    إليك صورة لمحرر السياسات:

    ![محرر السياسات](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## جرّب بنفسك

لنتأكد من أن خادم MCP يعمل كما هو مقصود.

> [!NOTE]
> تتيح إدارة واجهات API في Azure حاليًا هذا الخادم عبر نقطة نهاية
> HTTP `/mcp` . أما نقل HTTP+SSE الأقدم `/sse` فقد أُهمل، وينبغي
> استخدامه مع العملاء القديمة فقط.

تطبيق الاستضافة هو VS Code مع GitHub Copilot؛ إذ ينشئ عميل MCP
لكل خادم مهيأ. للإعداد الأصلي، استخدم **MCP: Add Server** واحفظ
الخادم في **Copilot Global** أو، عند توفر الخيار، في جذر مساحة العمل `.mcp.json`.
تستخدم هذه الوجهات الأصلية `mcpServers` المخطط:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

لا تستخدم `.vscode/mcp.json` لإعداد Copilot جديد. فهذا الملف الذي يديره المحرر
يستخدم `servers` مخطط مشغّل Local المهمل. راجع
[دليل تهيئة MCP في VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
للاطلاع على الوجهات الحالية وتفاصيل التوافق.

إذا كان منتج APIM يتطلب مفتاح اشتراك، فقم بتهيئة
**Ocp-Apim-Subscription-Key**. آلية الوصول الخاصة بـ APIM هذه ليست
رمز حامل OAuth. قدّم المفتاح دون `Bearer` بادئة، ولا تخزّنه
في ملف تهيئة مشترك. يمكن للتهيئة الأصلية الإشارة إلى
متغير بيئة:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

عيّن `APIM_KEY` في البيئة المتاحة لمضيف Copilot. أما إذا كان نشر MCP
محميًا بـ OAuth، فاتبع
[إرشادات أمان MCP في APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
و [المواصفات الحالية لتخويل MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
فمفتاح الاشتراك لا يحل محل تخويل المستخدم.

تعرض لقطات شاشة APIM المرتبطة إعدادًا سابقًا مُدارًا بواسطة المحرر، وقد لا
تتطابق مع واجهة Copilot الحالية. لم تُختبر خطوات واجهة VS Code ونقطة النهاية
البعيدة في هذا الدرس.

### استخدام وضع Agent

بعد إضافة الخادم عبر وجهة Copilot أصلية، افتح وضع Agent
وتحقق مما إذا كانت أدواته مدرجة. قد تختلف واجهة المستخدم الحالية عن لقطات الشاشة
المرتبطة، التي تعرض تدفق إعداد سابقًا.

ينبغي أن يظهر رمز الأدوات كما يلي، حيث تُدرج الأدوات التي يتيحها خادمك:

![الأدوات من الخادم](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. انقر على رمز الأدوات، وينبغي أن تظهر لك قائمة بالأدوات كما يلي:

    ![الأدوات](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. أدخل مطالبة في الدردشة لاستدعاء الأداة. على سبيل المثال، إذا اخترت أداة للحصول على معلومات عن طلب، فيمكنك سؤال الوكيل عن طلب. إليك مثال على مطالبة:

    ```text
    get information from order 2
    ```

    سيظهر لك الآن رمز للأدوات يطلب منك المتابعة باستدعاء أداة. اختر المتابعة لتشغيل الأداة، ومن المفترض أن ترى الآن مخرجات كما يلي:

    ![النتيجة من المطالبة](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **ما تراه أعلاه يعتمد على الأدوات التي أعددتها، لكن الفكرة هي أن تحصل على استجابة نصية مثل المعروضة أعلاه**

## التحقق واستكشاف الأخطاء وإصلاحها

بالنسبة إلى أداة طلبات للقراءة فقط، توقّع استجابة لطلب يُصرَّح للمتصل
بقراءته، أو خطأً صريحًا إذا لم يكن موجودًا. تعتمد الاستجابة الدقيقة
على النظام الخلفي؛ وليس مضمونًا أن يكون معرّف الطلب في المثال موجودًا.
إذا لم يظهر الخادم في VS Code، فتحقق من عنوان URL والتكوين وفقًا لـ
[دليل تكوين MCP في VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
بالنسبة إلى طلب مرفوض، تحقق من اشتراك APIM وسياسة التفويض؛
ولا تلصق المفاتيح مطلقًا في ملفات خاضعة للتحكم بالمصدر. إذا فشل الاكتشاف، فتحقق من
إصدار البروتوكول الذي تدعمه البوابة المنشورة بدلًا من افتراض أن نقطة نهاية HTTP
حديثة.

## الملخص

تعرض البوابة عمليات API محددة على شكل أدوات وتطبّق
السياسات المُعدّة. الاختيار والتفويض وتحديد المعدل قرارات منفصلة.
أزل أي موارد أُنشئت لهذا التمرين عند عدم الحاجة إليها، مع اتباع
سياسات مؤسستك للتنظيف والاحتفاظ.


## المراجع

إليك طرقًا لمعرفة المزيد:

- [برنامج تعليمي حول Azure API Management وMCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [مثال Python: تأمين خوادم MCP البعيدة باستخدام Azure API Management (تجريبي)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [مختبر تفويض عميل MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [استخدام ملحق Azure API Management لـ VS Code لاستيراد واجهات API وإدارتها](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [تسجيل خوادم MCP البعيدة واكتشافها في Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [بوابة الذكاء الاصطناعي](https://github.com/Azure-Samples/AI-Gateway) مستودع رائع يعرض العديد من إمكانات الذكاء الاصطناعي باستخدام Azure API Management
- [ورش عمل بوابة الذكاء الاصطناعي](https://azure-samples.github.io/AI-Gateway/)  تتضمن ورش عمل تستخدم Azure Portal، وهي طريقة رائعة لبدء تقييم إمكانات الذكاء الاصطناعي.

## ما التالي

- الحالة الاختيارية السابقة: [Azure DevOps وYouTube](./UpdateADOItemsFromYT.md)
- الحالة الاختيارية التالية: [النشر على وسائل التواصل الاجتماعي](./publora-social-publishing.md)
- العودة إلى: [نظرة عامة على دراسات الحالة](./README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->