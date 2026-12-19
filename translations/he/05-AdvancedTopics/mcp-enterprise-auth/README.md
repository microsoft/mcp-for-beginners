# מי הנפיק את האסימון, ולמי הוא מיועד?

> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

כל אסימון גישה עונה על שתי שאלות: מי הנפיק אותו, ולמי הוא מיועד. ב
מעבדה הזו מריצים זו לצד זו שלוש דרכים לקבלת אסימון עבור שרת MCP,
מול נתונים מקומיים. לאחר מכן בודקים בכל אסימון את המנפיק (`iss`), הנושא
(`sub`), והקהל (`aud`), וצופים בשרתים דוחים אסימונים ש
עונים לא נכון על אחת מהשאלות.

חשבו על בניין משרדים. תג **מבקר** הוא האצלת הרשאות למשתמש: הקבלה
מנפיקה אותו עבור אורח אחד, לקומה אחת, לאחר שהאורח נכנס לחשבון. לעומת זאת, **תג
כניסה לרכב משלוחים** הוא פרטי לקוח: הוא מאפשר לרכב להיכנס, אבל אין מאחוריו אדם
ולכן הוא לא יכול לפתוח משרד של אף אחד. תג **עובד** שהונפק על ידי המטה
הוא הרשאה בניהול ארגוני (EMA): המטה ערב לעובד, והקבלה המקומית מחליפה את המכתב הזה בתג קומה. איש אינו
משתמש במכתב של המטה כדי לפתוח דלת ישירות.
ה

מעבדה עוסקת בשתי הרחבות Stable להרשאות, בשינוי באופן שבו לקוחות
מגלים מטא-נתונים, ובבדיקות שמונעות שימוש לרעה באסימונים:

