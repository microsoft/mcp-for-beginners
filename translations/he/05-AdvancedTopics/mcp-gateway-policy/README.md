# מדיניות שער: הרשאה לבקשה שהשער מעביר בפועל

> השיעור הזה מתמקד ב־ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

בהרבה פריסות של MCP יש שער לפני השרת. השער מנתב,
מגביל קצב ומרשה תעבורה, לעיתים קרובות בלי לנתח JSON. מאז
2026-07-28, לקוחות HTTP מעתיקים את שיטת JSON-RPC, את שם הכלי או המשאב,
ואת הארגומנטים שנבחרו של הכלי לכותרות HTTP, כדי ששערים יוכלו לעשות זאת
בעלות נמוכה. הכותרות הן טענות של הלקוח, לא עובדות. במעבדה הזאת,
תבנו שער שמוכיח שהכותרות תואמות לגוף, מאמת את
האסימון, ואז מרשה על סמך האסימון והגוף שהוא מעביר, לעולם לא על סמך
כותרת בלבד.

חשבו על דלפק הקבלה של בניין משרדים. מדבקת המבקר שלכם אומרת "קומה 3,
פגישה עם סם." המאבטח בודק שהמדבקה תואמת להזמנה
ביומן המבקרים, בודק את תעודת הזהות שלכם, ומחליט על סמך ההזמנה ותעודת
הזהות. מדבקה שאינה תואמת להזמנה מחזירה אתכם לקבלה,
ומדבקה לבדה לעולם אינה פותחת דלת.

## יעדי הלמידה

- בדקו `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ו־ `Mcp-Param-*`
  מול גוף JSON-RPC, ודחו אי־התאמה באמצעות HTTP 400 ו־ `-32020`.
- הוסיפו הערה לארגומנט כלי שאינו סודי באמצעות `x-mcp-header`, והכירו את
  ההערות שהמפרט אוסר.
- הפרידו בין אימות (חתימה, מנפיק, קהל יעד, תפוגה) לבין
  הרשאה (היקפי הרשאות), והוכיחו שכותרות מוקרנות לעולם אינן מעניקות גישה.
- החזירו `403 insufficient_scope` אתגר, ואז הפעילו שלב העלאה מוגבל שמבקש את איחוד היקפי ההרשאות ו
  מבקש את איחוד היקפי ההרשאות ומטפל במשתמש שמסרב.
- העבירו את W3C `traceparent`, `tracestate`, ו־ `baggage` לאורך דילוג MCP אל ספק
  במורד הזרם, והסירו בדרך נתונים רגישים מיותרים.
- נסו שוב פעולת כתיבה שאבדה לה התגובה, עם מזהה בקשה חדש ואותו
  מפתח פעולה, כדי שהכתיבה תתבצע פעם אחת.

## דרישות מוקדמות

השלימו את [ברכת MCP המוגנת ב־OAuth](../mcp-oauth2-demo/README.md),
[ניתוב בקשות לכלי MCP](../mcp-routing/README.md), ו־
[בקשות חסרות מצב ומזהים מפורשים](../../03-GettingStarted/17-stateless-core/README.md).
הדוגמה של [אישור CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
מציגה את בדיקות הכותרות ו־RFC 9207 שעליהן מתבססת המעבדה הזאת.

| שפה | סביבת ריצה | גרסת SDK מקובעת | הוראות |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [פתרון Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ו־ `@modelcontextprotocol/client` 2.4.0 | [פתרון TypeScript](solution/typescript/README.md) |

אין צורך במינוי ענן, בספק זהויות אמיתי או בפרטי גישה של סביבת ייצור.
הכול פועל ב־ `127.0.0.1` עם מנפיק מקומי שמפתח החתימה שלו ציבורי בכוונה, לכן לעולם אל תשתמשו בו שוב. מדיניות Azure API Management
בסוף השיעור הזה היא תרגיל בחירה אופציונלי שלא נבדק.
(נשמר כטקסט המקור?)

## זרימת הבקשה

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

בכל פתרון יש אותם ארבעה חלקים:

| חלק | Python | TypeScript | מה הוא עושה |
| --- | --- | --- | --- |
| שער | `gateway.py` | `src/gateway.ts` | מאמת, מבצע אימות זהות והרשאה, מתעד מקטע ומעביר את הבתים המדויקים שבדק. |
| שרת MCP | `server.py` | `src/server.ts` | חושף את `get_forecast(region)` ואת `book_slot(operation_key, region, slot)`, בודק שוב את היקפי ההרשאות וקורא לספק. |
| לקוח מארח | `client.py` | `src/client.ts` | משקף כותרות, מעלה היקפי הרשאות, מפיץ הקשר מעקב ומנסה שוב בבטחה לאחר אובדן תגובות. |
| מנפיק המעבדה | `tokens.py` | `src/tokens.ts` | מנפיק ומאמת אסימוני HS256, ומריץ הסכמה מדומה והחלפת קוד. |

## הפעילו את המעבדה

מתוך [`solution/python`](solution/python/README.md), התקינו את ה־SDK המקובע ו־
הריצו את לקוח המארח. הוא מפעיל את הספק, את שרת MCP ואת השער
ביציאות מקומיות חופשיות.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

פלט צפוי:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| פלט | מה הוא מראה |
| --- | --- |
| `tools/list` | אף אחד מהכלים אינו מוחרג, לכן שתי `x-mcp-header` ההערות תקפות. |
| `same_trace` | המקטע של השרת חולק את מזהה המעקב של המארח. |
| `provider hop` | המארח שלח `tenant=contoso,user.email=alice@example.com`. רק ה־ `tenant` חבר ברשימת ההיתרים הגיע לספק. |
| `step-up consent` | לאסימון היה `forecast:read`. ה־ `book_slot` האתגר ביקש `slots:book`, והלקוח ביקש את האיחוד של שניהם. |
| `book_slot` | השער השמיט את התגובה הראשונה לאחר שההזמנה נשמרה. הניסיון החוזר השתמש במזהה בקשה חדש ובאותו מפתח פעולה, כך שהאחסון החזיר את ההזמנה השמורה במקום ליצור הזמנה שנייה. |

לפתרון TypeScript יש בדיקות בלבד. מתוך
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## בדקו את כותרות הניתוב מול הגוף

לקוח Streamable HTTP שולח את הכותרות האלה בכל POST. שער יכול
לקרוא אותן בלי לנתח JSON, ולכן עליו להוכיח תחילה שהן נכונות.

| כותרת | מקור בגוף | נדרשת ב־ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | כל בקשה |
| `Mcp-Method` | `method` | כל בקשה |
| `Mcp-Name` | `params.name` | `tools/call` ו־ `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

