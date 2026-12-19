# چه کسی این توکن را صادر کرده و برای چه کسی است؟

> این درس بر [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

هر توکن دسترسی به دو پرسش پاسخ می‌دهد: چه کسی آن را صادر کرده و برای چه کسی است. در
این آزمایشگاه، سه روش دریافت توکن برای یک سرور MCP را در کنار هم،
روی نمونه‌های محلی اجرا می‌کنید. سپس صادرکننده هر توکن را می‌خوانید (`iss`)، موضوع
(`sub`)، و مخاطب (`aud`)را بررسی می‌کنید و می‌بینید سرورها توکن‌هایی را که به یکی از این پرسش‌ها
پاسخ نادرست می‌دهند، رد می‌کنند.

یک ساختمان اداری را تصور کنید. یک **نشان بازدیدکننده** نمونه‌ای از واگذاری دسترسی کاربر است: بخش پذیرش
آن را برای یک مهمان و برای یک طبقه صادر می‌کند، آن هم پس از ورود مهمان. یک **مجوز
خودرو تحویل** اعتبارنامه‌های کلاینت است: اجازه ورود خودرو را می‌دهد، اما هیچ فردی پشت آن نیست،
پس نمی‌تواند درِ دفتر کسی را باز کند. یک **نشان کارمندی** صادرشده از سوی دفتر مرکزی
، مجوزدهی مدیریت‌شده سازمانی است (EMA): دفتر مرکزی اعتبار کارمند را تأیید می‌کند و بخش پذیرش محلی آن نامه را به یک نشان طبقه تبدیل می‌کند. هیچ‌کس
از نامه دفتر مرکزی برای باز کردن مستقیم در استفاده نمی‌کند.
از نامه دفتر مرکزی برای باز کردن مستقیم در استفاده نمی‌کند.

این آزمایشگاه دو افزونه پایدارِ مجوزدهی، یک تغییر در شیوه
یافتن فراداده توسط کلاینت‌ها و بررسی‌هایی را پوشش می‌دهد که مانع سوءاستفاده از توکن‌ها می‌شوند:

- [مجوزدهی مدیریت‌شده سازمانی](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`، SEP-990، پایدار)
- [اعتبارنامه‌های کلاینت OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`، SEP-1046، پایدار)
- [کشف سرور مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  برای صادرکنندگانی که مسیر دارند (SEP-2351)
- [توکن‌های نوسازی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  که ممکن است سرور مجوزدهی از صدور آن‌ها خودداری کند (SEP-2207)
- بررسی صادرکننده در پاسخ مجوزدهی
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))، و اعتبارنامه‌های کلاینت
  که برای هر صادرکننده جداگانه نگهداری می‌شوند

> [!IMPORTANT]
> همه‌چیز در اینجا نمونه‌ای آموزشی است. ارائه‌دهنده هویت، سرورهای
> مجوزدهی و سرورهای MCP، اشیای Python هستند که با کلیدهای موقت
> ES256 و ساعت ثابتی توکن امضا می‌کنند. درخواست‌ها هرگز از فرایند خارج نمی‌شوند. نمونه‌ها را در
> محیط عملیاتی به کار نبرید. به‌جای آن از ارائه‌دهنده هویت و SDK مربوط به MCP استفاده کنید.

## اهداف یادگیری

- سه جریان را ترسیم کنید: واگذاری دسترسی کاربر با کد مجوزدهی و PKCE،
  ارتباط ماشین‌به‌ماشین (M2M) با افزونه اعتبارنامه‌های کلاینت، و
  تبادل یک ادعای هویت با توکن دسترسی.
- صادرکننده، موضوع و مخاطب هر توکن را در هر جریان مشخص کنید و
  توضیح دهید چرا توکن ID،‏ ID-JAG و توکن دسترسی سه
  مخاطب متفاوت دارند.
- هویت یک سرویس را با کاربری که از طریق ارائه‌دهنده هویت سازمانی
  واگذار شده است (IdP).
- مقایسه کنید.
  تشخیص دهید سرور مجوزدهی چه زمانی یک افزونه را اعلام نمی‌کند و به
- جریان اصلی بازگردید یا به‌شکلی مناسب متوقف شوید.
- نشانی‌های URL فراداده را برای صادرکننده‌ای دارای مسیر، به ترتیب موردنیاز MCP بسازید.
  با سرور مجوزدهی‌ای که از صدور توکن نوسازی خودداری می‌کند کنار بیایید،
- بی‌آنکه دسترسی بیشتری درخواست کنید.
  سه بررسی صادرکننده را از هم تشخیص دهید: صادرکننده فراداده، صادرکننده پاسخ مجوزدهی
- و صادرکننده توکن دسترسی.
  اعتبارنامه‌های کلاینت را بر اساس صادرکننده سرور مجوزدهی نگه دارید و به ترتیب پیشنهادی ثبت کنید.

## پیش‌نیازها

بخش‌های OAuth در [امنیت MCP](../../02-Security/README.md)را بخوانید. درس
[Entra ID](../mcp-security-entra/README.md) و
[نمایش OAuth 2.0](../mcp-oauth2-demo/README.md) یک مستأجر واقعی و یک سرور مجوزدهی Spring را نشان می‌دهند.
این آزمایشگاه به هیچ‌کدام نیاز ندارد.

| زبان | محیط اجرا | SDK تثبیت‌شده | دستورالعمل‌ها |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [راهکار Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | هیچ‌کدام؛ TypeScript `6.0.3` برای ساخت | [راهکار TypeScript](solution/typescript/README.md) |
| HTTP | هر نمایشگر Markdown | هیچ‌کدام | [رونوشت‌ها](#run-the-lab) |

به منابع ابری، حساب کاربری یا دسترسی شبکه نیازی نیست. انتقال TypeScript
قرارداد اصلی را با همان صادرکننده‌های محلی اجرا می‌کند. همه آزمون‌های
Python را تکرار نمی‌کند؛ README آن را ببینید.

برای ۶۰ تا ۹۰ دقیقه برنامه‌ریزی کنید.

## با طرف‌های درگیر آشنا شوید

| طرف | شناسه | نقش |
| --- | --- | --- |
| IdP سازمانی | `https://idp.example.com` | کاربران را وارد می‌کند و توکن‌های ID و ID-JAG صادر می‌کند |
| سرور مجوزدهی MCP، مستأجر ۱ | `https://auth.example.com/tenant1` | برای هر دو سرور MCP توکن دسترسی صادر می‌کند. صادرکننده‌اش یک مسیر دارد. |
| سرور مجوزدهی MCP، مستأجر ۲ | `https://auth.example.com/tenant2` | فقط زمانی استفاده می‌شود که سرور یادداشت‌ها جابه‌جا شود |
| سرور MCP A | `https://mcp.example.com/notes` | ابزارهای یادداشت: `list_my_notes`, `create_note`, `index_stats` |
| سرور MCP B | `https://mcp.example.com/reports` | ابزار گزارش‌ها: `nightly_summary` |
| کاربران | `00u-alice` (مالی), `00u-bob` (فروش) | سیاست سازمانی به گروه مالی اجازه خواندن و نوشتن و به گروه فروش فقط اجازه خواندن می‌دهد |

کلاینت‌ها عبارت‌اند از `notes-desktop` (یک برنامه دسکتاپ که کاربر در آن وارد می‌شود),
`notes-agent` (یک عامل هوش مصنوعی که IdP سازمانی اعتبارش را تأیید می‌کند)، و دو سرویس
بدون کاربر: `notes-indexer` و `nightly-report-bot`.

## سه روش دریافت توکن دسترسی

### واگذاری دسترسی کاربر با کد مجوزدهی و PKCE

این جریان اصلی MCP است. آلیس از یک برنامه دسکتاپ استفاده می‌کند. برنامه مرورگر او را
با یک چالش PKCE به سرور مجوزدهی MCP می‌فرستد
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) و یک `resource`
پارامتر ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) که MCP server موردنظر را مشخص می‌کند
نام می‌برد. توکن دسترسی دریافتی درباره آلیس است و برای همان یک
سرور صادر شده است.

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

وقتی `create_note` برمی‌گرداند `403 insufficient_scope`، برنامه جریان
[افزایش سطح دسترسی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
را اجرا می‌کند و اجتماع مواردی را که قبلاً درخواست کرده بود و مواردی را که چالش
مشخص می‌کند، درخواست می‌کند (SEP-2350). ببینید [رونوشت ۰۱](transcripts/01-user-delegation.md).

### ماشین‌به‌ماشین با افزونه اعتبارنامه‌های کلاینت

یک کار شبانه هیچ کاربری ندارد. هویت خودش را با یک ادعای کلاینت امضاشده اثبات می‌کند
و از ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) استفاده می‌کند و
از `client_credentials` گرنت استفاده می‌کند. نه مرورگری در کار است و نه صفحه تأیید رضایت.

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

ببینید [رونوشت ۰۲](transcripts/02-client-credentials.md). این مورد همچنین نشان می‌دهد
`notes-indexer`، سرویس دومی که با راز کلاینت احراز هویت می‌کند.

### مجوزدهی مدیریت‌شده سازمانی

آلیس از قبل از طریق IdP شرکتش وارد یک عامل هوش مصنوعی شده است، بنابراین عامل
توکن ID او را در اختیار دارد. عامل از IdP می‌خواهد آن توکن ID را به یک
گرنت مجوزدهی JWT برای ادعای هویت (ID-JAG) با استفاده از تبادل توکن
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). سپس آن را ارائه می‌کند
و ID-JAG را با گرنت حامل JWT به سرور مجوزدهی MCP می‌فرستد. آلیس هیچ صفحه تأیید رضایتی نمی‌بیند و سیاست IdP تعیین می‌کند عامل چه کاری می‌تواند انجام دهد.
و سیاست IdP تعیین می‌کند عامل چه کاری می‌تواند انجام دهد.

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

