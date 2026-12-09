# من أصدر هذا الرمز، ولمن؟

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

يجيب كل رمز وصول عن سؤالين: من أصدره، ولمن هو مخصص؟ في
هذا المختبر، ستجرّب ثلاث طرق للحصول على رمز لخادم MCP، جنبًا إلى جنب،
باستخدام تجهيزات اختبار محلية. ثم تقرأ جهة إصدار كل رمز (`iss`)، والموضوع
(`sub`)، والجمهور (`aud`)، وتشاهد الخوادم وهي ترفض الرموز التي
تجيب عن أي من السؤالين إجابة خاطئة.

تخيّل مبنى مكاتب. **بطاقة الزائر** هي تفويض المستخدم: يطبعها موظف الاستقبال
لضيف واحد، لطابق واحد، بعد أن يسجّل الضيف دخوله. أما **تصريح
شاحنة التوصيل** فهو بيانات اعتماد العميل: يسمح لمركبة بالدخول، لكن لا يوجد شخص وراء
عجلة القيادة، لذا لا يمكنه فتح مكتب أي شخص. و**بطاقة الموظف** التي يصدرها المقر
الرئيسي هي التفويض المُدار من المؤسسة (EMA): يزكّي المقر
الرئيسي الموظف، ويستبدل موظف الاستقبال المحلي ذلك الخطاب ببطاقة للطابق. لا
يستخدم أحد خطاب المقر الرئيسي لفتح باب مباشرةً.

يغطي المختبر امتدادين مستقرين للتفويض، وتغييرًا في كيفية عثور العملاء على البيانات الوصفية،
والفحوصات التي تمنع إساءة استخدام الرموز:

- [التفويض المُدار من المؤسسة](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`، SEP-990، مستقر)
- [بيانات اعتماد عميل OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`، SEP-1046، مستقر)
- [اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  للجهات المُصدرة ذات المسار (SEP-2351)
- [رموز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  التي قد يرفض خادم التفويض إصدارها (SEP-2207)
- فحوصات جهة إصدار استجابة التفويض
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))، والاحتفاظ
  ببيانات اعتماد العميل لكل جهة مُصدرة

> [!IMPORTANT]
> كل ما هنا تجهيزات تعليمية. موفر الهوية وخوادم التفويض
> وخوادم MCP هي كائنات Python توقّع الرموز بمفاتيح ES256 مؤقتة
> وساعة ثابتة. لا تغادر الطلبات العملية. لا تنسخ
> التجهيزات إلى بيئة الإنتاج. استخدم موفر الهوية وحزمة تطوير MCP بدلًا من ذلك.

## أهداف التعلم

- ارسم التدفقات الثلاثة: تفويض المستخدم باستخدام رمز التفويض وPKCE،
  والاتصال بين الأجهزة (M2M) باستخدام امتداد بيانات اعتماد العميل، وتبادل EMA
  تأكيد الهوية برمز وصول.
- حدّد جهة الإصدار والموضوع والجمهور لكل رمز في كل تدفق، و
  اشرح لماذا تختلف جماهير رمز ID وID-JAG ورمز الوصول، بحيث يكون لكل منها
  جمهور مختلف.
- قارن بين هوية خدمة ومستخدم مفوّض عبر موفر هوية المؤسسة
  (IdP).
- اكتشف متى لا يعلن خادم التفويض عن امتداد، وانتقل
  إلى التدفق الأساسي أو أخفق بطريقة سليمة.
- أنشئ عناوين URL للبيانات الوصفية لجهة مُصدرة ذات مسار، بالترتيب الذي يتطلبه MCP.
- تعامل مع خادم تفويض يرفض إصدار رمز تحديث،
  دون طلب صلاحيات وصول إضافية.
- ميّز بين فحوصات جهات الإصدار الثلاث: جهة إصدار البيانات الوصفية، وجهة إصدار استجابة التفويض،
  وجهة إصدار رمز الوصول.
- احتفظ ببيانات اعتماد العميل مرتبطة بجهة إصدار خادم التفويض، وسجّلها
  بالترتيب الموصى به.

## المتطلبات الأساسية

اقرأ أقسام OAuth في [أمان MCP](../../02-Security/README.md). يعرض
[درس Entra ID](../mcp-security-entra/README.md) و
[عرض OAuth 2.0 التوضيحي](../mcp-oauth2-demo/README.md) مستأجرًا حقيقيًا وخادم
تفويض Spring. لا يحتاج هذا المختبر إلى أيٍّ منهما.

