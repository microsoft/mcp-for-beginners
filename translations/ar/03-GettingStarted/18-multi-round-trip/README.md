# إدخال المستخدم عبر جولات متعددة

يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اطلب من المستخدم اختيار نمط ملاحظة دون إبقاء طلب الأداة الأصلي
مفتوحًا. يعيد الخادم `input_required`؛ ويحصل العميل على قرار ثم
يعيد المحاولة بمعرّف طلب جديد. تعرض الأداة النص فقط: فهي لا تستدعي
نموذجًا، ولا تحفظ ملفًا، ولا تنفّذ إجراءً في العالم الحقيقي.

## أهداف التعلّم

- أعلن عن دعم استجلاء النماذج في إمكانات العميل بكل طلب.
- تعرّف على `input_required`, `inputRequests`، وعلى `requestState`.
- أعِد الحالة دون تغيير باستخدام `inputResponses` ومعرّف JSON-RPC جديد.
- تعامل مع القبول والرفض والإلغاء والإجابات غير السليمة والحالة منتهية الصلاحية.
- اربط المتابعة بمستدعيها ووسيطاتها دون الادعاء بمنع
  إعادة التشغيل أو اعتبار مدخلات المستخدم تفويضًا.
- ارفض `resultType` الذي لا يتعرّف عليه عميلك بدلًا من اعتباره
  مكتملًا.
- اجمع سرًا باستخدام الاستجلاء بوضع URL: اعرض الوجهة كاملة، واطلب
  الموافقة، ولا تجرِ جلبًا مسبقًا، وأعِد محاولة الطلب الأصلي لمعرفة النتيجة.

## المتطلبات الأساسية

أكمل [درس العميل](../02-client/README.md) و
[الطلبات عديمة الحالة](../17-stateless-core/README.md). اختر تطبيقًا:

| اللغة | بيئة التشغيل | حزمة SDK المثبّتة | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | الحزم المعيارية 2.4.0؛ ومحوّل Node‏ 2.1.2 | [حل TypeScript](solution/typescript/README.md) |
| C# | ‎.NET SDK 10.0.404، `net10.0` | `ModelContextProtocol` وتكامل ASP.NET Core‏ 2.4.1 | [حل# C](solution/dotnet/README.md) |

