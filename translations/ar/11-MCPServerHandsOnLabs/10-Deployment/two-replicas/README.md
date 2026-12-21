# شغّل الاستدعاء نفسه على نسختين متماثلتين حقيقيتين

> يستهدف هذا الدرس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يوسّع هذا المساق الاختياري [المختبر 10، استراتيجيات النشر](../README.md). تبدأ بـ
خادمي MCP كعمليتين منفصلتين في نظام التشغيل، وتضع وكيلاً عكسياً بالتناوب الدائري
أمامهُما، وتمنحهما مخزناً مشتركاً واحداً. ثم تعطّل أحدهما عمداً
وتتحقق من أن المستدعي لا يلاحظ ذلك.

تخيّل مكتباً لحفظ المعاطف يعمل فيه موظفان ورف واحد. رقم تذكرتك موجود
على الرف، لا في ذاكرة أحد الموظفين، لذا يستطيع أيٌّ منهما إحضار
معطفك. ومع ذلك، يتحقق الموظف من أن التذكرة تخصك. وإذا أخذ أحد الموظفين
استراحة، يواصل الآخر العمل من الرف نفسه.

خصص 45–60 دقيقة للجزء المحلي. جزء Azure اختياري.

## ما ستتعلمه

- لماذا لا يحتاج خادم 2026-07-28 إلى تثبيت الجلسة، وما الذي يحل محله.
- كيف يظل المعرّف الذي يصدره الخادم مرتبطاً بالمستدعي الذي أنشأه، على
  كل نسخة متماثلة.
- كيفية إعادة المحاولة بأمان عندما تتعطل نسخة متماثلة بعد تنفيذ العملية: رسالة JSON-RPC
  `id`جديدة، ومفتاح العملية التطبيقية نفسه، ومن دون أثر جانبي مكرر.
- كيف يتيح `traceparent` W3C `_meta` ضمّ الامتدادات من نسخ متماثلة مختلفة
  .
- كيفية قياس زمن الاستجابة البارد والدافئ، وعدد الاستدعاءات لكل نسخة متماثلة، وعمليات
  المخزن، ثم تحويل الأعداد إلى تقدير *للتكلفة*.
- لماذا يتعارض `subscriptions/listen` التدفق طويل الأمد مع حدود وقت التشغيل بلا خادم
  .

## المتطلبات المسبقة

- أكمل [الطلبات عديمة الحالة والمعرّفات الصريحة](../../../03-GettingStarted/17-stateless-core/README.md).
  ينقل هذا المختبر نسخه المتماثلة الموجودة داخل العملية إلى عمليات حقيقية.
- اقرأ [الاشتراكات وأحداث التغيير](../../../03-GettingStarted/19-subscriptions/README.md)
  للاطلاع على جدول المقارنة لاحقاً في هذا المختبر.
- CPython 3.13.17 (الهدف المعتمد للدورة) و `mcp==2.3.0`. وقد استُخدم في التشغيلات المسجلة
  CPython 3.13.14 على Windows.
- لا حاجة إلى Docker أو حساب سحابي أو واجهة API لنموذج أو بيانات اعتماد للجزء المحلي.

## كيف تتكامل مكوّنات التجهيزات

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
| `server.py` | نسخة متماثلة واحدة. Streamable HTTP عديم الحالة `MCPServer` باستخدام استجابات JSON. الأدوات `create_basket`, `add_item`و `view_basket`. يربط رمز حامل بالجهة الرئيسية، ويضيف `x-replica` و `x-replica-pid` ترويسات الاستجابة، ويكشف `/healthz`. |
| `balancer.py` | وكيل عكسي بسيط بالتناوب الدائري. لا يثبت المستدعي على نسخة متماثلة بعينها. إذا تعذر عليه الاتصال، يحاول مع النسخة التالية. وإذا تعطلت نسخة متماثلة بعد إرسال الطلب، يعيد `502` مع `x-upstream-error: after-send`، إذ لا يمكنه معرفة ما إذا كانت الأداة قد أتمت العملية. |
| `fleet.py` | يشغّل النسختين المتماثلتين وموازن الحمل على منافذ loopback مؤقتة، وينتظر `/healthz` مع تحديد مهلة، ثم يقتل نسخة متماثلة أو يعيد تشغيلها. |
| `client.py` | يشغّل السيناريو، ويسجل أي نسخة متماثلة عالجت كل طلب، ويعيد المحاولة بأمان، ويطبع القياسات. |
| `cost_estimate.py` | يحوّل الأعداد المقاسة إلى تقدير تكلفة موضّح التسمية. |
| `test_two_replicas.py` | سبعة اختبارات تثبت الثوابت. |
| `Dockerfile`, `../infra/` | نشر اختياري على Azure Container Apps. لم ينفذه مؤلفو الدورة. |