- [הרשאה בניהול ארגוני](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [פרטי לקוח של OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [גילוי שרת הרשאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  עבור מנפיקים עם נתיב (SEP-2351)
- [אסימוני רענון](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  ששרת הרשאות רשאי להחליט שלא להנפיק (SEP-2207)
- בדיקות מנפיק בתגובת הרשאה
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), וכן פרטי לקוח
  הנשמרים לפי מנפיק

> [!IMPORTANT]
> כל מה שמופיע כאן הוא סביבת הדגמה לימודית. ספק הזהויות, שרתי
> ההרשאות ושרתי MCP הם אובייקטי Python שחותמים על אסימונים באמצעות מפתחות
> ES256 חד-פעמיים ושעון קבוע. הבקשות אינן יוצאות מהתהליך. אל תעתיקו את
> סביבת ההדגמה לסביבת ייצור. השתמשו בספק הזהויות וב-SDK של MCP שלכם.

## יעדי למידה

- שרטטו את שלושת הזרימות: האצלת הרשאות למשתמש באמצעות authorization code ו-PKCE,
  תקשורת בין מכונה למכונה (M2M) באמצעות הרחבת פרטי הלקוח, וה
  חלפה של הצהרת זהות באסימון גישה.
- ציינו את המנפיק, הנושא והקהל של כל אסימון בכל זרימה, ו
  הסבירו מדוע לאסימון המזהה, ל-ID-JAG ולאסימון הגישה יש שלושה
  קהלים שונים.
- הבדילו בין זהות של שירות לבין משתמש שהורשה באמצעות ספק הזהויות
  הארגוני (IdP).
- זהו מצב שבו שרת הרשאות אינו מצהיר על תמיכה בהרחבה, ועברו
  לזרימת הליבה או נכשלו באופן מסודר.
- בנו את כתובות ה-URL של המטא-נתונים עבור מנפיק עם נתיב, בסדר ש-MCP דורש.
- טפלו בשרת הרשאות שמחליט שלא להנפיק אסימון רענון,
  בלי לבקש הרשאות גישה נוספות.
- הבחינו בין שלוש בדיקות המנפיק: מנפיק המטא-נתונים, מנפיק תגובת
  ההרשאה ומנפיק אסימון הגישה.
- שמרו פרטי לקוח לפי מנפיק שרת ההרשאות, ורשמו אותם
  בסדר המומלץ.

## דרישות קדם

קראו את פרקי OAuth בנושא [אבטחת MCP](../../02-Security/README.md). השיעור על
[Entra ID](../mcp-security-entra/README.md) וה
[הדגמת OAuth 2.0](../mcp-oauth2-demo/README.md) מציגים דייר אמיתי ושרת הרשאות של Spring.
מעבדה זו אינה זקוקה לאף אחד מהם.

| שפה | סביבת הריצה | SDK מקובע לגרסה | הוראות |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [פתרון Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | אין; TypeScript `6.0.3` לבנייה | [פתרון TypeScript](solution/typescript/README.md) |
| HTTP | כל מציג Markdown | אין | [תמלילים](#run-the-lab) |

אין צורך במשאבי ענן, בחשבונות או בגישה לרשת. מימוש TypeScript
מריץ את חוזה הליבה עם אותם מנפיקים מקומיים. הוא אינו חוזר על
כל בדיקות Python; ראו את קובץ README שלו.

תכננו 60 עד 90 דקות.

## הכירו את הצדדים

| צד | מזהה | תפקיד |
| --- | --- | --- |
| ספק זהויות ארגוני | `https://idp.example.com` | מאמת את זהות המשתמשים ומנפיק אסימוני זיהוי ו-ID-JAG |
| שרת הרשאות MCP, דייר 1 | `https://auth.example.com/tenant1` | מנפיק אסימוני גישה עבור שני שרתי MCP. למנפיק שלו יש נתיב. |
| שרת הרשאות MCP, דייר 2 | `https://auth.example.com/tenant2` | משמש רק כאשר שרת ההערות מועבר |
| שרת MCP A | `https://mcp.example.com/notes` | כלי הערות: `list_my_notes`, `create_note`, `index_stats` |
| שרת MCP B | `https://mcp.example.com/reports` | כלי דוחות: `nightly_summary` |
| משתמשים | `00u-alice` (כספים), `00u-bob` (מכירות) | המדיניות הארגונית מעניקה לצוות הכספים הרשאות קריאה וכתיבה, ולצוות המכירות הרשאות קריאה בלבד |

הלקוחות הם `notes-desktop` (יישום למחשב שולחני שמשתמש נכנס אליו),
`notes-agent` (סוכן AI שספק הזהויות הארגוני ערב לו), ושני שירותים
ללא משתמש: `notes-indexer` ו `nightly-report-bot`.

## שלוש דרכים לקבלת אסימון גישה

### האצלת הרשאות למשתמש באמצעות authorization code ו-PKCE

זוהי זרימת הליבה של MCP. אליס משתמשת ביישום למחשב שולחני. היישום שולח את הדפדפן שלה
לשרת ההרשאות של MCP עם אתגר PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ו `resource`
פרמטר ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) שמזהה את
שרת MCP. אסימון הגישה שמתקבל קשור לאליס ומיועד לאותו שרת
.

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

כש `create_note` מחזיר `403 insufficient_scope`, היישום מפעיל את זרימת
[העלאת ההרשאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ומבקש את האיחוד של ההרשאות שהתבקשו קודם ושל אלה שהאתגר
מציין (SEP-2350). ראו [תמליל 01](transcripts/01-user-delegation.md).

### תקשורת בין מכונה למכונה באמצעות הרחבת פרטי הלקוח

למשימה לילית אין משתמש. היא מוכיחה את זהותה שלה באמצעות הצהרת לקוח חתומה
בחתימה דיגיטלית ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ומשתמשת ב
מענק `client_credentials` . אין דפדפן ואין מסך הסכמה.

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

ראו [תמליל 02](transcripts/02-client-credentials.md). הוא גם מציג את
`notes-indexer`, שירות שני שמאמת את זהותו באמצעות סוד לקוח.

### הרשאה בניהול ארגוני

אליס כבר נכנסה לסוכן AI דרך ספק הזהויות של החברה שלה, ולכן הסוכן
מחזיק באסימון הזיהוי שלה. הסוכן מבקש מספק הזהויות להחליף את אסימון הזיהוי הזה ב
מענק הרשאת JWT של הצהרת זהות (ID-JAG) באמצעות החלפת אסימונים
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). לאחר מכן הוא מציג
את ה-ID-JAG לשרת ההרשאות של MCP באמצעות מענק נושא JWT. אליס אינה רואה
מסך הסכמה, והמדיניות של ספק הזהויות קובעת מה הסוכן רשאי לעשות.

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

ראו [תמליל 03](transcripts/03-enterprise-managed-authorization.md). הבקשה
האחרונה שלו שולחת את ה-ID-JAG ישירות לשרת MCP, שדוחה אותו.

## קראו את המנפיק והקהל של כל אסימון

### מנפיקים וקהלים בהחלפת ID-JAG

שלושה אסימונים, שני מנפיקים, שלושה קהלים. כל אסימון תקף רק עבור
השלב הבא. התוויות הן ערכי התביעות האמיתיים מסביבת ההדגמה, ובדיקה
משווה ביניהם לבין האסימונים שעברו ברשת.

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

- ה **אסימון הזיהוי**'שלו הוא לקוח ה-SSO (`notes-agent-sso`). הוא מוכיח ש
  אליס נכנסה לסוכן. הוא לא תקף בשום מקום אחר.
- ה **ID-JAG**'שלו הוא מנפיק שרת ההרשאות של MCP. מפרט EMA קובע שהחלפת האסימונים
  ה `audience` "**MUST** תהיה מזהה המנפיק
  של Resource Authorization Server", ושה `resource`, אם הוגדר,
  "**MUST** יהיה Resource Identifier של MCP Server"
  ([סעיף 4 של EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- אסימון **הגישה**'שלו הוא שרת MCP. שרת ההרשאות
  "**MUST**" להגביל אותו "לשרת MCP שמזוהה באמצעות התביעה `resource` של
  ה-ID-JAG" (סעיף 5.1 של EMA).

שרת MCP מקבל רק `at+jwt` אסימונים
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) משרת ההרשאות שלו עצמו, כאשר הוא עצמו מוגדר כקהל. לכן הוא לעולם אינו מקבל
ID-JAG, אף שאליס היא הנושא בשניהם.
ה

### מנפיקים וקהלים בחוזה פרטי הלקוח

ב-M2M הלקוח מנפיק את ההצהרה שלו עצמו, ואין משתמש כלל.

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

הרחבת פרטי הלקוח קובעת כי הערכים של ההצהרה הם `iss` ו `sub` הם
מזהה הלקוח, ושה `aud` הוא מזהה המנפיק של שרת ההרשאות "בתור
הערך היחיד", ולא כתובת URL של נקודת הקצה של האסימון
([פרטי לקוח של OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
סביבת ההדגמה דוחה הצהרה שמיועדת לנקודת הקצה של האסימון, והיא גם
דוחה הצהרה שכבר נעשה בה שימוש.

### כל האסימונים במעבדה

| אסימון | מנפיק (`iss`) | נושא (`sub`) | קהל (`aud`) | פועל בשם | נבדק על ידי |
| --- | --- | --- | --- | --- | --- |
| אסימון גישה בהאצלת הרשאות למשתמש | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | אליס, באמצעות `notes-desktop` | שרת MCP A |
| הצהרת לקוח | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | אף אחד. היא מוכיחה את זהות הלקוח. | שרת ההרשאות של MCP |
| אסימון גישה של פרטי לקוח | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | השירות עצמו | שרת MCP B |
| אסימון זיהוי | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | אליס, בכניסה לסוכן | הסוכן |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | אליס, באמצעות `notes-agent` | שרת ההרשאות של MCP |
| אסימון גישה של EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | אליס, באמצעות `notes-agent` | שרת MCP A |

אסימון המיועד לשרת B נדחה בשרת A, וכך גם אסימון ששני
השרתים מופיעים בקהל שלו, אסימון מדייר 2, אסימון שמציין את מנפיק השורש
`https://auth.example.com`, ואסימון שפג תוקפו. כל אחד מהם מקבל
`401 invalid_token`.

## זהות שירות לעומת האצלת הרשאות למשתמש

שתי ההרחבות מדלגות על הדפדפן, ולכן קל להתבלבל ביניהן. ההבדל הוא
למי האסימון מתייחס. כאן, `notes-indexer` משתמש בפרטי לקוח, ו
`notes-agent` משתמש ב-EMA מול אותו שרת הערות.

| שאלה | פרטי לקוח (זהות שירות) | הרשאה בניהול ארגוני (האצלת הרשאות למשתמש) |
| --- | --- | --- |
| הרחבה | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| מי מתחיל | משימה מתוזמנת, ללא נוכחות של משתמש | אליס, באמצעות סוכן AI שאליו נכנסה |
| מי ערב למבקש | הלקוח עצמו, באמצעות סוד או הצהרה חתומה | ספק הזהויות הארגוני, באמצעות ID-JAG על אליס |
| המענק בשרת ההרשאות של MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| הפניה מחדש של הדפדפן | אין | אין. הסוכן אינו מבקר בנקודת הקצה להרשאה של שרת ההרשאות של MCP. |
| אסימון גישה `sub` | `notes-indexer`, הלקוח | `00u-alice`, המשתמש |
| אסימון גישה `client_id` | `notes-indexer` | `notes-agent` |
| אסימון גישה `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| מי מגביל את ההרשאות | ההרשאות ששרת ההרשאות מתיר לאותו לקוח (`notes:read`) | מדיניות ספק הזהויות עבור קבוצת המשתמש, ולאחר מכן שרת ההרשאות |
| `list_my_notes` (פועל בשם משתמש) | 403 `user_delegation_required` | 200, פועל בשם `00u-alice` |
| `index_stats` (כלי שירות) | 200, ללא משתמש: השירות פועל בזהותו שלו | 200, פועל בשם `00u-alice` |
| אסימון רענון | אין. בקשו אסימון חדש עם אותם פרטי גישה. | אין. קבלו ID-JAG חדש מה-IdP. |

לאסימון של פרטי הכניסה של לקוח יש `sub` שווה ל- `client_id`. שרת ההערות
מתייחס לכך כאל "אין משתמש" ומסרב להפעיל כלים בשם משתמש. זו מדיניות של השרת
במעבדה הזו, ולא כלל של ההרחבה. השרת שלכם קובע לאילו
כלים שירות רשאי לקרוא. לעולם אל תאפשרו למזהה לקוח שרק במקרה תואם לנושא של משתמש
לפעול בשם אותו משתמש; שרת ההרשאות במעבדה הזו מסרב
לרשום לקוח כזה.

המדיניות פועלת באותו אופן גם דרך EMA. בוב עובד במכירות, ולכן ה-IdP נותן לו
`notes:read` בלבד. כש `create_note` מבקש `notes:write`, הסוכן מנסה
להתקדם, ה-IdP עדיין מאפשר קריאה בלבד, והסוכן עוצר עם
`403 insufficient_scope` במקום לנסות שוב.

## נהלו משא ומתן על ההרחבה, ועברו להתנהגות חלופית כשאינה זמינה

הרחבות הן opt-in: "הרחבות מופעלות רק בהסכמה מפורשת ולעולם אינן פעילות כברירת מחדל"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
כל צד מציין במה הוא תומך:

- הלקוח מציין את ההרחבה בכל בקשה, ב-
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. התמלילים
  מראים אותה בכל `tools/call`.
- עבור EMA, הלקוח בודק במטא-נתונים של שרת ההרשאות של MCP אם מופיע
  `urn:ietf:params:oauth:grant-profile:id-jag` ב-
  `authorization_grant_profiles_supported` (סעיף 6 של EMA), ובמטא-נתונים של ה-IdP אם מופיע
  במטא-נתונים של `urn:ietf:params:oauth:token-type:id-jag` ב-
  `identity_chaining_requested_token_types_supported`.
- עבור פרטי כניסה של לקוח, שרת ההרשאות מציין את `client_credentials`
  ב- `grant_types_supported`. שרת MCP יכול גם לפרסם את ההרחבה ב-
  יכולות שלו `server/discover` , שאותן ההרחבה מגדירה כאופציונליות אך
  מומלצות.

כשאחד הצדדים אינו תומך בהרחבה, "הצד התומך צריך
לחזור להתנהגות של פרוטוקול הליבה או לדחות את הבקשה עם
שגיאה מתאימה אם ההרחבה היא חובה"
([היחלשות הדרגתית](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
המעבדה בודקת את שתי התוצאות:

| מצב | פעולת הלקוח | האם ניתנת גישה |
| --- | --- | --- |
| שרת ההרשאות אינו מפרסם את פרופיל ID-JAG, ולסוכן יש חלופה | משתמש בזרימת קוד ההרשאה הבסיסית. הוא לעולם אינו פונה ל-IdP. | אותו הדבר `notes:read` שהיה מבקש עבורו |
| אותו הדבר, אבל הסוכן דורש EMA | מעלה שגיאה `ExtensionUnavailable` לפני שליחת בקשה כלשהי לאסימון | כלום |
| שרת ההרשאות אינו תומך ב- `client_credentials` | מעלה שגיאה `ExtensionUnavailable`. לא נשלחים פרטי גישה. | כלום |
| שרת MCP אינו מפרסם את ההרחבה של פרטי הכניסה של הלקוח | עדיין פועל: המטא-נתונים של שרת ההרשאות הם שקובעים | `reports:read` בלבד |

מעבר להתנהגות חלופית לעולם אינו פירושו לבקש יותר. לקוח שעובר להתנהגות חלופית מבקש את
ההיקפים ששרת MCP ציין, ולא דבר שההרחבה אולי הייתה מאפשרת. ראו את
[תמליל 04](transcripts/04-extension-not-advertised.md).

## מציאת מטא-נתונים של מנפיק עם נתיב

למנפיק של דייר 1 יש נתיב: `https://auth.example.com/tenant1`. יש שתי
דרכים להכניס `/.well-known/` שם לכתובת URL כזו:

- **הכנסה לנתיב** ממקמת את השם הידוע מראש בין המארח לנתיב.
- **הוספה לנתיב** מוסיפה את השם הידוע מראש אחרי הנתיב.

עבור כתובות URL של מנפיק שכוללות רכיבי נתיב, "לקוחות **חייבים** לנסות את נקודות הקצה בסדר העדיפויות
הבא"
([גילוי שרת הרשאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. מטא-נתונים של שרת הרשאות OAuth 2.0 עם הכנסה לנתיב:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. גילוי OpenID Connect עם הכנסה לנתיב:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. גילוי OpenID Connect עם הוספה לנתיב:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

עבור מנפיק ללא נתיב, כגון ה-IdP, הלקוח מנסה את
`/.well-known/oauth-authorization-server` ואז את
`/.well-known/openid-configuration` בשורש.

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

הנתונים המדומים יכולים לספק את המטא-נתונים של דייר 1 בכל אחת משלוש כתובות ה-URL. הם גם
מספקים נתוני הטעיה בשורש המארח, שמציינים את המנפיק `https://auth.example.com`
ומציעים היקף `notes:admin` . הלקוח נעצר ב- `200`הראשונה, ולעולם אינו
מבקש את כתובת ה-URL שבשורש, ומסרב לכל מסמך שבו ה- `issuer` אינו זהה בדיוק ל-
המנפיק שאותו חיפש. לפי המפרט, אם המנפיקים שונים,
"הלקוח **אסור לו** להשתמש במטא-נתונים". ה-SDK של MCP ל-Python בונה את אותה
רשימה, ובדיקה משווה בין השתיים. ראו את
[תמליל 05](transcripts/05-pathful-issuer-discovery.md), שבו שתי כתובות ה-URL הראשונות
מחזירות `404`.

## אל תסמכו על קבלת אסימון רענון

הכללים לגבי [אסימוני רענון](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) מעניקים ללקוחות הרשאה, לא הבטחה. לקוח "**רשאי** להוסיף
`offline_access` אל ה- `scope` פרמטר" כששרת ההרשאות מציין את
ב- `scopes_supported`, ואסור לו "**להניח** שאסימוני רענון יונפקו; לשרת ההרשאות יש שיקול דעת". שרתי MCP
לא אמורים "**לציין את**" במטא-נתוני המשאב המוגן שלהם.
`offline_access` במטא-נתונים של משאב מוגן.

דייר 1 מציין את `offline_access` ואת ההענקה של `refresh_token` , אבל בתרחיש הזה הוא בוחר שלא להנפיק אסימון כזה. הוא מעניק
ומוותר על `notes:read` אותם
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

הלקוח אינו מנסה שוב עם היקפים נוספים, ואינו שולח בקשת רענון שאין לו אסימון עבורה.
כשאסימון הגישה פג תוקף, הוא מבצע הרשאה מחדש
בדיוק עם ההיקפים שביקש בפעם הראשונה. ראו את
[תמליל 06](transcripts/06-refresh-token-declined.md).

שני כללים קשורים חלים בכל המעבדה:

- רענון לעולם אינו מרחיב את ההיקף. בקשת רענון שמבקשת יותר ממה שנכלל בהענקה
  המקורית נדחית באמצעות `invalid_scope`
  ([סעיף 6 של RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  אסימון רענון אינו יכול לעבור למשאב אחר, וכל אסימון רענון שעבר סבב תקף לשימוש פעם אחת. בקשת היקף רחב יותר מחייבת תמיד לבקש שוב מהמשתמש.
  בקשת היקף רחב יותר מחייבת תמיד לבקש שוב מהמשתמש.
- לאסימוני גישה של EMA אין אסימון רענון. שרת ההרשאות
  "לא אמור להחזיר אסימון רענון" עבור ID-JAG, והלקוח מקבל ID-JAG חדש
  כשתוקף אסימון הגישה פג
  ([סעיף 4.4.3 של ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## בדקו שלושה מנפיקים שונים

המונח "מנפיק" מופיע בשלוש בדיקות נפרדות, וכל אחת מהן עוצרת מתקפה אחרת
:

| בדיקה | מה משווים | מול מה | כלל | במקרה של אי-התאמה |
| --- | --- | --- | --- | --- |
| מנפיק המטא-נתונים | `issuer` במסמך המטא-נתונים | המנפיק ששימש לבניית כתובת ה-URL | [סעיף 3.3 של RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | אין להשתמש במטא-נתונים |
| מנפיק תגובת ההרשאה | `iss` בתשובת ההפניה חזרה לאפליקציה | המנפיק שאליו הפניתם את המשתמש | [סעיף 2.4 של RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | אין לממש את הקוד ואין להציג את השגיאה |
| מנפיק אסימון הגישה | `iss` התביעה באסימון | שרת ההרשאות של שרת MCP עצמו | [סעיף 4 של RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

הבדיקה השנייה עוצרת מתקפת בלבול, שבה שרת הרשאות זדוני
מטעה את האפליקציה שלכם לשלוח אליו קוד של שרת אחר. לקוחות MCP "**חייבים**
להחיל את האימות שבסעיף 2.4 של RFC 9207 לפני העברת
קוד ההרשאה לכל נקודת קצה של אסימון", ולהשוות באמצעות השוואת מחרוזות פשוטה
ללא המרת אותיות לרישיות או לאותיות קטנות וללא נרמול של לוכסן מסיים
([אימות תגובת ההרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` בתשובה | פעולת הלקוח |
| --- | --- | --- |
| `true` | קיים | להשוות למנפיק שנשמר |
| `true` | חסר | לדחות את התשובה |
| `false` או חסר | קיים | להשוות למנפיק שנשמר |
| `false` או חסר | חסר | להמשיך |

הבדיקות במעבדה מריצות כל שורה בטבלה מול ה-
`validate_authorization_response_iss`, ובודקות שאי-התאמה עוצרת את
הלקוח לפני בקשה כלשהי לאסימון. לדוגמת TypeScript ב-
[אבטחת MCP](../../02-Security/samples/cimd-dcr-auth/README.md) יש אותן
בדיקות ב-
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"אי-התאמה במנפיק חייבת לעצור את התהליך לפני החלפת האסימון".

> [!WARNING]
> הנושא של אסימון אינו אומר לכם מי הנפיק אותו. גם ID-JAG וגם אסימון הגישה
> מתייחסים ל- `00u-alice`. בדקו תמיד את `iss`, `aud`, את ה- `typ`
> ואת ה- יחד, וסמכו רק על המנפיקים שהגדרתם.

## רשמו פעם אחת לכל שרת הרשאות

לקוחות שתומכים בכל האפשרויות "**אמורים**" להירשם בסדר הזה
([רישום לקוח](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. פרטי לקוח שנרשמו מראש עבור שרת ההרשאות הזה.
2. מסמך מטא-נתונים של לקוח (CIMD), כאשר שרת ההרשאות מגדיר את
   `client_id_metadata_document_supported`.
3. רישום לקוח דינמי (DCR), שהוצא משימוש אך נשמר לצורך
   תאימות לאחור.
4. בקשו מהמשתמש.

פרטי הכניסה שייכים לשרת ההרשאות שהנפיק אותם. לקוחות
"**חייבים** לשייך את פרטי הכניסה האלה לשרת ההרשאות המסוים
שהנפיק אותם, לפי ה- `issuer` מזהה שלו", ואסור להם
"**לעולם** לעשות שימוש חוזר בפרטי כניסה של לקוח משרת הרשאות אחר"
(אותו עמוד, שיוך לשרת הרשאות).

ב- [תמליל 07](transcripts/07-client-registration.md), שרת ההערות
עובר מדייר 1 לדייר 2. שלושה לקוחות שולחניים מחזיקים ב- `notes-desktop`,
שהנפיק דייר 1, ולכן אף אחד מהם אינו שולח אותו לדייר 2:

- לקוח CIMD משתמש במזהה לקוח HTTPS שלו, שעובד בכל שרת הרשאות
  שתומך ב-CIMD. הוא לעולם אינו קורא לנקודת הקצה של הרישום.
- לקוח DCR שמשמיט את `application_type` נדחה, כי OIDC
  מתייחס אליו כאל `web` ואפליקציית `web` אינה יכולה להשתמש בכתובת URI להפניה חוזרת של loopback. לקוחות DCR
  לקוחות "**חייבים** לציין `application_type`".
- לקוח DCR ששולח את `application_type: "native"` מצליח, ושומר את
  מזהה הלקוח החדש תחת המנפיק של דייר 2.

גם DCR אינו יכול ליצור זהות שירות. שרת ההרשאות במעבדה הזו
רושם רק לקוחות ציבוריים עם מענקי `authorization_code` ו-
`refresh_token` , ומסמך CIMD אינו יכול להקנות לעצמו
`client_credentials`.

## שלחו מטא-נתונים של בקשות שהשרת יכול לבדוק

כל בקשת MCP בתמלילים כוללת את הכותרות `Mcp-Method` ואת `Mcp-Name`
לצד גוף JSON-RPC
([HTTP בזרימה](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
שרת MCP המדומה בודק את האסימון, ואז דוחה בקשה שהכותרות שלה
אינן תואמות לגוף שלה, עם HTTP `400` ושגיאת JSON-RPC `-32020`, לפני שהוא
מפעיל כלי כלשהו. גם ה-
לקוח שולח את גרסת הפרוטוקול ואת פרטי הלקוח שלו ב- `_meta` בכל
בקשה, כי אין הפעלה ששומרת אותם.

## הריצו את המעבדה

פעלו לפי [פתרון Python](solution/python/README.md) כדי להגדיר את המערכת, ואז הריצו את
ההדגמה מתוך `solution/python`:

```powershell
python -W error demo.py
```

ההדגמה מריצה שמונה תרחישים ומדפיסה דוח JSON אחד. תמלילי ה-HTTP שנכללו במאגר
מציגים את אותן בקשות כפי שנשלחו ברשת:

| תמליל | מה לחפש |
| --- | --- |
| [01 האצלת משתמש](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` בתשובת ההפניה, מעבר להיקף רחב יותר אל `notes:read notes:write` |
| [02 פרטי כניסה של לקוח](transcripts/02-client-credentials.md) | Assertion של לקוח, `sub` שווה ל- `client_id`, `403 user_delegation_required` |
| [03 הרשאה בניהול ארגוני](transcripts/03-enterprise-managed-authorization.md) | החלפת אסימון `audience`, הענקת JWT bearer, שרת MCP דוחה ID-JAG |
| [04 ההרחבה לא פורסמה](transcripts/04-extension-not-advertised.md) | אין בקשה ל-IdP, מעבר לזרימת קוד ההרשאה |
| [05 גילוי מנפיק עם נתיב](transcripts/05-pathful-issuer-discovery.md) | שתי `404` תשובות, ואז מטא-נתונים בכתובת ה-URL השלישית |
| [דחיית אסימון רענון](transcripts/06-refresh-token-declined.md) | `offline_access` התבקשו, `notes:read` הוענקו, הרשאה מחדש |
| [רישום לקוח](transcripts/07-client-registration.md) | CIMD, בקשת DCR שנדחתה, ואז `application_type` `native` |

### פלט צפוי

הדוח מקוצר כאן: חלק מהמפתחות הושמטו, וכל ערך שמוצג
תואם בדיוק להדגמה. בדיקה משווה את הבלוק הזה ל- `demo.py`.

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

## אימות ההתנהגות

מתוך `solution/python`, הריצו:

```powershell
python -W error -m pytest -q
```

צפו ל-33 בדיקות שעוברות. כל בדיקה מסתיימת בביקורת שקוראת את יומן
הבקשות, מאמתת כל אסימון שהונפק או התקבל, ומשווה אותו ל-
מגבלות שנלקחו מהתצורה: ההיקפים שכל שרת MCP מגדיר, ההקצאה של כל
שירות ומדיניות ה-IdP של כל קבוצה. גם רענון נבדק
מול ההענקה שממנה הגיע. לכן אף בדיקה לא יכולה לעבור כשזרימה כלשהי מרחיבה בשקט
את הגישה, ובדיקת-על מוכיחה שהביקורת מזהה כל סוג של הרחבה.

| קריטריון | בדיקה |
| --- | --- |
| המנפיקים וקבוצות קהלי היעד בתרשים חילופי ID-JAG תואמים לאסימונים אמיתיים | `test_c1_id_jag_exchange_issuers_and_audiences` |
| המנפיקים וקבוצות קהלי היעד בתרשים חוזה פרטי הכניסה של הלקוח תואמים לאסימונים אמיתיים | `test_c1_client_credentials_contract_issuers_and_audiences` |
| טבלת זהות השירות לעומת האצלת משתמש תואמת לנתוני הבדיקה | `test_c2_service_identity_versus_user_delegation_table` |
| מטא-נתונים מקומיים בלבד, עם שקעי רשת מושבתים | `test_c3_all_metadata_comes_from_local_fixtures` |
| מנפיק עם נתיב: הוספה ולאחר מכן שרשור, לפי סדר SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| שרת ההרשאה דוחה אסימון רענון, והלקוח מבצע הרשאה מחדש עם אותם היקפים | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| האצלת משתמש עם PKCE ו- `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| שלושה קהלי יעד נפרדים, ושרת MCP לעולם אינו מקבל ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| אסימון עם קהל יעד שגוי נדחה | `test_wrong_audience_token_rejected` |
| חלופה כאשר EMA אינו מפורסם | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| פרטי כניסה של לקוח אינם נתמכים | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` אי-התאמה נדחית לפני בקשת האסימון | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| שלוש בדיקות מנפיק נפרדות | `test_three_issuer_checks_are_distinct` |
| רענון לעולם אינו מרחיב את ההיקף | `test_refresh_never_broadens_scope` |
| EMA מתחדש באמצעות ID-JAG חדש, ולא באמצעות אסימון רענון | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| שרת ההרשאה דוחה ID-JAG שגויים: שגוי `aud`, `resource`, `client_id`, `typ`, או מפתח חתימה, פג תוקף, ללא נושא, או היקף החורג מ-ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| ה-IdP מחיל מדיניות קבוצתית ואת כללי קהל היעד בזמן החלפת האסימון | `test_idp_enforces_policy_on_token_exchange` |
| פרטי הכניסה של הלקוח נשארים בגבולות ההקצאה של כל שירות | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| שתי נקודות הקצה של האסימונים דוחות כמה שיטות אימות לקוח עם HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` וגם `Mcp-Name` חייבים להתאים לגוף הבקשה | `test_mcp_request_headers_must_match_body` |
| פרטי כניסה המשויכים למנפיק | `test_credentials_keyed_by_issuer_after_server_moves` |
| סדר הרישום, CIMD ו-DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| ספקי ה-SDK של MCP ל-Python פועלים מול נתוני הבדיקה | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| הביקורת מזהה הרחבה | `test_audit_detects_each_kind_of_broadening` |
| התמלילים וקובץ README הזה תואמים לנתוני הבדיקה | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

ה- [העברה ל-TypeScript](solution/typescript/README.md) מריצה בדיקות עם אותה
ביקורת. מתוך `solution/typescript`, הריצו `npm ci`, `npm run build`, ו-
`npm test`. הם מכסים את שלושת קהלי היעד, דחייה של קהל יעד שגוי, את
החלופה ואת הכישלון הנקי שלה, את אי-ההתאמה של RFC 9207 `iss` ואת אסימון הרענון
שנדחה, גילוי עם נתיב, ופרטי כניסה המשויכים למנפיק.

## התנסות עם דייר אמיתי

כדי לחזור על המעבדה מול ספק זהויות אמיתי, בדקו תחילה את המטא-נתונים
שפורסמו. חפשו את `authorization_grant_profiles_supported` בשרת ההרשאה של MCP ואת
ב-IdP. אם אחד מהם חסר, הספק אינו תומך ב-EMA ועל `identity_chaining_requested_token_types_supported`
הלקוח שלכם להשתמש בחלופה, כפי שמופיע בתמליל 04. לאחר מכן השוו את האסימונים שפוענחו
לטבלה שב-
כל אסימון במעבדה [המעבדה הזו לא הורצה מול Microsoft Entra ID, Okta או כל](#every-token-in-the-lab).

> [!NOTE]
> IdP מתארח אחר. לא נבדק אם ספק מסוים מנפיק ID-JAG, ואילו תביעות הוא כולל,
> במקרה כזה.
> **לא מאומת** כאן. שיעור [Entra ID](../mcp-security-entra/README.md)
> מציג הגדרת האצלת משתמש עובדת עם דייר אמיתי.

## מה המעבדה הזו אינה מאמתת

הנושאים האלה חורגים ממה שהבדיקות הריצו, ולצד כל אחד מהם מצוין **לא מאומת**:

- התנהגות של ספקי זהויות אמיתיים, כולל Microsoft Entra ID ו-Okta.
- תקשורת רשת ו-TLS אמיתיות. כל הבקשות הן קריאות פונקציה בתוך התהליך.
- חלקים ממעבדת Python שהעברת TypeScript אינה משחזרת, כגון
  בדיקות ספק ה-SDK ורישום CIMD ו-DCR. קובץ README שלה מפרט אותם.
- בדיקת Markdown ורינדור Mermaid של קובץ README הזה.
- תאימות מלאה של שרת MCP. שרת נתוני הבדיקה משיב `tools/call` רק ל-
  אובייקט היכולות שלו הוא זה שתוצאת `server/discover` הייתה כוללת,
  אבל הוא אינו מספק את השיטה `server/discover` .
- טענות SAML או אסימוני רענון של ה-IdP בתור הנושא של החלפת האסימון.
- ניהול מפתחות בסביבת ייצור. נתוני הבדיקה יוצרים מפתחות זמניים בעת האתחול.

## הקשר לשיעורים אחרים

- [אבטחת MCP](../../02-Security/README.md) מציג OAuth עבור MCP וכולל דוגמת CIMD ו-DCR ב-TypeScript.
  Entra ID
- [מנפיק אסימוני גישה כלליים של Entra](../mcp-security-entra/README.md) להאצלת משתמש. הוא אינו מציג את החלפת ID-JAG.
  הדגמת OAuth 2.0
- [מריצה שרת הרשאה של Spring](../mcp-oauth2-demo/README.md) עם
  . היא קודמת לחוזה של הרחבת פרטי הכניסה של הלקוח, כגון קהל היעד של הצהרת הלקוח. `client_credentials`מקור המידע
  נבדק ב-2026-12-03 מול הדפים שפורסמו למטה. שתי הרחבות ההרשאה

## מופיעות כ-

יציבות
בסקירת ההרחבות של **Stable** ב-
[סקירת ההרחבות](https://modelcontextprotocol.io/extensions/overview).

### מקורות נורמטיביים

| נושא | מקור | סטטוס |
| --- | --- | --- |
| EMA: החלפת אסימונים `audience` ו- `resource` (חובה), קהל היעד של אסימון הגישה (חובה), גילוי באמצעות `authorization_grant_profiles_supported` | [סקירת EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [מפרט EMA מ-2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) סעיפים 4, 5.1, 6 | SEP-990, יציב |
| תבנית ID-JAG, `typ` `oauth-id-jag+jwt`, ללא אסימון רענון (לא מומלץ), מטא-נתוני IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) סעיפים 4.4.1, 4.4.3, 7 | טיוטת אינטרנט של IETF |
| פרטי כניסה של לקוח: הצהרה `iss`, `sub`, וגם `aud` (המנפיק בלבד), יכולת לקוח ב- `_meta`, פרסום אופציונלי של השרת | [פרטי כניסה של לקוח ב-OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [מפרט מ-2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, יציב |
| הרחבות הן בגדר בחירה; יש להשתמש בחלופה או לדחות כשאינן נתמכות | [סקירת ההרחבות](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | עדכני |
| סדר גילוי של מנפיק עם נתיב (חובה), מנפיק המטא-נתונים המדויק (חובה) | [גילוי שרת הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (רשאי), אין להניח שקיים אסימון רענון (אסור), לא במטא-נתונים של המשאב (לא מומלץ) | [אסימוני רענון](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| בקשת העלאת רמת גישה מבקשת את איחוד ההיקפים | [זרימת הרשאה להעלאת רמת גישה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| אימות `iss` תגובת ההרשאה (חובה), ללא נרמול (אסור) | [אימות תגובת ההרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| סדר הרישום (מומלץ), `application_type` (חובה), פרטי כניסה המשויכים למנפיק (חובה) | [רישום לקוח](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR הוצא משימוש |
| רענון אינו יכול להרחיב את ההיקף | [RFC 6749 סעיף 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| כתובות URL של מטא-נתונים והמנפיק חייבים להתאים | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) סעיפים 3.1 ו-3.3 | RFC |
| אסימון גישה `typ` `at+jwt` ו- `iss` ו- `aud` בדיקות | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) סעיף 4 | RFC |
| החלפת אסימונים, הענקת אסימון נושא JWT והצהרות לקוח, PKCE, מחווני משאבים, מטא-נתונים של משאבים מוגנים | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### נוהג במעבדה, לא במפרט

- ה- `user_delegation_required` שגיאה והכלל שאוסר על אסימוני שירות
  לקרוא לכלי משתמש, הם מדיניות השרת של המעבדה הזו.
- מדיניות הקבוצות של ה-IdP, ההקצאות של היקפים לכל שירות, ובחירת
  שרת ההרשאה להשמיט את `offline_access` הם הגדרות של נתוני הבדיקה.
- ביצוע הרשאה מחדש עם אותם היקפים לאחר דחיית אסימון רענון הוא נוהג בטוח
  הנובע מהכלל שלעיל שאוסר זאת. המפרט אינו
  מכתיב מה הלקוח עושה לאחר מכן.
- סירוב לקבל מזהה לקוח התואם לנושא משתמש, דחיית הצהרות שכבר נעשה בהן שימוש,
  והגבלת משך חיי הצהרה ל-300 שניות הם בחירות להקשחת האבטחה.
  מייצג הפעלת דפדפן.
- `X-Fixture-User` שרתי הרשאה אמיתיים
  משתמשים בעוגיות ובעמוד כניסה.

חזרה אל [נושאים מתקדמים](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->