# مقارنة المهارات وبطاقات الخوادم والأحداث

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

المهارات وبطاقات الخوادم والأحداث هي امتدادات رسمية لـ MCP. وكلها
في المرحلة **التجريبية**: "نرحب بالاستخدام الفعلي. وتُوثَّق التغييرات المُخِلّة بالتوافق." وكل
منها يسهل الخلط بينه وبين ما ليس هو، ولا يمنح أي منها إذنًا
بفعل أي شيء. توضح هذه الصفحة ما يوحده كل منها، وكيف تعمل آلية
تدفقه، وما لا يثبته.

تخيل فندقًا. المهارة إجراء مطبوع يسلمك إياه مكتب الاستقبال،
مختومًا باسم المكتب الذي سلمه إليك. وبطاقة الخادم هي اللافتة
في الخارج. والحدث هو اتصال المكتب بغرفتك عند وصول طرد. ستقرأ
الإجراء قبل اتباعه، وتتحقق من اللافتة بمقارنتها بالشخص الموجود في
المكتب، وتقرر بنفسك ما إذا كنت ستنزل لاستلام الطرد.

الامتدادات معطلة افتراضيًا. يعلن الخادم عن امتداد في
`server/discover`، ولا يستخدمه العميل إلا بعد الاشتراك فيه ورؤية
ذلك الإعلان. وحزمة Python SDK التي يثبت هذا المختبر إصدارها، `mcp==2.3.0`، لا توفر دعمًا مدمجًا
لأي من الامتدادات الثلاثة: فالبحث في مصدرها لا يعثر على `skills/list`,
`skills/get`, `events/list`, `events/poll`، أو `server-card`. ولهذا فإن
الجزء الوحيد القابل للتشغيل في هذه الصفحة هو تمرين بطاقة الخادم الاختياري، الذي
ينفذه المختبر يدويًا.

## لمحة سريعة

| | المهارات | بطاقات الخوادم | الأحداث |
| --- | --- | --- | --- |
| **الامتداد** | `io.modelcontextprotocol/skills` | بطاقة خادم MCP، نوع الوسائط `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **المرحلة** | تجريبية، ولم تُحدد وجهتها النهائية بعد | تجريبية، ولم تُحدد وجهتها النهائية بعد | تجريبية، ولم تُحدد وجهتها النهائية بعد |
| **وسم المرحلة التجريبية في نظرة عامة على الامتدادات منذ** | 2026-10-29 (انتقلت المواصفة أيضًا إلى `specification/beta/` في ذلك اليوم) | 2026-10-29 | 2026-11-20 (أُضيفت المواصفة في المرحلة التجريبية بتاريخ 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)، نهائي. فُتح في 2026-04-23 ودُمج في 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)، نهائي. فُتح في 2026-01-21 ودُمج في 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)، نهائي. فُتح في 2026-10-05 ودُمج في 2026-11-19. |
| **ما يوحده** | تقديم مهارات الوكلاء عبر MCP: `skills/list`, `skills/get`، و `resources/directory/read`الاختياري، وإدخال مهارة يتضمن بيانات وصفية في المقدمة وقائمة ببصمات الملفات. تُقرأ الملفات باستخدام `resources/read`. | مستند JSON يصف هوية خادم واحد وتفاصيل الاتصال به قبل الاتصال، ويُعثر عليه عبر فهرس ذكاء اصطناعي في `/.well-known/ai-catalog.json` | الاشتراك في أحداث الأنظمة المصدرية باستخدام وسائط: `events/list`، ثم التسليم بالاستطلاع (`events/poll`)، أو الدفع (`events/stream`)، أو خطاف الويب (`events/subscribe`) مع مؤشر قابل للاستئناف |
| **من يقدمه** | خادم MCP متصل، عبر اتصال MCP الخاص بك | مشغّل الخادم، على أصل HTTP. ويمكن للفهرس الإشارة إلى بطاقات على نطاقات أخرى. | خادم MCP متصل يربط نظامًا مصدريًا، مثل نظام البريد أو الحوادث |
| **متى تقرؤه** | بعد أن يعلن `server/discover` عن الامتداد، عندما ينشئ المضيف قائمة مهاراته أو يختار النموذج أو المستخدم مهارة | قبل الاتصال بخادم HTTP بعيد، مثلًا لإعداد الاتصال | بعد أن يعلن `server/discover` عن الامتداد، عند الاشتراك وكلما وصل حدث |
| **ما لا يثبته** | أن المهارة آمنة أو أن كاتبها هو من تظنه. تثبت البصمات أن الملف يطابق الإدخال، لا أن أيًا منهما جدير بالثقة. ولا يدل اسم المهارة على هوية مؤلفها أو على اعتمادها. | أي أمر على نحو موثوق. يجب على العملاء عدم التعامل مع محتويات البطاقة بوصفها مرجعًا موثوقًا لقرارات الأمان أو التحكم في الوصول. وقد يختلف دعم الامتدادات من مستخدم إلى آخر. ولا تسرد البطاقة أي أدوات. | أن الحمولة صحيحة أو آمنة. الحمولات غير موثوقة، شأنها شأن نتائج الأدوات. ولا يمنح استلام حدث الوكيل إذنًا بالتصرف مطلقًا. |
| **ليس هو نفسه** | مهارات المورّدين، مثل [المهارات في وكلاء Microsoft Foundry (معاينة)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)، التي تؤلفها وتدير إصداراتها داخل ذلك المنتج. أو مهارات نظام الملفات المحلي، التي يجب على المضيفين عدم السماح لمهارة يقدمها MCP بانتحالها. أو أداة تعمل على الخادم بدلًا من توجيه النموذج. | إدخال سجل `server.json`، يقدمه الناشر إلى MCP Registry ضمن نطاق أسماء مُصادق عليه. `server/discover`، وهو حي وخاص بكل اتصال. أو فهرس خاص بمستخدم للأدوات المسموح لك باستدعائها. | `notifications/tools/list_changed` وبقية عناصر عائلة `list_changed` ، التي تقتصر على الإبلاغ عن تغير قائمة ولا تحمل وسائط أو حمولة أو مؤشرًا. `notifications/resources/updated`. أو المهام التي تتتبع عملية بدأها العميل بنفسه. |
| **الدعم في `mcp==2.3.0`** | لا يوجد | لا يوجد. يجلب هذا المختبر البطاقات ويتحقق منها باستخدام شيفرته الخاصة. | لا يوجد |
| **في هذا المختبر** | تُقارن هنا، ولا تُشغّل | التمرين [التجريبي الاختياري](README.md#elective-check-a-server-card-against-serverdiscover) | تُقارن هنا، ولا تُشغّل |

لمقارنة إدخال السجل وبطاقة الخادم و `server/discover`و `tools/list`
جنبًا إلى جنب، راجع
[أربع طرق للتعرف على خادم](README.md#four-ways-to-learn-about-a-server).

## اكتشاف المهارات المرتبط بالمصدر

تتكون هوية المهارة من تسمية المضيف للخادم الذي قدمها
ومعرّف URI الخاص بها. يمكن لخادمين أن يقدما
`skill://refunds/SKILL.md`، وتكونان مهارتين لا علاقة بينهما.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. يعلن الخادم عن `resources` و `io.modelcontextprotocol/skills` في
   `server/discover`. يستدعي العملاء `skills/list` و `skills/get` فقط بعد
   رؤية ذلك الإعلان.
