# نفّذ الاستدعاء نفسه على نسختين فعليتين

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يوسّع هذا الدرس الاختياري [المختبر 10، استراتيجيات النشر](../README.md). تبدأ بتشغيل
خادمين لـ MCP كعمليتين منفصلتين في نظام التشغيل، وتضع وكيلاً يوزّع الطلبات بالتناوب
أمامهما، وتزوّدهما بمخزن مشترك واحد. ثم تتسبب في تعطل أحدهما
عمداً وتتحقق من أن المستدعي لا يلاحظ ذلك.

تخيّل مكاناً لحفظ المعاطف فيه موظفان وحامل واحد. رقم تذكرتك موجود
على الحامل، وليس في ذاكرة أحد الموظفين، لذا يستطيع أي منهما إحضار
معطفك. ومع ذلك، يتحقق الموظف من أن التذكرة تخصك. وإذا أخذ أحد الموظفين
استراحة، يواصل الآخر العمل باستخدام الحامل نفسه.

خصّص 45–60 دقيقة للجزء المحلي. أما جزء Azure فهو اختياري.

## ما ستتعلمه

- لماذا لا يحتاج خادم 2026-07-28 إلى تثبيت الجلسة، وما الذي يحل محله.
- كيف يظل المعرّف الذي يصدره الخادم مرتبطاً بالمستدعي الذي أنشأه،
  على كل نسخة.
- كيفية إعادة المحاولة بأمان عندما تتعطل نسخة بعد تثبيت التغيير: استخدام معرّف JSON-RPC
  `id`جديد، ومفتاح عملية التطبيق نفسه، دون تكرار الأثر الجانبي.
- كيف يتيح لك `traceparent` من W3C الموجود في `_meta` ربط مقاطع التتبع من
  نسخ مختلفة.
- كيفية قياس زمن الاستجابة البارد والدافئ، وعدد الاستدعاءات لكل نسخة، وعمليات
  المخزن، ثم تحويل الأعداد إلى *تقدير للتكلفة*.
- لماذا يتعارض استمرار تدفق `subscriptions/listen` طويلاً مع الحدود الزمنية للخدمات
  عديمة الخوادم.

## المتطلبات المسبقة

- أكمل [الطلبات عديمة الحالة والمعرّفات الصريحة](../../../03-GettingStarted/17-stateless-core/README.md).
  ينقل هذا المختبر النسخ التي تعمل داخل عملية واحدة إلى عمليات فعلية منفصلة.
- اقرأ [الاشتراكات وأحداث التغيير](../../../03-GettingStarted/19-subscriptions/README.md)
  للاطلاع على جدول المقارنة لاحقاً في هذا المختبر.
- CPython 3.13.17 (الإصدار المستهدف في الدورة) و `mcp==2.3.0`. استخدمت التشغيلات المسجلة
  أدناه CPython 3.13.14 على Windows.
- لا يتطلب الجزء المحلي Docker أو حساباً سحابياً أو واجهة API لنموذج أو بيانات اعتماد.

## كيف تتكامل مكونات بيئة الاختبار

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| الملف | الدور |
| --- | --- |
| `server.py` | نسخة واحدة. تستخدم Streamable HTTP عديم الحالة `MCPServer` مع استجابات JSON. الأدوات هي `create_basket`, `add_item`، و `view_basket`. يربط رمز الحامل بهوية، ويضيف ترويستَي الاستجابة `x-replica` و `x-replica-pid` ، ويتيح `/healthz`. |
| `balancer.py` | وكيل عكسي صغير يوزّع الطلبات بالتناوب. لا يثبّت المستدعي على نسخة بعينها أبداً. إذا تعذّر عليه الاتصال، يحاول النسخة التالية. وإذا تعطلت نسخة بعد إرسال الطلب، فإنه يُرجع `502` مع `x-upstream-error: after-send`، لأنه لا يستطيع معرفة ما إذا كانت الأداة قد ثبّتت التغيير. |
| `fleet.py` | يشغّل النسختين وموازن التحميل على منافذ مؤقتة لواجهة الاسترجاع المحلية، وينتظر `/healthz` حتى موعد نهائي، وينهي نسخة أو يعيد تشغيلها. |
| `client.py` | يشغّل السيناريو، ويسجل النسخة التي خدمت كل طلب، ويعيد المحاولة بأمان، ويطبع القياسات. |
| `cost_estimate.py` | يحوّل الأعداد المقاسة إلى تقدير تكلفة موضّح. |
| `test_two_replicas.py` | سبعة اختبارات تثبت تحقق الثوابت. |
| `Dockerfile`, `../infra/` | نشر اختياري على Azure Container Apps. لم يشغّله مؤلفو الدورة. |

