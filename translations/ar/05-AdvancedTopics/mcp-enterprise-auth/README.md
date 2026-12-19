# من أصدر هذا الرمز، ولمن؟

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يجيب كل رمز وصول عن سؤالين: من أصدره، ولمن هو موجّه؟ في
هذا المختبر، ستنفّذ ثلاث طرق للحصول على رمز لخادم MCP جنبًا إلى جنب،
باستخدام تجهيزات محلية. ثم تقرأ جهة إصدار كل رمز (`iss`)، والموضوع
(`sub`)، والجمهور (`aud`)، وتشاهد الخوادم ترفض الرموز التي
تجيب عن أيٍّ من السؤالين على نحو خاطئ.

تخيّل مبنى مكاتب. إن **شارة الزائر** تمثّل تفويض المستخدم: يطبعها مكتب الاستقبال
لضيف واحد، لطابق واحد، بعد تسجيل الضيف الدخول. أما **تصريح
شاحنة التوصيل** فيمثّل بيانات اعتماد العميل: يسمح بدخول مركبة، لكن لا يقف وراءها أي شخص،
لذا لا يمكنه فتح مكتب أي شخص. أما **شارة الموظف** التي يصدرها المقر
الرئيسي فهي تفويض مُدار من المؤسسة (EMA): يضمن المقر الرئيسي هوية
الموظف، ويستبدل مكتب الاستقبال المحلي تلك الرسالة بشارة للطابق. لا
يستخدم أحد رسالة المقر الرئيسي لفتح باب مباشرةً.

يغطي المختبر امتدادَي تفويض مستقرَّين، وتغييرًا في طريقة عثور العملاء على البيانات الوصفية،
والفحوصات التي تمنع إساءة استخدام الرموز:

- [التفويض المُدار من المؤسسة](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`، SEP-990، مستقر)
- [بيانات اعتماد عميل OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`، SEP-1046، مستقر)
- [اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  للجهات المُصدرة التي تتضمن مسارًا (SEP-2351)
- [رموز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  التي قد يرفض خادم التفويض إصدارها (SEP-2207)
- فحوصات جهة الإصدار في استجابة التفويض
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))، وبيانات اعتماد العميل
  المحفوظة لكل جهة مُصدرة

> [!IMPORTANT]
> كل ما يرد هنا عبارة عن تجهيزات تعليمية. موفّر الهوية وخوادم
> التفويض وخوادم MCP هي كائنات Python توقّع الرموز بمفاتيح ES256 مؤقتة
> وساعة ثابتة. لا تغادر الطلبات العملية. لا تنسخ هذه التجهيزات إلى بيئة
> الإنتاج. استخدم موفّر هويتك وMCP SDK بدلًا من ذلك.

## أهداف التعلّم

- ارسم التدفقات الثلاثة: تفويض المستخدم باستخدام رمز التفويض وPKCE،
  والتواصل بين الآلات (M2M) باستخدام امتداد بيانات اعتماد العميل، وتدفق
  تبادل تأكيد الهوية برمز وصول.
- حدّد جهة الإصدار والموضوع والجمهور لكل رمز في كل تدفق، واشرح
  سبب اختلاف جماهير رمز الهوية وID-JAG ورمز الوصول
  الثلاثة.
- ميّز بين هوية الخدمة والمستخدم المفوَّض عبر موفّر الهوية
  المؤسسي (IdP).
- اكتشف متى لا يعلن خادم التفويض عن امتداد، وانتقل
  إلى التدفق الأساسي أو أوقف العملية بأمان.
- أنشئ عناوين URL للبيانات الوصفية لجهة مُصدرة تتضمن مسارًا، بالترتيب الذي يتطلبه MCP.
- تعامل مع خادم تفويض يرفض إصدار رمز تحديث،
  من دون طلب صلاحيات وصول إضافية.
- ميّز بين فحوصات جهات الإصدار الثلاث: جهة إصدار البيانات الوصفية، وجهة إصدار استجابة
  التفويض، وجهة إصدار رمز الوصول.
- احتفظ ببيانات اعتماد العميل مرتبطة بجهة إصدار خادم التفويض، وسجّلها
  بالترتيب الموصى به.

## المتطلبات الأساسية

اقرأ أقسام OAuth في [أمان MCP](../../02-Security/README.md). يوضّح
[درس Entra ID](../mcp-security-entra/README.md) و
[عرض OAuth 2.0 التوضيحي](../mcp-oauth2-demo/README.md) مستأجرًا حقيقيًا وخادم تفويض Spring. لا يحتاج هذا المختبر إلى أيٍّ منهما.
ولا يتطلب أيًّا منهما.

