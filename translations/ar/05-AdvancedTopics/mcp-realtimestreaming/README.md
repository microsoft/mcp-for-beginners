# معالجة البيانات الآنية عبر MCP

> يستهدف هذا الدرس [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

تستخدم الأمثلة القابلة للتشغيل Python **3.13.17** و `mcp` **2.3.0** من
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**المرحلة 5 · متقدم · المدة التقديرية 60–120 دقيقة**, باستثناء الإعداد والتنزيلات،
والتهيئة السحابية. أكمل [الوحدة 09](../../09-CaseStudy/README.md)
وأعِدّ [بيئة الاختبار المحلية](../README.md#run-and-validate).
الوسيط خدمة تتلقى الأحداث وتوزعها بين التطبيقات.
يحدد اشتراك Pulsar كيفية مشاركة المستهلكين للرسائل والإقرار باستلامها.
الأحداث المرسلة من الخادم (SSE) هي طريقة يرسل بها الخادم الأحداث عبر HTTP.

## أهداف التعلم

- ميّز بين تدفق بيانات الوسيط وتدفق استجابات MCP.
- عالج دفعة أحداث محدودة مع الإبلاغ عن التقدم ضمن نطاق الطلب.
- طبّق سياسات التحكم في التدفق والإلغاء والترتيب وإعادة التشغيل.
- اختر بين مقبض مهمة واشتراك وتقدم الطلب، و
  تعافَ من إخفاق كل منها.
- صمّم تكاملًا مع Kafka/أو Pulsar خلف نقطة نهاية MCP قابلة للتشغيل البيني.

## شغّل المثال

ابدأ بـ `stream_observations` في
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). يعالج من 1 إلى 10
ملاحظات اصطناعية، ويبلغ عن التقدم بعد كل واحدة، ويعيد نتيجة
منظمة نهائية. القيم الاصطناعية بيانات اختبار صريحة، وليست خيارًا
احتياطيًا للإنتاج عند تعطل وسيط.

من `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

يستدعي الاختبار عبر SDK الرسمي، ويتحقق من ترتيب الملاحظات وتحديثات التقدم
الثلاثة، ويتحقق من النتيجة النهائية `resultType: "complete"`.
في مخرجات العميل، ابحث عن نتيجة تحتوي على ثلاث ملاحظات ذات قيم
تسلسلية `0`, `1`، و `2`. إذا فشل استيراد Python، ففعّل
البيئة من [إعداد الوحدة](../README.md#run-and-validate).
يوضح [محوّل قائمة الانتظار](../../../../05-AdvancedTopics/samples/queue_transport.py) قوائم انتظار محدودة
تحتوي على رسالة واحدة وتنظيفًا حتميًا لوسيلة النقل.

## ثلاثة تدفقات مختلفة

| التدفق | الغرض | مدة البقاء |
| --- | --- | --- |
| موضوع الوسيط | الأحداث الدائمة ونقاط التحقق | مستقل عن MCP |
| استجابة الأداة/التقدم | الإبلاغ عن عمل عملية واحدة | ذلك الطلب |
| `subscriptions/listen` | إشعارات التغييرات عند الاشتراك فيها | تدفق POST واحد |

لا ترسل بيانات القياس عن بُعد العشوائية بوصفها إشعارات بتغييرات موارد MCP، ولا تُبقِ
طلب أداة مفتوحًا إلى الأبد ليكون اشتراكًا عامًا في وسيط. اعرض استعلامات
أو لقطات أو مقابض مؤشرات موضعية يصدرها الخادم، بما يناسب
التطبيق. يجب أن تنتهي صلاحية المقابض، وأن تكون قابلة للإبطال، وأن يُتحقق من أذوناتها عند كل استخدام.

لا يتضمن MCP تهيئةً على مستوى الاتصال أو جلسة بروتوكول. يؤدي انقطاع
تدفق الاستجابة إلى فقدان الطلب الجاري؛ ولا يستأنف Streamable HTTP الحالي
التدفق عبر معرّفات أحداث SSE أو `Last-Event-ID`. ويمكن لمؤشر موضعي على مستوى التطبيق
دعم إعادة تشغيل مقصودة، لكنه لا يتيح استئناف النقل.

## اسأل مجددًا لاحقًا، أو أخبرني عند حدوث تغيير، أو أخبرني بسير العمل

عندما يتعذر على العميل انتظار الرد ببساطة، فهو يطرح واحدًا من ثلاثة
أسئلة. تجيب MCP ‏2026-07-28 عن كل سؤال بآلية مختلفة، ولكل منها
طريقة إخفاق مختلفة. اختر الآلية وفقًا للسؤال الذي تطرحه، لا وفقًا لكلمة
«التدفق»:

| النمط | آلية MCP | التدفق المستخدم | من يبدأه | ما يحدث عند الإخفاق | ما يفعله العميل لاحقًا | المختبر |
| --- | --- | --- | --- | --- | --- | --- |
| **اسأل مجددًا لاحقًا** | امتداد Tasks، `io.modelcontextprotocol/tasks`. وهو امتداد تجريبي تختار الاشتراك فيه، وليس جزءًا من البروتوكول الأساسي. يعيد الاستدعاء مقبض مهمة؛ ثم تستخدم `tasks/get`, `tasks/update`و `tasks/cancel`. | لا يوجد تدفق مفتوح. كل استطلاع طلب قصير له استجابته الخاصة. | يعلن العميل عن الامتداد. ويقرر الخادم، لكل طلب، ما إذا كان سيعيد مقبضًا. | الاستدعاء من متصل آخر لـ `tasks/get` يحصل على `-32602`. ويُقَرّ بـ `tasks/cancel` بينما لا تزال المهمة `working`. | احفظ معرّف المهمة في تخزين دائم، واستطلع الحالة على فترات `pollIntervalMs` حتى تصل المهمة إلى حالة نهائية. | [مختبر Tasks](../mcp-tasks/README.md#run-the-lab) |
| **أخبرني عند تغيّر الفهرس** | أساسي `subscriptions/listen`، مع عوامل تصفية مثل `toolsListChanged` أو `resourceSubscriptions`، وإقرار، وإشعارات موسومة بمعرّف الاشتراك. | تدفق الاستجابة طويل الأمد الخاص بطلب الاستماع نفسه. | العميل، عبر تحديد أنواع الإشعارات التي يريدها. | ينتهي التدفق من دون `subscriptions/listen` نتيجة. ولا يُعاد تشغيل تغيير حدث أثناء انقطاعه. | أعِد الاستماع بمعرّف طلب جديد، وانتظر الإقرار الجديد، ثم أعد قراءة ما تعتمد عليه. | [مختبر الاشتراكات](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **أخبرني بسير هذا الطلب** | أساسي `notifications/progress`، ويُطابَق عبر `progressToken` الذي أرسله الطلب في `_meta`. | تدفق الاستجابة الخاص بذلك الطلب وحده. | العميل، بإرسال `progressToken`. ويقرر الخادم ما إذا كان سيبلغ عن التقدم. | تُفقد الإجابة بعد وصول التقدم إلى 2 من 2. لا شيء يستأنف التدفق أو يعيد تسليم الإجابة. | أعِد القراءة لمعرفة النتيجة، أو أرسل طلبًا جديدًا بمعرّف طلب جديد. أرسل مفتاح عملية مع عمليات الكتابة. | [مختبر الاشتراكات، تدفق الاستدعاء](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

يمكنك استخدامها معًا. يُبقي مختبر الاشتراكات تدفق استماع مفتوحًا
أثناء استدعائه أداةً تبلغ عن التقدم، ويميّز العميل بين الاثنين
بواسطة `subscriptionId` و `progressToken`.

### التقاط التتبعات والتحقق منها

يأتي كل تتبع إخفاق أدناه من تشغيل فعلي لشيفرة الخادم الخاصة بالمختبرات،
وليس من مثال مكتوب يدويًا. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) يشغّل
كل سيناريو في عملية Python منفصلة، ويسجل كل رسالة، ويحقن
إخفاقًا واحدًا. من `05-AdvancedTopics/mcp-realtimestreaming/traces`شغّل:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` يعيد تشغيل المختبرين ويقارن التقاطًا جديدًا بـ
التركيبات المحفوظة. ويطبع `Checked 3 fixtures: a fresh capture of each lab matches.`
شغّل النص البرمجي من دون `--check` لإعادة كتابة التركيبات بعد تغيير أحد المختبرات.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) يقرأ التركيبات المحفوظة فقط، لذا فهو
لا يحتاج إلى شبكة. وينتهي بـ `Ran 19 tests` و `OK`، ويسمى كل اختبار
باسم الادعاء الذي يتحقق منه، مثل
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