موازن التحميل عملية منفصلة، وليس توزيعاً بالتناوب من جانب العميل. يمكن
لحلقة على جانب العميل اختيار النسخ بنفسها، لكن العميل عندئذ سيعرف
بوجود النسخ، وهو بالضبط ما يخفيه موازن التحميل الحقيقي. مع الوكيل،
يرى العميل عنوان URL واحداً، كما هو الحال في Azure.

## تشغيله

من المجلد الجذري للمستودع:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

على macOS أو Linux، استخدم `python3` إذا لم يكن `python` ضمن مسار البحث لديك.

### المخرجات المتوقعة

تختلف معرّفات العمليات والمنافذ ومعرّفات التتبع والأزمنة في كل تشغيل. يمكن أن يبدأ
ترتيب النسخ بـ `B`. هذا مثال من تشغيل مسجّل:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

يسرد سجل `[A#9:502 -> B#10:200]` لكل محاولة النسخة ومعرّف JSON-RPC `id`، و
حالة HTTP. رمز الخروج في Windows لعملية أُنهِيت قسراً هو
`1`. أما رمز الخروج `70` فينتج عن خطاف الاختبار الذي يعطّل نسخة بعد أن
تثبّت التغيير.

## لماذا لا يلزم تثبيت الجلسة

تجعل المواصفة MCP بروتوكولاً عديم الحالة. في قسم
[انعدام الحالة](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
يُذكر أن الخوادم **يُستحسن ألا** تشترط على العميل إعادة استخدام الاتصال أو
العملية نفسها، وأن الحالة الممتدة عبر الطلبات **يجب** الإشارة إليها بمعرّف
صريح يمرّره العميل مع كل طلب. وقد أزالت
[آلية نقل Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
الجلسات على مستوى البروتوكول، لذلك لا يوجد `Mcp-Session-Id` يُستخدم لتوجيه الطلبات.

وهذا يترك لمبرمجك مهمتين:

1. **احتفظ بالحالة خارج العملية.** تفتح كلتا النسختين ملف SQLite نفسه.
   يفتح كل استدعاء أداة معاملته القصيرة الخاصة، وتستخدم عمليات الكتابة
   `BEGIN IMMEDIATE`، حتى لا تتداخل العمليتان في كتابة غير مكتملة.
2. **تحقق من صلاحية كل استخدام لمعرّف.** `create_basket` يُرجع
   غير قابل للتنبؤ `basket_id`، ويسجل المخزن الهوية المالكة
   له. يبحث كل من `view_basket` و `add_item` عن السلة *و* مالكها. يتلقى bob
   الإجابة نفسها `Basket unavailable` لسلة شخص آخر ولسلة
   غير موجودة، لذا لا يؤكد الخطأ أن المعرّف
   حقيقي.

لأن المهمتين تنفَّذان في الشيفرة والبيانات، يبقى إعداد Azure Container Apps الخاص بـ
[تثبيت الجلسة](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
على قيمته الافتراضية، وهي `none`.

## أعد تشغيل نسخة واحتفظ بالحالة

`fleet.kill("A")` ينهي عملية النسخة A. تفشل محاولة اتصال موازن التحميل،
فيرسل الطلب إلى B، التي تقرأ السلة من المخزن.
`fleet.restart("A")` يبدأ عملية جديدة بمعرّف عملية جديد ومنفذ
جديد، ويُبلَّغ موازن التحميل بالعنوان الجديد. ثم تخدم A بعد إعادة تشغيلها
سلة لم تشهد إنشاءها. هذه هي خاصية التوسّع الأفقي: لا تمتلك أي نسخة
أي شيء.

## إعادة المحاولة دون تكرار الأثر الجانبي

الفشل الخطير هو أن تثبّت نسخة التغيير ثم تتعطل قبل أن
تجيب. يفعل خطاف الاختبار ذلك تماماً في استدعاء `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

تجعل قاعدتان إعادة المحاولة آمنة:

- **معرّف JSON-RPC `id` جديد لكل محاولة.** إن `id` يربط الاستجابة فقط
  بطلبها. وتشترط المواصفة أن يختلف عن معرّف أي طلب
  لا يزال المرسل ينتظر ردّه، ولا تقول شيئاً عن حدوث العمل
  بالفعل. تخصص حزمة SDK معرّف `id` جديداً لكل محاولة، لذا لا
  تستخدم `id` لاكتشاف التكرارات.
- **مفتاح العملية نفسه للقصد نفسه.** `add_item` و
  `create_basket` يتطلبان `operation_key`. يحفظ المخزن كل مفتاح لكل
  هوية، مع بصمة للوسائط والنتيجة، في المعاملة نفسها
  التي يُجرى فيها التغيير. تؤدي إعادة الطلب بالوسائط نفسها إلى إرجاع
  النتيجة المخزنة مع `replayed: true`. أما إعادة الطلب بوسائط *مختلفة* فتُرفض
  مع `Operation key already used for a different request`.

`client.py` يعيد محاولة الأدوات المخصصة للقراءة فقط أو الاستدعاءات التي تحمل مفتاح عملية فقط.
تنتهي صلاحية المفاتيح والسلال، فيظل حجم المخزن محدوداً.

## ربط آثار التتبع عبر النسخ

تحجز المواصفة المفاتيح `traceparent`, `tracestate`، و `baggage` لـ
في [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
لسياق التتبع الخاص بـ W3C. `client.py` يرسل معرّف تتبع واحدًا لعملية `cheese`
بأكملها ومعرّف نطاق جديدًا لكل محاولة:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

يسجل موازن الأحمال معرّف التتبع الذي مرّره، وتكتب كل نسخة متماثلة سطر سجل JSON
`tool_call` يتضمن `trace_id`, `parent_span_id`, `jsonrpc_id`، و
`operation_key`. في المخرجات المتوقعة، سجلت النسخة المتماثلة A المحاولة
المعتمدة وسجلت النسخة المتماثلة B إعادة التنفيذ، وكلاهما ضمن التتبع
`ba68082fee58d280957fa593d06a6a0d`. ابحث عن هذا المعرّف لتحصل على كلا النطاقين.
تُتجاهل قيمة `traceparent` غير الصالحة، وتبدأ النسخة المتماثلة تتبعًا جديدًا.

يكتب هذا المختبر سطور سجلات بدلًا من تصدير نطاقات OpenTelemetry، لذا
يمكنك قراءتها دون جامع. تتوافق أسماء الحقول مع ما سيرسله
المصدّر.

## قياس زمن الاستجابة والاستدعاءات وعمليات المخزن

يحتوي جدول زمن الاستجابة على صف واحد لكل *عملية*, نسخة متماثلة، لذا تحصل النسخة المتماثلة
التي يُعاد تشغيلها على صف جديد:

- **بدء التشغيل بالمللي ثانية**: من إطلاق العملية حتى يصبح `/healthz`.
- **البدء البارد بالمللي ثانية**: أول طلب MCP خدمته تلك العملية.
- **الوسيط الدافئ بالمللي ثانية**: وسيط بقية الطلبات.
- **الطلبات** و **عمليات المخزن**: يحسبها العميل ومسار
  النسخة المتماثلة `/stats` في كل نسخة، وكذلك سطور السجل. تتحقق الاختبارات من
  تطابق المقاييس الثلاثة.

هذه قياسات عبر واجهة الاسترجاع على جهاز واحد. وهي توضح أين يُستهلك الوقت،
مثل بدء تشغيل المفسّر، لكنها لا تمثل زمن استجابة السحابة. تتحقق الاختبارات من
الثوابت، لا من حدود التوقيت: خدمت كلتا النسختين الطلبات، وظلت الحالة محفوظة.

## تقدير التكلفة من قياساتك

`cost_estimate.py` هو **تقدير**, مصنّف على أنه ممارسة هندسية. وهو
ليس فاتورة أو قائمة أسعار أو متطلبًا للبروتوكول:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

لا تتضمن الدورة أسعارًا، لأنها تتغير وتعتمد على المنطقة
والعملة. انسخ `prices.example.json` إلى `prices.json`، وأدخل أسعار
الوحدات من صفحات تسعير Azure المرتبطة، ثم شغّل:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

يستخدم التقدير أحجام vCPU والذاكرة المطابقة لـ `infra/main.bicep`. وهو
لا يطرح المنحة المجانية الشهرية، لأن كل
التطبيقات في اشتراكك تتشاركها. تبالغ عملية التحجيم الخطي في تقدير الحوسبة لتطبيق نشط،
وتقلل من تقديرها عندما يُبقي `minReplicas` النسخ المتماثلة الخاملة قيد التشغيل، لذا قارنه
بأرقام فعلية إذا نشرت التطبيق.

## التدفقات طويلة الأمد مقابل قيود الاستضافة

تناسب استدعاءات الأدوات القصيرة أي مضيف تقريبًا. أما تدفق `subscriptions/listen` فمختلف:
فهو طلب واحد تبقى استجابته مفتوحة.

| السؤال | `subscriptions/listen` (البروتوكول) | Azure Container Apps | Azure Functions، مشغّل HTTP |
| --- | --- | --- | --- |
| ما أقصى مدة لطلب واحد؟ | لا يوجد حد أقصى في البروتوكول. يظل التدفق مفتوحًا حتى يلغي العميل الطلب أو ينهيه الخادم أو تُغلق وسيلة النقل. | بالنسبة إلى الدخول، [مهلة الطلب هي 240 ثانية](https://learn.microsoft.com/azure/container-apps/ingress-overview). ويضيف الدخول المميز، الذي يعمل على ملف تعريف حمل عمل مخصص ومدفوع، [مهلة خمول للطلب تتراوح بين 4 و30 دقيقة](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (الافتراضي 4). | يجب أن تستجيب الدالة المشغّلة عبر HTTP خلال [230 ثانية](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) في كل الخطط. بعد ذلك يتلقى المستدعي `502` بينما تستمر الدالة في العمل. |
| حد تنفيذ منفصل | لا يوجد. | لا يوجد حد لكل طلب بخلاف حد الدخول. تعمل النسخ المتماثلة حتى يُخفض عددها. | مهلة الدالة: في Consumption، خمس دقائق افتراضيًا وعشر دقائق كحد أقصى. وفي Flex Consumption وPremium وDedicated، ثلاثون دقيقة افتراضيًا. |
| ماذا يحدث عندما ينتهي التدفق على نحو غير متوقع؟ | تُغلق [وسيلة النقل دون نتيجة اكتمال](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). يمكن للعميل إعادة الاتصال، ويجب عليه إرسال `subscriptions/listen` مجدّدًا، وينبغي له جلب الحالة الحالية، لأن الإشعارات الفائتة لا يُعاد إرسالها. | قواعد البروتوكول نفسها. ويمكن أن يؤدي خفض عدد النسخ أو إصدار مراجعة جديدة أيضًا إلى إنهاء التدفقات المفتوحة. | قواعد البروتوكول نفسها، لكن بلوغ الحد يحدث بوتيرة أعلى بكثير. |
| الملاءمة لهذا المختبر | غير مستخدم. أدوات هذا المختبر استدعاءات قصيرة. | مناسب للاستدعاءات القصيرة. تحتاج التدفقات الطويلة إلى عميل يعيد الاتصال والجلب. | الاستدعاءات القصيرة مناسبة. لا يناسب تدفق الاستماع طويل الأمد حد HTTP. |

قيود الاستضافة حقائق خاصة بالمنصة. أما قبول إعادة الاتصال المتكررة فهو
ممارسة هندسية، وليس متطلبًا للبروتوكول. لم يُتحقق هنا مما إذا كان حد
Container Apps البالغ 240 ثانية يقطع تدفقًا يواصل إرسال الأحداث.
اختبر ذلك في بيئة النشر الخاصة بك قبل الاعتماد عليه.

## اختياري: النشر على Azure Container Apps بميزانية محدودة

> [!IMPORTANT]
> **نشر غير متحقق منه.** ترجم مؤلفو الدورة الشيفرة وفحصوها ساكنًا
> `infra/main.bicep` باستخدام Bicep CLI 0.49.2، لكنهم لم يبنوا الصورة أو
> ينشروها. تنشئ الخطوات موارد مدفوعة: سجل حاويات
> من فئة Basic، وحساب تخزين، ومساحة عمل Log Analytics،
> وتطبيق حاوية. ترسل الميزانية تنبيهات لكنها لا توقف الإنفاق، وقد تتأخر بيانات
> التكلفة من 8 إلى 24 ساعة. احذف جميع الموارد عند الانتهاء.

`infra/main.bicep` يبقي حجم النشر صغيرًا:

- `minReplicas: 0` افتراضيًا، لذا [ينخفض عدد نسخ التطبيق إلى صفر](https://learn.microsoft.com/azure/container-apps/scale-app)
  ولا تترتب عليه رسوم استخدام أثناء الخمول.
- `maxReplicas: 2`، وهو الحد الأقصى الذي يسمح به القالب.
- تقارب الجلسات `none`، ووضع المراجعة الواحدة، و0.25 vCPU مع 0.5 GiB لكل
  نسخة متماثلة.
- حد يومي لاستيعاب البيانات في Log Analytics واحتفاظ لمدة 30 يومًا.
- ميزانية شهرية مع تنبيهات عند 50% و90% من التكلفة الفعلية وعند 100% من
  التكلفة المتوقعة.
- سحب الصورة باستخدام هوية مُدارة، وتمرير رموز حامل عشوائية باعتبارها
  سرًا. يرفض الخادم البدء خارج واجهة الاسترجاع باستخدام رموز
  الاختبار العامة.

> [!WARNING]
> يحمّل القالب ملف SQLite من مشاركة Azure Files. وهذا يبقي
> هذا التمرين مقتصرًا على مكوّن متغير واحد، لكن استخدام SQLite عبر نظام ملفات شبكي
> آمن فقط عند انخفاض التزامن، وفقًا لـ
> [إرشادات SQLite نفسها](https://www.sqlite.org/useovernet.html). أما لحركة
> المرور الفعلية، فنفّذ عقد المخزن نفسه في قاعدة بيانات مُدارة.

انشر باستخدام PowerShell 7 وAzure CLI. `az acr build` يبني الصورة في
Azure، لذا لا تحتاج إلى Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

يطبع البرنامج النصي عنوان MCP URL ويضبط `TWO_REPLICAS_TOKEN` و
`TWO_REPLICAS_BOB_TOKEN` في جلسة PowerShell دون طباعتهما.

لقياس نسختين متماثلتين دافئتين، ارفع الحد الأدنى أثناء القياس فقط:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

لقياس بدء بارد، انتظر حتى ينخفض عدد نسخ التطبيق إلى صفر. يحدث خفض العدد
بعد فترة تهدئة، لذا تحقّق باستخدام
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ثم شغّل العميل مجددًا. يتضمن طلبه الأول بدء تشغيل النسخة المتماثلة.

تأتي أسماء النسخ المتماثلة من متغير البيئة `CONTAINER_APP_REPLICA_NAME` .
تأتي عمليات المخزن وربط التتبعات من
[سجلات وحدة التحكم في Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

قِس التكلفة الفعلية في مدخل Azure: افتح **Cost Management** > **Cost
analysis**, واضبط النطاق على مجموعة الموارد الخاصة بك، وجمّع حسب **Meter**, واستخدم
التفصيل اليومي. قارن ذلك بمخرجات `cost_estimate.py` وعدّل
افتراضاتك. انتظر يومًا حتى تصل البيانات.

احذف جميع الموارد:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

يطبع الأمر الثاني `false` عند اكتمال الحذف.

## التحقق

شغّل الاختبارات من `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

النتيجة المتوقعة: `7 passed`. يبدأ كل اختبار زوجًا خاصًا به من النسخ المتماثلة، لذا يستغرق
تشغيل المجموعة دقيقة أو دقيقتين. أضف `-s` للاطلاع على جدول زمن الاستجابة.

| المعيار | الاختبار |
| --- | --- |
| تتناوب الاستدعاءات بين عمليتين، ويعمل مقبض من إحدى النسختين المتماثلتين على الأخرى من دون ترويسة جلسة | `test_calls_alternate_and_handle_works_on_both_replicas` |
| يُمنع مستخدم آخر على كلتا النسختين المتماثلتين، ويؤدي طلب بلا رمز إلى `401` | `test_other_principal_is_denied_on_either_replica` |
| أوقف النسخة المتماثلة التي أنشأت مقبضًا، وواصل العمل على الأخرى، ثم أعد تشغيلها واقرأ الحالة نفسها على كلتيهما؛ ولا يزال الوصول مرفوضًا لـ bob | `test_recycling_a_replica_preserves_authorized_state` |
| يُعاد تنفيذ عطل بعد الإيداع باستخدام `id` جديد لـ JSON-RPC ومفتاح العملية نفسه، من دون عنصر مكرر؛ ويُرفض استخدام المفتاح مجددًا مع وسيطات مختلفة | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| يربط معرّف تتبّع واحد موازن التحميل وكلتا النسختين المتماثلتين؛ ويبدأ `traceparent` غير صالح تتبّعًا جديدًا | `test_traceparent_correlates_spans_across_replicas` |
| يُقاس زمن الاستجابة البارد والدافئ، وعدد الطلبات لكل نسخة متماثلة، وعمليات التخزين، وتُحصى بثلاث طرق وتُستخدم في تقدير ذي تسميات | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ترفض نسخة متماثلة مربوطة بما يتجاوز واجهة الاسترجاع المحلية رموز التجهيزات العامة | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

اختبر فهمك:

- لماذا يستطيع موازن التحميل التحويل إلى نسخة احتياطية عند حدوث خطأ في الاتصال، لكنه لا يستطيع ذلك بعد أن
  يكون قد أرسل الطلب؟
- ما الخطأ الذي قد يحدث إذا أعادت المحاولة استخدام مفتاح العملية نفسه، لكنها غيّرت
  العنصر؟
- أي الأرقام الواردة في الجدول ستتغير على Azure، وأيها ستظل
  كما هي؟

## مصدر المعلومات

المواصفات (2026-07-28):

- [انعدام الحالة](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  و[سياق التتبّع `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [نقل HTTP القابل للبث](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [الاشتراكات والإلغاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

حزمة تطوير البرامج Python SDK `mcp==2.3.0`
([الإصدار](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)` و`tool()` و`streamable_http_app()` مع
  `stateless_http=True` و`json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- ينقل `Context.request_context.meta` قيمة `_meta` الخاصة بالعميل، بما في ذلك
  `traceparent`: `src/mcp/server/mcpserver/context.py` و
  `src/mcp/server/context.py`.
- `id` جديد لـ JSON-RPC لكل طلب: `src/mcp/shared/jsonrpc_dispatcher.py`.
- يظهر `502` من موازن التحميل على هيئة `MCPError` مع الرمز `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure، على Microsoft Learn:

- [نظرة عامة على الدخول](https://learn.microsoft.com/azure/container-apps/ingress-overview)،
  [تقارب الجلسات](https://learn.microsoft.com/azure/container-apps/sticky-sessions)،
  و[إعدادات دخول البيئة](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [قواعد التوسيع وحدود النسخ المتماثلة](https://learn.microsoft.com/azure/container-apps/scale-app)،
  [فحوصات السلامة](https://learn.microsoft.com/azure/container-apps/health-probes)،
  و[عمليات تحميل Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [الفوترة والمنحة المجانية](https://learn.microsoft.com/azure/container-apps/billing)
  و[متغيرات البيئة المضمنة](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [مهل Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  و[حدود مشغّل HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [إنشاء الميزانيات](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  و[الحد اليومي لـ Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- الأسعار: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/)،
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)، و
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

جمع مؤلفو الدورة `infra/main.bicep` وشغّلوه عبر أداة التحقق من التنسيق (Bicep CLI 0.49.2،
من دون تحذيرات) وحلّلوا `infra/deploy.ps1` من دون أخطاء. لم يتم التحقق من: نشر
القالب، وبناء الصورة، وتشغيل نص النشر البرمجي،
وقفل SQLite على Azure Files، وحذف الميزانية، واستعلامات KQL، والتكلفة الفعلية،
وكيفية تعامل Container Apps أو Functions مع تدفّق `subscriptions/listen` طويل
.

## ما التالي

عُد إلى [المختبر 10، استراتيجيات النشر](../README.md)، أو اقرأ
[توسيع تطبيق MCP عديم الحالة](../../../05-AdvancedTopics/mcp-scaling/README.md)
للاطلاع على أنماط الإنتاج.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->