ببینید [رونوشت ۰۳](transcripts/03-enterprise-managed-authorization.md). آخرین
درخواست آن، ID-JAG را مستقیماً به سرور MCP می‌فرستد و سرور آن را رد می‌کند.

## صادرکننده و مخاطب هر توکن را بخوانید

### صادرکنندگان و مخاطبان در تبادل ID-JAG

سه توکن، دو صادرکننده، سه مخاطب. هر توکن فقط در گام
بعدی معتبر است. برچسب‌ها مقادیر واقعی claimها در نمونه‌اند و یک آزمون
آن‌ها را با توکن‌های ارسالی مقایسه می‌کند.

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

- توکن **ID**'مخاطبش کلاینت SSO (`notes-agent-sso`)است. این توکن ثابت می‌کند
  آلیس وارد عامل شده است. در هیچ جای دیگری کاربرد ندارد.
- توکن **ID-JAG**'مخاطبش صادرکننده سرور مجوزدهی MCP است. مشخصات EMA می‌گوید تبادل توکن
  مشخصات می‌گوید که تبادل توکن `audience` "**MUST** شناسه صادرکننده
  «سرور مجوزدهی منبع» باشد و `resource`نیز، در صورت تنظیم،
  "**MUST** «شناسه منبع سرور MCP» باشد
  ([بخش ۴ EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- توکن **دسترسی**'مخاطبش سرور MCP است. سرور مجوزدهی
  "**MUST**" آن را «به سرور MCP مشخص‌شده با ادعای `resource` مخاطب
  در ID-JAG» محدود کند (بخش ۵.۱ EMA).

سرور MCP فقط `at+jwt` توکن‌های
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) صادرشده از سرور مجوزدهی خودش را می‌پذیرد، آن هم با خودش به‌عنوان مخاطب. به همین دلیل هرگز
ID-JAG را نمی‌پذیرد، با اینکه آلیس موضوع هر دو توکن است.
ID-JAG را نمی‌پذیرد، با اینکه آلیس موضوع هر دو توکن است.

### صادرکنندگان و مخاطبان در قرارداد اعتبارنامه‌های کلاینت

در M2M، کلاینت ادعای خودش را صادر می‌کند و هیچ کاربری در میان نیست.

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

افزونه اعتبارنامه‌های کلاینت می‌گوید که ادعای کلاینت باید دارای `iss` و `sub` باشد که همان
شناسه کلاینت است و `aud` شناسه صادرکننده سرور مجوزدهی است، «به‌عنوان
تنها مقدار»، نه نشانی URL نقطه پایانی توکن
([اعتبارنامه‌های کلاینت OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
نمونه، ادعایی را که برای نقطه پایانی توکن نشانی‌گذاری شده باشد رد می‌کند و
ادعای بازپخش‌شده را نیز رد می‌کند.

### همه توکن‌های آزمایشگاه

| توکن | صادرکننده (`iss`) | موضوع (`sub`) | مخاطب (`aud`) | به نمایندگی از | بررسی‌شده توسط |
| --- | --- | --- | --- | --- | --- |
| توکن دسترسی واگذاری کاربر | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | آلیس، از طریق `notes-desktop` | سرور MCP A |
| ادعای کلاینت | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | هیچ‌کس. هویت کلاینت را اثبات می‌کند. | سرور مجوزدهی MCP |
| توکن دسترسی اعتبارنامه‌های کلاینت | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | خود سرویس | سرور MCP B |
| توکن ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | آلیس، هنگام ورود به عامل | عامل |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | آلیس، از طریق `notes-agent` | سرور مجوزدهی MCP |
| توکن دسترسی EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | آلیس، از طریق `notes-agent` | سرور MCP A |

توکنی که برای سرور B صادر شده باشد در سرور A رد می‌شود؛ توکنی که مخاطبانش هر دو
سرور باشند، توکنی از مستأجر ۲، توکنی که صادرکننده ریشه را نام ببرد
`https://auth.example.com`و توکن منقضی‌شده نیز همین‌طور. هرکدام باعث می‌شوند
`401 invalid_token`.

## هویت سرویس در برابر واگذاری دسترسی کاربر

هر دو افزونه مرورگر را کنار می‌گذارند، پس به‌راحتی می‌توان آن‌ها را با هم اشتباه گرفت. تفاوت در این است که
توکن درباره چه کسی است. در اینجا، `notes-indexer` از اعتبارنامه‌های کلاینت استفاده می‌کند و
`notes-agent` در برابر همان سرور یادداشت‌ها از EMA استفاده می‌کند.

| پرسش | اعتبارنامه‌های کلاینت (هویت سرویس) | مجوزدهی مدیریت‌شده سازمانی (واگذاری دسترسی کاربر) |
| --- | --- | --- |
| افزونه | `io.modelcontextprotocol/oauth-client-credentials` (پایدار) | `io.modelcontextprotocol/enterprise-managed-authorization` (پایدار) |
| چه کسی آن را آغاز می‌کند | یک کار زمان‌بندی‌شده، بدون حضور کاربر | آلیس، از طریق عاملی که در آن وارد شده است |
| چه کسی اعتبار درخواست‌کننده را تأیید می‌کند | خود کلاینت، با یک راز یا ادعای امضاشده | IdP سازمانی، با یک ID-JAG درباره آلیس |
| گرنت در سرور مجوزدهی MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| تغییرمسیر مرورگر | هیچ‌کدام | هیچ‌کدام. عامل هرگز به نقطه پایانی مجوزدهی سرور مجوزدهی MCP مراجعه نمی‌کند. |
| توکن دسترسی `sub` | `notes-indexer`، کلاینت | `00u-alice`، کاربر |
| توکن دسترسی `client_id` | `notes-indexer` | `notes-agent` |
| توکن دسترسی `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| چه کسی دامنه‌ها را محدود می‌کند | میزان دسترسی مجاز سرور مجوزدهی برای آن کلاینت (`notes:read`) | سیاست IdP برای گروه کاربر و سپس سرور مجوزدهی |
| `list_my_notes` (از طرف یک کاربر عمل می‌کند) | 403 `user_delegation_required` | ۲۰۰، از طرف `00u-alice` |
| `index_stats` (ابزار سرویس) | ۲۰۰، بدون کاربر: سرویس در نقش خودش عمل می‌کند | ۲۰۰، به نمایندگی از `00u-alice` |
| توکن نوسازی | هیچ‌کدام. با همان اعتبارنامه‌ها توکن تازه‌ای درخواست کنید. | هیچ‌کدام. یک ID-JAG تازه از IdP بگیرید. |

توکن اعتبارنامه‌های کلاینت دارای `sub` برابر با `client_id`است. سرور یادداشت‌ها
این را به‌معنای «بدون کاربر» می‌گیرد و ابزارهایی را که از طرف کاربر عمل می‌کنند رد می‌کند. این یک
سیاست سرور در این آزمایشگاه است، نه قاعده‌ای از افزونه. سرور شما تعیین می‌کند کدام
ابزارها را یک سرویس می‌تواند فراخوانی کند. هرگز اجازه ندهید شناسهٔ کلاینتی که اتفاقاً با شناسهٔ کاربر یکی است،
در نقش آن کاربر عمل کند؛ سرور مجوزدهی این آزمایشگاه از ثبت چنین کلاینتی
خودداری می‌کند.

سیاست در EMA هم به همین شکل عمل می‌کند. باب در بخش فروش است، بنابراین IdP فقط
`notes:read` را به او می‌دهد. وقتی `create_note` درخواست می‌کند `notes:write`، عامل
سطح دسترسی را بالا می‌برد؛ IdP همچنان فقط دسترسی خواندن را مجاز می‌داند و عامل با
`403 insufficient_scope` به‌جای تلاش دوباره، متوقف می‌شود.

## افزونه را مذاکره کنید و در نبود آن به روش جایگزین برگردید

افزونه‌ها اختیاری‌اند: «افزونه‌ها اختیاری هستند و هرگز به‌طور پیش‌فرض فعال نیستند»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
هر طرف قابلیت‌های پشتیبانی‌شدهٔ خود را اعلام می‌کند:

- کلاینت افزونه را در هر درخواست، در بخش
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`قرار می‌دهد.
  رونوشت‌ها نشان می‌دهند که این مورد در هر `tools/call`.
- برای EMA، کلاینت فرادادهٔ سرور مجوزدهی MCP را برای
  `urn:ietf:params:oauth:grant-profile:id-jag` در
  `authorization_grant_profiles_supported` (بخش ۶ EMA)و فرادادهٔ IdP را برای
  بررسی می‌کند؛ `urn:ietf:params:oauth:token-type:id-jag` در
  `identity_chaining_requested_token_types_supported`.
- برای اعتبارنامه‌های کلاینت، سرور مجوزدهی `client_credentials`
  را در `grant_types_supported`فهرست می‌کند. یک سرور MCP همچنین می‌تواند افزونه را در
  قابلیت‌های `server/discover` خود اعلام کند؛ افزونه آن را اختیاری، اما
  توصیه‌شده می‌داند.

وقتی یکی از طرفین از افزونه پشتیبانی نمی‌کند، «طرف پشتیبان باید
یا به رفتار پروتکل اصلی برگردد یا اگر افزونه الزامی است، درخواست را با یک
خطای مناسب رد کند»
([کاهش قابلیت به‌شکل کنترل‌شده](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
آزمایشگاه هر دو حالت را بررسی می‌کند:

| وضعیت | کاری که کلاینت انجام می‌دهد | مجوز دسترسی |
| --- | --- | --- |
| سرور مجوزدهی نمایهٔ ID-JAG را اعلام نمی‌کند و عامل یک روش جایگزین دارد | از جریان اصلی کد مجوزدهی استفاده می‌کند. هرگز IdP را فراخوانی نمی‌کند. | همان `notes:read` که درخواست می‌کرد |
| همان، اما عامل به EMA نیاز دارد | ایجاد می‌کند `ExtensionUnavailable` پیش از ارسال هرگونه درخواست توکن | هیچ‌چیز |
| سرور مجوزدهی از `client_credentials` | ایجاد می‌کند `ExtensionUnavailable`پشتیبانی نمی‌کند. هیچ اعتبارنامه‌ای ارسال نمی‌شود. | هیچ‌چیز |
| سرور MCP افزونهٔ اعتبارنامه‌های کلاینت را اعلام نمی‌کند | همچنان کار می‌کند: فرادادهٔ سرور مجوزدهی تعیین‌کننده است | `reports:read` فقط |

بازگشت به روش جایگزین هرگز به‌معنای درخواست دسترسی بیشتر نیست. کلاینت جایگزین،
دامنه‌هایی را درخواست می‌کند که سرور MCP نام برده است، نه دامنه‌هایی را که شاید افزونه اجازه می‌داد. ببینید
[رونوشت 04](transcripts/04-extension-not-advertised.md).

## فرادادهٔ صادرکننده‌ای را که مسیر دارد پیدا کنید

صادرکنندهٔ Tenant 1 دارای مسیر است: `https://auth.example.com/tenant1`دو
روش برای قرار دادن یک `/.well-known/` نام در نشانی اینترنتی‌ای از این دست وجود دارد:

- **درج در مسیر** نام شناخته‌شده را میان میزبان و مسیر قرار می‌دهد.
- **افزودن به انتهای مسیر** نام شناخته‌شده را پس از مسیر می‌آورد.

برای نشانی‌های صادرکننده‌ای که مؤلفهٔ مسیر دارند، «کلاینت‌ها **باید** نقاط پایانی را به ترتیب اولویت زیر
امتحان کنند»
([کشف سرور مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. فرادادهٔ سرور مجوزدهی OAuth 2.0 با درج در مسیر:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. کشف OpenID Connect با درج در مسیر:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. کشف OpenID Connect با افزودن به انتهای مسیر:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

برای صادرکننده‌ای بدون مسیر، مانند IdP، کلاینت ابتدا
`/.well-known/oauth-authorization-server` و سپس
`/.well-known/openid-configuration` را در مسیر ریشه امتحان می‌کند.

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

دادهٔ آزمایشی می‌تواند فرادادهٔ Tenant 1 را در هر یک از سه نشانی اینترنتی ارائه کند. همچنین
در ریشهٔ میزبان یک سند طعمه ارائه می‌کند که صادرکننده‌اش را `https://auth.example.com`
معرفی می‌کند و دامنهٔ `notes:admin` را ارائه می‌دهد. کلاینت در نخستین `200`توقف می‌کند و هرگز
نشانی اینترنتی ریشه را درخواست نمی‌کند؛ همچنین هر سندی را که `issuer` آن دقیقاً با
صادرکننده‌ای که دنبالش بوده مطابقت نداشته باشد، رد می‌کند. مشخصات می‌گوید اگر صادرکننده‌ها متفاوت باشند،
«کلاینت **نباید** از فراداده استفاده کند». MCP Python SDK همان
فهرست را می‌سازد و یک آزمون این دو را با هم مقایسه می‌کند. ببینید
[رونوشت 05](transcripts/05-pathful-issuer-discovery.md)، که در آن دو نشانی اینترنتی نخست
را برمی‌گردانند `404`.

## روی توکن نوسازی حساب نکنید

قواعد [توکن نوسازی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(در SEP-2207) به کلاینت‌ها اجازه می‌دهند، اما وعده‌ای نمی‌دهند. کلاینت "**می‌تواند** اضافه کند
`offline_access` به پارامتر `scope` وقتی سرور مجوزدهی آن را در
فهرست کرده باشد `scopes_supported`؛ اما "**نباید** فرض کند که توکن‌های نوسازی
صادر می‌شوند؛ سرور مجوزدهی اختیار تصمیم‌گیری را برای خود محفوظ می‌دارد». سرورهای MCP "**نباید**" را
`offline_access` در فرادادهٔ منابع محافظت‌شدهٔ خود فهرست کنند.

Tenant 1، `offline_access` و مجوز `refresh_token` را فهرست می‌کند، اما در این
سناریو از صدور توکن نوسازی خودداری می‌کند. این سرور `notes:read` را صادر و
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

کنار می‌گذارد. کلاینت با دامنه‌های اضافی دوباره تلاش نمی‌کند و درخواست نوسازی‌ای را که توکنی برایش ندارد هم ارسال نمی‌کند.
وقتی توکن دسترسی منقضی می‌شود، دوباره مجوز می‌گیرد
و دقیقاً همان دامنه‌هایی را درخواست می‌کند که بار اول خواسته بود. ببینید
[رونوشت 06](transcripts/06-refresh-token-declined.md).

دو قاعدهٔ مرتبط در سراسر آزمایشگاه برقرار است:

- نوسازی هرگز دامنهٔ دسترسی را گسترش نمی‌دهد. درخواست نوسازی‌ای که بیش از
  مجوز اولیه درخواست کند، با `invalid_scope`
  ([بخش ۶ RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  رد می‌شود؛ توکن نوسازی نمی‌تواند به منبع دیگری منتقل شود و هر توکن نوسازیِ چرخش‌یافته فقط یک‌بار کار می‌کند.
  درخواست دامنهٔ بیشتر همیشه مستلزم درخواست دوباره از کاربر است.
- توکن‌های دسترسی EMA توکن نوسازی ندارند. سرور مجوزدهی
  «نباید برای ID-JAG توکن نوسازی برگرداند» و کلاینت وقتی توکن دسترسی منقضی می‌شود،
  یک ID-JAG تازه می‌گیرد
  ([بخش ۴.۴.۳ ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## سه صادرکنندهٔ متفاوت را بررسی کنید

«صادرکننده» در سه بررسی جداگانه مطرح می‌شود و هرکدام جلوی حمله‌ای متفاوت را می‌گیرد
:

| بررسی | مقایسه | با | قاعده | در صورت عدم تطابق |
| --- | --- | --- | --- | --- |
| صادرکنندهٔ فراداده | `issuer` در سند فراداده | صادرکننده‌ای که نشانی اینترنتی را از روی آن ساختید | [بخش ۳.۳ RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | از فراداده استفاده نکنید |
| صادرکنندهٔ پاسخ مجوزدهی | `iss` در پاسخ تغییرمسیر به برنامهٔ شما | صادرکننده‌ای که کاربر را به آن فرستادید | [بخش ۲.۴ RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | کد را مبادله نکنید و خطا را نشان ندهید |
| صادرکنندهٔ توکن دسترسی | `iss` ادعای صادرکننده در توکن | سرور مجوزدهی خودِ سرور MCP | [بخش ۴ RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

بررسی دوم جلوی حملهٔ سردرگمی را می‌گیرد؛ در این حمله، سرور مجوزدهی مخرب
برنامهٔ شما را فریب می‌دهد تا کد سرور دیگری را برای آن بفرستد. کلاینت‌های MCP "**باید**
اعتبارسنجی بخش ۲.۴ RFC 9207 را پیش از ارسال
کد مجوزدهی به هر نقطهٔ پایانیِ توکن اعمال کنند» و مقایسه را با تطبیق سادهٔ رشته‌ها انجام دهند،
بدون یکسان‌سازی بزرگی و کوچکی حروف یا نرمال‌سازی اسلش انتهایی
([اعتبارسنجی پاسخ مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` در پاسخ | اقدام کلاینت |
| --- | --- | --- |
| `true` | وجود دارد | مقایسه با صادرکنندهٔ ثبت‌شده |
| `true` | وجود ندارد | رد پاسخ |
| `false` یا وجود ندارد | وجود دارد | مقایسه با صادرکنندهٔ ثبت‌شده |
| `false` یا وجود ندارد | وجود ندارد | ادامه |

آزمون‌های آزمایشگاه همهٔ ردیف‌های این جدول را در برابر
`validate_authorization_response_iss`MCP Python SDK بررسی می‌کنند و مطمئن می‌شوند که عدم تطابق،
کلاینت را پیش از هرگونه درخواست توکن متوقف می‌کند. نمونهٔ TypeScript در
[امنیت MCP](../../02-Security/samples/cimd-dcr-auth/README.md) همین
بررسی‌ها را در
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
دارد: «عدم تطابق صادرکننده باید پیش از مبادلهٔ توکن موجب توقف شود».

> [!WARNING]
> موضوع یک توکن به شما نمی‌گوید چه کسی آن را صادر کرده است. ID-JAG و توکن دسترسی هر دو مربوط به
> هستند. همیشه `00u-alice`و `iss`, `aud`را بررسی کنید و `typ`
> آن‌ها را با هم بسنجید؛ فقط به صادرکنندگانی اعتماد کنید که پیکربندی کرده‌اید.

## برای هر سرور مجوزدهی فقط یک‌بار ثبت‌نام کنید

کلاینت‌هایی که از همهٔ گزینه‌ها پشتیبانی می‌کنند "**باید**" به این ترتیب ثبت‌نام کنند
([ثبت‌نام کلاینت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. اطلاعات کلاینتی که از پیش برای آن سرور مجوزدهی ثبت شده است.
2. یک سند فرادادهٔ شناسهٔ کلاینت (CIMD)، وقتی سرور مجوزدهی تنظیم کرده باشد
   `client_id_metadata_document_supported`.
3. ثبت‌نام پویای کلاینت (DCR)، که منسوخ شده و برای
   سازگاری با نسخه‌های پیشین نگه داشته شده است.
4. از کاربر بپرسید.

اعتبارنامه‌ها به سرور مجوزدهی‌ای تعلق دارند که آن‌ها را صادر کرده است. کلاینت‌ها
"**باید** آن اعتبارنامه‌ها را به سرور مجوزدهی مشخصی که آن‌ها را صادر کرده است
نسبت دهند و این کار را با استفاده از شناسهٔ `issuer` سرور مجوزدهی انجام دهند؛ همچنین
"**نباید** اعتبارنامه‌های کلاینتِ یک سرور مجوزدهی دیگر را دوباره استفاده کنند»
(همان صفحه، پیوند سرور مجوزدهی).

در [رونوشت 07](transcripts/07-client-registration.md)، سرور یادداشت‌ها
از Tenant 1 به Tenant 2 منتقل می‌شود. سه کلاینت دسکتاپ، اعتبارنامه‌هایی دارند `notes-desktop`,
که Tenant 1 صادر کرده است؛ بنابراین هیچ‌کدام آن‌ها را به Tenant 2 نمی‌فرستد:

- کلاینت CIMD از شناسهٔ کلاینت HTTPS خود استفاده می‌کند؛ این شناسه در هر سرور مجوزدهی‌ای که از CIMD پشتیبانی کند کار می‌کند.
  این کلاینت هرگز نقطهٔ پایانی ثبت‌نام را فراخوانی نمی‌کند.
- کلاینت DCR که `application_type` را نادیده می‌گیرد، رد می‌شود؛ چون OIDC
  آن را به‌صورت `web` در نظر می‌گیرد و یک برنامهٔ `web` نمی‌تواند از URI تغییرمسیر حلقهٔ بازگشت استفاده کند. کلاینت‌های DCR
  کلاینت‌ها "**باید** مقدار مناسبی برای `application_type`".
- مشخص کنند. `application_type: "native"` کلاینت DCR که
  می‌فرستد، موفق می‌شود و شناسهٔ کلاینت تازه را زیر صادرکنندهٔ Tenant 2 ذخیره می‌کند.

DCR نمی‌تواند هویت سرویس هم ایجاد کند. سرور مجوزدهی این
آزمایشگاه فقط کلاینت‌های عمومی را با مجوزهای `authorization_code` و
`refresh_token` ثبت می‌کند و یک سند CIMD نمی‌تواند برای خودش
`client_credentials`.

## فرادادهٔ درخواست قابل‌بررسی برای سرور ارسال کنید

هر درخواست MCP در رونوشت‌ها دارای `Mcp-Method` و `Mcp-Name`
سرآیندها در کنار بدنهٔ JSON-RPC است
([HTTP جریانی](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
سرور MCP دادهٔ آزمایشی توکن را بررسی می‌کند، سپس درخواستی را که سرآیندهایش با بدنهٔ آن
ناهمخوان باشد، با HTTP `400` و خطای JSON-RPC رد می‌کند؛ `-32020`پیش از آنکه
هیچ ابزاری را اجرا کند. کلاینت
همچنین نسخهٔ پروتکل و اطلاعات کلاینت خود را در `_meta` هر
درخواستی می‌فرستد، چون هیچ نشستّی این اطلاعات را به خاطر نمی‌سپارد.

## آزمایشگاه را اجرا کنید

برای راه‌اندازی، از [راهکار Python](solution/python/README.md) پیروی کنید و سپس
نمایش آزمایشی را از `solution/python`:

```powershell
python -W error demo.py
```

اجرا کنید. نمایش آزمایشی هشت سناریو را اجرا و یک گزارش JSON چاپ می‌کند. رونوشت‌های HTTP ثبت‌شده
همان درخواست‌ها را روی سیم نشان می‌دهند:

| رونوشت | به چه چیزی توجه کنید |
| --- | --- |
| [01 واگذاری دسترسی کاربر](transcripts/01-user-delegation.md) | PKCE، `resource`, `iss` در تغییرمسیر، ارتقای سطح دسترسی به `notes:read notes:write` |
| [02 اعتبارنامه‌های کلاینت](transcripts/02-client-credentials.md) | تأیید کلاینت، `sub` برابر است با `client_id`, `403 user_delegation_required` |
| [03 مجوزدهی مدیریت‌شدهٔ سازمانی](transcripts/03-enterprise-managed-authorization.md) | مبادلهٔ توکن `audience`، مجوز JWT bearer، رد ID-JAG از سوی سرور MCP |
| [04 افزونه اعلام نشده است](transcripts/04-extension-not-advertised.md) | بدون درخواست به IdP؛ بازگشت به جریان کد مجوزدهی |
| [05 کشف صادرکنندهٔ دارای مسیر](transcripts/05-pathful-issuer-discovery.md) | دو `404` پاسخ، سپس فراداده در نشانی اینترنتی سوم |
| [۰۶ رد شدن توکن نوسازی](transcripts/06-refresh-token-declined.md) | `offline_access` درخواست‌شده، `notes:read` اعطاشده، مجوزدهی مجدد |
| [۰۷ ثبت‌نام کلاینت](transcripts/07-client-registration.md) | CIMD، یک درخواست DCR ردشده، سپس `application_type` `native` |

### خروجی مورد انتظار

گزارش در اینجا خلاصه شده است: برخی کلیدها حذف شده‌اند و هر مقداری که نمایش داده می‌شود
دقیقاً با دمو مطابقت دارد. یک آزمون این بلوک را با `demo.py`.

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

## رفتار را بررسی کنید

از `solution/python`، اجرا کنید:

```powershell
python -W error -m pytest -q
```

انتظار می‌رود ۳۳ آزمون موفق شوند. هر آزمون با ممیزی‌ای پایان می‌یابد که گزارش
درخواست‌ها را می‌خواند، هر توکنی را که صادر یا پذیرفته شده بررسی می‌کند و آن را با
محدودیت‌های پیکربندی مقایسه می‌کند: دامنه‌هایی که هر سرور MCP تعریف می‌کند، سهمیهٔ هر
سرویس و سیاست IdP هر گروه. توکن نوسازی نیز با مجوزی که از آن آمده بررسی
می‌شود. بنابراین هیچ آزمونی نمی‌تواند موفق شود درحالی‌که جریانی بی‌سروصدا
دسترسی را گسترش داده باشد؛ همچنین یک فراآزمون ثابت می‌کند که ممیزی هر نوع گسترش دسترسی را تشخیص می‌دهد.

| معیار | آزمون |
| --- | --- |
| صادرکنندگان و مخاطبان در نمودار تبادل ID-JAG با توکن‌های واقعی مطابقت دارند | `test_c1_id_jag_exchange_issuers_and_audiences` |
| صادرکنندگان و مخاطبان در نمودار قرارداد اعتبارنامه‌های کلاینت با توکن‌های واقعی مطابقت دارند | `test_c1_client_credentials_contract_issuers_and_audiences` |
| جدول هویت سرویس در برابر تفویض کاربر با داده‌های آزمایشی مطابقت دارد | `test_c2_service_identity_versus_user_delegation_table` |
| فقط فرادادهٔ محلی، با غیرفعال‌بودن سوکت‌ها | `test_c3_all_metadata_comes_from_local_fixtures` |
| صادرکنندهٔ دارای مسیر: درج و سپس الحاق، به ترتیب SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| سرور مجوزدهی توکن نوسازی را رد می‌کند و کلاینت با همان دامنه‌ها دوباره مجوز می‌گیرد | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| تفویض کاربر با PKCE و `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| سه مخاطب متمایز، و سرور MCP هرگز ID-JAG را نمی‌پذیرد | `test_c1_id_jag_exchange_issuers_and_audiences` |
| توکن با مخاطب نادرست رد می‌شود | `test_wrong_audience_token_rejected` |
| جایگزین در صورت اعلام‌نشدن EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| اعتبارنامه‌های کلاینت پشتیبانی نمی‌شوند | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` ناهمخوانی پیش از درخواست توکن رد می‌شود | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| سه بررسی صادرکننده از یکدیگر متمایزند | `test_three_issuer_checks_are_distinct` |
| توکن نوسازی هرگز دامنه را گسترش نمی‌دهد | `test_refresh_never_broadens_scope` |
| EMA با یک ID-JAG جدید تمدید می‌کند، نه با توکن نوسازی | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| سرور مجوزدهی ID-JAGهای نامعتبر را رد می‌کند: مقدار `aud`, `resource`, `client_id`, `typ`، یا کلید امضای نادرست، منقضی‌شده، بدون موضوع، یا دارای دامنه‌ای فراتر از ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP هنگام تبادل توکن، سیاست گروه و قواعد مخاطب را اعمال می‌کند | `test_idp_enforces_policy_on_token_exchange` |
| اعتبارنامه‌های کلاینت در محدودهٔ سهمیهٔ هر سرویس باقی می‌مانند | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| هر دو نقطهٔ پایانی توکن، چندین روش احراز هویت کلاینت را با HTTP 400 رد می‌کنند `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` و `Mcp-Name` باید با بدنه مطابقت داشته باشند | `test_mcp_request_headers_must_match_body` |
| اعتبارنامه‌هایی که بر اساس صادرکننده کلیدگذاری شده‌اند | `test_credentials_keyed_by_issuer_after_server_moves` |
| ترتیب ثبت‌نام، CIMD و DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| ارائه‌دهنده‌های Python SDK برای MCP با داده‌های آزمایشی کار می‌کنند | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| ممیزی گسترش دسترسی را تشخیص می‌دهد | `test_audit_detects_each_kind_of_broadening` |
| رونوشت‌ها و این README با داده‌های آزمایشی مطابقت دارند | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

نسخهٔ [TypeScript](solution/typescript/README.md) آزمون‌ها را با
همان ممیزی اجرا می‌کند. از `solution/typescript`، اجرا کنید `npm ci`, `npm run build`، و
`npm test`. آن‌ها سه مخاطب، ردشدن مخاطب نادرست،
جایگزین و شکست تمیز آن، ناهمخوانی `iss` RFC 9207، توکن نوسازی
ردشده، کشف مسیر‌دار و اعتبارنامه‌های کلیدگذاری‌شده بر اساس صادرکننده را پوشش می‌دهند.

## آن را با یک مستأجر واقعی امتحان کنید

برای تکرار آزمایشگاه در برابر یک ارائه‌دهندهٔ هویت واقعی، ابتدا فرادادهٔ منتشرشدهٔ آن را
بررسی کنید. به دنبال `authorization_grant_profiles_supported` در سرور مجوزدهی
MCP و `identity_chaining_requested_token_types_supported`
در IdP بگردید. اگر هرکدام وجود نداشته باشد، ارائه‌دهنده از EMA پشتیبانی نمی‌کند و
کلاینت شما باید مانند رونوشت ۰۴ به روش جایگزین روی بیاورد. سپس توکن‌های رمزگشایی‌شده را با جدول
مقایسه کنید. [هر توکن در آزمایشگاه](#every-token-in-the-lab).

> [!NOTE]
> این آزمایشگاه در برابر Microsoft Entra ID، Okta یا هیچ IdP میزبانی‌شدهٔ دیگری اجرا نشده است.
> این‌که ارائه‌دهنده‌ای مشخص ID-JAG صادر می‌کند یا نه، و با چه ادعاهایی،
> **تأییدنشده** است. درس [Entra ID](../mcp-security-entra/README.md)
> راه‌اندازی کارکردهٔ تفویض کاربر را با یک مستأجر واقعی نشان می‌دهد.

## مواردی که این آزمایشگاه تأیید نمی‌کند

این موارد خارج از محدودهٔ اجرای آزمون‌ها هستند و هرکدام با برچسب **تأییدنشده**:

- رفتار ارائه‌دهندگان هویت واقعی، ازجمله Microsoft Entra ID و Okta.
- شبکه‌سازی واقعی و TLS. همهٔ درخواست‌ها فراخوانی‌های تابع درون‌فرایندی هستند.
- بخش‌هایی از آزمایشگاه Python که در نسخهٔ TypeScript تکرار نشده‌اند، مانند
  آزمون‌های ارائه‌دهندهٔ SDK و ثبت‌نام CIMD و DCR. README آن‌ها را فهرست می‌کند.
- بررسی نگارشی Markdown و رندر Mermaid در این README.
- انطباق کامل سرور MCP. سرور داده‌های آزمایشی فقط به `tools/call` پاسخ می‌دهد.
  شیء قابلیت‌های آن همان چیزی است که نتیجهٔ `server/discover` در خود خواهد داشت،
  اما روش `server/discover` را ارائه نمی‌کند.
- ادعاهای SAML یا توکن‌های نوسازی IdP به‌عنوان موضوع تبادل توکن.
- مدیریت کلید در محیط عملیاتی. داده‌های آزمایشی هنگام راه‌اندازی کلیدهای موقت تولید می‌کنند.

## ارتباط این موضوع با درس‌های دیگر

- [امنیت MCP](../../02-Security/README.md) OAuth را برای MCP معرفی می‌کند و نمونهٔ
  CIMD و DCR در TypeScript را دارد.
- [Entra ID](../mcp-security-entra/README.md) توکن‌های دسترسی عمومی Entra را برای تفویض کاربر صادر می‌کند.
  این درس تبادل ID-JAG را نشان نمی‌دهد.
- [دموی OAuth 2.0](../mcp-oauth2-demo/README.md) یک سرور مجوزدهی Spring را
  با `client_credentials`اجرا می‌کند. این دمو پیش از قرارداد افزونهٔ
  اعتبارنامه‌های کلاینت ارائه شده است؛ برای نمونه، مخاطب ادعای کلاینت.

## منشأ منابع

در تاریخ ۲۰۲۶-۱۲-۰۳ با صفحات منتشرشدهٔ زیر تطبیق داده شد. هر دو افزونهٔ مجوزدهی
در نمای کلی افزونه‌ها به‌عنوان **پایدار** در
[نمای کلی افزونه‌ها](https://modelcontextprotocol.io/extensions/overview).

### منابع هنجاری

| موضوع | منبع | وضعیت |
| --- | --- | --- |
| EMA: تبادل توکن `audience` و `resource` (MUST)، مخاطب توکن دسترسی (MUST)، کشف از طریق `authorization_grant_profiles_supported` | [نمای کلی EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [مشخصات EMA، ۲۰۲۶-۰۷-۲۸](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) بخش‌های ۴، ۵.۱، ۶ | SEP-990، پایدار |
| قالب ID-JAG، `typ` `oauth-id-jag+jwt`، بدون توکن نوسازی (SHOULD NOT)، فرادادهٔ IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) بخش‌های ۴.۴.۱، ۴.۴.۳، ۷ | پیش‌نویس اینترنتی IETF |
| اعتبارنامه‌های کلاینت: ادعا `iss`, `sub`، و `aud` (فقط صادرکننده)، قابلیت کلاینت در `_meta`، اعلام اختیاری سرور | [مشخصات اعتبارنامه‌های کلاینت OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [مشخصات، ۲۰۲۶-۰۷-۲۸](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046، پایدار |
| استفاده از افزونه‌ها اختیاری است؛ در صورت پشتیبانی‌نشدن، به روش جایگزین بروید یا درخواست را رد کنید | [نمای کلی افزونه‌ها](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | جاری |
| ترتیب کشف صادرکنندهٔ دارای مسیر (MUST)، صادرکنندهٔ دقیق فراداده (MUST) | [کشف سرور مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351، ۲۰۲۶-۰۷-۲۸ |
| `offline_access` (MAY)، بدون فرض‌گرفتن توکن نوسازی (MUST NOT)، در فرادادهٔ منبع نیست (SHOULD NOT) | [توکن‌های نوسازی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207، ۲۰۲۶-۰۷-۲۸ |
| درخواست مرحلهٔ ارتقا، اجتماع دامنه‌ها را می‌خواهد | [جریان مجوزدهی مرحلهٔ ارتقا](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350، ۲۰۲۶-۰۷-۲۸ |
| اعتبارسنجی پاسخ مجوزدهی `iss` اعتبارسنجی (MUST)، بدون نرمال‌سازی (MUST NOT) | [اعتبارسنجی پاسخ مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| ترتیب ثبت‌نام (SHOULD), `application_type` (MUST)، اعتبارنامه‌های کلیدگذاری‌شده بر اساس صادرکننده (MUST) | [ثبت‌نام کلاینت](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | ۲۰۲۶-۰۷-۲۸؛ DCR منسوخ شده است |
| نوسازی نمی‌تواند دامنه را گسترش دهد | [بخش ۶ از RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| نشانی‌های URL فراداده و صادرکننده با هم مطابقت دارند | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) بخش‌های ۳.۱ و ۳.۳ | RFC |
| توکن دسترسی `typ` `at+jwt` و `iss` و `aud` بررسی‌ها | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) بخش ۴ | RFC |
| تبادل توکن، مجوز حامل JWT و ادعاهای کلاینت، PKCE، شاخص‌های منبع، فرادادهٔ منبع محافظت‌شده | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### رویهٔ آزمایشگاه، نه مشخصات

- خطای `user_delegation_required` و قاعده‌ای که می‌گوید توکن‌های سرویس نمی‌توانند
  ابزارهای کاربر را فراخوانی کنند، سیاست سرور این آزمایشگاه است.
- سیاست گروه IdP، سهمیه‌های دامنه برای هر سرویس و
  انتخاب سرور مجوزدهی برای حذف `offline_access` از تنظیمات داده‌های آزمایشی هستند.
- مجوزگیری دوباره با همان دامنه‌ها پس از ردشدن توکن نوسازی، رویه‌ای ایمن است که
  از MUST NOT بالا پیروی می‌کند. مشخصات تعیین نمی‌کند که کلاینت بعد از آن چه
  کاری انجام دهد.
- ردکردن شناسهٔ کلاینتی که با موضوع کاربر مطابقت دارد، ردکردن ادعاهای
  تکراری و محدودکردن عمر ادعا به ۳۰۰ ثانیه، انتخاب‌هایی برای تقویت امنیت
  هستند.
- `X-Fixture-User` جایگزین یک نشست مرورگر می‌شود. سرورهای مجوزدهی واقعی
  از کوکی‌ها و صفحهٔ ورود استفاده می‌کنند.

بازگشت به [موضوعات پیشرفته](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->