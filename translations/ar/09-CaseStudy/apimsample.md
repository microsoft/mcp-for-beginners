# دراسة حالة: إتاحة واجهة REST API في API Management كخادم MCP

يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متوسط. **المدة:** 20–40 دقيقة، باستثناء إعداد الحساب و
توفير الموارد السحابية. أكمل [دراسة الحالة التوثيقية](./docs-mcp/README.md)
وراجع [الأمان](../02-Security/README.md) أولاً. يتطلب التمرين المجاني
أدناه سيناريو المثال فقط؛ أما الجولة الاختيارية في المدخل
فتتطلب اشتراكاً في Azure، ومثيلاً لـ API Management، وواجهة REST
API مستوردة، وVS Code، وإمكانية الوصول إلى Copilot. قد تترتب رسوم على موارد Azure.

نقطة نهاية API هي عنوان لعملية. وتقع البوابة أمام
واجهة API وتطبّق القواعد المُعدّة على الطلبات. ويمكن لرمز ويب JSON (JWT) أن يحمل
مطالبات تُستخدم للتخويل؛ ويضع حد المعدل سقفاً لعدد الطلبات خلال فترة زمنية.

## أهداف التعلّم

- اشرح كيف تتحول عملية API إلى أداة MCP عبر بوابة.
- اختر عملية للقراءة فقط وحدد احتياجاتها من الوصول وحد المعدل.