موازن الحمل عملية منفصلة بدلاً من تنفيذ التناوب الدائري من جهة العميل. يمكن
لحلقة من جهة العميل اختيار النسخ المتماثلة بنفسها، لكن عندئذ سيعرف عميلك
بوجود النسخ المتماثلة، وهذا تحديداً ما يخفيه موازن الحمل الحقيقي. مع وكيل،
يرى العميل عنوان URL واحداً، كما هو الحال في Azure.

## شغّله

من جذر المستودع:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

على macOS أو Linux، استخدم `python3` إذا `python` لم يكن في مسارك.

### الناتج المتوقع

تختلف معرّفات العمليات والمنافذ ومعرّفات التتبّع والأزمنة في كل تشغيل. وقد يبدأ ترتيب
النسخ المتماثلة بـ `B`. هذا مقتطف من تشغيل مسجل:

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

كل `[A#9:502 -> B#10:200]` مسار يسرد النسخة المتماثلة ورسالة JSON-RPC `id`ورمز حالة HTTP لكل محاولة. رمز الخروج في Windows للعملية المقتولة هو
. وينشأ رمز الخروج
`1`من خطاف الاختبار الذي يعطّل نسخة متماثلة بعد أن `70` تُتم العملية.
يُجري الإتمام.

## لماذا لا نحتاج إلى تثبيت الجلسة

