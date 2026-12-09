# إدخال المستخدم عبر جولات متعددة

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اطلب من المستخدم اختيار نمط للملاحظة دون إبقاء طلب الأداة الأصلي
مفتوحًا. يعيد الخادم `input_required`؛ ويحصل العميل على قرار و
يعيد المحاولة بمعرّف طلب جديد. تكتفي الأداة بمعاينة النص: فهي لا تستدعي
نموذجًا، ولا تحفظ ملفًا، ولا تنفذ إجراءً في العالم الحقيقي.

## أهداف التعلم

- الإعلان عن إمكانية استنباط المدخلات بالنماذج ضمن إمكانات العميل في كل طلب.
- التعرّف على `input_required`, `inputRequests`، و `requestState`.
- إعادة الحالة دون تغيير باستخدام `inputResponses` ومعرّف JSON-RPC جديد.
- التعامل مع القبول والرفض والإلغاء والإجابات غير الصحيحة والحالة المنتهية الصلاحية.
- ربط المتابعة بمستدعيها ووسائطها دون الادعاء بمنع
  إعادة التشغيل أو اعتبار إدخال المستخدم تفويضًا.
- رفض `resultType` الذي لا يتعرف عليه العميل بدلًا من اعتباره
  مكتملًا.
- جمع سر باستخدام استنباط المدخلات بنمط URL: اعرض الوجهة الدقيقة، واطلب
  الموافقة، ولا تجلب مسبقًا أبدًا، وأعد محاولة الطلب الأصلي لمعرفة النتيجة.

## المتطلبات الأساسية

أكمل [درس العميل](../02-client/README.md) و
[الطلبات عديمة الحالة](../17-stateless-core/README.md). اختر تنفيذًا:

| اللغة | بيئة التشغيل | إصدار SDK المثبّت | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | الحزم المعيارية 2.4.0؛ محوّل Node 2.1.2 | [حل TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404، و `net10.0` | `ModelContextProtocol` وتكامل ASP.NET Core 2.4.1 | [C# الحل](solution/dotnet/README.md) |

لا يلزم أي موارد سحابية أو بيانات اعتماد لنموذج. هذه هي الإصدارات المستهدفة
المثبّتة للمستودع، وليست أقدم الإصدارات الداعمة؛ راجع
[جدول الحد الأدنى للدعم](../../working/mcp-2026-07-28-migration.md#sdk-support).
لا تتوفر في Java إلا عميل بنمط URL؛ راجع
[تمرين التكافؤ (Java)](#parity-exercise-java). لم يُنفّذ Rust هنا؛
وغيابه ليس دليلًا على وجود قيود في ميزات SDK.

## تشغيل التبادل وملاحظته

اتبع ملف README الخاص بلغتك. يبدأ العميل خادم STDIO حقيقيًا افتراضيًا.
بالنسبة إلى HTTP، ابدأ الخادم باستخدام `--http`، ثم مرّر
`--url http://127.0.0.1:8018/mcp` إلى العميل.

| المرحلة | السلوك الفعلي |
| --- | --- |
| قبل الإدخال | يستدعي العميل `preview_note` باستخدام `topic: "MCP"` وبيانات وصفية لإمكانية استنباط المدخلات بالنماذج. |
| الإدخال مطلوب | يكمل الخادم ذلك الطلب بإرجاع `resultType: "input_required"`، وهو طلب `style` إدخال تكون طريقته `elicitation/create`، وحالة متابعة محمية. |
| قرار المستخدم | يطلب العميل `brief`, `detailed`, `decline`، أو `cancel`. لا يُعد الإدخال غير المعروف موافقة. ولا يُرسل طلب من الخادم إلى العميل تلقائيًا. |
| إعادة المحاولة | يستدعي العميل الأداة نفسها بالوسائط نفسها، ومعرّف JSON-RPC جديد، و `requestState`الدقيق، و `inputResponses.style`. تُرسل جميع البيانات الوصفية المطلوبة مجددًا. |
| الإكمال | يتحقق الخادم من الحالة والإجابة، ثم يعيد `resultType: "complete"`. يؤدي قبول `brief` إلى إنتاج `brief note about MCP`؛ بينما يؤدي الرفض/الإلغاء إلى نتيجة خطأ بلا ملاحظة. |

يعرض Python وTypeScript الاستدعاءين صراحةً. ويستخدم C# معالج استنباط المدخلات في SDK الخاص به
وإعادة المحاولة التلقائية؛ وتتحقق اختبارات الاتصال من المعرّف الجديد،
والحالة والوسائط التي لم تتغير، واستجابة الإدخال بدلًا من افتراض صحتها.

يؤدي طلب إدخال نموذج دون هذه الإمكانية إلى إرجاع `-32021`. يتحقق Python وC#
من ذلك صراحةً في كل استدعاء للأداة. أما مساعد استنباط المدخلات في TypeScript فيتحقق
عند إرجاع طلب إدخال، بما في ذلك إعادة المطالبة بعد إجابة مفقودة.
ولا يشترط استنباط المدخلات لإرجاع معاينة مكتملة بالفعل. وتواصل عملاء
SDK الثلاثة الإعلان عن إمكانية النماذج عند إعادة المحاولة.

### تحقق من `resultType` قبل أن تتصرف

يحدد [البروتوكول الأساسي](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ثلاث قواعد للنتائج:

- النتيجة **يجب** أن تتضمن `resultType`. إذا أغفل خادم يستخدم المراجعة 2026-07-28
  هذا الحقل، فقد أرسل نتيجة غير صالحة.
- قيمة `resultType` لا يتعرف عليها العميل **يجب** اعتبارها
  غير صالحة. تشمل المجموعة المدعومة القيم الأساسية، `complete` و
  `input_required`، بالإضافة إلى قيم الامتدادات المُعلن عنها عبر
  الإمكانات. لا يعلن هذا العميل عن أي منها.
- العملاء **يجب** أن يعاملوا غياب `resultType` على أنه `complete` فقط من أجل
  التوافق مع الإصدارات السابقة للخوادم التي تستخدم مراجعات بروتوكول أقدم، والتي
  لا ترسل الحقل.

يرفض Python SDK نتيجة الأداة التي تفتقر إلى `resultType` على اتصال يستخدم المراجعة 2026-07-28،
لكنه يقبل سلسلة نصية غير معروفة مثل `"mystery"`. وتعالج عملاء Python
هذه الفجوة بفحص صغير لـ `known()` يُصدر خطأ
بدلًا من طباعة نتيجة. ويثبت `test_result_type.py` كلتا الحالتين مقابل
الخادم الحقيقي.

## حماية حالة المتابعة

> [!WARNING]
> يستخدم نمط HTTP هويات تعليمية عامة `Bearer local-alice` و
> `Bearer local-bob`. وهي ليست مصادقة صالحة للإنتاج: يمكن لمستخدم محلي آخر
> انتحال أي منهما. ترتبط المستمعات بواجهة الاسترجاع، وتقيّد Host،
> وترفض ترويسات Origin الخاصة بالمتصفح. لا تعرّضها أو تمررها عبر نفق.

يستمد الخادم الهوية عند هذه الحدود المحلية، وليس أبدًا من `clientInfo`
أو من وسيط أداة. يستخدم STDIO حدود العملية و `local-process`.
تحتاج عمليات النشر الإنتاجية إلى بيانات اعتماد يتم التحقق منها بشكل مستقل وتفويض
لكل استدعاء.

| التنفيذ | حماية الحالة |
| --- | --- |
| Python | `RequestStateSecurity` بمفتاح عشوائي محلي للعملية، وانتهاء صلاحية، وربط بطلب SDK، ودالة رد نداء لربط المستدعي. |
| TypeScript | `createRequestStateCodec` بمفتاح عشوائي وانتهاء صلاحية؛ وتُفحص قيم الطريقة/وربط المستدعي الموقّعة وقيم الأداة/والموضوع المحمية عند إعادة المحاولة. الرمز موقّع، **وليس مشفّرًا**. |
| C# | حماية بيانات مؤقتة ومحددة المدة من ASP.NET Core؛ ويُتحقق من المستدعي والطريقة والأداة والموضوع المحمية عند إعادة المحاولة. لا تُكتب أي مفاتيح في ملف تعريف المستخدم. |

تنتهي صلاحية الحالة بعد عشر دقائق. تضبط الاختبارات `SAMPLE_STATE_TTL_SECONDS=1` على
لاختبار انتهاء الصلاحية دون انتظار طويل. تفقد جميع التطبيقات مفاتيحها عند
إعادة التشغيل. يحتاج النشر الفعلي متعدد المثيلات إلى مفاتيح مشتركة بأمان وحدود
هوية متسقة.

أبقِ الرموز معتمة بالنسبة إلى العملاء ولا تضع أسرارًا فيها. لا تجعل سلامة الرمز
وانتهاء صلاحيته صالحًا للاستخدام مرة واحدة فقط. يعيد الاختبار عمدًا تشغيل
متابعة صالحة ويتلقى المعاينة غير الضارة نفسها. أما الأداة التي تعدّل البيانات فستحتاج
إلى تكرارية آمنة دائمة مرتبطة بالمستدعي أو استهلاك معاملي لقيمة nonce.
لا يحل التحقق من المدخلات وموافقة المستخدم محل التفويض.

## التحقق من السلوك

تُجري كل لغة الاختبارات الخمسة نفسها على خادم SDK الحقيقي الخاص بها. وهي تغطي
كلتا وسيلتي النقل، وعملاء SDK الفعليين، والإمكانات المعلنة، والقبول/الرفض/
الإلغاء، والأنماط غير الصالحة، والإجابات المفقودة، والعبث، وتغييرات المستدعي/الموضوع،
وانتهاء الصلاحية، وإعادة التشغيل الآمنة. ويتحقق مسجّل HTTP يعيد توجيه الطلبات من
معرّف إعادة المحاولة الجديد لدى عميل SDK وإعادته للحالة بدقة. وتوفر الاختبارات إجابات محددة مسبقًا
للعميل الذي تشغّله للاختبار فقط؛ أما العميل العادي فينتظر اختيار المستخدم.

يكتشف Inspector 2.17.0 في النمط الحديث كل خادم ويسرد `preview_note`.
فحص Inspector المسجّل هو **اكتشاف الأدوات**, وليس إكمال MRTR
التفاعلي؛ استخدم عميل SDK أو الاختبارات لإجراء تبادل الإدخال كاملًا.

لا تبدأ اختبارات HTTP إلا بعد أن يستجيب الخادم لطلب `server/discover`
فعلي. ويعيد المساعد المشترك `readiness.py` المحاولة بفترات انتظار متزايدة لمدة تصل إلى 20
ثوانٍ ثم يفشل مع آخر خطأ، حتى لا يتسبب بطء الجهاز في
إخفاق كاذب. وتبدأ الخوادم أيضًا بالاستماع قبل أن تطبع عنوان URL الخاص بها.

## اطلب في المتصفح دون كشف بيانات الاعتماد

يشبه النموذج الإجابة بصوت عالٍ عن سؤال موظف الاستقبال: يسمع موظف الاستقبال
إجابتك وينقلها. أما وضع URL فيشبه إرشاد موظف الاستقبال لك إلى كشك خاص تابع
للبنك. تُدخل رقم PIN الخاص بك في الكشك، ولا يسمعه موظف الاستقبال مطلقًا. وعندما
تعود، يسأل موظف الاستقبال البنك مرة أخرى، ويخبر البنك إن كنت قد انتهيت.


في هذا المختبر، يكون موظف الاستقبال هو عميل MCP، والكشك صفحة صغيرة يستضيفها
الخادم على `127.0.0.1`، وطلب المعلومات مجددًا هو إعادة محاولة استدعاء الأداة الأصلي.
تحتاج أداة `demo_forecast` إلى مفتاح API وهمي قبل أن تعرض توقعات وهمية.
لا يصل المفتاح مطلقًا إلى العميل أو سجلاته أو أي نموذج.
يُنفَّذ هذا الجزء بلغة Python فقط.

### اختر وضع النموذج أو وضع URL

| | وضع النموذج (`preview_note`) | وضع URL (`demo_forecast`) |
| --- | --- | --- |
| ما يرسله الخادم | `mode: "form"` و`message` و`requestedSchema` | `mode: "url"` و`message` و`url`؛ بلا حقول |
| طريقة إجابة المستخدم | في واجهة المستخدم الخاصة بالعميل | على صفحة الخادم، في متصفح |
| ما يعيده العميل | `accept` مع `content` أو `decline` أو `cancel` | `accept` (الموافقة فقط) أو `decline` أو `cancel`؛ بلا محتوى |
| من يرى الإجابة | العميل، ثم الخادم | الخادم فقط |
| يُستخدم لـ | خيارات غير حساسة، مثل نمط الملاحظات | كلمات المرور ومفاتيح API ورموز الوصول وبيانات اعتماد الدفع |
| الاشتراك الاختياري للعميل | `elicitation.form` (ويعني الكائن الفارغ `elicitation` أيضًا استخدام النموذج) | `elicitation.url` |

> [!IMPORTANT]
> **يجب ألّا** تستخدم الخوادم وضع النموذج لطلب كلمات المرور أو مفاتيح API أو
> رموز الوصول أو بيانات اعتماد الدفع، و**يجب** أن تستخدم وضع URL لهذه البيانات
> ([نموذج تفاعل المستخدم في طلب المعلومات](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> لا تضف مطلقًا حقل كلمة مرور إلى نموذج، حتى لأغراض العرض التوضيحي.

### تتبّع التبادل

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

1. **الاشتراك الاختياري.** يعلن العميل عن
   `{"elicitation": {"form": {}, "url": {}}}` في
   `_meta["io.modelcontextprotocol/clientCapabilities"]` لكل طلب. **يجب ألّا**
   ترسل الخوادم وضعًا لا يدعمه العميل
   ([الإمكانات](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   من دون `url`، يعيد الخادم الخطأ `-32021` مع
   `data.requiredCapabilities` ولا ينشئ أي رابط. لا يوجد بديل باستخدام النموذج،
   لأن السر لا يمكن إدخاله عبر وضع النموذج. تعلن SDK Python عن كلا الوضعين
   كلما مررت أي `elicitation_callback`، لذا يلغي `url_client.py`
   طلبات النموذج التي لا يعرضها.
2. **الربط بطريقة مبهمة.** ينتهي الرابط بمعرّف عشوائي من 32 حرفًا. ولا يحتوي
   على اسم مستخدم أو مدينة أو مفتاح. يحتفظ الخادم بالمالك ووقت انتهاء الصلاحية في
   ذاكرته، ويضع المعرّف نفسه في `requestState`، الذي يغلّفه `MCPServer` بحيث
   لا يستطيع العميل قراءته أو تغييره.
3. **طلب الموافقة.** يعرض العميل الخادم الذي يطلب المعلومات والسبب
   وعنوان URL كاملًا والنطاق المميز، إلى جانب تحذيرات بشأن Punycode والنص
   السابق لـ `@` وصفحات HTTP غير الآمنة. لا يفتح المتصفح إلا عند اختيار `open`؛ وأي
   إجابة أخرى تعني الإلغاء. لا يجلب العميل عنوان URL أو بياناته الوصفية مطلقًا.
4. **الإكمال خارج القناة.** لا تقبل الصفحة المفتاح إلا من الشخص نفسه
   الذي بدأ الطلب، ومن النطاق الأصلي للصفحة فقط، ولمرة واحدة فقط.
5. **إعادة المحاولة لمعرفة النتيجة.** تعني `accept` «وافقتُ»، لا «أنهيتُ».
   يعيد العميل محاولة `tools/call` الأصلي باستخدام معرّف JSON-RPC جديد،
   والوسيطات نفسها، و`requestState` المطابق تمامًا، و`inputResponses.connect`.
   يفحص الخادم مخزونه الخاص. وإذا لم تكن الصفحة قد اكتملت، يعيد الخادم
   `input_required` آخر مع الرابط نفسه، ولا يطلب العميل
   الموافقة مرة أخرى
   ([طلبات وضع URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

أزال التعديل بتاريخ 2026-07-28 `notifications/elicitation/complete` وحقل
`elicitationId`. يعرف العميل النتيجة بإعادة محاولة الطلب الأصلي،
والخوادم التي تحتاج إلى ربط محاولات الإعادة تضع معرّفها الخاص في
`requestState` ([عنصر سجل التغييرات 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
لا تنتظر إشعارًا بالإكمال.

### تشغيل مختبر وضع URL

في `solution/python`، مع تفعيل البيئة من
[حل Python](solution/python/README.md):

```powershell
python -W error url_client.py
```

اكتب `open`. سيفتح متصفحك الافتراضي الصفحة. سجّل الدخول باسم `local-process`،
وأدخل مفتاحًا وهميًا مثل `demo-key-12345` (من 8 إلى 64 حرفًا أو رقمًا أو شرطة
أو شرطة سفلية)، ثم اختر **اتصال**. عُد إلى الطرفية واضغط Enter.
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

إذا ضغطت Enter قبل أن تنتهي، فسترى سطرًا ثانيًا
من `input_required` و`The server says the browser step isn't finished yet.`
أعد التشغيل واكتب `decline` لرؤية نتيجة واضحة غير ناجحة:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

استخدم `--no-browser` لطباعة عنوان URL بدلًا من فتح متصفح. لاستخدام HTTP،
شغّل `python -W error url_server.py --http` في طرفية و
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` في طرفية أخرى.
يرسل العميل `Bearer local-alice`، لذا سجّل الدخول إلى الصفحة باسم `local-alice`.
عمليات تسجيل الدخول التعليمية هذه عامة؛ أما الصفحة الحقيقية فتستخدم تسجيل الدخول الخاص بها، مثل
جلسة OpenID Connect.

### كيف يلتزم المختبر بقواعد الأمان

جميع القواعد مستمدة من
[صفحة طلب المعلومات](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ما لم يُذكر خلاف ذلك.

| القاعدة | مستوى الإلزام | في هذا المختبر |
| --- | --- | --- |
| إظهار الخادم الذي يطلب المعلومات | على العميل **الالتزام** | يذكر الطلب اسم الخادم ووسيلة النقل الخاصة به. |
| توفير خيارات واضحة للرفض والإلغاء | على العميل **الالتزام** | `decline` و`cancel` في الطلب؛ و`cancel` أثناء الانتظار. |
| عدم جلب عنوان URL أو بياناته الوصفية مسبقًا | على العميل **الامتناع** | لا يتصل العميل بالصفحة مطلقًا؛ وتحسب الاختبارات كل طلب للصفحة. |
| عدم فتح عنوان URL دون موافقة صريحة | على العميل **الامتناع** | لا يبدأ المتصفح إلا عند اختيار `open`. |
| عرض عنوان URL كاملًا قبل الموافقة | على العميل **الالتزام** | سطر `Full URL:`، مع تهريب الأحرف غير ASCII. |
| إبراز النطاق والتحذير من Punycode | على العميل **الاستحسان** | `Destination: >>> host <<<` والتحذيرات. |
| فتح عنوان URL بحيث لا يتمكن العميل والنموذج من رؤية المحتوى أو المدخلات | على العميل **الالتزام** | يفتحه متصفح النظام؛ ولا يقرأ العميل الصفحة مطلقًا. |
| عدم تضمين بيانات المستخدم النهائي أو الوصول الموثّق مسبقًا في عنوان URL | على الخادم **الامتناع** | لا يحتوي الرابط إلا على معرّف عشوائي؛ وتظل الصفحة تتطلب تسجيل الدخول. |
| أن يكون المستخدم الذي يكمل الخطوة هو نفسه الذي بدأها | على الخادم **الالتزام** | يجب أن يطابق تسجيل الدخول في الصفحة هوية المتصل الذي أنشأ الرابط. |
| ربط طلب المعلومات بهوية العميل والمستخدم | على الخادم **الالتزام** | يرتبط الرابط و`requestState` المختوم بهوية المتصل. |
| لا تنتقل بيانات الاعتماد عبر العميل؛ ولا يرسلها الخادم إلى العميل | **يجب** ([قسم تدفقات OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | لا تفيد نتيجة الأداة إلا بأن المفتاح ظل على الخادم. |
| التعامل مع الرفض والإلغاء | **يجب** على الخادم | يتخلّص الخادم من الرابط ويعيد نتيجة خطأ. |
| استخدام HTTPS خارج بيئة التطوير | **ينبغي** للخادم | HTTP على عنوان loopback مخصص لهذا المختبر فقط. |

هذه الخيارات ممارسات وليست قواعد بروتوكول: يعمل كل رابط مرة واحدة، وينتهي
أجله مع حالة الطلب بعد عشر دقائق، وتتحقق الصفحة من `Host`
و`Origin` وترسل `no-store` وسياسة أمان محتوى تقييدية.
يتصل نمط URL بخدمة تابعة لجهة خارجية؛ ولا يُستخدم لتسجيل الدخول إلى خادم MCP.
**يجب ألا** تعتمد الخوادم على نمط URL لتخويل المستخدمين لديها.

### التحقق من نمط URL

في `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

توقّع `Ran 27 tests` و`OK`. تجيب الاختبارات نيابة عن الشخص باستخدام استدعاءات رجوع
محقونة، وتتصرف كالمتصفح باستخدام عميل HTTP محلي، لذلك لا يُفتح أي متصفح حقيقي.


| ما الذي تم إثباته | الاختبارات في `test_url_mode.py` ما لم يُذكر خلاف ذلك |
| --- | --- |
| الاشتراك المحلي الاختياري | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| الوجهة الدقيقة والموافقة | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| عدم الجلب المسبق | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| الارتباط المبهم | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| بقاء السر بعيدًا عن العميل | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| إعادة المحاولة للحصول على النتيجة؛ دون `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| النموذج مقابل URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| الرفض يعني بوضوح عدم النجاح | `test_decline_discards_the_link_and_a_replay_starts_over` |
| بدء المستخدم نفسه وإكماله | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| `resultType` غير معروف غير صالح | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### تمرين التكافؤ (Java)

انقل عميل نمط URL إلى واجهة SDK Java الحديثة
(`io.modelcontextprotocol.modern`). توجد إجابة تطبيقية في
[عميل Java لنمط URL](solution/java/README.md). إنه عميل فقط؛ ويتواصل
مع `url_server.py` الخاص بـPython.

1. أعلن عن `elicitation.url` ضمن إمكانات العميل في كل طلب.
2. عندما تعيد أداة ما `input_required` مع طلب بنمط URL، اطبع
   اسم الخادم وعنوان URL الكامل والمضيف، ثم اقرأ `open` أو `decline` أو
   `cancel`.
3. افتح عنوان URL فقط بعد `open`، باستخدام `java.awt.Desktop.browse` أو عبر
   طباعته. لا ترسل إليه أي طلب HTTP من العميل.
4. أعد المحاولة باستخدام `tools/call` الأصلي مع معرّف طلب جديد، ونفس
   الوسيطات، و`requestState` الدقيق، و`inputResponses.connect`.
5. ارفض أي `resultType` غير `complete` أو `input_required`.
6. وجّهه إلى `url_server.py --http` وتحقق من أنه يطبع أسطر
   `complete:` و`error: decline:` نفسها التي يطبعها عميل Python.

تتضمن الإجابة التطبيقية 4 اختبارات JUnit، ويشغّل `parity_check.py` ستة سيناريوهات
تقارن مخرجات Java وPython سطرًا بسطر. وتبقى فجوة واحدة:
يقبل Java SDK 2.2.0 نتيجة بلا `resultType` على أنها `complete`، حتى من خادم
بتاريخ 2026-07-28، ويسجل اختبار التكافؤ ذلك. فتح متصفح حقيقي
**غير متحقق منه**؛ إذ تستخدم الفحوص الآلية `--no-browser`.

## ما الذي يحل هذا محله

يستخدم Elicitation
[نمط MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) الحالي.
ولا يحوّل حمولات Sampling أو Roots المهجورة إلى واجهات برمجية موصى بها.
لتوليد النماذج، استخدم
[عملاء المزوّد المباشر](../03-llm-client/README.md) الحاليين أو
[استدعِ نموذجًا مباشرة (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
للسياق، استخدم [وسيطات المستندات المسموح بها](../17-stateless-core/README.md).
راجع [موضع انتقال الدرس 3.14](../14-sampling/README.md) و
[السجل المهجور](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## مصدر المعلومات

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  و`src/mcp/server/mcpserver/tools/base.py`؛
  [دليل MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  و`packages/server/src/server/requestStateCodec.ts`
  ([المصدر](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  و`src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([المصدر](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- يستخدم نمط URL أنواع `mcp==2.3.0` المثبتة `ElicitRequestURLParams` و
  `InputRequiredResult` (`mcp_types/_types.py`). تأتي إمكانية العميل
  من `ClientSession` (`mcp/client/session.py`)، الذي يعلن نمطي النموذج وURL
  معًا كلما تم تعيين `elicitation_callback`.
- المواصفات: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)،
  [طلبات متعددة الذهاب والإياب (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)،
  [قواعد `resultType`](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)،
  و[سجل التغييرات](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

توجد عمليات التشغيل المسجلة والقيود في [تقرير الترحيل](../../working/mcp-2026-07-28-migration.md).
عُد إلى [مسار تعلم الوحدة](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->