2. `skills/list` يعيد البيانات الوصفية في مقدمة كل مهارة وقائمة كاملة
   بملفاتها مع بصمات SHA-256 وأحجامها. عندما لا يملك المضيف سوى URI،
   `skills/get` يعيد ذلك الإدخال وحده. ويعيد URI غير المعروف `-32602`.
3. عندما يقرأ المضيف ملفًا مدرجًا، يجب عليه التحقق من الحجم والبصمة،
   ويجب عليه عدم استخدام محتوى غير مطابق. ويجب عليه أيضًا مقارنة
   `SKILL.md` البيانات الوصفية في المقدمة بالإدخال.
4. يجب على المضيفين وسم محتوى المهارة بخادمها الأصلي عند نقطة
   دخوله إلى سياق النموذج، ويجب تحديد الخوادم بتسمية يعينها المضيف،
   لا باستخدام `serverInfo.name`.
5. إذا احتفظ المضيف بموافقة، فيجب عليه ربطها بكل `uri` و
   `digest` في الإدخال. وأي مجموعة مختلفة تعني إلغاء الموافقة،
   ويجب على المضيف طلبها مجددًا قبل التحميل أو التنفيذ.

الاكتشاف ليس إذنًا. يجب على المضيفين التعامل مع محتوى المهارة بوصفه مدخلًا غير موثوق،
ويجب عدم اعتباره أعلى سلطة من بقية السياق. ويتطلب تنفيذ الشيفرة على جانب
المضيف وحقل `allowed-tools` موافقة صريحة لكل مهارة. وتسمح
المواصفة للمضيفين باشتراط الموافقة للتحميل نفسه؛ وتتبع ممارسة هذا المختبر
ذلك، وتطلب الموافقة مجددًا كلما تغيرت قائمة الملفات.