تجعل المواصفة MCP بروتوكولاً عديم الحالة. في
[انعدام الحالة](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ينبغي ألا **تطلب الخوادم** من العميل إعادة استخدام الاتصال نفسه أو
العملية، وأن تكون الحالة التي تمتد عبر الطلبات **مرجعاً** إلى معرّف صريح
يمرره العميل مع كل طلب. وقد أزال
[نقل Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
الجلسات على مستوى البروتوكول، لذا لا يوجد `Mcp-Session-Id` ما ينبغي التوجيه بناءً عليه.

وهذا يترك مهمتين ليتولاهما الكود:

1. **إبقاء الحالة خارج العملية.** تفتح النسختان المتماثلتان ملف SQLite نفسه.
   يفتح كل استدعاء أداة معاملة قصيرة خاصة به، وتستخدم عمليات الكتابة
   `BEGIN IMMEDIATE`، لذا لا تتداخل الكتابات الجزئية بين العمليتين أبداً.
2. **التصريح باستخدام كل معرّف.** `create_basket` يعيد
   غير قابل للتنبؤ `basket_id`، ويسجل المخزن الجهة الرئيسية المالكة
   له. `view_basket` و `add_item` ابحث عن السلة *و* والمالك. يحصل bob
   على الإجابة نفسها `Basket unavailable` لسلة شخص آخر كما يحصل عليها لسلة
   غير موجودة، لذا لا يؤكد الخطأ أن المعرّف
   حقيقي.

وبما أن المهمتين تنفذان في الكود والبيانات، يظل إعداد Azure Container Apps الخاص بـ
[تثبيت الجلسة](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
على قيمته الافتراضية، `none`.

## أعِد تدوير نسخة متماثلة مع الحفاظ على الحالة

`fleet.kill("A")` ينهي عملية النسخة المتماثلة A. وتفشل محاولة اتصال الموازن
لذا يرسل الطلب إلى B، التي تقرأ السلة من المخزن.
`fleet.restart("A")` يبدأ عملية جديدة بمعرّف عملية جديد
ومنفذ جديد، ويُبلّغ الموازن بالعنوان الجديد. ثم تخدم النسخة A التي أعيد تشغيلها
سلة لم ترَ إنشاءها قط. هذه هي خاصية التوسع الأفقي: لا تملك أي نسخة متماثلة
أي شيء.

## أعِد المحاولة من دون تكرار الأثر الجانبي

الإخفاق الخطير هو أن تُتم نسخة متماثلة العملية ثم تتعطل قبل أن
ترسل الإجابة. يفعل خطاف الاختبار ذلك تحديداً لاستدعاء `cheese` :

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

تجعلان قاعدتان إعادة المحاولة آمنة:

- **معرّف JSON-RPC `id` جديد لكل محاولة.** لا يربط `id` إلا الاستجابة
  بطلبها. وتقتضي المواصفة أن يختلف عن أي طلب
  لا يزال المرسل بانتظار استجابته، ولا تقول شيئاً عما إذا كان العمل
  قد حدث بالفعل. تخصص SDK قيمة `id` جديدة لكل محاولة، لذا لا
  تستخدم `id` لاكتشاف التكرارات.
- **مفتاح العملية نفسه للغرض نفسه.** `add_item` و
  `create_basket` اشترط وجود `operation_key`. يحفظ المخزن كل مفتاح، لكل
  جهة رئيسية، مع بصمة للوسائط والنتيجة، ضمن المعاملة نفسها
  التي تُجري التغيير. وتُعيد المحاولة بالوسائط نفسها
  النتيجة المخزنة مع `replayed: true`. أما المحاولة باستخدام *وسائط* مختلفة، فيتم
  رفضها مع `Operation key already used for a different request`.

`client.py` لا تعيد المحاولة إلا للأدوات المخصصة للقراءة فقط أو للاستدعاءات التي تحمل مفتاح عملية.
تنتهي صلاحية المفاتيح والسلال، وبذلك يظل حجم المخزن محدوداً.

## اربط آثار التتبّع عبر النسخ المتماثلة

تحجز المواصفة `traceparent`, `tracestate`، و `baggage` مفاتيح
في [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context. `client.py` يرسل معرّف تتبّع واحداً للعملية بأكملها، ومعرّف امتداد جديداً لكل محاولة: `cheese`
يُسجل الموازن معرّف التتبّع الذي مرّره، وتكتب كل نسخة متماثلة سطراً بتنسيق JSON

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

للسجل
`tool_call` مع `trace_id`, `parent_span_id`, `jsonrpc_id`و
`operation_key`. وفي الناتج المتوقع، سجلت النسخة A
المحاولة المكتملة، وسجلت النسخة B إعادة التشغيل، وكلتاهما تحت معرّف التتبّع
`ba68082fee58d280957fa593d06a6a0d`. ابحث عن ذلك المعرّف وستجد الامتدادين.
يُتجاهل `traceparent` المشوّه، وتبدأ النسخة المتماثلة تتبّعاً جديداً.

يكتب هذا المختبر أسطر سجلات بدلاً من تصدير امتدادات OpenTelemetry، لذا يمكنك
قراءتها من دون مُجمِّع. وتتوافق أسماء الحقول مع ما
قد يرسله المُصدِّر.

## قِس زمن الاستجابة والاستدعاءات وعمليات المخزن

يحتوي جدول زمن الاستجابة على صف لكل عملية *نسخة متماثلة*, لذا تحصل النسخة المتماثلة التي أعيد تشغيلها
على صف جديد:

- **زمن بدء التشغيل بالمللي ثانية**: من إنشاء العملية إلى جاهزية `/healthz`.
- **الزمن البارد بالمللي ثانية**: أول طلب MCP عالجته تلك العملية.
- **وسيط الزمن الدافئ p50 بالمللي ثانية**: وسيط بقية الطلبات.
- **الطلبات** و **عمليات المخزن**: التي يحتسبها العميل، وكل
  مسار للنسخة المتماثلة، `/stats` وأسطر السجل. تتحقق الاختبارات من أن
  القيم الثلاث متطابقة.

هذه قياسات loopback على جهاز واحد. وهي توضح أين يُستهلك الوقت،
مثل بدء تشغيل المفسّر، لكنها لا تمثل زمن الاستجابة السحابي. وتتحقق الاختبارات من
الثوابت، لا من حدود زمنية: عالجت النسختان المتماثلتان الطلبات، وظلت الحالة محفوظة.

## قدّر التكلفة من القياسات التي أجريتها

`cost_estimate.py` هو **تقدير**, مصنّف على أنه ممارسة هندسية. فهو
ليس فاتورة أو قائمة أسعار أو متطلباً للبروتوكول:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

لا تتضمن الدورة الأسعار، لأنها تتغير وتعتمد على المنطقة
والعملة. انسخ `prices.example.json` إلى `prices.json`، واملأ أسعار الوحدات
من صفحات أسعار Azure المرتبطة، ثم شغّل:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

يستخدم التقدير أحجام vCPU والذاكرة المطابقة لـ `infra/main.bicep`. ولا
يخصم الحصة المجانية الشهرية، لأنها مشتركة بين كل
التطبيقات في اشتراكك. يبالغ التوسع الخطي في تقدير الحوسبة لتطبيق مزدحم،
ويقلل من تقديرها عندما `minReplicas` تُبقي النسخ المتماثلة الخاملة قيد التشغيل، لذا قارن التقدير
بالأرقام الفعلية إذا نشرت التطبيق.

## التدفقات طويلة الأمد مقابل حدود الاستضافة

تناسب استدعاءات الأدوات القصيرة أي مضيف تقريباً. أما `subscriptions/listen` التدفق
فمختلف: إنه طلب واحد تظل استجابته مفتوحة.

| السؤال | `subscriptions/listen` (البروتوكول) | Azure Container Apps | Azure Functions، مشغّل HTTP |
| --- | --- | --- | --- |
| ما المدة التي يمكن أن يستغرقها الطلب الواحد؟ | لا حد أقصى في البروتوكول. يظل التدفق مفتوحاً حتى يلغيه العميل أو ينهيه الخادم أو يُغلق النقل. | مهلة الطلب في [المدخل هي 240 ثانية](https://learn.microsoft.com/azure/container-apps/ingress-overview). ويضيف المدخل المميز، الذي يعمل على ملف تعريف حمل عمل مخصص مدفوع، [مهلة خمول للطلب مدتها 4–30 دقيقة](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (والافتراضي 4). | يجب أن تستجيب الدالة التي تُشغّل عبر HTTP خلال [230 ثانية](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) في كل الخطط. بعد ذلك يتلقى المستدعي `502` بينما تواصل الدالة العمل. |
| حد تنفيذ منفصل | لا يوجد. | لا يوجد حد لكل طلب يتجاوز حد المدخل. تظل النسخ المتماثلة قيد التشغيل حتى تقليصها. | مهلة الدالة: 5 دقائق افتراضياً، و10 دقائق كحد أقصى في خطة Consumption. و30 دقيقة افتراضياً في خطط Flex Consumption وPremium وDedicated. |
| ما الذي يحدث عندما ينتهي التدفق على نحو غير متوقع؟ | يُغلق [النقل من دون نتيجة إكمال](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). يجوز للعميل إعادة الاتصال، ويجب أن يرسل `subscriptions/listen` مجدداً، وينبغي له جلب الحالة الحالية، لأن الإشعارات الفائتة لا يعاد تشغيلها. | قواعد البروتوكول نفسها. وقد يؤدي تقليص النطاق أو إصدار جديد إلى إنهاء التدفقات المفتوحة أيضاً. | قواعد البروتوكول نفسها، لكن ذلك يحدث بوتيرة أعلى بكثير. |
| مدى الملاءمة لهذا المختبر | غير مستخدم. أدوات هذا المختبر عبارة عن استدعاءات قصيرة. | ملائم للاستدعاءات القصيرة. أما التدفقات الطويلة فتحتاج إلى عميل يعيد الاتصال ويجلب البيانات مجدداً. | تلائم الاستدعاءات القصيرة هذا الخيار. لكن تدفق الاستماع طويل الأمد لا يلائم حد HTTP. |

حدود الاستضافة حقائق خاصة بالمنصة. أما قبول عمليات إعادة الاتصال المتكررة فهو
ممارسة هندسية، وليس متطلباً للبروتوكول. ولم يتم التحقق هنا من أن حد
240 ثانية في Container Apps يقطع تدفقاً يستمر في إرسال الأحداث.
اختبر ذلك في عملية النشر الخاصة بك قبل الاعتماد عليه.

## اختياري: النشر على Azure Container Apps بميزانية محدودة

> [!IMPORTANT]
> **نشر لم يتم التحقق منه.** جمّع مؤلفو الدورة الشيفرة وفحصوها باستخدام
> `infra/main.bicep` Bicep CLI 0.49.2، لكنهم لم ينشئوا الصورة أو
> انشره. تنشئ الخطوات موارد تُحتسب تكلفتها: سجل حاويات Basic
> وحساب تخزين ومساحة عمل Log Analytics وتطبيق حاويات.
> ترسل الميزانية تنبيهات لكنها لا توقف الإنفاق، وقد تتأخر بيانات التكلفة من 8 إلى 24 ساعة. أزِل كل الموارد عند الانتهاء.
> أزِل كل الموارد عند الانتهاء.

`infra/main.bicep` تحافظ على صغر حجم عملية النشر:

- `minReplicas: 0` افتراضيًا، لذا فإن التطبيق [يتدرج إلى الصفر](https://learn.microsoft.com/azure/container-apps/scale-app)
  ولا تُفرض أي رسوم استخدام أثناء الخمول.
- `maxReplicas: 2`، وهو الحد الأقصى الذي يسمح به القالب.
- التقارب في الجلسة `none`، ووضع المراجعة الواحدة، و0.25 vCPU مع 0.5 GiB لكل
  نسخة متماثلة.
- حد يومي لاستيعاب البيانات في Log Analytics وفترة احتفاظ مدتها 30 يومًا.
- ميزانية شهرية مع تنبيهات عند 50% و90% من التكلفة الفعلية، وعند 100% من
  التكلفة المتوقعة.
- تُسحب الصورة باستخدام هوية مُدارة، وتُمرر رموز الحامل العشوائية باعتبارها
  سرًا. يرفض الخادم بدء التشغيل خارج loopback عند استخدام رموز
  الاختبار العامة.

> [!WARNING]
> يثبّت القالب ملف SQLite من مشاركة Azure Files. وهذا يُبقي
> هذا التمرين مقتصرًا على عنصر متغير واحد، لكن استخدام SQLite عبر نظام ملفات شبكي
> آمن فقط في حالات التزامن المنخفض، وفقًا لـ
> [إرشادات SQLite نفسها](https://www.sqlite.org/useovernet.html). أما بالنسبة إلى
> حركة المرور الحقيقية، فضع عقد التخزين نفسه في قاعدة بيانات مُدارة.

انشر باستخدام PowerShell 7 وAzure CLI. `az acr build` تنشئ الصورة في
Azure، لذا لا تحتاج إلى Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

يطبع البرنامج النصي عنوان URL لـ MCP ويضبط `TWO_REPLICAS_TOKEN` و
`TWO_REPLICAS_BOB_TOKEN` في جلسة PowerShell من دون طباعتهما.

لقياس نسختين متماثلتين دافئتين، ارفع الحد الأدنى أثناء القياس فقط:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

لقياس بدء التشغيل البارد، انتظر حتى يتدرج التطبيق إلى الصفر. يحدث تقليص النطاق
بعد فترة تهدئة، لذا تحقق باستخدام
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ثم شغّل العميل مرة أخرى. يتضمن طلبه الأول بدء تشغيل النسخة المتماثلة.

تأتي أسماء النسخ المتماثلة من متغير البيئة `CONTAINER_APP_REPLICA_NAME` البيئة.
تأتي عمليات التخزين وربط آثار التتبع من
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

قِس التكلفة الفعلية في مدخل Azure: افتح **إدارة التكاليف** > **التكلفة
التحليل**, واضبط النطاق على مجموعة الموارد، واجمع حسب **المقياس**, واستخدم
الدقة اليومية. قارنها بمخرجات `cost_estimate.py` وعدّل
افتراضاتك. انتظر يومًا حتى تصل البيانات.

أزِل كل الموارد:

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

النتيجة المتوقعة: `7 passed`. يبدأ كل اختبار زوجًا خاصًا به من النسخ المتماثلة، لذا تستغرق
المجموعة دقيقة أو دقيقتين. أضف `-s` لعرض جدول زمن الاستجابة.

| المعيار | الاختبار |
| --- | --- |
| تتناوب الاستدعاءات بين عمليتين، ويعمل معرّف من إحدى النسختين المتماثلتين على الأخرى من دون ترويسة جلسة | `test_calls_alternate_and_handle_works_on_both_replicas` |
| يُرفض مستخدم آخر على كلتا النسختين المتماثلتين، ويحصل الطلب الذي لا يتضمن رمزًا على `401` | `test_other_principal_is_denied_on_either_replica` |
| اقتل النسخة المتماثلة التي أنشأت معرّفًا، وواصل العمل على الأخرى، ثم أعد تشغيلها واقرأ الحالة نفسها على كلتيهما؛ يظل bob مرفوضًا | `test_recycling_a_replica_preserves_authorized_state` |
| تُعاد محاولة التعطل بعد الالتزام باستخدام JSON-RPC جديد `id` ومفتاح العملية نفسه، من دون عنصر مكرر؛ ويُرفض استخدام المفتاح نفسه مع وسيطات مختلفة | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| يربط معرّف تتبع واحد موازن التحميل وكلتا النسختين المتماثلتين؛ وتبدأ رسالة غير سليمة `traceparent` تتبعًا جديدًا | `test_traceparent_correlates_spans_across_replicas` |
| يُقاس زمن الاستجابة البارد والدافئ، والطلبات لكل نسخة متماثلة، وعمليات التخزين، وتُحتسب بثلاث طرق وتُستخدم في تقدير موضّح التسميات | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ترفض النسخة المتماثلة المرتبطة بعنوان يتجاوز loopback رموز الاختبار العامة | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

اختبر فهمك:

- لماذا يستطيع موازن التحميل التحويل عند حدوث خطأ في الاتصال، لكنه لا يستطيع ذلك بعد أن
  يكون قد أرسل الطلب؟
- ما المشكلة التي ستحدث إذا أعادت المحاولة استخدام مفتاح العملية نفسه لكنها غيّرت
  العنصر؟
- أي الأرقام في الجدول ستتغير على Azure، وأيها ستبقى
  كما هي؟

## مصدر المعلومات

المواصفات (2026-07-28):

- [انعدام الحالة](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  و [`_meta` سياق التتبع](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [نقل Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [الاشتراكات والإلغاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

حزمة تطوير البرمجيات Python `mcp==2.3.0`
([الإصدار](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`، و `streamable_http_app()` مع
  `stateless_http=True` و `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` يحمل `_meta`الخاص بالعميل، بما في ذلك
  `traceparent`: `src/mcp/server/mcpserver/context.py` و
  `src/mcp/server/context.py`.
- طلب JSON-RPC جديد `id` لكل طلب: `src/mcp/shared/jsonrpc_dispatcher.py`.
- يظهر `502` من موازن التحميل على هيئة `MCPError` برمز `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure، على Microsoft Learn:

- [نظرة عامة على الإدخال](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [التقارب في الجلسة](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  و [إعدادات إدخال البيئة](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [قواعد التوسّع وحدود النسخ المتماثلة](https://learn.microsoft.com/azure/container-apps/scale-app),
  [فحوصات السلامة](https://learn.microsoft.com/azure/container-apps/health-probes),
  و [عمليات تحميل Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [الفوترة والمنحة المجانية](https://learn.microsoft.com/azure/container-apps/billing)
  و [متغيرات البيئة المضمنة](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [مهلات Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  و [حدود مشغّل HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [إنشاء الميزانيات](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  و [الحد اليومي لـ Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- الأسعار: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)، و
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

جمع مؤلفو الدورة ملفات `infra/main.bicep` (Bicep CLI 0.49.2،
من دون تحذيرات) وحلّلوها `infra/deploy.ps1` من دون أخطاء. لم يتم التحقق من:
نشر القالب، وإنشاء الصورة، وتشغيل برنامج النشر النصي،
وأقفال SQLite على Azure Files، وحذف الميزانية، واستعلامات KQL، والتكلفة الفعلية،
وكيفية تعامل Container Apps أو Functions مع `subscriptions/listen`
تدفق طويل.

## ما التالي

عُد إلى [المختبر 10، استراتيجيات النشر](../README.md)، أو اقرأ
[توسيع نطاق تطبيق MCP عديم الحالة](../../../05-AdvancedTopics/mcp-scaling/README.md)
للتعرّف على أنماط الإنتاج.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->