שיטה שאינה מציינת דבר, כגון `tools/list` או `server/discover`, אינה כוללת
`Mcp-Name`, והשער מקבל אותה:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

התחילו מבקשה תקפה ושנו דבר אחד, והשער דוחה אותה
לפני שהוא מעביר משהו. אלה אותם מקרי קצה שליליים ש־
[דוגמת האבטחה 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
שולחת לשרת שלה:

| השינוי בבקשה תקפה | תוצאה | בדיקת Python |
| --- | --- | --- |
| הסירו את `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| שלחו `Mcp-Method: tools/list` עם `tools/call` גוף | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| שלחו `tools/call` ללא `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| שלחו `resources/read` עם `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| הסירו את `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| שלחו `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` עם `data.supported` | `test_older_protocol_version_rejected_400_32022` |

הבקשה התקפה `tools/list` שלמעלה, ללא `Mcp-Name`, מתקבלת
`test_tools_list_without_mcp_name_passes`.

עבור `resources/read`, `Mcp-Name` נושא את ה־URI, למשל
`Mcp-Name: forecast://regions`. ערך שאי אפשר להעביר כ־ASCII פשוט משתמש ב־
מציין `=?base64?...?=` , והשער מפענח אותו לפני ההשוואה.

השער מריץ את הבדיקות שלו בסדר קבוע, וכל כשל עוצר את
הבקשה לפני העברה של משהו:

1. דחו דפדפן `Origin` (403), גוף שאינו JSON (415), או גוף שגודלו עולה על
   64 KB (413).
2. אמתו את אסימון הנושא (401).
3. נתחו בקשת JSON-RPC אחת (`-32700` או `-32600`).
4. דחו כותרת ניתוב חוזרת, כותרת `MCP-Protocol-Version`
   (`-32020`)חסרה, או גרסה שהשער אינו תומך בה (`-32022`).
5. בדקו את `Mcp-Method` ואת `Mcp-Name` מול הגוף (`-32020`).
6. חפשו את הכלי או השיטה במדיניות השער. כל דבר שאינו מופיע בה נדחה
   403 `access_denied`.
7. בדקו כל כותרת `Mcp-Param-*` מול הארגומנטים של הכלי (`-32020`).
8. בדקו היקפי הרשאות (403 `insufficient_scope`).
9. תעדו מקטע שער והעבירו את הבתים המאומתים.

כותרת שאינה תואמת לגוף מקבלת HTTP 400 ושגיאת JSON-RPC,
למשל:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## שקפו ארגומנט שאינו סודי באמצעות `Mcp-Param-Region`

שרת עשוי לבקש מלקוחות להעתיק ארגומנט של כלי אל תוך `Mcp-Param-{Name}`
כותרת. אזור התחזית אינו סודי, ולכן שרת Python מוסיף לו הערה:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` ואז מחזיר את סכמת המאפיינים הזאת, והלקוח שולח
`Mcp-Param-Region: north` בכל קריאה:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

המפרט קובע שהערה אינה תקפה אם הערך שלה ריק, אינו
אסימון RFC 9110, או חוזר על מקרה אחר של הערה ללא הבחנה בין אותיות גדולות לקטנות. היא
גם אינה תקפה בפרמטר מסוג `number`, `object`, או `array` במאפיין שמוגדר כ־
דרך `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
או `$ref`. לקוחות חייבים להסיר כלי שההערה שלו אינה תקפה מתוך
רשימת הכלים שלהם. ה־SDK של Python מרחיק לכת עוד יותר ומסרב לרשום את הכלי.

> [!IMPORTANT]
> שרתי Proxy, מאזני עומסים ויומנים יכולים לראות ערכי כותרות. לעולם אל תוסיפו הערה ל־
> סיסמה, מפתח API, אסימון או נתונים אישיים. המפרט אומר ששרתים
> **לא אמורים** לעשות זאת.

השער גם מעביר כותרת `Mcp-Param-*` שאינו מזהה, כפי שדורש ה־
מפרט, אבל הכותרת הזאת לעולם אינה משנה החלטת מדיניות.

## אמתו זהות, ואז הרשו על סמך הגוף

השער מריץ שתי בדיקות נפרדות, ויש בדיקה שמכסה כל כשל בפני
עצמו.

**אימות זהות** עונה על השאלה "מי מתקשר?" השער מאמת את
החתימה, `iss`, `aud`, ואת `exp`. אסימון ממנפיק אחר נכשל גם
אם הוא מכיל את כל היקפי ההרשאות, ואסימון שהונפק עבור משאב אחר נכשל
משום שהקהל חייב להיות כתובת ה־URL של השער הזה. שניהם מקבלים 401 `invalid_token`.
בקשה ללא אסימון מקבלת 401 ללא קוד שגיאה, ובנוסף `scope` ו־
`resource_metadata` כדי שהלקוח יידע מאיפה להתחיל:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**הרשאה** עונה על השאלה "האם למתקשר הזה מותר לעשות את מה שהגוף מבקש?" השער
קורא את שם הכלי מתוך הגוף (לאחר שאישר שהכותרות תואמות לו) ו־
מחפש את היקף ההרשאות הנדרש. `slots:admin` כולל `slots:book`, משום ש־
שרתים חייבים להביא בחשבון היררכיות של היקפי הרשאות. היקף חסר גורם לאתגר יחיד
שמפרט את כל היקפי ההרשאות הדרושים לפעולה:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

כותרות מוקרנות לעולם אינן משמשות לאישור. בקשה שכותרותיה מציינות
`get_forecast` בעוד שהגוף קורא ל־ `book_slot` נכשלת בבדיקת הכותרות לפני ש־
מתבצעת לוגיקת היקפי הרשאות כלשהי. זהות המתקשר מגיעה רק מהטענה של האסימון `sub`
. השער מתעלם מ־ `clientInfo` ומעביר רק רשימת היתרים של כותרות
, לכן כותרת כמו `X-User: admin` לעולם אינה מגיעה לשרת.

שרת MCP מאמת מחדש את אותו אסימון ובודק שוב את היקפי ההרשאות, ולכן בקשה
שעוקפת את השער עדיין אינה יכולה לעשות יותר ממה שהאסימון שלה מאפשר. כשהשרת
קורא לספק, הוא משתמש בפרטי הגישה שלו עצמו, לעולם לא באסימון של המשתמש.

## העלו הרשאות כאשר חסר היקף הרשאות

כשהמארח מקבל `403 insufficient_scope`, הוא:

1. קורא את `scope` מהאתגר.
2. מבקש את האיחוד של היקפי ההרשאות שביקש קודם ושל היקפי ההרשאות
   שבאתגר. ב־Python, `union_scopes()` מתוך `mcp.client.auth.utils` עושה זאת.
3. מריץ הסכמה. מנפיק המעבדה קורא לפונקציית callback של הסכמה, שבדיקה יכולה להגדיר
   כך שתאשר, תסרב או תעניק רק חלק מהיקפי ההרשאות.
4. מאמת `iss` בתגובת ההרשאה מול המנפיק המתועד
   לפני שהוא מממש את הקוד (RFC 9207).
5. מנסה שוב את הבקשה המקורית פעם אחת עם האסימון החדש ומזהה בקשה חדש.

הלקוח מאפשר העלאת הרשאות אחת לכל שרת ופעולה. אם המשתמש
מסרב, הלקוח מעלה `StepUpDeclined`, שומר על האסימון הקיים שלו, ו
אינו מציג שוב בקשה עבור אותה פעולה. הקריאות שהאסימון הישן כבר
אישר ממשיכות לפעול. אם המנפיק מעניק רק חלק מההיקפים, ניסיון חוזר
נכשל שוב והלקוח מפסיק במקום להיכנס ללולאה.

> [!NOTE]
> למנפיק המעבדתי אין הפניה לדפדפן, PKCE, גילוי או
> רישום לקוח. הוא מדגים רק את ההסכמה, איחוד ההיקפים, `iss`, והלוגיקה של ניסיון חוזר. השתמשו ב
> ב [דוגמת ההרשאה של CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> או בספק זהויות אמיתי לצורך זרימת קוד ההרשאה המלאה.

## העברת מעקב לאורך דילוג MCP

המארח מוסיף לבקשה הקשר מעקב של W3C בתוך `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

כל דילוג מתחיל מקטע צאצא עם אותו מזהה מעקב ומזהה מקטע חדש:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

המקטעים של השער ושל השרת הם אחים, כי השער מעביר את
הגוף ללא שינוי, ולכן `_meta.traceparent` עדיין מציין את מקטע המארח. כדי להפוך את
השער לאב של השרת, יהיה עליו לשכתב את הגוף שזה עתה
אימת.

בדילוג אל הספק, השרת שולח את המעקב בכותרות HTTP סטנדרטיות. הוא
מעביר `tracestate` רק כאשר `traceparent` נותח, ומשאיר רק
מפתחות baggage שנמצאים ברשימת ההיתרים. הוא מסיר מאפייני איבר המופרדים בנקודה-פסיק
מכיוון שרשימת ההיתרים של המפתחות אינה מאשרת את המאפיינים האלה. כך מוסרים
`user.email` גם כאיבר נפרד וגם כמאפיין של `tenant`. ערך פגום של
`traceparent` אינו גורם לכשל בקריאה. השרת מתחיל מעקב חדש ומסיר את
`tracestate`, כנדרש על פי W3C Trace Context.

## ניסיון חוזר לבקשה שאבדה בלי לגרום לתופעת לוואי שנייה

ב-2026-07-28, זרם תגובה פגום מאבד את הבקשה שבטיפול. אין
אפשרות `Last-Event-ID` להפעיל אותה מחדש. הלקוח חייב לשלוח את הבקשה שוב עם מזהה
בקשה חדש, ולכן על היישום שלכם להבטיח שהניסיון החוזר בטוח.

שער הבדיקה מעביר קריאת `book_slot` , מאפשר להזמנה להתחייב, ו
לאחר מכן מחזיר זרם אירועים ריק. הלקוח אינו מקבל תגובה ומעלה
`ResponseLost`. לאחר מכן הוא שולח את אותם ארגומנטים, כולל אותו
`operation_key`, תחת מזהה JSON-RPC חדש. מאגר ההזמנות מזוהה לפי המתקשר
ומפתח הפעולה, ולכן הוא מחזיר את ההזמנה הראשונה עם `replayed: true`
במקום לבצע הזמנה נוספת. בדיקה תואמת מראה שמפתח חדש ייצור שתי הזמנות, ובדיקה אחרת מראה ששימוש חוזר במפתח עם ארגומנטים שונים נכשל.
מפתח הפעולה

> [!TIP]
> צרו את מפתח הפעולה פעם אחת לכל כוונת משתמש, לפני
> הניסיון הראשון, והשתמשו בו שוב בכל ניסיון חוזר של אותה כוונה.

## דרישות נורמטיביות ונהלים במעבדה

| כלל | רמה | מקור | ראיות מהמעבדה |
| --- | --- | --- | --- |
| שלחו `Mcp-Method` בכל בקשה ו `Mcp-Name` ב `tools/call`, `resources/read`, ו `prompts/get` | חובה | [כותרות בקשה סטנדרטיות](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | בדיקות ניתוב |
| דחו כותרת ניתוב חסרה או שאינה תואמת באמצעות 400 ו `-32020` | חובה | [אימות בשרת](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | בדיקות ניתוב |
| מתווך שמסתמך על כותרות משוקפות דוחה גרסה חסרה או ישנה | מומלץ | [אימות בשרת](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | בדיקות גרסה |
| שרתים רשאים להוסיף הערות לפרמטרים; לקוחות משקפים אותן ומסירים כלים עם הערות לא תקינות | רשאי / חובה | [כותרות מותאמות אישית מפרמטרים של כלים](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` בדיקות |
| אל תוסיפו הערות לפרמטרים רגישים | לא מומלץ | [כלים: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` הוא הערך היחיד שמסומנת עליו הערה |
| אמתו ערכי כותרות מול הגוף; העבירו כותרות שאינן מזוהות `Mcp-Param-*` כותרות | חובה | [התנהגות שרת עבור כותרות מותאמות אישית](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` בדיקות |
| אמתו את הכותרת `Origin` ודחו ערך לא תקין שלה באמצעות 403 | חובה | [אבטחה ונקודת קצה](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | בדיקת Origin |
| אמתו את קהל היעד של האסימון; החזירו 401 עבור אסימון לא תקין או שפג תוקפו | חובה | [טיפול באסימונים](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | בדיקות אימות |
| אל תעבירו את האסימון של הלקוח אל API במעלה הזרם | אסור | [שיקולי אבטחה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | בדיקת פרטי האימות של הספק |
| החזירו 403 עם `insufficient_scope`, `scope`, ו `resource_metadata`, תוך ציון כל ההיקפים הנדרשים באתגר אחד | מומלץ | [שגיאות בזמן ריצה של insufficient scope](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | בדיקות היקפים |
| התחשבו בהיררכיות של היקפים | חובה | [זרימת הרשאה להעלאת הרשאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` בדיקה |
| בקשו את איחוד ההיקפים, נסו שוב לכל היותר כמה פעמים, ותעדו את הניסיונות | מומלץ | [זרימת הרשאה להעלאת הרשאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | בדיקות העלאת הרשאות |
| אמתו ערך `iss` קיים לפני מימוש הקוד | חובה | [אימות תגובת הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | בדיקות RFC 9207 |
| כאשר קיים, `traceparent`, `tracestate`, ו `baggage` פעלו לפי הפורמטים של W3C | חובה | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | בדיקות מעקב |
| הנפיקו מחדש בקשה מתוך זרם פגום עם מזהה בקשה חדש | חובה | [פריט 9 ביומן השינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | בדיקות תגובה שאבדה |
| דחו כלים לא מוכרים, הגבילו כותרות מועברות לרשימת היתרים, סננו baggage והשתמשו במפתח פעולה | נוהג | המעבדה הזו | כל קבוצות הבדיקות |

## מיפוי הבדיקות ל-Azure API Management (אופציונלי)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) מתאר את אותן בדיקות כמדיניות Azure API
Management, בהתאם ל
[הגדרת גבול APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
הוא משתמש ב `validate-jwt` לצורך אימות, מנתח את הגוף באמצעות
`preserveContent: true`, משווה את `Mcp-Method`, `Mcp-Name`, ו
`Mcp-Param-Region` לגוף, בודק היקפים מתוך האסימון המאומת, ו
מעביר את הבקשה באמצעות `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` היא אפשרות בחירה שלא נבדקה. היא לא נפרסה ולא הופעלה. בדקו
> אותה במופע API Management שאינו מיועד לייצור לפני שתסתמכו עליה. בדיקות
> Python ו-TypeScript הן התנהגות הייחוס.

## הבדלי SDK שתבחינו בהם

- **הערות לא תקינות:** Python מעלה `InvalidSignature` בעת רישום
  הכלי. TypeScript 2.4.0 רושם אזהרה ובכל זאת רושם אותו, ולכן בדיקת
  TypeScript בודקת את סורק ההערות של השער עצמו.
- **בדיקות ניתוב:** הבדיקה של Python `classify_inbound_request()` מבצעת בדיקות `Mcp-Name`.
  ה-SDK של TypeScript משאיר את בדיקות הנוכחות והשם הפנימיות, ולכן
  `src/gateway.ts` מבצע אותן בעצמו.
- **אתגר עקב אסימון חסר:** שני שערי המעבדה אינם שולחים קוד שגיאה כאשר
  האסימון חסר, כפי שממליץ RFC 6750 סעיף 3.1. ה
  העצמיות `requireBearerAuth` מוסיף `invalid_token`.
- **טופולוגיה:** Python מפעילה את השער, השרת והספק כשלושה מאזיני loopback. TypeScript מפעילה רק את השער על loopback וקוראת
  לשרת ולספק בתוך התהליך.
  בתוך התהליך.

## אימות ההתנהגות

ל-Python יש 44 בדיקות ב- `test_gateway.py`, ול-TypeScript יש 27 בדיקות ב-
`test/gateway.test.ts`. הן פועלות ללא חיבור לרשת ומשתמשות ביציאות loopback זמניות.

| קריטריון | בדיקת Python | בדיקת TypeScript |
| --- | --- | --- |
| בקשה תקינה ללא `Mcp-Name` עוברת | `test_tools_list_without_mcp_name_passes` | "tools/רשימה ללא Mcp-Name עוברת" |
| `Mcp-Name` הוא ה-URI ב `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | לא הועבר |
| חסר או שאינו תואם `Mcp-Method` מחזיר 400 ו `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method חסר נדחה עם 400 ו-32020-, ‏Mcp-Method שאינו תואם לגוף נדחה" |
| חסר או שאינו תואם `Mcp-Name` נדחה ולא מועבר | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name שאינו תואם לגוף נדחה ואינו מועבר", "קריאה ל-tools/ללא Mcp-Name נדחית ואינה מועברת" |
| גרסת הפרוטוקול נבדקת | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "גרסת פרוטוקול חסרה מחזירה 32020-, וגרסה ישנה יותר מחזירה 32022-" |
| כותרות חוזרות, `Origin`, ו-GET נדחים | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "כותרת ניתוב חוזרת נדחית" |
| הערת `Mcp-Param-Region` תקינה משוקפת ומאומתת | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "הסכימה המפורטת מכילה x-mcp-header ולקוח ה-SDK משקף אותה" |
| הערה לא תקינה נדחית | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "הערות x-mcp-header תקינות ולא תקינות" |
| כותרת/שאינה תואמת לגוף או חסרה `Mcp-Param` נדחית | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "כותרת Region שאינה תואמת לגוף נדחית ואינה מועברת", "כותרת Region חסרה נדחית" |
| כותרת שאינה מזוהה `Mcp-Param` מועברת ואינה מעניקה הרשאות | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | לא הועבר |
| אימות: אסימון, מנפיק, קהל יעד, תפוגה או חתימה חסרים | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "אסימון חסר מקבל 401 עם מטא-נתוני משאב וללא קוד שגיאה", "אסימון ממנפיק שגוי מקבל 401 גם כשכל ההיקפים קיימים", "אסימון שמיועד למשאב אחר מקבל 401", "אסימון שפג תוקפו מקבל 401" |
| הרשאה: היקפים, נשמרים בנפרד מהמנפיק | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "היקף חסר מקבל 403 insufficient_scope עם ההיקף שיש לבקש" |
| כותרות מוקרנות ו `clientInfo` אינן מעניקות הרשאה | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "כותרות מוקרנות אינן מעניקות הרשאה: הכותרות מציינות כלי מותר, הגוף מציין כלי אחר", "הזהות נקבעת לפי האסימון, ולא לפי clientInfo או כותרת" |
| השרת בודק שוב את ההיקפים | `test_server_rechecks_scope_when_gateway_bypassed` | "השרת בודק שוב את ההיקפים כאשר עוקפים את השער" |
| העלאת הרשאות: אתגר, הסכמה, איחוד, ניסיון חוזר אחד | `test_step_up_challenge_consent_union_and_single_retry` | "אתגר, הסכמה, איחוד היקפים וניסיון חוזר אחד" |
| סירוב להעלאת הרשאות משאיר את הגישה הקיימת ואינו יוצר לולאה | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "סירוב משאיר את הגישה הקיימת ואינו יוצר לולאה" |
| מספר הניסיונות החוזרים להעלאת הרשאות מוגבל | `test_step_up_bounded_when_issuer_grants_subset` | "מספר הניסיונות החוזרים מוגבל כשהמנפיק מעניק רק חלק מההיקפים" |
| RFC 9207 `iss` נבדק לפני החלפת הקוד באסימון | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ערך iss שגוי או חסר עוצר את התהליך לפני החלפת האסימון" |
| אותו מזהה מעקב וקישורי אב נכונים אל הספק | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "אותו מזהה מעקב, מזהי מקטע חדשים, tracestate נשמר, baggage רגיש מוסר" |
| `tracestate` נשמר, baggage רגיש מוסר, אסימון המשתמש אינו מועבר | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "אותו מזהה מעקב, מזהי מקטע חדשים, tracestate נשמר, baggage רגיש מוסר" |
| ערך פגום של `traceparent` מתחיל מעקב חדש | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent פגום מתחיל מעקב חדש במקום לגרום לכשל בקריאה" |
| תגובה שאבדה: מזהה חדש, אותו מפתח, תופעת לוואי אחת, ללא `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "מזהה בקשה חדש, אותו מפתח פעולה, הזמנה אחת" |
| תגובה שאבדה כשלא נותרו ניסיונות חוזרים גורמת להעלאת `ResponseLost` | `test_fresh_key_retry_would_double_book` | "תגובה שאבדה מוצגת כ־ResponseLost כשנגמרים הניסיונות החוזרים" |
| מפתח חדש יוצר הזמנה פעמיים, ושימוש חוזר במפתח עם ארגומנטים חדשים נכשל | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | לא הוסב |
| פלט ההדגמה המתועד תואם | `test_documented_demo_output` | לא רלוונטי |

## מה המעבדה הזו אינה מכסה

- ספק זהויות אמיתי, הפניות מחדש בדפדפן, PKCE, גילוי שרת הרשאות,
  רישום לקוח ואסימוני רענון.
- ערכת SDK ומייצא של OpenTelemetry. המעבדה מתעדת מקטעים בזיכרון כדי שהבדיקות
  יוכלו לוודא אותם.
- שמירת תגובות במטמון בשער. בדקו את `cacheScope` של כל תוצאה לפני ש
  מטמון מתווך משותף שומר אותה במטמון.
- הרחבת Tasks, הגבלת קצב וניהול מפתחות בסביבת ייצור.

## מקור המקור

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`וגם
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (דוחה ערך לא תקין של `x-mcp-header` בעת הרישום) ו
  `src/mcp/client/auth/utils.py` (`union_scopes` ו
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ו
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- הדפוסים במעבדה פועלים לפי `02-Security/samples/cimd-dcr-auth` ב
  מאגר, בלי לשנות אותו.
- [תעבורת HTTP ניתנת לזרימה](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ו [יומן השינויים מ־2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)ו
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

חזרה אל [שיעורי נושאים מתקדמים](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->