| اللغة | بيئة التشغيل | حزمة SDK المثبتة الإصدار | التعليمات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [حل Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | لا شيء؛ TypeScript `6.0.3` للبناء | [حل TypeScript](solution/typescript/README.md) |
| HTTP | أي عارض Markdown | لا شيء | [النصوص](#run-the-lab) |

لا حاجة إلى موارد سحابية أو حسابات أو اتصال بالشبكة. ينفّذ إصدار TypeScript
العقد الأساسي باستخدام الجهات المُصدرة المحلية نفسها. ولا يكرر
كل اختبارات Python؛ راجع ملف README الخاص به.

خطّط لقضاء 60 إلى 90 دقيقة.

## تعرّف على الأطراف

| الطرف | المعرّف | الدور |
| --- | --- | --- |
| موفّر الهوية المؤسسي | `https://idp.example.com` | يسجّل دخول المستخدمين ويصدر رموز الهوية وID-JAGs |
| خادم تفويض MCP، المستأجر 1 | `https://auth.example.com/tenant1` | يصدر رموز وصول لخادمي MCP. وتتضمن جهة إصداره مسارًا. |
| خادم تفويض MCP، المستأجر 2 | `https://auth.example.com/tenant2` | يُستخدم فقط عند نقل خادم الملاحظات |
| خادم MCP A | `https://mcp.example.com/notes` | أدوات الملاحظات: `list_my_notes`, `create_note`, `index_stats` |
| خادم MCP B | `https://mcp.example.com/reports` | أداة التقارير: `nightly_summary` |
| المستخدمون | `00u-alice` (المالية), `00u-bob` (المبيعات) | تتيح سياسة المؤسسة لموظفي المالية القراءة والكتابة، وللمبيعات القراءة فقط |

العملاء هم `notes-desktop` (تطبيق سطح مكتب يسجّل المستخدم الدخول إليه),
`notes-agent` (وكيل ذكاء اصطناعي يضمن موفّر الهوية المؤسسي موثوقيته)، وخدمتان
من دون مستخدم: `notes-indexer` و `nightly-report-bot`.

## ثلاث طرق للحصول على رمز وصول

### تفويض المستخدم باستخدام رمز التفويض وPKCE

هذا هو تدفق MCP الأساسي. تستخدم أليس تطبيقًا لسطح المكتب. يوجّه التطبيق متصفحها
إلى خادم تفويض MCP مع تحدّي PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) و `resource`
معلمة ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) تسمّي
خادم MCP. يتعلق رمز الوصول العائد بأليس، وهو مخصص لذلك الخادم وحده.
وحده.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

عندما `create_note` يُعيد `403 insufficient_scope`، ينفّذ التطبيق تدفق
[الترقية](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ويطلب اتحاد ما طلبه سابقًا وما يسمّيه التحدي
من صلاحيات (SEP-2350). راجع [النص 01](transcripts/01-user-delegation.md).

### التواصل بين الآلات باستخدام امتداد بيانات اعتماد العميل

لا يوجد مستخدم للعمل الليلي المجدول. فهو يثبت هويته بنفسه باستخدام تأكيد عميل
موقّع ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ويستخدم
منحة `client_credentials` . لا متصفح ولا شاشة موافقة.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

راجع [النص 02](transcripts/02-client-credentials.md). ويعرض أيضًا
`notes-indexer`خدمة ثانية تصادق باستخدام سرّ العميل.

### التفويض المُدار من المؤسسة

سبق أن سجّلت أليس الدخول إلى وكيل ذكاء اصطناعي عبر موفّر الهوية الخاص بشركتها، لذا
يحتفظ الوكيل برمز هويتها. ويطلب الوكيل من موفّر الهوية استبدال رمز الهوية هذا بمنحة
JWT لتفويض تأكيد الهوية (ID-JAG) باستخدام تبادل الرموز
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). ثم يقدّم
ID-JAG إلى خادم تفويض MCP باستخدام منحة حامل JWT. لا ترى أليس
شاشة موافقة، وتحدد سياسة موفّر الهوية ما يمكن للوكيل فعله.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

راجع [النص 03](transcripts/03-enterprise-managed-authorization.md). ويرسل طلبه
الأخير ID-JAG مباشرةً إلى خادم MCP، الذي يرفضه.

## اقرأ جهة إصدار كل رمز وجمهوره

### جهات الإصدار والجماهير في تبادل ID-JAG

ثلاثة رموز، وجهتا إصدار، وثلاثة جماهير. لا يصلح كل رمز إلا للقفزة
التالية. التسميات هي قيم المطالبات الفعلية من التجهيز، ويقارنها اختبار
بالرموز المتبادلة فعليًا.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- إن **رمز الهوية**'جمهوره هو عميل الدخول الموحّد SSO (`notes-agent-sso`). وهو يثبت أن
  أليس سجّلت الدخول إلى الوكيل. ولا يصلح لأي مكان آخر.