يختبر [تمرين المهارات الاختياري](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
كل خطوة مرقمة مقابل لقطات مسجلة في
`SkillsElectiveTests` ضمن
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
لا يوجد خادم `skills/list` حي في هذا المختبر.

## استرجاع بطاقة خادم عامة

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ينبغي للعملاء الذين يجرون اكتشافًا على مستوى النطاق تجربة
   `/.well-known/ai-catalog.json`.
2. يحتوي إدخال بطاقة الخادم على `identifier`، و `type` بقيمة
   `application/mcp-server-card+json`، وواحد فقط من `url` أو `data`.
3. ينبغي للعميل إرسال `Accept: application/mcp-server-card+json` عندما
   يجلب البطاقة. ويمكن للخادم استضافة بطاقته في
   `<streamable-http-url>/server-card`.
4. يجب أن تستخدم البطاقات المستضافة HTTPS في بيئة الإنتاج. أما HTTP فهو للتطوير المحلي
   فقط، ولهذا يقتصر التمرين الاختياري على `127.0.0.1`.
5. ينبغي للعملاء التحقق من ادعاءات البطاقة بمقارنتها بالاتصال الحي،
   وتفضيل قيم وقت التشغيل عند وجود اختلاف. ويجب على العملاء عدم التعامل مع
   محتويات البطاقة بوصفها مرجعًا موثوقًا لقرارات الأمان أو التحكم في الوصول.

الاكتشاف ليس إذنًا. البطاقة وصف عام مسبق. وهي
لا تعدد الأدوات، وليست خاصة بمستخدم، ويُتفاوض على دعم الامتدادات
في `server/discover`.

## تسليم الأحداث من الأنظمة المصدرية

يوضح هذا التسلسل التسليم بالاستطلاع. ويقدم الدفع وخطاف الويب
الشكل نفسه لواقعة الحدث.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. يجب على العميل عدم إرسال طلبات `events/*` إلى خادم لم
   يعلن عن الامتداد.
2. `events/list` يصف كل نوع من الأحداث. يشترك العميل باستخدام اسم
   ووسائط، ويعني المؤشر `null` «البدء من الآن».
3. كل واقعة هي `{eventId, name, timestamp, data, cursor}`. ويحفظ العميل
   المؤشر ويستأنف منه.
4. `truncated: true` يعني أنه ربما تم تجاوز أحداث. وينبغي للعملاء التعامل
   مع ذلك بوصفه فجوة وحفظ المؤشر الجديد.
5. يجب التعامل مع الحمولات بالحذر نفسه المتبع مع نتائج الأدوات،
   وينبغي للعملاء تنقيتها أو عزلها قبل وصولها إلى نموذج.

الاكتشاف ليس إذنًا. لا يمنح استلام حدث الوكيل إذنًا
بالتصرف. وتخضع استدعاءات الأدوات اللاحقة لتفويض MCP المعتاد، وكذلك
لبوابة الموافقة على الأدوات نفسها في مضيف مثل مضيف هذا المختبر.

> [!NOTE]
> تدفقات العمل الثلاثة هذه تجريبية واختيارية. لا تحتاج إليها لإكمال
> المختبر. راجع [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview)
> لمعرفة المرحلة الحالية قبل البناء على أي منها.

## مصادر المعلومات

المراحل وتواريخها:

- [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview),
  وهي مصدر وسم كل مرحلة ووصف المرحلة التجريبية. ويحدد تاريخها في
  `modelcontextprotocol/modelcontextprotocol` تواريخ الوسوم:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29، المهارات وبطاقات
  الخوادم) و `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20، الأحداث).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «نقل مواصفة المهارات إلى مسار المواصفة/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «إضافة مواصفة امتداد الأحداث في المرحلة التجريبية»، 2026-11-19.
- تواريخ طلبات سحب SEP مأخوذة من GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  و [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

تدفقات العمل والقواعد:

- المهارات:
  [نظرة عامة](https://modelcontextprotocol.io/extensions/skills/overview) و
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (التفاوض على القدرات L35-67، ومعرّفات URI للمهارات L196-205، والسلامة L476-512،
  واعتبارات الأمان L921-958).
- بطاقات الخوادم:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) و
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (معرّف URI المعروف L20-31، وإدخالات الفهرس L33-43، وتدفق العميل L102-126،
  والاتساق L146-179، وموقع الاستضافة L181-200، وأمان النقل
  L287-290).
- الأحداث:
  [نظرة عامة](https://modelcontextprotocol.io/extensions/events/overview) و
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (المقدمة L11-17، والبديل L78، ومؤشر الاستطلاع L281، والفجوات L689،
  والحمولات غير الموثوقة L823-831، والتفويض L837-843).
- مهارات المورّدين:
  [استخدام المهارات مع وكلاء Microsoft Foundry (معاينة)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  لم يُتحقق مما إذا كانت هذه الميزة تستطيع استخدام المهارات التي يقدمها MCP.
- دعم SDK: لم يُسفر البحث في حزمة `mcp==2.3.0` المثبتة عن أسماء
  الأساليب ومعرّفات الامتدادات المذكورة أعلاه عن أي نتائج.

العودة إلى [المختبر](README.md) أو إلى [مساهمات المجتمع](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->