تضع Azure API Management بوابة أمام واجهات API. وبحسب
الإعدادات، يمكنها التحقق من بيانات الاعتماد، والحد من معدلات الطلبات، وتوجيه
الطلبات إلى نقاط نهاية الواجهة الخلفية. كما توفر إمكانات
[بوابة الذكاء الاصطناعي](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## لماذا MCP وAzure API Management؟

يمكن لأداة MCP استخدام عملية API موجودة. وتتيح API Management عمليات محددة
عبر خادم MCP، مع تطبيق سياسات البوابة التي تضبطها.

## نظرة عامة

تستكشف دراسة الحالة هذه كيفية إتاحة عمليات API محددة كأدوات MCP.

يتبع سير العمل الاختياري في المدخل
[إرشادات API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
يجب اختبار دعم عملية النشر للمراجعة المستهدفة بشكل منفصل.
للتحقق من دعم MCP 2026-07-28 لنقطة نهاية Streamable HTTP،
استخدم عميلاً من SDK حديثاً وصارماً
لنقل `server/discover`وفحص `supportedVersions`واختبار
`tools/list` وواجهة للقراءة فقط `tools/call`. أما
[عميل التوثيق](./docs-mcp/solution/python/README.md) فيعرض
حدود الاكتشاف؛ كما يتطلب نشر APIM إعداد المصادقة الخاص به.

## الميزات الرئيسية

- حدد العمليات التي ستُتاح كأدوات.
- اضبط سياسات لهذه العمليات، مثل تحديد معدل الطلبات.

## التدرّب دون نشر

تخيّل واجهة API تتضمن `GET /orders/{id}` و `DELETE /orders/{id}`. اختر العملية
للقراءة فقط `GET` لتكون أول أداة. دوّن رقم الطلب المطلوب،
والإذن المطلوب للمتصل، وما ينبغي أن يحدث عندما يكون الطلب
غير موجود. يحمي تحديد المعدل السعة، لكنه لا يمنح صلاحية الوصول؛ فلا
تُتح العملية الخاصة بالحذف دون حاجة عمل وموافقة صريحتين.

## اختياري: استيراد واجهة API

إذا لم تتضمن نسخة API Management لديك واجهة API، فاتبع
[استيراد واجهة API للجهة الخلفية ونشرها](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## اختياري: إتاحة واجهة API كخادم MCP

لإتاحة نقاط نهاية واجهة API، اتبع الخطوات التالية:

1. انتقل إلى مدخل Azure والعنوان التالي <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
انتقل إلى مثيل API Management لديك.

1. في القائمة اليمنى، حدد APIs > MCP Servers > + Create new MCP Server.

1. في API، حدد واجهة REST API لإتاحتها كخادم MCP.

1. حدد عملية أو أكثر من عمليات API لإتاحتها كأدوات. يمكنك تحديد جميع العمليات أو عمليات معينة فقط.

    ![حدد الأساليب المراد إتاحتها](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. حدد **إنشاء**.

1. انتقل إلى خيار القائمة **APIs** و **MCP Servers**, من المفترض أن ترى ما يلي:

    ![عرض خادم MCP في الجزء الرئيسي](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    تم إنشاء خادم MCP وإتاحة عمليات API كأدوات. يظهر خادم MCP في جزء MCP Servers. ويعرض عمود URL نقطة نهاية خادم MCP التي يمكنك استدعاؤها للاختبار أو ضمن تطبيق عميل.

## اختياري: إعداد السياسات

السياسات قواعد XML تُطبّق على الطلبات. يحد المثال التالي من الاتصالات
بحسب عنوان IP للعميل. ولا يغني تحديد معدل الطلبات عن المصادقة أو التخويل.

إليك كيفية إعداد سياسة لتحديد معدل الطلبات على خادم MCP:

1. في المدخل، ضمن APIs، حدد **MCP Servers**.

1. حدد خادم MCP الذي أنشأته.

1. في القائمة اليمنى، ضمن MCP، حدد **Policies**.

1. في محرر السياسات، أضف السياسات التي تريد تطبيقها على أدوات خادم MCP أو حررها. تُعرّف السياسات بتنسيق XML. مثلاً، يمكنك إضافة سياسة للحد من الاتصالات بأدوات خادم MCP (في هذا المثال، 5 اتصالات كل 30 ثانية لكل عنوان IP للعميل). إليك XML الذي سيؤدي إلى تحديد معدل الطلبات:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    إليك صورة لمحرر السياسات:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## جرّب ذلك

لنتأكد من أن خادم MCP يعمل كما هو مقصود.

> [!NOTE]
> تتيح Azure API Management هذا الخادم حالياً عبر نقطة نهاية
> HTTP `/mcp` . أما وسيلة النقل الأقدم HTTP+SSE `/sse` فقد أصبحت مهملة، وينبغي
> استخدامها مع العملاء القديمة فقط.

تطبيق المضيف هو VS Code مع GitHub Copilot؛ إذ ينشئ عميل MCP
لكل خادم مُعدّ. للإعداد الأصلي، استخدم **MCP: Add Server** واحفظ
الخادم في **Copilot Global** أو، عند توفر الخيار، في جذر مساحة العمل `.mcp.json`.
تستخدم وجهات الإعداد الأصلية هذه `mcpServers` مخطط:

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
يستخدم `servers` مخطط أداة Local القديمة المهملة. راجع
[دليل إعداد MCP في VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
للاطلاع على الوجهات الحالية وتفاصيل التوافق.

إذا كان منتج APIM يتطلب مفتاح اشتراك، فاضبط
**Ocp-Apim-Subscription-Key**. آلية الوصول الخاصة بـ APIM هذه ليست
رمز حامل OAuth. أدخل المفتاح دون `Bearer` بادئة، ولا تحفظه
في ملف إعداد مشترك. يمكن للإعداد الأصلي أن يشير إلى متغير
بيئة:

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

اضبط `APIM_KEY` في البيئة المتاحة لمضيف Copilot. بالنسبة إلى
نشر MCP المحمي بـ OAuth، اتبع
[إرشادات أمان MCP في APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
و [مواصفة تخويل MCP الحالية](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
فمفتاح الاشتراك ليس بديلاً عن تخويل المستخدم.

تعرض لقطات شاشة APIM المرتبطة إعداداً سابقاً يديره المحرر، وقد لا
تطابق واجهة Copilot الحالية. لم تُختبر خطوات واجهة VS Code ونقطة النهاية
البعيدة في هذا الدرس.

### استخدم وضع Agent

بعد إضافة الخادم عبر وجهة Copilot أصلية، افتح وضع Agent
وتحقق من ظهور أدواته. قد تختلف واجهة المستخدم الحالية عن
لقطات الشاشة المرتبطة التي تعرض تدفق إعداد أقدم.

من المفترض أن تظهر أيقونة Tools كما يلي، وتُعرض فيها الأدوات المتاحة من خادمك:

![الأدوات من الخادم](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. انقر أيقونة الأدوات، ومن المفترض أن ترى قائمة بالأدوات كما يلي:

    ![الأدوات](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. أدخل مطالبة في المحادثة لاستدعاء الأداة. مثلاً، إذا اخترت أداة للحصول على معلومات عن طلب، فيمكنك أن تسأل الوكيل عن طلب. إليك مثالاً على مطالبة:

    ```text
    get information from order 2
    ```

    ستظهر لك الآن أيقونة أدوات تطلب منك المتابعة لاستدعاء أداة. حدد المتابعة لتشغيل الأداة؛ ومن المفترض أن ترى الآن مخرجات كما يلي:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## التحقق واستكشاف الأخطاء وإصلاحها

بالنسبة إلى أداة طلب للقراءة فقط، توقّع استجابة بشأن طلب يحق للمتصل
قراءته، أو رسالة خطأ صريحة إذا لم يكن موجوداً. تعتمد الاستجابة الدقيقة
على الواجهة الخلفية؛ وليس مضموناً أن يكون رقم الطلب الوارد في المثال موجوداً.
إذا لم يظهر الخادم في VS Code، فتحقق من عنوان URL والإعدادات بالرجوع إلى
[دليل إعداد MCP في VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
إذا رُفض الطلب، فتحقق من اشتراك APIM وسياسة التخويل؛
ولا تلصق المفاتيح مطلقاً في ملفات خاضعة للتحكم بالمصدر. وإذا فشل الاكتشاف، فتحقق من
إصدار البروتوكول الذي تدعمه البوابة المنشورة بدلاً من افتراض أن نقطة نهاية HTTP
محدّثة.

## الملخص

تتيح البوابة عمليات API محددة كأدوات وتطبّق السياسات
المُعدة. ويُعد تحديد الأدوات والتخويل وتحديد معدل الطلبات قرارات منفصلة.
أزل أي موارد أُنشئت لهذا التمرين عند عدم الحاجة إليها، وفقاً
لسياسات مؤسستك بشأن التنظيف والاحتفاظ.


## المراجع

إليك ما يمكنك الاطلاع عليه لمعرفة المزيد:

- [برنامج تعليمي حول Azure API Management وMCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [مثال Python: تأمين خوادم MCP البعيدة باستخدام Azure API Management (تجريبي)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [مختبر تخويل عميل MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [استخدم ملحق Azure API Management لـ VS Code لاستيراد واجهات API وإدارتها](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [تسجيل خوادم MCP البعيدة واكتشافها في Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [بوابة الذكاء الاصطناعي](https://github.com/Azure-Samples/AI-Gateway) مستودع رائع يعرض العديد من إمكانات الذكاء الاصطناعي باستخدام Azure API Management
- [ورش عمل بوابة الذكاء الاصطناعي](https://azure-samples.github.io/AI-Gateway/)  تتضمن ورش عمل تستخدم مدخل Azure، وهي طريقة رائعة لبدء تقييم إمكانات الذكاء الاصطناعي.

## ما الخطوة التالية؟

- دراسة الحالة الاختيارية السابقة: [Azure DevOps وYouTube](./UpdateADOItemsFromYT.md)
- دراسة الحالة الاختيارية التالية: [النشر على وسائل التواصل الاجتماعي](./publora-social-publishing.md)
- العودة إلى: [نظرة عامة على دراسات الحالة](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->