- أما **ID-JAG**'فجمهوره هو جهة إصدار خادم تفويض MCP. وتنص
  مواصفة EMA على أن تبادل الرموز `audience` "**يجب** أن يكون معرّف جهة إصدار
  خادم تفويض المورد»، وأن يكون `resource`، إذا ضُبط،
  "**معرّف** المورد لخادم MCP»
  ([القسم 4 من EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- أما **رمز الوصول**'فجمهوره هو خادم MCP. ويجب على خادم التفويض
  "**أن**" يقيّده «بخادم MCP الذي تحدده مطالبة `resource` الجمهور
  في ID-JAG» (القسم 5.1 من EMA).

لا يقبل خادم MCP إلا `at+jwt` الرموز
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) الصادرة عن خادم التفويض الخاص به، والموجّهة إليه هو نفسه. لهذا السبب لا يقبل أبدًا
رمز ID-JAG، رغم أن أليس هي الموضوع في كليهما.
في كليهما.

### جهات الإصدار والجماهير في عقد بيانات اعتماد العميل

في M2M، يصدر العميل تأكيده بنفسه، ولا يوجد أي مستخدم على الإطلاق.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

ينص امتداد بيانات اعتماد العميل على أن مطالبتَي التأكيد `iss` و `sub` هما
معرّف العميل، وأن `aud` مطالبته
هي معرّف جهة إصدار خادم التفويض «بوصفه
([القيمة الوحيدة»، وليس عنوان URL لنقطة نهاية الرمز](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
يرفض التجهيز تأكيدًا موجّهًا إلى نقطة نهاية الرمز، كما
يرفض تأكيدًا أُعيد استخدامه.

### كل رمز في المختبر

| الرمز | جهة الإصدار (`iss`) | الموضوع (`sub`) | الجمهور (`aud`) | يمثّل | يتحقق منه |
| --- | --- | --- | --- | --- | --- |
| رمز وصول تفويض المستخدم | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | أليس، عبر `notes-desktop` | خادم MCP A |
| تأكيد العميل | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | لا أحد. فهو يثبت هوية العميل. | خادم تفويض MCP |
| رمز وصول بيانات اعتماد العميل | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | الخدمة نفسها | خادم MCP B |
| رمز الهوية | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | أليس، أثناء تسجيل الدخول إلى الوكيل | الوكيل |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | أليس، عبر `notes-agent` | خادم تفويض MCP |
| رمز وصول EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | أليس، عبر `notes-agent` | خادم MCP A |

يُرفض الرمز المخصص للخادم B عند الخادم A، وكذلك الرمز الذي يتضمن كلا
الخادمين في جمهوره، والرمز الصادر عن المستأجر 2، والرمز الذي يسمّي جهة الإصدار الجذرية
`https://auth.example.com`، والرمز المنتهي الصلاحية. ولكل منها
`401 invalid_token`.

## هوية الخدمة مقابل تفويض المستخدم

يتجاوز كلا الامتدادين المتصفح، لذا يسهل الخلط بينهما. والفرق هو
لمن يتعلّق الرمز. هنا، يستخدم `notes-indexer` بيانات اعتماد العميل، بينما يستخدم
`notes-agent` تفويض EMA مع خادم الملاحظات نفسه.

| السؤال | بيانات اعتماد العميل (هوية الخدمة) | التفويض المُدار من المؤسسة (تفويض المستخدم) |
| --- | --- | --- |
| الامتداد | `io.modelcontextprotocol/oauth-client-credentials` (مستقر) | `io.modelcontextprotocol/enterprise-managed-authorization` (مستقر) |
| من يبدأه | مهمة مجدولة، من دون وجود مستخدم | أليس، عبر وكيل ذكاء اصطناعي سجّلت الدخول إليه |
| من يضمن هوية المتصل | العميل نفسه، باستخدام سرّ أو تأكيد موقّع | موفّر الهوية المؤسسي، باستخدام ID-JAG يتعلق بأليس |
| المنحة لدى خادم تفويض MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| إعادة توجيه المتصفح | لا يوجد | لا يوجد. فالوكيل لا يزور مطلقًا نقطة نهاية التفويض لدى خادم تفويض MCP. |
| رمز الوصول `sub` | `notes-indexer`، العميل | `00u-alice`، المستخدم |
| رمز الوصول `client_id` | `notes-indexer` | `notes-agent` |
| رمز الوصول `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| من يضع حدًا للنطاقات | ما يسمح به خادم التفويض لذلك العميل (`notes:read`) | سياسة موفّر الهوية لمجموعة المستخدم، ثم خادم التفويض |
| `list_my_notes` (يتصرف نيابةً عن مستخدم) | 403 `user_delegation_required` | 200، متصرفًا نيابةً عن `00u-alice` |
| `index_stats` (أداة الخدمة) | 200، بلا مستخدم: تعمل الخدمة بصفتها نفسها | 200، وتعمل نيابةً عن `00u-alice` |
| رمز التحديث | لا شيء. اطلب رمزًا جديدًا باستخدام بيانات الاعتماد نفسها. | لا شيء. احصل على ID-JAG جديد من IdP. |

يحتوي رمز بيانات اعتماد العميل على `sub` يساوي `client_id`. يتعامل خادم الملاحظات
مع ذلك على أنه «بلا مستخدم» ويرفض الأدوات التي تعمل نيابةً عن مستخدم. هذه سياسة
الخادم في هذا المختبر، وليست قاعدةً من الامتداد. يحدد خادمك الأدوات التي يجوز
للخدمة استدعاؤها. لا تسمح مطلقًا لمعرّف عميل يصادف أنه يطابق معرّف موضوع مستخدم
بالتصرف كمستخدم؛ إذ يرفض خادم التفويض في هذا المختبر
تسجيل مثل هذا العميل.

تعمل السياسة بالطريقة نفسها عبر EMA. ينتمي Bob إلى قسم المبيعات، لذا يمنحه IdP
`notes:read` للقراءة فقط. عندما `create_note` يطلب `notes:write`، يتدرج الوكيل
في الصلاحيات، لكن IdP يظل يمنح صلاحية القراءة فقط، فيتوقف الوكيل مع
`403 insufficient_scope` بدلًا من إعادة المحاولة.

## تفاوض على الامتداد، واستخدم سلوكًا بديلًا عند غيابه

الامتدادات اختيارية: «الامتدادات اختيارية ولا تكون نشطة مطلقًا افتراضيًا»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
يذكر كل طرف ما يدعمه:

- يسرد العميل الامتداد في كل طلب ضمن
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. وتُظهر
  التتبعات ذلك في كل `tools/call`.
- بالنسبة إلى EMA، يتحقق العميل من بيانات وصفية لخادم تفويض MCP بحثًا عن
  `urn:ietf:params:oauth:grant-profile:id-jag` في
  `authorization_grant_profiles_supported` (القسم 6 من EMA)، ومن بيانات IdP الوصفية بحثًا عن
  في `urn:ietf:params:oauth:token-type:id-jag` ضمن
  `identity_chaining_requested_token_types_supported`.
- بالنسبة إلى بيانات اعتماد العميل، يسرد خادم التفويض `client_credentials`
  ضمن `grant_types_supported`. ويمكن لخادم MCP أيضًا الإعلان عن الامتداد في
  إمكاناته `server/discover` ، وهو ما يصفه الامتداد بأنه اختياري لكنه
  موصى به.

عندما لا يدعم أحد الطرفين امتدادًا، «يحتاج الطرف الداعم إلى
العودة إلى سلوك البروتوكول الأساسي أو رفض الطلب بخطأ
مناسب إذا كان الامتداد إلزاميًا»
([التدهور السلس](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
يختبر المختبر النتيجتين:

| الحالة | ما يفعله العميل | نتيجة منح الوصول |
| --- | --- | --- |
| لا يعلن خادم التفويض عن ملف ID-JAG، ولدى الوكيل خيار بديل | يستخدم تدفق رمز التفويض الأساسي. ولا يستدعي IdP مطلقًا. | نفس `notes:read` ما كان سيطلبه |
| الحالة نفسها، لكن الوكيل يتطلب EMA | يصدر `ExtensionUnavailable` قبل إرسال أي طلب رمز | لا شيء |
| لا يدعم خادم التفويض `client_credentials` | يصدر `ExtensionUnavailable`. ولا تُرسل أي بيانات اعتماد. | لا شيء |
| لا يعلن خادم MCP عن امتداد بيانات اعتماد العميل | يظل يعمل: تحدد بيانات خادم التفويض الوصفية | `reports:read` فقط |

لا يعني الرجوع أبدًا طلب المزيد. يطلب العميل الذي يستخدم الخيار البديل
النطاقات التي سمّاها خادم MCP، لا أي شيء ربما كان الامتداد سيسمح به. راجع
[التتبّع 04](transcripts/04-extension-not-advertised.md).

## اعثر على بيانات وصفية لمُصدِر ذي مسار

يحتوي مُصدِر المستأجر 1 على مسار: `https://auth.example.com/tenant1`. توجد طريقتان
لوضع `/.well-known/` اسم في عنوان URL كهذا:

- **الإدراج في المسار** يضع الاسم المعروف بين المضيف والمسار.
- **إلحاق المسار** يضيف الاسم المعروف بعد المسار.

بالنسبة إلى عناوين URL للمُصدِر التي تتضمن مكونات مسار، «يجب على العملاء **إلزاميًا** تجربة نقاط النهاية حسب
ترتيب الأولوية التالي»
([اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. بيانات وصفية لخادم تفويض OAuth 2.0 مع الإدراج في المسار:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. اكتشاف OpenID Connect مع الإدراج في المسار:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. اكتشاف OpenID Connect مع إلحاق المسار:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

بالنسبة إلى مُصدِر بلا مسار، مثل IdP، يجرّب العميل
`/.well-known/oauth-authorization-server` ثم
`/.well-known/openid-configuration` في الجذر.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

يمكن للبيئة التجريبية تقديم بيانات المستأجر 1 الوصفية عند أي من عناوين URL الثلاثة. كما أنها
تقدم بيانات مضللة عند جذر المضيف، وتذكر مُصدِرًا `https://auth.example.com`
وتعرض نطاقًا `notes:admin` . يتوقف العميل عند أول `200`، ولا
يطلب عنوان URL الجذري، ويرفض أي مستند لا تكون قيمة `issuer` فيه مطابقة تمامًا لـ
المُصدِر الذي بحث عنه. وتنص المواصفة على أنه إذا اختلف المُصدِران،
«يجب على العميل **ألا** يستخدم البيانات الوصفية». ينشئ MCP Python SDK القائمة نفسها،
ويقارن أحد الاختبارات بين القائمتين. راجع
[التتبّع 05](transcripts/05-pathful-issuer-discovery.md)، حيث يعيد أول عنواني
URL القيمة `404`.

## لا تعتمد على رمز التحديث

تمنح قواعد [رمز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) العملاءَ إذنًا، لا ضمانًا. ويجوز للعميل "**أن** يضيف
`offline_access` إلى مَعلمة `scope` عند إدراج خادم التفويض
إياها في `scopes_supported`، ولا يجوز له "**أن** يفترض إصدار رموز تحديث؛ إذ يحتفظ خادم التفويض بتقديره» . ولا
ينبغي لخوادم MCP "**أن**" تدرج
`offline_access` في بيانات الموارد المحمية الوصفية.

يسرد المستأجر 1 `offline_access` والمنحة `refresh_token` ، لكنه في هذا
السيناريو يرفض إصدار واحد. ويمنح `notes:read` ويسقط
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

لا يعيد العميل المحاولة بنطاقات إضافية، ولا يرسل طلب تحديث ليس لديه رمز له.
وعندما تنتهي صلاحية رمز الوصول، يعيد التفويض
بالنطاقات نفسها تمامًا التي طلبها أول مرة. راجع
[التتبّع 06](transcripts/06-refresh-token-declined.md).

تنطبق قاعدتان مرتبطتان في كل مواضع المختبر:

- لا يؤدي التحديث مطلقًا إلى توسيع النطاق. وإذا طلب طلب التحديث نطاقًا أوسع من
  المنحة الأصلية، فستكون النتيجة `invalid_scope`
  ([القسم 6 من RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  لا يمكن لرمز التحديث الانتقال إلى مورد آخر، ولا يعمل كل رمز تحديث مُدوّر إلا مرة واحدة. ويعني النطاق الأوسع دائمًا طلب المستخدم مجددًا.
  كلما زاد النطاق، وجب طلب إذن المستخدم مجددًا.
- لا تأتي رموز الوصول في EMA مصحوبة برمز تحديث. «ينبغي لخادم التفويض
  ألا يعيد رمز تحديث» لـ ID-JAG، ويحصل العميل على ID-JAG جديد
  عند انتهاء صلاحية رمز الوصول
  ([القسم 4.4.3 من ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## تحقق من ثلاثة مُصدِرين مختلفين

يظهر مصطلح «المُصدِر» في ثلاثة فحوص منفصلة، ويمنع كل فحص
هجومًا مختلفًا:

| الفحص | ما تتم مقارنته | مقابل | القاعدة | الإجراء عند عدم التطابق |
| --- | --- | --- | --- | --- |
| مُصدِر البيانات الوصفية | `issuer` في مستند البيانات الوصفية | المُصدِر الذي أنشأت عنوان URL استنادًا إليه | [القسم 3 من RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | لا تستخدم البيانات الوصفية |
| مُصدِر استجابة التفويض | `iss` في إعادة التوجيه إلى تطبيقك | المُصدِر الذي أرسلت المستخدم إليه | [القسم 2.4 من RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | لا تستبدل الرمز، ولا تعرض الخطأ |
| مُصدِر رمز الوصول | `iss` المطالبة في الرمز | خادم التفويض الخاص بخادم MCP | [القسم 4 من RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

يمنع الفحص الثاني هجوم الالتباس، حيث يخدع خادم تفويض خبيث
تطبيقك ليرسل إليه رمزًا صادرًا عن خادم آخر. يجب على عملاء MCP "**أن**
يطبقوا التحقق الوارد في القسم 2.4 من RFC9207 قبل إرسال
رمز التفويض إلى أي نقطة نهاية للرمز»، وأن يقارنوا باستخدام مقارنة نصية بسيطة
من دون توحيد حالة الأحرف أو تطبيع الشرطة المائلة الختامية
([التحقق من استجابة التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` في الاستجابة | إجراء العميل |
| --- | --- | --- |
| `true` | موجود | قارن بالمُصدِر المسجل |
| `true` | غائب | ارفض الاستجابة |
| `false` أو غائب | موجود | قارن بالمُصدِر المسجل |
| `false` أو غائب | غائب | تابع |

تشغّل اختبارات المختبر كل صف في ذلك الجدول على MCP Python SDK،
`validate_authorization_response_iss`وتتحقق من أن عدم التطابق يوقف
العميل قبل أي طلب رمز. ويتضمن النموذج المكتوب بـ TypeScript في
[أمان MCP](../../02-Security/samples/cimd-dcr-auth/README.md) الفحوص نفسها
ضمن
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«يجب أن يؤدي عدم تطابق المُصدِر إلى التوقف قبل تبادل الرمز».

> [!WARNING]
> لا تخبرك مطالبة الموضوع في الرمز بمن أصدره. فكل من ID-JAG ورمز الوصول
> يتعلقان بـ `00u-alice`. تحقق دائمًا من `iss`, `aud`، ومن `typ`
> معًا، ولا تثق إلا بالمُصدِرين الذين أعددتهم.

## سجّل مرة واحدة لكل خادم تفويض

ينبغي للعملاء الذين يدعمون كل الخيارات "**أن**" يسجّلوا بهذا الترتيب
([تسجيل العميل](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. معلومات العميل المسجلة مسبقًا لخادم التفويض ذاك.
2. مستند بيانات تعريف العميل (CIMD)، عندما يضبط خادم التفويض
   `client_id_metadata_document_supported`.
3. تسجيل العميل الديناميكي (DCR)، وهو مهمل ويُحتفظ به من أجل
   التوافق مع الإصدارات السابقة.
4. اسأل المستخدم.

تخص بيانات الاعتماد خادم التفويض الذي أصدرها. يجب على العملاء
"**أن** يربطوا بيانات الاعتماد بخادم التفويض المحدد
الذي أصدرها، باستخدام معرّف خادم التفويض `issuer` مفتاحًا لها»، و
"**ألا** يعيدوا استخدام بيانات اعتماد عميل من خادم تفويض مختلف»
(الصفحة نفسها، ربط خادم التفويض).

في [التتبّع 07](transcripts/07-client-registration.md)، ينتقل خادم الملاحظات
من المستأجر 1 إلى المستأجر 2. تحتفظ ثلاثة عملاء لسطح المكتب ببيانات اعتماد `notes-desktop`,
أصدرها المستأجر 1، لذلك لا يرسل أي منها تلك البيانات إلى المستأجر 2:

- يستخدم عميل CIMD معرّف العميل عبر HTTPS، وهو صالح لدى أي خادم تفويض
  يدعم CIMD. ولا يستدعي نقطة نهاية التسجيل مطلقًا.
- يُرفض عميل DCR الذي لا يحدد `application_type` ، لأن OIDC
  يعامله على أنه `web` ولأن تطبيق `web` لا يمكنه استخدام URI إعادة توجيه باتصال رجوعي محلي. ويجب على عملاء DCR
  أن "**يحددوا** URI إعادة توجيه مناسبًا `application_type`".
- ينجح عميل DCR الذي يرسل `application_type: "native"` ويخزّن معرّف العميل
  الجديد ضمن مُصدِر المستأجر 2.

لا يمكن لـ DCR إنشاء هوية خدمة أيضًا. لا يسجّل خادم التفويض في هذا
المختبر إلا العملاء العموميين الذين يستخدمون `authorization_code` والمنح
`refresh_token` ، ولا يمكن لمستند CIMD أن يمنح نفسه
`client_credentials`.

## أرسل بيانات الطلب الوصفية التي يستطيع الخادم التحقق منها

يحمل كل طلب MCP في التتبعات `Mcp-Method` و `Mcp-Name`
رؤوسًا إلى جانب نص JSON-RPC
([HTTP القابل للتدفق](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
يتحقق خادم MCP في البيئة التجريبية من الرمز، ثم يرفض الطلب الذي تختلف رؤوسه
عن نصه، مع HTTP `400` وخطأ JSON-RPC `-32020`، قبل أن
يشغّل أي أداة. كما يرسل
العميل إصدار البروتوكول ومعلومات العميل ضمن `_meta` في كل
طلب، إذ لا توجد جلسة تحتفظ بها.

## شغّل المختبر

اتبع [حل Python](solution/python/README.md) للإعداد، ثم شغّل
العرض التوضيحي من `solution/python`:

```powershell
python -W error demo.py
```

يشغّل العرض التوضيحي ثمانية سيناريوهات ويطبع تقرير JSON واحدًا. وتعرض
تتبعات HTTP المضمّنة الطلبات نفسها على السلك:

| التتبّع | ما ينبغي البحث عنه |
| --- | --- |
| [01 تفويض المستخدم](transcripts/01-user-delegation.md) | PKCE، `resource`, `iss` في إعادة التوجيه، والتدرج إلى `notes:read notes:write` |
| [02 بيانات اعتماد العميل](transcripts/02-client-credentials.md) | إقرار العميل، `sub` يساوي `client_id`, `403 user_delegation_required` |
| [03 التفويض المُدار من المؤسسة](transcripts/03-enterprise-managed-authorization.md) | تبادل الرموز `audience`، ومنحة حامل JWT، ورفض خادم MCP لـ ID-JAG |
| [04 الامتداد غير مُعلن](transcripts/04-extension-not-advertised.md) | لا يوجد طلب إلى IdP، والرجوع إلى تدفق رمز التفويض |
| [05 اكتشاف مُصدِر ذي مسار](transcripts/05-pathful-issuer-discovery.md) | إجابتان `404` ، ثم البيانات الوصفية عند عنوان URL الثالث |
| [06 رفض رمز التحديث](transcripts/06-refresh-token-declined.md) | `offline_access` مطلوب، `notes:read` ممنوح، إعادة التفويض |
| [07 تسجيل العميل](transcripts/07-client-registration.md) | CIMD، ثم طلب DCR مرفوض `application_type` `native` |

### الناتج المتوقع

التقرير مختصر هنا: حُذفت بعض المفاتيح، وكل قيمة معروضة
تطابق العرض التوضيحي تمامًا. ويتحقق اختبار من هذا الجزء بمقارنته مع `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## التحقق من السلوك

من `solution/python`، شغّل:

```powershell
python -W error -m pytest -q
```

توقّع نجاح 33 اختبارًا. وينتهي كل اختبار بتدقيق يقرأ سجل
الطلبات، ويتحقق من كل رمز تم إصداره أو قبوله، ويقارنه بـ
الحدود المستمدة من الإعدادات: النطاقات التي يحددها كل خادم MCP، وحدود كل
خدمة، وسياسة موفّر الهوية لكل مجموعة. ويُتحقق أيضًا من أن التحديث
يتوافق مع التفويض الذي صدر عنه. لذلك لا يمكن لأي اختبار أن ينجح مع توسيع
للوصول خفيةً في أي تدفق، ويثبت اختبار فوقي أن التدقيق يكتشف كل نوع من التوسيع.

| المعيار | الاختبار |
| --- | --- |
| يتطابق المُصدِرون والجماهير في مخطط تبادل ID-JAG مع الرموز الحقيقية | `test_c1_id_jag_exchange_issuers_and_audiences` |
| يتطابق المُصدِرون والجماهير في مخطط عقد بيانات اعتماد العميل مع الرموز الحقيقية | `test_c1_client_credentials_contract_issuers_and_audiences` |
| يتطابق جدول هوية الخدمة مقابل تفويض المستخدم مع بيانات الاختبار | `test_c2_service_identity_versus_user_delegation_table` |
| بيانات وصفية محلية فقط، مع تعطيل المقابس | `test_c3_all_metadata_comes_from_local_fixtures` |
| المُصدِر ذو المسار: الإدراج ثم الإلحاق، وفق ترتيب SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| يرفض خادم التفويض رمز تحديث، ويعيد العميل التفويض بالنطاقات نفسها | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| تفويض المستخدم مع PKCE و `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ثلاث جماهير متميزة، ولا يقبل خادم MCP مطلقًا رمز ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| يُرفض الرمز ذو الجمهور الخاطئ | `test_wrong_audience_token_rejected` |
| الرجوع إلى البديل عند عدم الإعلان عن EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| بيانات اعتماد العميل غير مدعومة | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` يُرفض عدم التطابق قبل طلب الرمز | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| ثلاثة اختبارات مُصدِر متميزة | `test_three_issuer_checks_are_distinct` |
| لا يوسّع التحديث النطاق مطلقًا | `test_refresh_never_broadens_scope` |
| يجدد EMA باستخدام ID-JAG جديد، وليس رمز تحديث | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| يرفض خادم التفويض رموز ID-JAG غير الصالحة: مُصدِر خاطئ، `aud`, `resource`, `client_id`, `typ`، أو مفتاح توقيع، أو منتهي الصلاحية، أو بلا موضوع، أو بنطاق يتجاوز ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| يطبّق موفّر الهوية سياسة المجموعة وقواعد الجمهور عند تبادل الرموز | `test_idp_enforces_policy_on_token_exchange` |
| تظل بيانات اعتماد العميل ضمن حدود كل خدمة | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ترفض نقطتا نهاية الرموز كلتاهما طرق مصادقة متعددة للعميل مع HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` و `Mcp-Name` يجب أن يطابقا المتن | `test_mcp_request_headers_must_match_body` |
| بيانات اعتماد مفهرسة حسب المُصدِر | `test_credentials_keyed_by_issuer_after_server_moves` |
| ترتيب التسجيل وCIMD وDCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| يعمل موفّرو MCP Python SDK مع بيانات الاختبار | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| يكشف التدقيق التوسيع | `test_audit_detects_each_kind_of_broadening` |
| تتطابق النصوص المسجلة وملف README هذا مع بيانات الاختبار | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

منفذ [TypeScript](solution/typescript/README.md) يشغّل الاختبارات باستخدام
التدقيق نفسه. من `solution/typescript`، شغّل `npm ci`, `npm run build`، و
`npm test`. وهي تغطي الجماهير الثلاث، ورفض الجمهور الخاطئ، و
الرجوع إلى البديل وإخفاقه النظيف، وعدم تطابق RFC 9207 `iss` ، ورمز التحديث المرفوض
، والاكتشاف ذي المسار، وبيانات الاعتماد المفهرسة حسب المُصدِر.

## جرّبه مع مستأجر حقيقي

لإعادة المختبر باستخدام موفّر هوية حقيقي، تحقّق أولًا من بياناته الوصفية
المنشورة. ابحث عن `authorization_grant_profiles_supported` على خادم تفويض MCP
و `identity_chaining_requested_token_types_supported`
على موفّر الهوية. إذا غاب أي منهما، فالموفّر لا يدعم EMA، وينبغي
للعميل الرجوع إلى البديل كما في النص المسجل 04. ثم قارن الرموز المفكوكة
بالجدول في [كل رمز في المختبر](#every-token-in-the-lab).

> [!NOTE]
> لم يُجرَ هذا المختبر باستخدام Microsoft Entra ID أو Okta أو أي موفّر هوية
> مستضاف آخر. إن كان موفّر معين يصدر ID-JAG، وما المطالبات التي يتضمنها، فهذا أمر
> **غير متحقق منه** هنا. يوضح [درس Entra ID](../mcp-security-entra/README.md)
> إعدادًا ناجحًا لتفويض المستخدم باستخدام مستأجر حقيقي.

## ما لا يتحقق منه هذا المختبر

تقع هذه الأمور خارج نطاق ما اختبرته الاختبارات، وقد وُسِم كل منها بأنه **غير متحقق منه**:

- سلوك موفّري الهوية الحقيقيين، بما فيهم Microsoft Entra ID وOkta.
- الشبكات الحقيقية وTLS. جميع الطلبات هي استدعاءات دوال داخل العملية.
- أجزاء من مختبر Python لا يعيدها منفذ TypeScript، مثل
  اختبارات موفّري SDK وتسجيل CIMD وDCR. يسردها ملف README الخاص به.
- تدقيق Markdown وعرض Mermaid في ملف README هذا.
- الامتثال الكامل لخادم MCP. يجيب خادم بيانات الاختبار `tools/call` فقط.
  كائن الإمكانات فيه هو الكائن الذي ستتضمنه نتيجة `server/discover` ،
  لكنه لا يخدم الطريقة `server/discover` .
- تأكيدات SAML أو رموز تحديث موفّر الهوية بوصفها موضوع تبادل الرموز.
- إدارة مفاتيح الإنتاج. تنشئ بيانات الاختبار مفاتيح مؤقتة عند بدء التشغيل.

## صلة هذا الدرس بالدروس الأخرى

- [أمن MCP](../../02-Security/README.md) يقدّم OAuth لـ MCP ويتضمن
  نموذج TypeScript لـ CIMD وDCR.
- [Entra ID](../mcp-security-entra/README.md) يصدر رموز وصول عامة من Entra
  لتفويض المستخدم. ولا يعرض تبادل ID-JAG.
- [عرض توضيحي لـ OAuth 2.0](../mcp-oauth2-demo/README.md) يشغّل خادم تفويض Spring
  باستخدام `client_credentials`. وهو أسبق من عقد امتداد
  بيانات اعتماد العميل، مثل جمهور تأكيد العميل.

## مصادر المعلومات

تم التحقق في 2026-12-03 بالرجوع إلى الصفحات المنشورة أدناه. وكلا امتدادي
التفويض مدرجان بصفة **مستقر** في
[نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview).

### المصادر المعيارية

| الموضوع | المصدر | الحالة |
| --- | --- | --- |
| EMA: تبادل الرموز `audience` و `resource` (يجب)، جمهور رمز الوصول (يجب)، الاكتشاف عبر `authorization_grant_profiles_supported` | [نظرة عامة على EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [مواصفة EMA بتاريخ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) الأقسام 4 و5.1 و6 | SEP-990، مستقر |
| تنسيق ID-JAG، `typ` `oauth-id-jag+jwt`، لا رمز تحديث (ينبغي ألا)، البيانات الوصفية لموفّر الهوية | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) الأقسام 4.4.1 و4.4.3 و7 | مسودة إنترنت من IETF |
| بيانات اعتماد العميل: تأكيد `iss`, `sub`، و `aud` (المُصدِر فقط)، قدرة العميل في `_meta`، إعلان اختياري من الخادم | [بيانات اعتماد عميل OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [مواصفة بتاريخ 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046، مستقر |
| الامتدادات اختيارية؛ ارجع إلى البديل أو ارفض عند عدم الدعم | [نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | الحالي |
| ترتيب اكتشاف المُصدِر ذي المسار (يجب)، المُصدِر الدقيق للبيانات الوصفية (يجب) | [اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351، 2026-07-28 |
| `offline_access` (يجوز)، لا تفترض وجود رمز تحديث (يجب ألا)، ليس في بيانات الموارد الوصفية (ينبغي ألا) | [رموز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207، 2026-07-28 |
| تطلب خطوة الارتقاء اتحاد النطاقات | [تدفق تفويض خطوة الارتقاء](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350، 2026-07-28 |
| استجابة التفويض `iss` التحقق (يجب)، بلا تطبيع (يجب ألا) | [التحقق من استجابة التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ترتيب التسجيل (ينبغي), `application_type` (يجب)، بيانات اعتماد مفهرسة حسب المُصدِر (يجب) | [تسجيل العميل](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28؛ تم إهمال DCR |
| لا يمكن للتحديث توسيع النطاق | [القسم 6 من RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| تطابق عناوين URL للبيانات الوصفية والمُصدِر | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) القسمان 3.1 و3.3 | RFC |
| رمز الوصول `typ` `at+jwt` و `iss` و `aud` عمليات التحقق | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) القسم 4 | RFC |
| تبادل الرموز، وتفويض JWT bearer، وتأكيدات العميل، وPKCE، ومؤشرات الموارد، والبيانات الوصفية للموارد المحمية | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ممارسة المختبر، وليست مواصفة

- إن `user_delegation_required` الخطأ والقاعدة التي تمنع رموز الخدمة من
  استدعاء أدوات المستخدم هي سياسة خادم هذا المختبر.
- سياسة مجموعة موفّر الهوية، وحدود النطاق لكل خدمة، وإعدادات
  خادم التفويض لإسقاط `offline_access` هي إعدادات بيانات الاختبار.
- إعادة التفويض بالنطاقات نفسها بعد رفض رمز تحديث ممارسة آمنة
  مستمدة من قاعدة «يجب ألا» المذكورة أعلاه. ولا تحدد المواصفة
  ما ينبغي للعميل فعله بعد ذلك.
- رفض معرّف عميل يطابق موضوع المستخدم، ورفض التأكيدات المعاد تشغيلها،
  وتقييد عمر التأكيد إلى 300 ثانية، كلها خيارات
  لتعزيز الأمان.
- `X-Fixture-User` يمثل جلسة متصفح. تستخدم خوادم التفويض الحقيقية
  ملفات تعريف الارتباط وصفحة تسجيل الدخول.

العودة إلى [المواضيع المتقدمة](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->