لا يلزم توفير موارد سحابية أو بيانات اعتماد لنموذج. هذه إصدارات
مستهدفة مثبتة في المستودع، وليست أقدم الإصدارات الداعمة؛ راجع
[جدول الحد الأدنى للإصدارات المدعومة](../../working/mcp-2026-07-28-migration.md#sdk-support).
يتضمن Java عميلًا لوضع URL فقط؛ راجع
[تمرين التكافؤ (Java)](#parity-exercise-java). لم يُطبّق Rust هنا؛
ولا يدل غيابه على وجود قيد في ميزات SDK.

## شغّل التبادل وراقبه

اتبع ملف README الخاص بلغتك. يبدأ العميل خادم STDIO حقيقيًا افتراضيًا.
لتشغيل HTTP، ابدأ الخادم باستخدام `--http`، ثم مرّر
`--url http://127.0.0.1:8018/mcp` إلى العميل.

| المرحلة | السلوك الفعلي |
| --- | --- |
| قبل الإدخال | يستدعي العميل `preview_note` باستخدام `topic: "MCP"` وبيانات وصفية لإمكانات استجلاء النماذج. |
| الإدخال مطلوب | يُكمل الخادم ذلك الطلب باستخدام `resultType: "input_required"`، وهو `style` طلب إدخال تكون طريقته `elicitation/create`وحالة متابعة محمية. |
| قرار المستخدم | يطلب العميل `brief`, `detailed`, `decline`، أو `cancel`؛ ولا يُعد الإدخال غير المعروف موافقة. لا يرسل الخادم أي طلب إلى العميل. |
| إعادة المحاولة | يستدعي العميل الأداة نفسها بالوسيطات ذاتها، ومعرّف JSON-RPC جديد، و `requestState`الدقيق، و `inputResponses.style`. تُرسل كل البيانات الوصفية المطلوبة مجددًا. |
| الإكمال | يتحقق الخادم من الحالة والإجابة، ثم يعيد `resultType: "complete"`. يؤدي القبول `brief` إلى `brief note about MCP`؛ أما الرفض/والإلغاء فيؤديان إلى نتيجة خطأ بلا ملاحظة. |

يعرض Python وTypeScript الاستدعاءين صراحةً. أما C# فيستخدم
معالج الاستجلاء وإعادة المحاولة التلقائية في SDK؛ وتتحقق اختبارات النقل من المعرّف الجديد،
والحالة غير المتغيرة، والوسيطات، واستجابة الإدخال بدلًا من افتراضها.

يؤدي طلب إدخال النموذج دون تلك الإمكانية إلى إرجاع `-32021`. يتحقق Python وC#
من ذلك صراحةً عند كل استدعاء للأداة. ويتحقق مساعد الاستجلاء في TypeScript
عند إعادة طلب الإدخال، بما في ذلك إعادة الطلب بعد غياب إجابة.
ولا يشترط الاستجلاء لإرجاع معاينة مكتملة مسبقًا. وتواصل عملاء
SDK الثلاثة الإعلان عن إمكانية النماذج في محاولات الإعادة.

### تحقّق من `resultType` قبل أن تتصرف

يحدد [البروتوكول الأساسي](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ثلاث قواعد للنتائج:

- يجب أن **تتضمن** النتيجة `resultType`. إن خادمًا يعمل وفق مراجعة 2026-07-28
  ويحذفها يكون قد أرسل نتيجة غير صالحة.
- يجب `resultType` اعتبار القيمة التي لا يتعرف عليها العميل **على أنها** غير صالحة. وتشمل المجموعة المدعومة القيم الأساسية،
  و `complete` ، بالإضافة إلى القيم الواردة في الامتدادات المعلَن عنها عبر
  `input_required`الإمكانات. لا يعلن هذا العميل عن أي منها.
  يجب على
- العملاء **اعتبار غياب** بمثابة `resultType` فقط `complete` للتوافق مع الإصدارات السابقة
  من الخوادم العاملة وفق مراجعات أقدم للبروتوكول، والتي
  لا ترسل هذا الحقل.

ترفض Python SDK نتيجة أداة لا تحتوي على `resultType` في اتصال وفق 2026-07-28،
لكنها تقبل سلسلة غير معروفة مثل `"mystery"`. ويسد عملاء Python
هذه الفجوة بإجراء تحقق `known()` بسيط يرفع خطأً
بدلًا من طباعة نتيجة. `test_result_type.py` ويتحقق ذلك من الحالتين باستخدام
الخادم الحقيقي.

## احمِ حالة المتابعة

> [!WARNING]
> يستخدم وضع HTTP هويتين عامتين لأغراض تعليمية، هما `Bearer local-alice` و
> `Bearer local-bob`. وهما ليستا مصادقة إنتاجية: إذ يمكن لمستخدم محلي آخر
> انتحال أي منهما. تستمع الخوادم على واجهة loopback، وتقيّد Host،
> وترفض ترويسات Origin الخاصة بالمتصفح. لا تكشفها ولا تمرّرها عبر نفق.

يستمد الخادم الهوية عند هذا الحد المحلي، ولا يستمدها مطلقًا من `clientInfo`
أو من وسيط للأداة. ويستخدم STDIO حدود العملية، بينما `local-process`.
تتطلب عمليات النشر الإنتاجية بيانات اعتماد يجري التحقق منها على نحو مستقل،
وتفويضًا لكل استدعاء.

| التطبيق | حماية الحالة |
| --- | --- |
| Python | `RequestStateSecurity` بمفتاح عشوائي محلي للعملية، وانتهاء صلاحية، وربط بطلب SDK، ودالة ردّ تربط الحالة بالمستدعي. |
| TypeScript | `createRequestStateCodec` بمفتاح عشوائي وانتهاء صلاحية؛ وربط المستدعي بالطريقة الموقّعة/إضافةً إلى قيم أداة/المحمية التي يجري التحقق منها عند إعادة المحاولة. الرمز موقّع، **وليس مشفّرًا**. |
| C# | حماية بيانات مؤقتة محدودة الصلاحية في ASP.NET Core؛ يُتحقق عند إعادة المحاولة من المستدعي والطريقة والأداة والموضوع المحمي. ولا تُكتب أي مفاتيح في ملف تعريف المستخدم. |

تنتهي صلاحية الحالة بعد عشر دقائق. تضبط الاختبارات `SAMPLE_STATE_TTL_SECONDS=1` على
لاختبار انتهاء الصلاحية دون انتظار طويل. تفقد كل التطبيقات مفاتيحها عند
إعادة التشغيل. ويتطلب النشر الحقيقي متعدد النسخ مفاتيح مشتركة بأمان،
وحدود هوية متسقة.

أبقِ الرموز مبهمة على العملاء، ولا تضع أسرارًا فيها. فسلامة الرمز
وانتهاء صلاحيته لا يجعلان استخدامه لمرة واحدة. يعيد الاختبار عمدًا
تشغيل متابعة صالحة ويحصل على المعاينة الآمنة نفسها. أما الأداة التي تُجري
تغييرات فتحتاج إلى ضمان عدم تكرار دائم مرتبط بالمستدعي، أو استهلاك nonce ضمن معاملة.
لا يغني التحقق من المدخلات وموافقة المستخدم عن التفويض.

## تحقّق من السلوك

تشغّل كل لغة الاختبارات الخمسة نفسها على خادم SDK حقيقي. وهي تغطي
وسيلتي النقل، وعملاء SDK الفعليين، والإمكانات المعلنة، والقبول،/والرفض،/
والإلغاء، وأنماط التنسيق غير الصالحة، والإجابات المفقودة، والتلاعب، وتغييرات/المستدعي والموضوع،
وانتهاء الصلاحية وإعادة التشغيل الآمن. ويتحقق مسجل HTTP المُمرِّر من
معرّف إعادة المحاولة الجديد للعميل ومن إعادة الحالة كما هي تمامًا. ولا تزود
الاختبارات بإجابات حتمية إلا العميل الذي أُطلق للاختبار؛ أما العميل العادي فينتظر اختيار المستخدم.

استخدم Inspector 2.18.0 في الوضع الحديث لاكتشاف كل خادم وسرد `preview_note`.
أما فحص Inspector 2.17.0 المسجّل فقد شمل **اكتشاف الأدوات**, ولم يشمل إكمال MRTR التفاعلي؛
استخدم عميل SDK أو الاختبارات لإجراء تبادل الإدخال الكامل.

لا تبدأ اختبارات HTTP إلا بعد أن يستجيب الخادم لطلب `server/discover`
حقيقي. يعيد المساعد المشترك `readiness.py` المحاولة مع تأخير متزايد لمدة تصل إلى 20
ثانية، ثم يفشل مع آخر خطأ، لذا لا يتسبب بطء الجهاز في
إخفاق زائف. وتبدأ الخوادم الاستماع قبل طباعة عنوان URL أيضًا.

## اطلب الإدخال في المتصفح دون كشف بيانات الاعتماد

يشبه النموذج الإجابة بصوت مسموع عن سؤال موظف استقبال: يسمع الموظف
إجابتك وينقلها. أما وضع URL فيشبه أن يدلك موظف الاستقبال
على كشك خاص تابع للمصرف. تُدخل رقم PIN في الكشك،
ولا يسمعه موظف الاستقبال أبدًا. وعندما تعود، يسأل الموظف
المصرف مرة أخرى، فيخبره المصرف ما إذا كنت قد أتممت العملية.

في هذا المختبر، موظف الاستقبال هو عميل MCP، والكشك صفحة صغيرة يستضيفها
الخادم على `127.0.0.1`، وطرح السؤال مجددًا هو إعادة لمحاولة استدعاء الأداة
الأصلي. وتحتاج `demo_forecast` الأداة إلى مفتاح API وهمي قبل أن تعيد
توقعات وهمية. ولا يصل المفتاح إلى العميل أو سجلاته أو أي نموذج.
هذا الجزء مطبّق بلغة Python فقط.

### اختر وضع النموذج أو وضع URL

| | وضع النموذج (`preview_note`) | وضع URL (`demo_forecast`) |
| --- | --- | --- |
| يرسل الخادم | `mode: "form"`, `message`، و `requestedSchema` | `mode: "url"`, `message`، و `url`؛ دون حقول |
| يجيب الشخص | في واجهة العميل نفسها | على صفحة الخادم في متصفح |
| يعيد العميل | `accept` مع `content`, `decline`، أو `cancel` | `accept` (الموافقة فقط), `decline`، أو `cancel`؛ دون محتوى |
| من يرى الإجابة | العميل، ثم الخادم | الخادم فقط |
| يُستخدم من أجل | الخيارات غير الحساسة، مثل نمط ملاحظة | كلمات المرور ومفاتيح API ورموز الوصول وبيانات اعتماد الدفع |
| موافقة العميل | `elicitation.form` (كائن فارغ `elicitation` يعني أيضًا اختيار النموذج) | `elicitation.url` |

> [!IMPORTANT]
> يجب على الخوادم **ألا** تستخدم وضع النموذج لطلب كلمات المرور أو مفاتيح API أو رموز
> الوصول أو بيانات اعتماد الدفع، كما **يجب** أن تستخدم وضع URL لهذه البيانات
> ([الاستجلاء: نموذج تفاعل المستخدم](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> لا تضف أبدًا حقل كلمة مرور إلى نموذج، حتى في عرض توضيحي.

### اتبع سير التبادل

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **فعّل الخيار.** يعلن العميل عن
   `{"elicitation": {"form": {}, "url": {}}}` في كل طلب ضمن
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. ويجب على الخوادم **ألا**
   ترسل وضعًا لا يدعمه العميل
   ([الإمكانات](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   من دون `url`، يعيد الخادم الخطأ `-32021` مع
   `data.requiredCapabilities` ولا ينشئ رابطًا. لا يوجد بديل بالنموذج،
   لأن السر لا يمكن استخدامه في وضع النموذج. تعلن Python SDK عن كلا الوضعين
   متى مرّرت أي `elicitation_callback`، لذا `url_client.py` تلغي
   طلبات النموذج التي لا تعرضها.
2. **اربط الطلب دون كشف الهوية.** ينتهي الرابط بمعرّف عشوائي من 32 حرفًا. ولا يحتوي على
   اسم مستخدم أو مدينة أو مفتاح. يحتفظ الخادم بالمالك ووقت انتهاء الصلاحية في
   ذاكرته، ويضع المعرّف نفسه في `requestState`، الذي `MCPServer` يغلّف بحيث لا يستطيع العميل قراءته أو تغييره.
   اطلب الموافقة
3. **يعرض العميل الخادم الذي يطلب الإجراء وسببه،.** وعنوان URL كاملًا والمضيف المميز، إضافةً إلى تحذيرات بشأن Punycode والنص
   قبل
   ، والصفحات غير الآمنة عبر HTTPS. وحده `@`يفتح المتصفح؛ وأي `open` إجابة أخرى تُعد إلغاءً. ولا يجلب العميل عنوان URL أو بياناته الوصفية أبدًا.
   أكمل العملية خارج القناة
4. **لا تقبل الصفحة المفتاح إلا من الشخص نفسه.** الذي بدأ الطلب، ومن المصدر نفسه فقط، ولمرة واحدة فقط.
   أعِد المحاولة لمعرفة النتيجة
5. **تعني «وافقت»، لا «أتممت»..** `accept` يعيد العميل محاولة
   الأداة الأصلية `tools/call` بمعرّف JSON-RPC جديد، و
   الوسيطات نفسها، و `requestState`الدقيق، و `inputResponses.connect`.
   . يتحقق الخادم من مخزونه الخاص. إذا لم تكن الصفحة قد اكتملت،
   يعيد الخادم `input_required` آخر بالرابط نفسه، ولا يعيد العميل
   طلب الموافقة
   ([طلبات وضع URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

أزالت المراجعة 2026-07-28 الحقلين `notifications/elicitation/complete` و
`elicitationId` . يعرف العميل النتيجة بإعادة محاولة
الطلب الأصلي، وتضع الخوادم التي تحتاج إلى ربط المحاولات معرّفها الخاص في
`requestState` ([البند 11 من سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
لا تنتظر إشعارًا بالإكمال.

### تشغيل مختبر وضع URL

في `solution/python`، مع البيئة من
[حل Python](solution/python/README.md) النشط:

```powershell
python -W error url_client.py
```

اكتب `open`. سيفتح متصفحك الافتراضي الصفحة. سجّل الدخول باسم `local-process`,
أدخل مفتاحًا وهميًا مثل `demo-key-12345` (من 8 إلى 64 حرفًا أو رقمًا أو واصلة أو
شرطة سفلية)، ثم اختر **اتصال**. عُد إلى الطرفية واضغط على Enter.
يختلف المنفذ ومعرّف الرابط في كل تشغيل:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

إذا ضغطت على Enter قبل الانتهاء، فسترى سطرًا
`input_required` ثانيًا و `The server says the browser step isn't finished yet.`
شغّل مجددًا واكتب `decline` لترى نتيجة واضحة غير ناجحة:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

استخدم `--no-browser` لطباعة عنوان URL بدلًا من فتح متصفح. بالنسبة إلى HTTP،
شغّل `python -W error url_server.py --http` في طرفية واحدة و
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` في طرفية أخرى.
يرسل العميل `Bearer local-alice`، لذا سجّل الدخول إلى الصفحة باسم `local-alice`.
عمليات تسجيل الدخول التعليمية هذه عامة؛ أما الصفحة الحقيقية فتستخدم تسجيل دخولها الخاص، مثل
جلسة OpenID Connect.

### كيف يلتزم المختبر بقواعد الأمان

جميع القواعد مأخوذة من
[صفحة الاستيضاح](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ما لم يُذكر خلاف ذلك.

| القاعدة | القوة | في هذا المختبر |
| --- | --- | --- |
| إظهار الخادم الذي يطلب المعلومات | العميل **يجب** | تذكر المطالبة اسم الخادم ووسيلة النقل الخاصة به. |
| توفير خيارات واضحة للرفض والإلغاء | العميل **يجب** | `decline` و `cancel` في المطالبة؛ `cancel` أثناء الانتظار. |
| عدم جلب عنوان URL أو بياناته الوصفية مسبقًا | العميل **يجب ألا** | لا يتصل العميل بالصفحة مطلقًا؛ وتحتسب الاختبارات كل طلب إلى الصفحة. |
| عدم فتح عنوان URL دون موافقة صريحة | العميل **يجب ألا** | فقط `open` يفتح المتصفح. |
| إظهار عنوان URL كاملًا قبل الموافقة | العميل **يجب** | `Full URL:` سطر، مع ترميز الأحرف غير ASCII. |
| تمييز النطاق؛ والتحذير من Punycode | العميل **ينبغي** | `Destination: >>> host <<<` والتحذيرات. |
| فتح عنوان URL بحيث لا يستطيع العميل والنموذج رؤية المحتوى أو الإدخال | العميل **يجب** | يفتحه متصفح النظام؛ ولا يقرأ العميل الصفحة مطلقًا. |
| عدم تضمين بيانات المستخدم النهائي أو الوصول المصادق عليه مسبقًا في عنوان URL | الخادم **يجب ألا** | لا يحتوي الرابط إلا على معرّف عشوائي؛ وما زالت الصفحة تتطلب تسجيل الدخول. |
| أن يكون المستخدم الذي يُكمل الخطوة هو نفسه الذي بدأها | الخادم **يجب** | يجب أن يتطابق تسجيل الدخول إلى الصفحة مع هوية المتصل الذي أنشأ الرابط. |
| ربط الاستيضاح بهوية العميل والمستخدم | الخادم **يجب** | الرابط وsealed `requestState` مرتبطان بالمتصل. |
| ألا تمر بيانات الاعتماد عبر العميل؛ وألا يرسلها الخادم إلى العميل | **يجب** ([قسم تدفقات OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | لا تفيد نتيجة الأداة إلا بأن المفتاح بقي على الخادم. |
| معالجة الرفض والإلغاء | الخادم **يجب** | يتخلص الخادم من الرابط ويعيد نتيجة خطأ. |
| استخدام HTTPS خارج بيئة التطوير | الخادم **ينبغي** | يُستخدم HTTP على loopback لهذا المختبر فقط. |

هذه الخيارات للتدريب وليست قواعد بروتوكول: يعمل كل رابط مرة واحدة، و
تنتهي صلاحيته مع حالة الطلب بعد عشر دقائق، وتتحقق الصفحة من `Host`
و `Origin` وترسل `no-store` وسياسة أمان محتوى تقييدية.
يتصل وضع URL بخدمة تابعة لجهة خارجية؛ وليس تسجيل دخول إلى خادم MCP.
يجب على الخوادم **ألا** تعتمد على وضع URL لتفويض المستخدمين لنفسها.

### التحقق من وضع URL

في `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

توقّع `Ran 27 tests` و `OK`. تجيب الاختبارات نيابةً عن الشخص عبر استدعاءات
راجعة مُحقنة، وتعمل كأنها المتصفح باستخدام عميل HTTP محلي، لذا لا يُفتح
أي متصفح حقيقي.

| ما الذي تم إثباته | الاختبارات في `test_url_mode.py` ما لم يُذكر خلاف ذلك |
| --- | --- |
| تفعيل اختياري محلي | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| الوجهة الدقيقة والموافقة | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| عدم الجلب المسبق | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| ارتباط غامض | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| بقاء السر خارج العميل | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| إعادة المحاولة للحصول على النتيجة؛ دون `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| نموذج مقابل URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| الرفض نتيجة واضحة غير ناجحة | `test_decline_discards_the_link_and_a_replay_starts_over` |
| المستخدم نفسه يبدأ وينهي | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| غير معروف `resultType` غير صالح | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### تمرين التكافؤ (Java)

انقل عميل وضع URL إلى واجهة SDK الحديثة لـ Java
(`io.modelcontextprotocol.modern`). توجد إجابة محلولة في
[عميل وضع URL لـ Java](solution/java/README.md). إنه عميل فقط؛ ويتصل
بـ Python `url_server.py`.

1. أعلن عن `elicitation.url` في إمكانات العميل لكل طلب.
2. عندما تعيد أداة `input_required` مع طلب وضع URL، اطبع
   اسم الخادم وعنوان URL الكامل والمضيف، ثم اقرأ `open`, `decline`أو
   `cancel`.
3. افتح عنوان URL فقط بعد `open`، باستخدام `java.awt.Desktop.browse` أو عن طريق
   طباعته. لا ترسل أي طلب HTTP إليه من العميل.
4. أعِد محاولة الطلب الأصلي `tools/call` بمعرّف طلب جديد، وبـ
   الوسيطات نفسها، و `requestState`الدقيق، و `inputResponses.connect`.
5. ارفض أي `resultType` بخلاف `complete` أو `input_required`.
6. وجّهه إلى `url_server.py --http` وتحقق من أنه يطبع السطرين نفسيهما
   `complete:` و `error: decline:` مثل عميل Python.

تتضمن الإجابة المحلولة 4 اختبارات JUnit، و `parity_check.py` تشغّل 6 سيناريوهات
تقارن نصوص Java وPython سطرًا بسطر. وتبقى فجوة واحدة:
يقبل Java SDK 2.2.0 نتيجةً لا تتضمن `resultType` بوصفها `complete`، حتى من خادم
2026-07-28، ويسجل اختبار التكافؤ ذلك. إن فتح متصفح حقيقي
**غير متحقق منه**; تستخدم الفحوصات الآلية `--no-browser`.

## ما الذي يحل هذا محله

يستخدم الاستيضاح الحالي
[نمط MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
ولا يحوّل حمولات Sampling أو Roots المهملة إلى واجهات API موصى بها.
لتوليد النماذج، استخدم
[عملاء المزوّد المباشرين](../03-llm-client/README.md) أو
[استدعِ نموذجًا مباشرةً (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
للسياق، استخدم [وسائط المستندات المدرجة في قائمة السماح](../17-stateless-core/README.md).
راجع [حيث نُقل الدرس 3.14](../14-sampling/README.md) و
[السجل المهمل](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## مصدر المعلومات

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  و `src/mcp/server/mcpserver/tools/base.py`;
  [دليل MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  و `packages/server/src/server/requestStateCodec.ts`
  ([المصدر](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  و `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([المصدر](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- يستخدم وضع URL الأنواع `mcp==2.3.0` المثبتة `ElicitRequestURLParams` و
  `InputRequiredResult` (`mcp_types/_types.py`). تأتي قدرة العميل على التحديد
  من `ClientSession` (`mcp/client/session.py`)، الذي يعرّف نمطي النموذج وURL معًا كلما تم تعيين
  وضع `elicitation_callback` .
- المواصفات: [الاستيضاح](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [طلبات الذهاب والإياب المتعددة (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` القواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  و [سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

ترد عمليات التشغيل المسجلة والقيود في [تقرير الترحيل](../../working/mcp-2026-07-28-migration.md).
عُد إلى [مسار تعلم الوحدة](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->