اختُصر كل مقتطف إلى سطر واحد لكل رسالة:

- `->` تعني من العميل إلى الخادم، و `<-` تعني من الخادم إلى العميل، و `XX` تعني رسالة من الخادم
  أسقطها مرحّل الاختبار.
- `#` تُظهر الأسطر ما شاهده تطبيق العميل، أو خطوة اتخذها المختبر.
- لا تتضمن المقتطفات `jsonrpc`، أي إصدار البروتوكول الخاص بكل طلب، `_meta` (ومعلومات العميل وإمكاناته
  ، وتلميحات التخزين المؤقت ومدد الصلاحية والطوابع الزمنية للمهام،)، والمحتوى
  `isError: false`، و `type`الخاص بالمورد `uri` و `mimeType` في نتائج القراءة. كما لا تتضمن تبادلات
  و `server/discover` . وهي تحتفظ بـ `tools/list`
  ومعرّف الاشتراك. تتضمن التركيبات `progressToken` كل الرسائل، ويتحقق
  من كل سطر في المقتطفات بمقارنتها بها. `test_readme_excerpts_come_from_the_fixtures`
  فشل التتبع: اسأل مجددًا لاحقًا

### المصدر:

tasks-ask-again-later.json [التُقط من](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
مختبر Python Tasks [عبر Streamable HTTP داخل الذاكرة. كل زوج من](../mcp-tasks/solution/python/README.md)
و `->` يمثل طلب POST واحدًا واستجابته عبر `<-` HTTP. أليس وبوب عميلان منفصلان لكل منهما رمز حامل خاص به، لذا يبدأ كل منهما بمعرّف الطلب 1، مع
استبدال معرّف المهمة العشوائي، ولا تسجل التركيبة
الترويسة. `server/discover`. `<taskId>`
ما الذي يوضحه `Authorization`
أن مقبض المهمة ليس بيانات اعتماد، وأن إقرار الإلغاء

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ليس نهاية العمل. يُرفض طلب بوب، وتظل مهمة أليس:** إلى أن يُظهر استطلاع لاحق
في
يصف `working` الرد نفسه، ويصف `cancelled`.

المهمة. تأتي هذه القواعد من `tasks/get` مواصفة Tasks `resultType: "complete"` إلغاء المهمة
«عند النجاح، `status` يجب
[على الخادم الإقرار بالطلب بنتيجة فارغة». وقد تظل الحالة التي يمكن ملاحظتها للمهمة](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [مسموحًا لها أن](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  بلا تغيير **أو تظل في حالة أخرى غير نهائية** بعد الإقرار». «الإلغاء
  تعاوني "**يشير الطلب إلى النية، ويقرر الخادم ما إذا كان** سيستجيب لها ومتى».» `working` (اعتبارات الأمان
  «يجب) على الخوادم
  **إجراء فحوصات المصادقة والتفويض لكل طلب متعلق بمهمة، للتأكد من أن العميل مخوّل بالوصول إلى المهمة».**: استطلاع المهام
  «ينبغي
- [على العملاء](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  حفظ معرّفات المهام في تخزين دائم كي يمكن **استئناف الاستطلاع بعد تعطل أو إعادة تشغيل».** بالنسبة إلى «معرّف غير صالح أو غير موجود
  »، فإن
  أخطاء البروتوكول
- [في المواصفة تقول: «يجب](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  على الخوادم **إرجاع هذا الخطأ عند** »، أي
  . ولا تحدد

المواصفة خطأً لحالة مهمة متصل آخر. وإرجاع الخطأ نفسه هو `taskId`الممارسة
[المتبعة في المختبر،](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
حتى لا يتمكن المتصل من **معرفة ما إذا كانت مهمة شخص آخر موجودة. كما تسمح المواصفة للعميل بالتوقف عن** الاستطلاع بمجرد استدعائه `tasks/get`. إذا كانت النتيجة مهمة لك، فواصل `-32602`الاستطلاع: فقد يكتمل العمل لاحقًا بوصفه
فشل التتبع: أخبرني عند تغيّر الفهرس
`-32602` المصدر:
[subscriptions-catalog-changes.json](../mcp-tasks/README.md#practice-in-this-lab)التُقط من
مختبر الاشتراكات
عبر تدفقات SDK الرسمية داخل الذاكرة، التي تحمل الرسائل نفسها التي تحملها `tasks/cancel`stdio.
، و `completed`.

### تمثل ثلاثة اتصالات للعميل بخادم واحد و

لوحة واحدة. معرّفات الطلبات هي المعرفات الخاصة بـ SDK، ولم يُحجب أي شيء.
[ما الذي يوضحه](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
يحصل تدفق الاستماع الجديد على معرّف جديد وإقرار جديد، لكنه لا يتلقى التغيير الذي فاته. ولا يعرف العميل [إلا بإعادة قراءة اللوحة، التي انتقلت من](../../03-GettingStarted/19-subscriptions/README.md)
المراجعة 0 إلى المراجعة 1.
تأتي هذه القواعد من صفحة `A`, `writer`الاشتراكات `B` :
الإقرار

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**«يجب:** على الخادم إرسال
بوصفها أول رسالة تحمل معرّف الاشتراك ضمن
`Missed during disconnect` تحت
الإغلاق السلس

يشير إغلاق وسيلة نقل من دون نتيجة الإكمال إلى «انقطاع غير متوقع، ويجوز للعميل
[اعتباره محفزًا لإعادة](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
الاتصال». وفي stdio، «يجب على العميل

- [إعادة إرسال](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  لإعادة إنشاء اشتراكاته؛ إذ لا يحتفظ الخادم بحالة الاشتراك **عبر عمليات إعادة الاتصال».»** لا تعيد أي رسالة على التدفق الجديد تسليم التغيير الفائت، لذا فإن إعادة القراءة بعد `notifications/subscriptions/acknowledged` الإقرار الجديد هي الطريقة التي يلحق بها العميل بالتغييرات. يشترك المختبر في تحديثات مورد واحد. تستخدم
  عوامل التصفية `_meta` و
  `io.modelcontextprotocol/subscriptionId`".
- [التدفق نفسه للاستماع والإقرار، كما تستخدم](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  للتعافي، لكن هذا التتبع لا يختبرها.
  فشل التتبع: أخبرني بسير هذا الطلب **المصدر:** progress-request-status.json
  التُقط من أدوات **مختبر الاشتراكات** و `subscriptions/listen` عبر تدفقات الذاكرة نفسها. الاتصال
  لديه بالفعل تدفق استماع
  مفتوح. يُسقط المرحّل استجابتين: النتيجة بعد

إشعاري التقدم، والرد على
مفتاح
. ثم تنتهي مهلة SDK البالغة ثانية واحدة وتُبلغ عن `toolsListChanged`, `promptsListChanged`ما الذي يوضحه
`resourcesListChanged` وصل التقدم إلى 2 من 2، لكن الرد لم يصل أبدًا، لذا فإن
النتيجة لـ

### تأخر التتبع: أخبرني بسير هذا الطلب

المصدر: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
التُقط من `import_tasks` مختبر الاشتراكات `add_task` وأدواته عبر
تدفقات الذاكرة نفسها. الاتصال `C` لديه بالفعل تدفق استماع
`listen-1` مفتوح. يُسقط المرحّل ردّين: النتيجة بعد `import_tasks` إشعاري التقدم، والرد على طلب ذي مفتاح
. ثم تُبلغ مهلة SDK البالغة ثانية واحدة عن `add_task`ما الذي يوضحه
وصل التقدم إلى 2 من 2، لكن الرد لم يصل أبدًا، لذا فإن `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ما الذي يوضحه:** وصل التقدم إلى 2 من 2، لكن الرد لم يصل أبدًا، لذا فإن
أخبر التقدّم العميل بأن العمل جارٍ، لا كيف انتهى. ويتعرّف العميل
على نتيجة الاستيراد من خلال القراءة، ويعيد محاولة الكتابة كطلب جديد
(بمعرّف 4، لا 3) باستخدام مفتاح العملية نفسه، الذي لا يطبّقه الخادم
مرتين.

تأتي هذه القواعد من المواصفة:

- [سجل التغييرات، التغيير الرئيسي 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «الإشعارات المرتبطة بالطلب، مثل `notifications/progress` و
  `notifications/message` تواصل التدفق عبر قناة الاستجابة الخاصة بـ
  الطلب الذي تتعلق به، وليس عبر `subscriptions/listen` قناة التدفق».
- [سجل التغييرات، التغيير الرئيسي 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «يؤدي تعطل قناة الاستجابة إلى فقدان الطلب الجاري؛ وعلى العملاء **يجب**
  إعادة إصداره كطلب جديد بمعرّف طلب جديد».
- [التقدّم](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  إشعارات التقدّم **يجب** أن تتوقف بعد الإكمال».
- [الإلغاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  على stdio، «يجب على العميل **يجب** إرسال `notifications/cancelled`
  إشعار يشير إلى معرّف الطلب». أما على Streamable HTTP، «يُعد إغلاق قناة استجابة
  SSE إشارة الإلغاء».

في هذه التدفقات الموجودة في الذاكرة، كما في stdio، يشترك تحديث الاستماع والتقدّم في قناة واحدة؛
ويُبقيانهما منفصلين. على `subscriptionId` و `progressToken` يبقيانهما منفصلين. وعلى
على Streamable HTTP، كان التقدّم سينتقل عبر قناة الاستجابة الخاصة بـ `tools/call` الخاصة به عبر SSE
قناة الاستجابة. `-32001` هو رمز انتهاء المهلة في Python SDK، وليس خطأً في المواصفة:
يترك سجل التغييرات `-32000` إلى `-32019` لتحديده بحسب التنفيذ. أما
`operation_key` الوسيط
اطّلع على [المكوّنات الجانبية للموثوقية](../../08-BestPractices/reliability-sidecars/README.md).

## ربط Kafka أو Pulsar خلف أداة

أبقِ خادم MCP القياسي واجهةً عامة، واستخدم وسيطًا
داخليًا. وبالنسبة إلى Kafka، حدّد تفويض الموضوع/والقسم،
ملكية مجموعة المستهلكين، وعمليات إيداع الإزاحة، ومعالجة التكرارات. وبالنسبة إلى Pulsar،
حدّد نوع الاشتراك، والإقرارات، والإقرارات السلبية، وسياسة
إعادة التسليم. لا تستخدم موضوعًا أو اشتراكًا يقدّمه النموذج لتجاوز
قائمة السماح.

حدّد حجم الطوابير الداخلية واستخدم الضغط العكسي بدلًا من الذاكرة غير المحدودة.
مرّر المواعيد النهائية والإلغاء، وأغلق المستهلكين ضمن إجراءات
التنظيف عند انتهاء دورة الحياة. افصل بين الإقرار بالاستلام ونجاح المعالجة.
سجّل نقطة تحقق آمنة فقط بعد استيفاء شرط الثابت الخاص بتطبيقك.
لا يضمن MCP ولا الوسيط تلقائيًا تنفيذ الأثر الجانبي مرة واحدة بالضبط.

في إنترنت الأشياء، استخدم وقت الحدث وتقبّل القراءات المتأخرة. أما عند اتخاذ
قرارات مالية أو تشغيلية، فلا تساوِ بين انخفاض زمن الاستجابة والصحة؛ حدّد سياسات البيانات القديمة و
أحمال إعادة التشغيل/والتعبئة السابقة
عن الطلبات التفاعلية، واحمِ الحصص المشتركة.

## اختبر الحدود ووثّقها

استبدل منتِج الملاحظات الاصطناعي بوسيط تتحكم فيه، مع الإبقاء على
واجهة الأداة محدودة النطاق. اختبر الأحداث المكررة وغير المرتبة، وتعطّل المستهلك،
وانتهاء صلاحية المؤشر، والإلغاء، وامتلاء طابور داخلي. قِس
عمر الحدث من البداية إلى النهاية، وكذلك زمن استجابة الطلب.

يختبر المثال المحلي حدود MCP؛ لكنه لا يثبت وجود
Kafka/أو اتصال بـ Pulsar، أو إعادة تشغيل دائمة، أو نشر سحابي، أو معدل نقل، أو
منصة كاملة لمعالجة الأحداث. اختبر ذلك باستخدام وسطاء مجهّزين.

تستخدم آثار الأعطال وسائل نقل في الذاكرة وساعةً وهمية. وهي لا تعرض
انقطاعًا حقيقيًا في الشبكة، أو تعطل قناة استجابة Streamable HTTP في منتصف
التقدّم، أو مختبر# مهام C#.

## تحقّق واسترجع

هل تدفق التقدّم الناتج عن استدعاء أداة واحد اشتراك دائم في وسيط؟
لا. فهو مرتبط بذلك الطلب؛ أما إعادة التشغيل الدائمة ونقاط التحقق فهي من
مسؤوليات التطبيق والوسيط على نحو منفصل. يعالج المثال المحلي دفعة
اصطناعية محدودة، لا أحداثًا مباشرة.

أقرّ خادم باستلام `tasks/cancel`. هل توقف العمل؟ ليس
بالضرورة. فالإلغاء تعاوني، لذا واصل الاستطلاع إذا كانت النتيجة مهمة. وإذا
انقطع تدفق الاستماع، فاستمع مجددًا وأعِد القراءة: لن يعيد التدفق الجديد
ما فاتك.

## ما التالي

**السابق:** [بحث الويب](../web-search-mcp/README.md) ·
**التالي:** [بحث الويب في الوقت الفعلي](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->