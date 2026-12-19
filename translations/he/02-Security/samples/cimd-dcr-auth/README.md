# דוגמה להרשאת CIMD

השיעור הזה מיועד ל [מפרט MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**מעבדה מתקדמת אופציונלית. זמן משוער:** 60–120 דקות, לא כולל התקנה,
הורדות, הגדרת ספק והקצאת משאבי ענן. יש להשלים תחילה את
[שיעור האבטחה](../../README.md), [האימות הפשוט](../../../03-GettingStarted/11-simple-auth/README.md),
ואת [שיעור OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) תחילה.
המעבדה דורשת ספק הרשאות חיצוני תואם ונקודת קצה ציבורית
של HTTPS; הבדיקות המקומיות אינן דורשות זאת.
ה [מונחים מתקדמים](../../README.md#terms-for-the-advanced-references)
מגדירים JWT, PKCE ומושגי הרשאה קשורים.

דוגמת TypeScript זו משווה בין שתי דרכים שבהן לקוח OAuth יכול לקבל זהות
לפני גישה לשרת MCP מוגן:

- **מסמכי מטא-נתונים של מזהה לקוח (CIMD)** משתמשים בכתובת HTTPS יציבה בתור
  `client_id`. זהו המנגנון המועדף עבור לקוחות ושרתי
  הרשאות שאין ביניהם קשר קודם.
- **רישום לקוחות דינמי (DCR)** מבקש משרת ההרשאות להנפיק
  מזהה לקוח אטום בזמן ריצה. MCP `2026-07-28` משאיר את DCR רק לצורך תאימות
  לאחור.

הדוגמה משתמשת ב-SDK היציב של MCP ל-TypeScript בגרסה 2, ובמודל
הבקשות של `2026-07-28` . היא מיועדת לשרת הרשאות חיצוני של OAuth 2.1/OpenID
Connect, כגון Auth0. שרת MCP הוא שרת משאבים: הוא מאמת אסימוני גישה אך אינו מאמת משתמשים או מנפיק
אסימונים.
אינו מנפיק אסימונים.

**יעד:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
שרת TypeScript/לקוח/ליבה **2.4.0**, מתאם Node **2.1.2**, ומתאם Express
מתאם **2.0.2**. השרת דוחה תעבורה מדור קודם; לקוחות הבדיקה מקבעים את
המהדורה במקום להפעיל נסיגה אוטומטית למצב מדור קודם. יש לפעול לפי
[דרישות ההרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ו [שיטות העבודה המומלצות לאבטחה](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## יעדי למידה

לאחר השלמת הדוגמה הזו תוכלו:

- להסביר מדוע CIMD עדיף על DCR עבור לקוחות MCP חדשים.
- לפרסם מסמך CIMD תקין עבור לקוח native ציבורי.
- להגדיר שרת משאבי MCP לגילוי OAuth ולאימות JWT.
- להתנסות ב-CIMD וב-DCR עם אותו שרת MCP ואותו שרת הרשאות.
- לאכוף היקף OAuth בתוך כלי MCP.
- לזהות אילו תחומי אחריות שייכים ללקוח, לשרת המשאבים ולשרת
  ההרשאות.

## ארכיטקטורה

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

שרת ההרשאות בוחר את מנגנון הרישום ומאמת אותו.
שרת MCP רואה רק את ה- `client_id` המאומת שמתקבל. לכתובת HTTPS
עם נתיב יש צורה של מזהה CIMD; היא אינה מוכיחה שהספק
אימת מסמך מטא-נתונים. מזהה אטום אינו מספיק כדי להוכיח DCR, משום שגם לקוח
שרשום מראש יכול להשתמש במזהה אטום; ההגדרה האופציונלית
`DCR_CLIENT_ID_PREFIX` מספקת רמז הדגמה ייחודי לספק.

## סדר העדיפויות לרישום

לקוחות MCP שתומכים בכל המנגנונים צריכים להשתמש בסדר הזה:

1. השתמשו בפרטי לקוח רשומים מראש, אם הם כבר זמינים.
2. השתמשו ב-CIMD כאשר שרת ההרשאות מפרסם
   `client_id_metadata_document_supported: true`.
3. השתמשו ב-DCR רק כחלופה כאשר השרת מפרסם
   `registration_endpoint`.
4. בקשו מהמשתמש פרטי לקוח רשומים מראש כשאף אחת מהאפשרויות שלעיל אינה
   זמינה.

## מבנה הפרויקט

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## דרישות מקדימות

- Node.js **26.14.0 LTS** או גרסה חדשה יותר. הסקריפטים משתמשים ב- `--env-file` וב- `--import`.
- שרת הרשאות OAuth 2.1/OpenID Connect שתומך ב:
  - תהליך Authorization Code עם PKCE מסוג S256.
  - מטא-נתונים של משאבים מוגנים ב-OAuth ומזהי משאבים.
  - אסימוני גישה מסוג JWT ונקודת קצה של JWKS.
  - CIMD, וכן DCR אם ברצונכם להשוות לחלופה מדור קודם.
- MCP Inspector **2.18.0** או לקוח MCP מודרני אחר `2026-07-28` .
- כתובת HTTPS ציבורית למסמך CIMD. מנהרת פיתוח מתאימה
  למעבדה; בסביבת ייצור השתמשו בדומיין יציב.

## התקנה ובדיקה

משורש המאגר, היכנסו לתיקיית הדוגמה:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

ב-PowerShell, השתמשו ב- `cd 02-Security\samples\cimd-dcr-auth` במקום זאת. לאחר מכן הפעילו:

```bash
npm ci
npm run build
npm test
```

הבדיקות משתמשות במפתחות חתימה מקומיים זמניים, במנפיק בדיקה דרך loopback ובאותו
יישום HTTP ומאמת JWT שבהם משתמשת `npm start`. אין צורך בחשבון אצל שרת
הרשאות. הרצה מוצלחת מסתיימת ללא בדיקות שנכשלו.
הבדיקות מכסות:

- מבנה מסמך CIMD ומגבלות כתובת URL.
- סיווג מדויק של מזהי לקוח שהם כתובות URL או מזהים אטומים.
- טיפול בבקשות ובתגובות של DCR.
- דחיית נקודות קצה לא מאובטחות של DCR שאינן loopback.
- אימות חתימת JWT, מנפיק, קהל, תפוגה, מזהה לקוח והיקף.
- גילוי ושני הכלים באמצעות HTTP אמיתי, ללא כותרות לחיצת יד או הפעלה.
- `resultType`, רמזים למטמון פרטי, כותרות HTTP נדרשות ושגיאות `-32022` .
- בדיקות מארח/ובדיקות Origin, ניתוח Bearer, דחיית אסימונים והעלאת רמת היקף `403` ב-HTTP.
- החלפת קוד הרשאה עם S256 ובדיקות RFC 8707 של `resource` פרטי כניסה המשויכים למנפיק, באמצעות לקוח ה-SDK הרשמי. סביבת הבדיקה מדמה הסכמת משתמש;
  היא אינה בודקת דפדפן אינטראקטיבי או כניסה אצל ספק אמיתי.
  היא אינה בדיקת כניסה אינטראקטיבית בדפדפן או אצל ספק אמיתי.
- בדיקות RFC 9207 לפני החלפת הקוד, כולל ערך `iss` ללא
  פרסום וערך `iss` חסר כאשר התמיכה מפורסמת.
- רישום חדש לאחר בחירה בשרת הרשאות אחר.

סביבת הבדיקה אינה מאחזרת כתובת CIMD ציבורית ואינה מממשת שרת
הרשאות לסביבת ייצור. אירוח מסמך HTTPS ציבורי, וכן הגדרות ההסכמה,
אימות CIMD, מדיניות אסימוני רענון ותצורת לוח הבקרה של הספק, עדיין דורשים
אימות ידני.

### שילוב עם Inspector

הגדירו את `INSPECTOR_CLI` לנתיב המוחלט של נקודת הכניסה ל-CLI של Inspector, שהותקן או נבנה מהמקור,
ואז הריצו:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

פעולה זו מפעילה שירותי loopback מבודדים, מריצה את Inspector בפועל עם
`--transport http --protocol-era modern --connect-timeout 15000`, מציגה את רשימת
הכלים, קוראת לשני הכלים באמצעות JWT בדיקה מאומת ומכבה את כל השירותים.
היא אינה משתמשת במצב OAuth השמור שלכם.

## הגדרת שרת ההרשאות

השמות המדויקים של האפשרויות משתנים בין ספקים. הגדירו את היכולות הבאות:

1. צרו שרת API או משאבים שהמזהה שלו תואם בדיוק לכתובת ה-URL של MCP
   כולל `/mcp`, למשל `http://127.0.0.1:3001/mcp`.
2. השתמשו באסימוני גישה מסוג RS256 והוסיפו תביעה מסוג `client_id` או `azp` .
3. הוסיפו את ההרשאה או את ההיקף `tool:greet` .
4. הפעילו תהליך Authorization Code עם PKCE מסוג S256 עבור לקוחות native ציבוריים.
5. הפעילו מסמכי מטא-נתונים של מזהי לקוח.
6. לצורך ההשוואה בלבד, הפעילו רישום לקוחות דינמי.
7. ודאו שמטא-נתוני שרת ההרשאות מפרסמים:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` כאשר DCR מופעל
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` כאשר התשובות
     כוללות RFC 9207 `iss`

### דוגמה עבור Auth0

ב-Auth0, הפעילו רישום באמצעות מסמכי מטא-נתונים של מזהי לקוח, רישום
יישומים דינמי של OIDC ותאימות לפרמטרי משאבים. צרו API
שהמזהה שלו הוא כתובת ה-URL המדויקת של MCP והוסיפו את ההרשאה `tool:greet` .
אפשרו למשתמש הבדיקה וללקוחות צד שלישי לבקש הרשאה זו.

לוחות הבקרה של הספקים והזמינות של תכונות משתנים עם הזמן. בדקו את
תיעוד הספק לפני שימוש בהגדרות האלה מחוץ למעבדה.

## הגדרת הדוגמה

צרו את `.env` מתוך הדוגמה:

```powershell
Copy-Item .env.example .env
```

במעטפות תואמות bash:

```bash
cp .env.example .env
```

הגדירו את הערכים האלה:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

פרטים חשובים:

- `AUTHORIZATION_SERVER_ISSUER` חייב להתאים בדיוק ל- `issuer` במטא-נתוני שרת ההרשאות שהתגלו, כולל כל לוכסן בסוף.
  במטא-נתוני שרת ההרשאות שהתגלו, כולל כל לוכסן בסוף.
- `MCP_SERVER_URL` חייב להתאים לקהל של אסימון הגישה.
- `CLIENT_METADATA_URL` חייב להשתמש ב-HTTPS, לכלול נתיב שאינו שורש ולהיות
  הכתובת הציבורית שמגישה את נתיב המטא-נתונים. מחרוזות שאילתה ומקטעים
  נדחים כדי שהנתיב ו- `client_id` יישארו זהים.
- `OAUTH_REDIRECT_URIS` היא רשימת היתרים מופרדת בפסיקים. ברירת המחדל היא קריאת ה-loopback של
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` היא אופציונלית וספציפית לספק. השאירו אותה ריקה אם
  לספק שלכם אין קידומת DCR אמינה.

## פרסום מסמך CIMD

הפעילו מנהרה שמעבירה את מקור ה-HTTPS הציבורי שלה אל `127.0.0.1:3001`.
הגדירו את `CLIENT_METADATA_URL` למקור הזה בתוספת `/client-metadata.json`, ואז הריצו:

```bash
npm run build
npm start
```

אמתו את שני מסמכי הגילוי:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

נקודת הקצה של תקינות השירות מחזירה `{"status":"ok"}`; נקודות הקצה של המטא-נתונים מחזירות
JSON. בדקו את `client_id` במטא-נתוני הלקוח ואת מזהה המשאב
במטא-נתוני המשאב המוגן מול כתובות ה-URL שהגדרתם.

הערך `client_id` שמוחזר מכתובת ה-HTTPS הציבורית של המטא-נתונים חייב להיות זהה לה, בית-לבית.
שרת ההרשאות חייב לאמת את המסמך ואת
כתובת ההפניה שלו לפני הנפקת אסימון.

> [!NOTE]
> הדוגמה מארחת את מסמך הלקוח ואת שרת משאבי MCP באותו תהליך
> כדי לשמור על היקף מצומצם של המעבדה. בסביבת ייצור, לקוח MCP הוא הבעלים של מסמך ה-CIMD שלו ומארח אותו
> בנפרד משרת המשאבים.

## השוואה בין CIMD ל-DCR

הפעילו את MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

השתמשו ב-Streamable HTTP והתחברו אל `http://127.0.0.1:3001/mcp`.
השתמשו ב-Inspector 2.18.0 במצב פרוטוקול **מודרני** ואל תבחרו בנסיגה אוטומטית למצב
מדור קודם. אם המרשם עדיין לא פרסם את 2.18.0, השתמשו ב-
[מקור המהדורה הרשמי](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
במקום להחליף ל-Inspector ישן יותר.

### CIMD (מועדף)

1. הזינו את הכתובת הציבורית של `CLIENT_METADATA_URL` בתור מזהה לקוח OAuth.
2. בקשו את `tool:greet` בתוספת כל היקפי הזהות שהספק שלכם דורש.
3. השלימו כניסה והסכמה.
4. קראו ל- `registration-info`. הוא מדווח `mechanism: "cimd"`.
5. קראו ל- `greet` עם `{"name":"Ada"}`. עם `tool:greet`, תוצאת הטקסט שלו היא
   `Hello, Ada.` ללא ההיקף הזה, השרת מאתגר את הבקשה במקום זאת.

### DCR (חלופת תאימות)

1. נקו את מצב OAuth השמור של Inspector.
2. השאירו את מזהה לקוח OAuth ריק כדי ש-Inspector יוכל להשתמש ב-
   `registration_endpoint`.
3. השלימו כניסה והסכמה.
4. קראו ל- `registration-info`.
5. אם `DCR_CLIENT_ID_PREFIX` תואם למזהים שהספק יצר, הכלי
   מדווח `mechanism: "dcr"`; אחרת הוא מדווח כראוי
   `opaque-client-id`.

אפשר גם להדגים את בקשת הרישום ישירות:

```bash
npm run build
npm run register:dcr
```

כלי העזר מציג את מזהה הלקוח שהוחזר, אך לעולם אינו מציג סוד לקוח.
יש להתייחס לכל סוד שהוחזר כמידע רגיש ולאחסן אותו בכספת סודות מתאימה.

## פתרון בעיות

- **משתנה סביבה חסר:** בדקו את `.env` מול `.env.example` והפעילו מחדש את השרת. אל תשתפו אסימונים או סודות כשאתם מבקשים עזרה.
  והפעילו מחדש את השרת. אל תשתפו אסימונים או סודות בעת בקשת עזרה.
- **אי-התאמה של מנפיק או קהל:** השוו את המנפיק שהוגדר בדיוק,
  כולל הלוכסן בסוף, למטא-נתוני הספק. קהל האסימון
  חייב להתאים ל- `MCP_SERVER_URL`, כולל `/mcp`.
- **היקף לא מספיק:** בקשו את `tool:greet` מהספק והנפיקו
  אסימון חדש לפני קריאה ל- `greet`.
- **CIMD לא מאוחזר:** ודאו שכתובת ה-HTTPS הציבורית של המטא-נתונים
  נגישה לספק ותואמת בדיוק לערך שהוחזר שלו `client_id`.
  התמיכה והגדרות ההסכמה משתנות בין ספקים.
- **חבילת Inspector אינה זמינה:** השתמשו במהדורת המקור הרשמית המקושרת
  לעיל; חבילת הבדיקות המקומית אינה דורשת Inspector.

עצרו את השרת באמצעות Ctrl+C וכבו את מנהרת הפיתוח כשתסיימו.

## כלים

| כלי | היקף נדרש | מטרה |
| --- | --- | --- |
| `registration-info` | לקוח מאומת | דיווח על סוג מזהה הלקוח |
| `greet` | `tool:greet` | הדגמת הרשאה לכל כלי בנפרד |

## הערות אבטחה

- אמתו חתימות JWT באמצעות נקודת הקצה JWKS של שרת ההרשאות.
- דרשו התאמה מדויקת של המנפיק והקהל.
- דרשו תביעות תפוגה ומזהה לקוח.
- לעולם אל תקבלו אסימון שהונפק עבור משאב אחר.
- לעולם אל תעבירו את אסימון MCP דרך ממשק API במורד הזרם.
- השאירו את פרטי הכניסה של DCR קשורים למנפיק שיצר אותם.
- שייכו אסימונים ורישומים למנפיק; הירשמו מחדש בעת החלפת
  שרתי הרשאות. לפני החלפת קוד, השוו כל ערך קיים של
  `iss` בדיוק למנפיק שתועד לפני ההפניה, גם אם הערך לא
  פורסם. דחו ערך חסר של `iss` כאשר המטא-נתונים מפרסמים תמיכה.
- אמת כתובות URI להפניה מחדש של CIMD בהתאמה מדויקת.
- החל בקרות SSRF כאשר שרת הרשאות מאחזר כתובות URL של CIMD.
- אכוף מדיניות של כתובות שנפתרו והפניות מחדש עבור OAuth/אחזורי CIMD, עם הגבלות על
  גדלי תגובות/ופסקי זמן, והגבלת תעבורת היציאה לרשת. המעבדה המקומית הזו בודקת
  סכמות של נקודות קצה מוגדרות וזהות מנפיק, ולא מדיניות SSRF כללית
  עבור מטא-נתונים ציבוריים שרירותיים.
- השתמש ב-HTTPS עבור נקודות קצה של הרשאות ומטא-נתונים מחוץ ל-loopback
  בפיתוח.
- אל תסיק DCR ממזהה לקוח אטום, אלא אם הספק מתעד
  מוסכמת מזהים אמינה.

## התנהגות הפרוטוקול הנוכחית

כל בקשה נושאת את גרסת הפרוטוקול השמורה, את פרטי הלקוח ואת היכולות
ב `_meta`. HTTP דורש בנוסף `MCP-Protocol-Version`, `Mcp-Method`,
ו `Mcp-Name` עבור `tools/call`. ה-SDK מספק ומאמת את השדות האלה.
השתמש ב `server/discover`, ולא ב `initialize`; בקשות GET ו-DELETE מחזירות `405`.
השרת מאמת את `Host` ואת ה `Origin`, מאמת כל JWT, ו
מאתגר `greet` באמצעות `403 insufficient_scope` לפני ההפעלה כשנדרש.
`registration-info` עדיין פועל עם אסימון מאומת שחסר בו `tool:greet`.

ה-SDK פולט `resultType: "complete"` ומגדיר כברירת מחדל גילוי שניתן לשמור במטמון/רשימה
תוצאות ל `ttlMs: 0`, `cacheScope: "private"`. הדוגמה הזו מפרסמת כלים
בלבד: אין בה מימוש של משאבים, הנחיות, מינויים או אינטראקציות MRTR.
להנחיות בנושא MRTR, מזהי מצב מפורשים, בידוד מערכת קבצים ורישום לכל בקשה,
עיין ב [רשימת הבדיקה של המודול](../../README.md#secure-the-current-request-model).

### הערות מדור קודם

[Roots, Sampling, Logging ו-DCR הוצאו משימוש, אך לא הוסרו](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
עזר ה-DCR האופציונלי משווה בין מנגנוני רישום; הוא אינו מאפשר
הגשת שירות באמצעות פרוטוקול MCP מדור קודם. ללקוחות חדשים, העדף CIMD או רישום מראש.

## מקורות

- [מפרט ההרשאות של MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [רישום לקוח MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [שיטות מומלצות לאבטחה ב-MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [מדריך ההרשאות של MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [רישום לקוח דינמי של OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [טיוטת מסמך המטא-נתונים של מזהה לקוח של OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## תודות

גישת ההוראה זו לצד זו קיבלה השראה מ-
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). ה
דוגמה זו היא מימוש מקורי וניטרלי לספק, שנבנה באמצעות ה
MCP TypeScript SDK v2 הרשמי עבור תוכנית הלימודים הזו.

## מה למדת

השרת המקומי מאמת אסימונים בכל בקשה ודורש `tool:greet`
עבור `greet`. CIMD ו-DCR הן דרכים לזהות או לרשום לקוח; אף אחת מהן
אינה מחליפה אימות אסימונים או הרשאה בידי שרת המשאבים.

## המשך במסע שלך

**הקודם:** [שיעור אבטחה](../../README.md) ו
[שיעור OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**הבא:** [אבטחת Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->