| اللغة | بيئة التشغيل | حزمة SDK مثبتة الإصدار | التعليمات |
| --- | --- | --- | --- |
| بايثون | بايثون 3.13.17 | `mcp==2.3.0` | [حل بايثون](solution/python/README.md) |
| تايب سكريبت | Node.js 26.14.0 | لا شيء؛ تايب سكريبت `6.0.3` للبناء | [حل تايب سكريبت](solution/typescript/README.md) |
| HTTP | أي عارض Markdown | لا شيء | [النصوص](#run-the-lab) |

لا حاجة إلى موارد سحابية أو حسابات أو اتصال بالشبكة. يشغّل منفذ تايب سكريبت
العقد الأساسي باستخدام جهات الإصدار المحلية نفسها. لا يكرّر
جميع اختبارات بايثون؛ راجع ملف README الخاص به.

خصّص من 60 إلى 90 دقيقة.

## تعرّف على الأطراف

| الطرف | المعرّف | الدور |
| --- | --- | --- |
| موفّر الهوية المؤسسي | `https://idp.example.com` | يسجّل دخول المستخدمين ويصدر رموز الهوية ورموز ID-JAG |
| خادم تفويض MCP، المستأجر 1 | `https://auth.example.com/tenant1` | يصدر رموز الوصول لكلا خادمي MCP. يحتوي عنوان جهة الإصدار على مسار. |
| خادم تفويض MCP، المستأجر 2 | `https://auth.example.com/tenant2` | يُستخدم فقط عند نقل خادم الملاحظات |
| خادم MCP A | `https://mcp.example.com/notes` | أدوات الملاحظات: `list_my_notes`، `create_note`، `index_stats` |
| خادم MCP B | `https://mcp.example.com/reports` | أداة التقارير: `nightly_summary` |
| المستخدمون | `00u-alice` (المالية)، `00u-bob` (المبيعات) | تمنح سياسة المؤسسة فريق المالية صلاحية القراءة والكتابة، وفريق المبيعات صلاحية القراءة فقط |

العملاء هم `notes-desktop` (تطبيق سطح مكتب يسجّل المستخدم الدخول إليه)،
`notes-agent` (وكيل ذكاء اصطناعي يضمنه موفّر الهوية المؤسسي)، وخدمتان
بلا مستخدم: `notes-indexer` و`nightly-report-bot`.

## ثلاث طرق للحصول على رمز وصول

### تفويض المستخدم باستخدام رمز التفويض وPKCE

هذا هو تدفق MCP الأساسي. تستخدم أليس تطبيقًا لسطح المكتب. يوجّه التطبيق متصفحها
إلى خادم تفويض MCP مع تحدي PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ومعلمة `resource`
([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) لتحديد
خادم MCP. رمز الوصول الناتج خاص بأليس وموجّه إلى ذلك الخادم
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

عندما يعيد `create_note` الرمز `403 insufficient_scope`، يشغّل التطبيق
[تدفق رفع مستوى المصادقة](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ويطلب اتحاد ما طلبه سابقًا وما يحدده التحدي
(SEP-2350). راجع [النص 01](transcripts/01-user-delegation.md).

### من آلة إلى آلة باستخدام امتداد بيانات اعتماد العميل

لا يملك العمل الليلي مستخدمًا. يثبت هويته بنفسه باستخدام ادعاء عميل موقّع
([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ويستخدم
المنحة `client_credentials`. لا يوجد متصفح ولا شاشة موافقة.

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

راجع [النص 02](transcripts/02-client-credentials.md). كما يعرض
`notes-indexer`، وهي خدمة ثانية تصادق باستخدام سر العميل.

### التفويض المُدار مؤسسيًا

سبق أن سجّلت أليس الدخول إلى وكيل ذكاء اصطناعي عبر موفّر الهوية الخاص بشركتها، لذا
يحتفظ الوكيل برمز هويتها. يطلب الوكيل من موفّر الهوية استبدال رمز الهوية هذا
بمنحة تفويض JSON Web Token الخاصة بتأكيد الهوية (ID-JAG) باستخدام تبادل الرموز
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). ثم يقدّم
ID-JAG إلى خادم تفويض MCP باستخدام منحة حامل JWT. لا ترى أليس
شاشة موافقة، وتحدّد سياسة موفّر الهوية ما يُسمح للوكيل بفعله.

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

راجع [النص المفرغ 03](transcripts/03-enterprise-managed-authorization.md). طلبه
الأخير يرسل ID-JAG مباشرةً إلى خادم MCP، الذي يرفضه.

## اقرأ مُصدِر كل رمز وجمهوره

### المُصدِرون والجماهير في تبادل ID-JAG

ثلاثة رموز، ومُصدِران، وثلاثة جماهير. كل رمز صالح فقط للقفزة
التالية. التسميات هي قيم المطالبات الفعلية من بيانات الاختبار، ويقارن اختبار
بينها وبين الرموز المتداولة.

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

- جمهور **رمز ID** هو عميل SSO (`notes-agent-sso`). وهو يثبت
  أن Alice سجّلت الدخول إلى الوكيل. ولا يصلح لأي مكان آخر.
- جمهور **ID-JAG** هو مُصدِر خادم تخويل MCP. وتنص مواصفة EMA على أن تبادل الرموز
  `audience` "**يجب** أن يكون معرّف المُصدِر
  لخادم تخويل المورد"، وأن `resource`، إن تم ضبطه،
  "**يجب** أن يكون معرّف المورد لخادم MCP"
  ([القسم 4 من EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- جمهور **رمز الوصول** هو خادم MCP. ويجب على خادم التخويل
  "**أن**" يقصره "على خادم MCP المحدد بواسطة مطالبة `resource`
  في ID-JAG" (القسم 5.1 من EMA).

لا يقبل خادم MCP إلا رموز `at+jwt`
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) الصادرة عن خادم التخويل الخاص به،
ويكون هو نفسه الجمهور. لهذا السبب
لا يقبل ID-JAG مطلقًا، رغم أن Alice هي موضوع كليهما.

### المُصدِرون والجماهير في اتفاقية بيانات اعتماد العميل

في M2M، يصدر العميل تأكيده الخاص، ولا يوجد مستخدم على الإطلاق.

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

ينص امتداد بيانات اعتماد العميل على أن `iss` و`sub` الخاصتين بالتأكيد هما
معرّف العميل، وأن `aud` هو معرّف مُصدِر خادم التخويل «
بوصفه القيمة الوحيدة»، وليس عنوان URL لنقطة نهاية الرمز
([بيانات اعتماد عميل OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
ترفض بيانات الاختبار تأكيدًا موجّهًا إلى نقطة نهاية الرمز، كما ترفض
إعادة استخدام تأكيد سبق استخدامه.

### كل رمز في المختبر

| الرمز | المُصدِر (`iss`) | الموضوع (`sub`) | الجمهور (`aud`) | يعمل لصالح | يتحقق منه |
| --- | --- | --- | --- | --- | --- |
| رمز وصول تفويض المستخدم | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice، عبر `notes-desktop` | خادم MCP A |
| تأكيد العميل | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | لا أحد. فهو يثبت هوية العميل. | خادم تخويل MCP |
| رمز وصول بيانات اعتماد العميل | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | الخدمة نفسها | خادم MCP B |
| رمز ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice، عند تسجيل الدخول إلى الوكيل | الوكيل |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice، عبر `notes-agent` | خادم تخويل MCP |
| رمز وصول EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice، عبر `notes-agent` | خادم MCP A |

يُرفض الرمز المخصص للخادم B عند الخادم A، وكذلك يُرفض الرمز الذي يحتوي على كليهما
خوادم ضمن الجمهور المستهدف له، ورمزًا من المستأجر 2، ورمزًا يسمّي جهة الإصدار الجذرية
`https://auth.example.com`، ورمزًا منتهي الصلاحية. يحصل كل منها على
`401 invalid_token`.

## هوية الخدمة مقابل تفويض المستخدم

يتجاوز كلا الامتدادين المتصفح، لذا يسهل الخلط بينهما. الفرق هو
الجهة التي يتناولها الرمز. هنا، يستخدم `notes-indexer` بيانات اعتماد العميل، ويستخدم
`notes-agent` EMA مع خادم الملاحظات نفسه.

| السؤال | بيانات اعتماد العميل (هوية الخدمة) | التفويض المُدار مؤسسيًا (تفويض المستخدم) |
| --- | --- | --- |
| الامتداد | `io.modelcontextprotocol/oauth-client-credentials` (مستقر) | `io.modelcontextprotocol/enterprise-managed-authorization` (مستقر) |
| من يبدأه | مهمة مجدولة، دون وجود مستخدم | أليس، عبر وكيل ذكاء اصطناعي سجّلت الدخول إليه |
| من يضمن هوية المتصل | العميل نفسه، باستخدام سر أو إقرار موقّع | موفّر الهوية المؤسسي (IdP)، باستخدام ID-JAG خاص بأليس |
| المنحة في خادم تفويض MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| إعادة التوجيه عبر المتصفح | لا شيء | لا شيء. لا يزور الوكيل مطلقًا نقطة نهاية التفويض في خادم تفويض MCP. |
| رمز الوصول `sub` | `notes-indexer`، العميل | `00u-alice`، المستخدم |
| رمز الوصول `client_id` | `notes-indexer` | `notes-agent` |
| رمز الوصول `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| من يقيّد النطاقات | السماح الذي يمنحه خادم التفويض لذلك العميل (`notes:read`) | سياسة موفّر الهوية لمجموعة المستخدم، ثم خادم التفويض |
| `list_my_notes` (يتصرف نيابةً عن مستخدم) | 403 `user_delegation_required` | 200، يتصرف نيابةً عن `00u-alice` |
| `index_stats` (أداة خدمة) | 200، دون مستخدم: تتصرف الخدمة بصفتها نفسها | 200، يتصرف نيابةً عن `00u-alice` |
| رمز التحديث | لا شيء. اطلب رمزًا جديدًا باستخدام بيانات الاعتماد نفسها. | لا شيء. احصل على ID-JAG جديد من موفّر الهوية. |

يحتوي رمز بيانات اعتماد العميل على `sub` تساوي `client_id`. ويتعامل خادم الملاحظات
مع ذلك على أنه «لا يوجد مستخدم»، ويرفض الأدوات التي تتصرف نيابةً عن مستخدم. هذه سياسة
خادم في هذا المختبر، وليست قاعدة يفرضها الامتداد. يحدد خادمك الأدوات التي يمكن
للخدمة استدعاؤها. لا تسمح مطلقًا لمعرّف عميل يصادف أن يطابق معرّف موضوع مستخدم بأن
يتصرف بصفته ذلك المستخدم؛ يرفض خادم التفويض في هذا المختبر
تسجيل مثل هذا العميل.

تعمل السياسة بالطريقة نفسها عبر EMA. بوب يعمل في قسم المبيعات، لذا يمنحه موفّر الهوية
`notes:read` فقط. عندما يطلب `create_note` ‏`notes:write`، يرفع الوكيل
مستوى الطلب، لكن موفّر الهوية يظل يحدد صلاحية القراءة فقط، فيتوقف الوكيل مع
`403 insufficient_scope` بدلًا من إعادة المحاولة.

## تفاوض على الامتداد، وانتقل إلى البديل عند غيابه

الامتدادات اختيارية: «الامتدادات اختيارية ولا تكون مفعّلة افتراضيًا أبدًا»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
يحدّد كل طرف ما يدعمه:

- يدرج العميل الامتداد في كل طلب ضمن
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. وتُظهر
  النصوص المسجّلة ذلك في كل `tools/call`.
- بالنسبة إلى EMA، يتحقق العميل من البيانات الوصفية لخادم تفويض MCP بحثًا عن
  `urn:ietf:params:oauth:grant-profile:id-jag` ضمن
  `authorization_grant_profiles_supported` (القسم 6 من EMA)، ومن البيانات الوصفية لموفّر الهوية بحثًا عن
  `urn:ietf:params:oauth:token-type:id-jag` ضمن
  `identity_chaining_requested_token_types_supported`.
- بالنسبة إلى بيانات اعتماد العميل، يسرد خادم التفويض `client_credentials`
  في `grant_types_supported`. ويمكن لخادم MCP أيضًا الإعلان عن الامتداد ضمن
  إمكانات `server/discover` الخاصة به، ويصف الامتداد ذلك بأنه اختياري لكنه
  موصى به.

عندما لا يدعم أحد الطرفين امتدادًا، «يحتاج الطرف الداعم إلى
إما الرجوع إلى سلوك البروتوكول الأساسي أو رفض الطلب برسالة خطأ
مناسبة إذا كان الامتداد إلزاميًا»
([التدهور السلس](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
يختبر المختبر كلتا النتيجتين:

| الحالة | ما يفعله العميل | الوصول الممنوح |
| --- | --- | --- |
| لا يعلن خادم التفويض عن ملف تعريف ID-JAG، ولدى الوكيل خيار احتياطي | يستخدم تدفق رمز التفويض الأساسي. ولا يتصل مطلقًا بموفر الهوية. | نفس `notes:read` الذي كان سيطلبه |
| الحالة نفسها، لكن الوكيل يتطلب EMA | يرفع `ExtensionUnavailable` قبل إرسال أي طلب رمز | لا شيء |
| لا يدعم خادم التفويض `client_credentials` | يرفع `ExtensionUnavailable`. ولا تُرسل أي بيانات اعتماد. | لا شيء |
| لا يعلن خادم MCP عن امتداد بيانات اعتماد العميل | يظل يعمل: فبيانات تعريف خادم التفويض هي التي تحدد ذلك | `reports:read` فقط |

لا يعني الرجوع إلى خيار احتياطي مطلقًا طلب المزيد. يطلب العميل الاحتياطي
النطاقات التي سمّاها خادم MCP، وليس أي شيء ربما كان الامتداد سيسمح به. راجع
[النص المسجل 04](transcripts/04-extension-not-advertised.md).

## اعثر على بيانات تعريف مُصدِر ذي مسار

لمُصدِر المستأجر 1 مسار: `https://auth.example.com/tenant1`. وهناك طريقتان
لإدراج اسم `/.well-known/` في عنوان URL كهذا:

- **الإدراج في المسار** يضع الاسم المعروف بين المضيف والمسار.
- **إلحاق المسار** يضيف الاسم المعروف بعد المسار.

بالنسبة إلى عناوين URL للمُصدِر التي تتضمن مكونات مسار، «**يجب** على العملاء تجربة نقاط النهاية وفق
ترتيب الأولوية التالي»
([اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)،
SEP-2351):

1. بيانات تعريف خادم التفويض OAuth 2.0 مع الإدراج في المسار:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. اكتشاف OpenID Connect مع الإدراج في المسار:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. اكتشاف OpenID Connect مع إلحاق المسار:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

بالنسبة إلى مُصدِر بلا مسار، مثل موفر الهوية، يجرّب العميل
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

يمكن للتركيبة الاختبارية تقديم بيانات تعريف المستأجر 1 في أي من عناوين URL الثلاثة. كما أنها
تقدم مستندًا مضللًا في جذر المضيف يحدد المُصدِر `https://auth.example.com`
ويتيح نطاق `notes:admin`. يتوقف العميل عند أول `200`، ولا
يطلب مطلقًا عنوان URL الجذر، ويرفض أي مستند لا تكون قيمة `issuer` فيه مطابقة تمامًا
للمُصدِر الذي بحث عنه. وتنص المواصفة على أنه إذا اختلف المُصدِران،
«**يجب ألا** يستخدم العميل بيانات التعريف». تنشئ حزمة MCP Python SDK القائمة نفسها
ويقارن اختبار بين القائمتين. راجع
[النص المسجل 05](transcripts/05-pathful-issuer-discovery.md)، حيث يعيد أول عنواني URL
القيمة `404`.

## لا تعتمد على وجود رمز تحديث

تمنح [قواعد رمز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) العملاء إذنًا، لا وعدًا. «**يجوز** للعميل إضافة
`offline_access` إلى المعامل `scope`» عندما يسرده خادم التفويض
في `scopes_supported`، و«**يجب ألا** يفترض أن رموز التحديث ستُصدر؛
إذ يحتفظ خادم التفويض بحرية التصرف». و«**ينبغي ألا**» تسرد خوادم MCP
`offline_access` في بيانات تعريف الموارد المحمية الخاصة بها.

يدرج المستأجر 1 `offline_access` ومنحة `refresh_token`، لكنه في هذا
السيناريو يرفض إصدار واحدة. ويمنح `notes:read` ويحذف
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

لا يعيد العميل المحاولة بنطاقات إضافية، ولا يرسل طلب تحديث
لا يملك رمزًا له. عند انتهاء صلاحية رمز الوصول، يعيد التفويض
بالنطاقات نفسها تمامًا التي طلبها في المرة الأولى. راجع
[النص الكامل 06](transcripts/06-refresh-token-declined.md).

تنطبق قاعدتان مرتبطتان في جميع أنحاء المختبر:

- لا يوسّع التحديث النطاق مطلقًا. طلب التحديث الذي يطلب أكثر من
  المنحة الأصلية يحصل على `invalid_scope`
  ([القسم 6 من RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6))،
  ولا يمكن لرمز التحديث الانتقال إلى مورد آخر، ويعمل كل رمز تحديث مُدوّر مرة واحدة.
  طلب نطاق أوسع يعني دائمًا مطالبة المستخدم مجددًا.
- لا تأتي رموز الوصول EMA مع رمز تحديث. "ينبغي ألا يعيد" خادم التفويض رمز تحديث
  لـ ID-JAG، ويحصل العميل على ID-JAG جديد
  عند انتهاء صلاحية رمز الوصول
  ([القسم 4.4.3 من ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## تحقق من ثلاث جهات إصدار مختلفة

تَرِد كلمة "جهة الإصدار" في ثلاثة فحوص منفصلة، ويمنع كل منها
هجومًا مختلفًا:

| الفحص | المقارنة | مقابل | القاعدة | عند عدم التطابق |
| --- | --- | --- | --- | --- |
| جهة إصدار البيانات الوصفية | `issuer` في مستند البيانات الوصفية | جهة الإصدار التي أنشأت منها عنوان URL | [القسم 3.3 من RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | لا تستخدم البيانات الوصفية |
| جهة إصدار استجابة التفويض | `iss` عند إعادة التوجيه إلى تطبيقك | جهة الإصدار التي أرسلت المستخدم إليها | [القسم 2.4 من RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | لا تستبدل الرمز، ولا تعرض الخطأ |
| جهة إصدار رمز الوصول | ادعاء `iss` في الرمز | خادم التفويض الخاص بخادم MCP | [القسم 4 من RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

يمنع الفحص الثاني هجوم الخلط، حيث يخدع خادم تفويض خبيث
تطبيقك لإرسال رمز خادم آخر إليه. **يجب** على عملاء MCP "أن
يطبقوا التحقق الوارد في القسم 2.4 من RFC9207 قبل إرسال
رمز التفويض إلى أي نقطة نهاية للرموز"، وأن يقارنوا باستخدام مقارنة نصية بسيطة
من دون توحيد حالة الأحرف أو تطبيع الشرطة المائلة الختامية
([التحقق من استجابة التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` في الاستجابة | إجراء العميل |
| --- | --- | --- |
| `true` | موجود | قارِن بجهة الإصدار المسجلة |
| `true` | غير موجود | ارفض الاستجابة |
| `false` أو غير موجود | موجود | قارِن بجهة الإصدار المسجلة |
| `false` أو غير موجود | غير موجود | تابع |

تشغّل اختبارات المختبر كل صف في هذا الجدول على
`validate_authorization_response_iss` في حزمة تطوير البرامج Python لـ MCP، وتتحقق من أن عدم التطابق يوقف
العميل قبل أي طلب رمز. يحتوي المثال TypeScript في
[أمان MCP](../../02-Security/samples/cimd-dcr-auth/README.md) على الفحوص نفسها
في
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"يجب أن يؤدي عدم تطابق جهة الإصدار إلى التوقف قبل تبادل الرموز".

> [!WARNING]
> لا يخبرك موضوع الرمز بمن أصدره. يتعلق كل من ID-JAG ورمز الوصول بـ
> `00u-alice`. تحقّق دائمًا من `iss` و`aud` و`typ`
> معًا، ولا تثق إلا بالجهات المُصدِرة التي أعددتها.

## التسجيل مرة واحدة لكل خادم تفويض

العملاء الذين يدعمون جميع الخيارات "**ينبغي لهم**" التسجيل بهذا الترتيب
([تسجيل العميل](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. معلومات العميل المسجلة مسبقًا لخادم التفويض ذلك.
2. مستند بيانات وصفية لمعرّف العميل (CIMD)، عندما يضبط خادم التفويض
   `client_id_metadata_document_supported`.
3. التسجيل الديناميكي للعميل (DCR)، وهو مهمل ويُحتفظ به من أجل
   التوافق مع الإصدارات السابقة.
4. اسأل المستخدم.

تنتمي بيانات الاعتماد إلى خادم التفويض الذي أصدرها. يجب على العملاء
"**أن** يربطوا بيانات الاعتماد هذه بخادم التفويض المحدد
الذي أصدرها، باستخدام `issuer` معرّف خادم التفويض مفتاحًا»، و
"**يجب ألا** يعيدوا استخدام بيانات اعتماد العميل من خادم تفويض مختلف»
(الصفحة نفسها، ربط خادم التفويض).

في [السجل 07](transcripts/07-client-registration.md)، ينتقل خادم الملاحظات
من المستأجر 1 إلى المستأجر 2. يحتفظ ثلاثة عملاء لسطح المكتب بالرمز `notes-desktop`,
الذي أصدره المستأجر 1، لذا لا يرسله أي منهم إلى المستأجر 2:

- يستخدم عميل CIMD معرّف عميله من نوع HTTPS، الذي يعمل مع أي خادم
  تفويض يدعم CIMD. وهو لا يستدعي نقطة نهاية التسجيل مطلقًا.
- يُرفض عميل DCR الذي يحذف `application_type` ، لأن OIDC
  يتعامل معه على أنه `web` وأن تطبيقًا من نوع `web` لا يمكنه استخدام URI لإعادة التوجيه عبر واجهة الاسترجاع المحلية. أما
  عملاء DCR "**فيجب عليهم** تحديد قيمة مناسبة لـ `application_type`".
- ينجح عميل DCR الذي يرسل `application_type: "native"` ، ويخزّن
  معرّف العميل الجديد تحت الجهة المُصدِرة للمستأجر 2.

لا يستطيع DCR إنشاء هوية خدمة أيضًا. لا يسجّل خادم التفويض في هذا
المختبر سوى العملاء العامين الذين يستخدمون منحتَي `authorization_code` و
`refresh_token` ، ولا يمكن لمستند CIMD منح نفسه
`client_credentials`.

## إرسال بيانات وصفية للطلب يمكن للخادم التحقق منها

يحمل كل طلب MCP في السجلات ترويسات `Mcp-Method` و `Mcp-Name`
إلى جانب متن JSON-RPC
([HTTP القابل للبث](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
يتحقق خادم MCP المستخدم في الاختبار من الرمز، ثم يرفض الطلب الذي
تختلف ترويساته عن متنه، برمز HTTP `400` وخطأ JSON-RPC `-32020`، قبل أن
يشغّل أي أداة.
يرسل العميل أيضًا إصدار البروتوكول ومعلومات العميل في `_meta` مع كل طلب
، لأنه لا توجد جلسة تتذكرها.

## تشغيل المختبر

اتبع [حل Python](solution/python/README.md) للإعداد، ثم شغّل
العرض التوضيحي من `solution/python`:

```powershell
python -W error demo.py
```

يشغّل العرض التوضيحي ثمانية سيناريوهات ويطبع تقرير JSON واحدًا. وتُظهر
سجلات HTTP المحفوظة الطلبات نفسها كما أُرسلت:

| السجل | ما ينبغي البحث عنه |
| --- | --- |
| [01 تفويض المستخدم](transcripts/01-user-delegation.md) | PKCE، `resource`, `iss` عند إعادة التوجيه، ورفع مستوى المصادقة إلى `notes:read notes:write` |
| [02 بيانات اعتماد العميل](transcripts/02-client-credentials.md) | إثبات العميل، `sub` يساوي `client_id`, `403 user_delegation_required` |
| [03 التفويض المُدار من المؤسسة](transcripts/03-enterprise-managed-authorization.md) | تبادل الرموز `audience`، ومنحة JWT bearer، ورفض خادم MCP لـ ID-JAG |
| [04 الامتداد غير مُعلَن عنه](transcripts/04-extension-not-advertised.md) | لا يوجد طلب IdP، واللجوء إلى مسار رمز التفويض |
| [05 اكتشاف المُصدِر ذي المسار](transcripts/05-pathful-issuer-discovery.md) | إجابتان من `404`، ثم بيانات وصفية عند عنوان URL الثالث |
| [06 رفض رمز التحديث](transcripts/06-refresh-token-declined.md) | طُلب `offline_access`، ومُنح `notes:read`، وإعادة التفويض |
| [07 تسجيل العميل](transcripts/07-client-registration.md) | CIMD، وطلب DCR مرفوض، ثم `application_type` `native` |

### المخرجات المتوقعة

التقرير هنا مختصر: بعض المفاتيح محذوفة، وكل قيمة معروضة
تطابق العرض التوضيحي تمامًا. يختبر اختبار هذه الكتلة مقابل `demo.py`.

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

توقّع نجاح 33 اختبارًا. ينتهي كل اختبار بتدقيق يقرأ سجل
الطلبات، ويتحقق من كل رمز صدر أو قُبل، ويفحصه مقابل
الحدود المستمدة من الإعدادات: النطاقات التي يحددها كل خادم MCP، والحد المسموح به لكل
خدمة، وسياسة IdP لكل مجموعة. ويُفحص التحديث أيضًا
مقابل التفويض الذي صدر عنه. لذلك لا يمكن لأي اختبار أن ينجح بينما يوسّع تدفقٌ ما
الوصول سرًا، كما يثبت اختبار فوقي أن التدقيق يكتشف كل نوع من أنواع التوسيع.

| المعيار | الاختبار |
| --- | --- |
| تطابق المُصدِرات والجماهير المستهدفة في مخطط تبادل ID-JAG مع الرموز الحقيقية | `test_c1_id_jag_exchange_issuers_and_audiences` |
| تطابق المُصدِرات والجماهير المستهدفة في مخطط عقد بيانات اعتماد العميل مع الرموز الحقيقية | `test_c1_client_credentials_contract_issuers_and_audiences` |
| تطابق جدول هوية الخدمة مقابل تفويض المستخدم مع بيانات الاختبار | `test_c2_service_identity_versus_user_delegation_table` |
| البيانات الوصفية المحلية فقط، مع تعطيل المقابس | `test_c3_all_metadata_comes_from_local_fixtures` |
| المُصدِر ذو المسار: الإدراج ثم الإلحاق، وفق ترتيب SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| يرفض خادم التفويض رمز تحديث، ويعيد العميل التفويض بالنطاقات نفسها | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| تفويض المستخدم باستخدام PKCE و`resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| ثلاث جماهير مستهدفة متميزة، ولا يقبل خادم MCP مطلقًا ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| يُرفض رمز ذو جمهور مستهدف خاطئ | `test_wrong_audience_token_rejected` |
| الرجوع إلى البديل عند عدم الإعلان عن EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| بيانات اعتماد العميل غير مدعومة | `test_client_credentials_not_supported_fails_cleanly` |
| يُرفض عدم تطابق `iss` وفق RFC 9207 قبل طلب الرمز | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| عمليات التحقق الثلاث من المُصدِر منفصلة | `test_three_issuer_checks_are_distinct` |
| لا يوسّع التحديث النطاق مطلقًا | `test_refresh_never_broadens_scope` |
| يجدّد EMA باستخدام ID-JAG جديد، لا باستخدام رمز تحديث | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| يرفض خادم التفويض رموز ID-JAG غير الصالحة: `aud` أو `resource` أو `client_id` أو `typ` خاطئ، أو مفتاح توقيع خاطئ، أو منتهي الصلاحية، أو بلا موضوع، أو بنطاق يتجاوز نطاق ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| يطبّق IdP سياسة المجموعة وقواعد الجمهور المستهدف عند تبادل الرموز | `test_idp_enforces_policy_on_token_exchange` |
| تظل بيانات اعتماد العميل ضمن الحد المسموح به لكل خدمة | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| ترفض نقطتا نهاية الرمز كلتاهما طرق مصادقة متعددة للعميل باستخدام HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| يجب أن يتطابق `Mcp-Method` و`Mcp-Name` مع نص الطلب | `test_mcp_request_headers_must_match_body` |
| بيانات الاعتماد المفهرسة حسب المُصدِر | `test_credentials_keyed_by_issuer_after_server_moves` |
| ترتيب التسجيل، وCIMD، وDCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| يعمل موفّرو SDK الخاص بـ MCP لـ Python مع التركيبات الاختبارية | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| يكشف التدقيق عن التوسّع | `test_audit_detects_each_kind_of_broadening` |
| تتطابق نصوص المحادثات وملف README هذا مع التركيبات الاختبارية | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

يشغّل [نقل TypeScript](solution/typescript/README.md) الاختبارات باستخدام
التدقيق نفسه. من `solution/typescript`، شغّل `npm ci`, `npm run build`، و
`npm test`. وهي تغطي الجماهير الثلاثة، ورفض الجمهور المستهدف الخاطئ،
وآلية الرجوع وإخفاقها النظيف، وعدم تطابق `iss` وفق RFC 9207، ورمز التحديث
المرفوض، والاكتشاف ذي المسار، وبيانات الاعتماد المرتبطة بالمُصدِر.

## جرّبه مع مستأجر حقيقي

لتكرار المختبر مقابل موفّر هوية حقيقي، تحقّق أولًا من بياناته الوصفية
المنشورة. ابحث عن `authorization_grant_profiles_supported` على خادم تفويض MCP
و`identity_chaining_requested_token_types_supported`
لدى موفّر الهوية. إذا كان أحدهما مفقودًا، فهذا يعني أن موفّر الهوية لا يدعم EMA، وينبغي لعميلك
الرجوع إلى الطريقة البديلة كما في نص المحادثة 04. ثم قارن الرموز المميّزة التي تم فك ترميزها
بالجدول في [كل رمز مميز في المختبر](#every-token-in-the-lab).

> [!NOTE]
> لم يُجرَ هذا المختبر باستخدام Microsoft Entra ID أو Okta أو أي موفّر هوية
> مستضاف آخر. إن كان موفّر معين يصدر ID-JAGs، وما المطالبات التي يتضمنها، أمر
> **غير مُتحقَّق منه** هنا. يوضّح [درس Entra ID](../mcp-security-entra/README.md)
> إعدادًا ناجحًا لتفويض المستخدم باستخدام مستأجر حقيقي.

## ما لا يتحقق منه هذا المختبر

هذه أمور لم تشملها الاختبارات، وكل منها موسوم بأنه **غير مُتحقَّق منه**:

- سلوك موفّري الهوية الحقيقيين، بما في ذلك Microsoft Entra ID وOkta.
- الشبكات وTLS الفعليان. جميع الطلبات عبارة عن استدعاءات دوال داخل العملية.
- أجزاء من مختبر Python لا يكررها نقل TypeScript، مثل
  اختبارات موفّر SDK والتسجيل باستخدام CIMD وDCR. يسردها ملف README الخاص به.
- التحقق من صياغة Markdown وعرض Mermaid لملف README هذا.
- التوافق الكامل لخادم MCP. لا يجيب خادم التركيبات الاختبارية إلا عن `tools/call`.
  كائن الإمكانات الخاص به هو ما ستحمله نتيجة `server/discover`،
  لكنه لا يوفّر الطريقة `server/discover`.
- تأكيدات SAML أو رموز التحديث المميزة لموفّر الهوية بوصفها موضوع تبادل الرموز المميزة.
- إدارة مفاتيح الإنتاج. تنشئ التركيبات الاختبارية مفاتيح مؤقتة عند بدء التشغيل.

## صلة هذا الدرس بالدروس الأخرى

- يقدّم [أمان MCP](../../02-Security/README.md) OAuth لـ MCP، ويتضمن
  عيّنة TypeScript لـ CIMD وDCR.
- يصدر [Entra ID](../mcp-security-entra/README.md) رموز وصول عامة من Entra
  لتفويض المستخدم. ولا يعرض تبادل ID-JAG.
- يشغّل [عرض OAuth 2.0 التوضيحي](../mcp-oauth2-demo/README.md) خادم تفويض
  Spring باستخدام `client_credentials`. وقد سبق ذلك عقد
  امتداد بيانات اعتماد العميل، مثل جمهور تأكيد العميل.

## مصدر المعلومات

تم التحقق منه في 2026-12-03 بالاستناد إلى الصفحات المنشورة أدناه. ويُدرج امتدادا
التفويض على أنهما **مستقران** في
[نظرة عامة على الامتدادات](https://modelcontextprotocol.io/extensions/overview).

### المصادر المعيارية

| الموضوع | المصدر | الحالة |
| --- | --- | --- |
| EMA: تبادل الرموز `audience` و`resource` (يجب)، جمهور رمز الوصول (يجب)، الاكتشاف عبر `authorization_grant_profiles_supported` | [نظرة عامة على EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)، [مواصفة EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) الأقسام 4، 5.1، 6 | SEP-990، مستقر |
| تنسيق ID-JAG، `typ` `oauth-id-jag+jwt`، عدم استخدام رمز تحديث (ينبغي ألا)، بيانات وصفية لموفر الهوية | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) الأقسام 4.4.1، 4.4.3، 7 | مسودة إنترنت لـ IETF |
| بيانات اعتماد العميل: تأكيد `iss`، `sub`، و`aud` (جهة الإصدار فقط)، قدرة العميل في `_meta`، إعلان اختياري من الخادم | [بيانات اعتماد عميل OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)، [المواصفة 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046، مستقر |
| الإضافات اختيارية؛ ارجع إلى البديل أو ارفض عند عدم الدعم | [نظرة عامة على الإضافات](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | حالي |
| ترتيب اكتشاف جهة الإصدار ذات المسار (يجب)، تطابق جهة الإصدار في البيانات الوصفية تمامًا (يجب) | [اكتشاف خادم التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351، 2026-07-28 |
| `offline_access` (يجوز)، عدم افتراض وجود رمز تحديث (يجب ألا)، ليس في البيانات الوصفية للمورد (ينبغي ألا) | [رموز التحديث](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207، 2026-07-28 |
| يطلب التصعيد نطاقات الصلاحيات مجتمعةً | [تدفق تفويض التصعيد](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350، 2026-07-28 |
| التحقق من `iss` في استجابة التفويض (يجب)، عدم التطبيع (يجب ألا) | [التحقق من استجابة التفويض](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)، [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ترتيب التسجيل (ينبغي)، `application_type` (يجب)، بيانات الاعتماد مرتبطة بجهة الإصدار (يجب) | [تسجيل العميل](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28؛ تم إهمال DCR |
| لا يمكن للتحديث توسيع نطاق الصلاحيات | [RFC 6749 القسم 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| تطابق عناوين URL للبيانات الوصفية وجهة الإصدار | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) القسمان 3.1 و3.3 | RFC |
| فحوصات `typ` و`at+jwt` و`iss` و`aud` لرمز الوصول | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) القسم 4 | RFC |
| تبادل الرموز، ومنحة حامل JWT وتأكيدات العميل، وPKCE، ومؤشرات الموارد، والبيانات الوصفية للموارد المحمية | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)، [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)، [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)، [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)، [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### ممارسة المختبر، وليست مواصفة

- خطأ `user_delegation_required` والقاعدة التي تنص على أن رموز الخدمة لا يمكنها
  استدعاء أدوات المستخدم هي سياسة الخادم الخاصة بهذا المختبر.
- سياسة المجموعات لدى موفّر الهوية (IdP)، والسماحات المحددة للنطاقات لكل خدمة، و
  اختيار خادم التفويض إسقاط `offline_access` هي إعدادات الاختبار.
- إعادة التفويض بالنطاقات نفسها بعد رفض رمز تحديث ممارسة آمنة
  تنبع مما سبق من وجوب عدم القيام بذلك. لا تحدد المواصفة
  ما يفعله العميل بعد ذلك.
- رفض معرّف عميل يطابق موضوع مستخدم، ورفض
  التأكيدات المعاد تشغيلها، وتقييد مدة صلاحية التأكيد إلى 300 ثانية، كلها خيارات
  لتعزيز الأمان.
- يمثّل `X-Fixture-User` جلسة متصفح. تستخدم خوادم التفويض الحقيقية
  ملفات تعريف الارتباط وصفحة تسجيل الدخول.

عُد إلى [المواضيع المتقدمة](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->