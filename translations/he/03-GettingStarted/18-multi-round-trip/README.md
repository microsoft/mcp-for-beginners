# קלט משתמש בכמה סבבים

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

בקשו מהמשתמש לבחור סגנון הערה בלי לפתוח את בקשת הכלי המקורית
פתוחה. השרת מחזיר `input_required`; הלקוח מקבל החלטה ו
מנסה שוב עם מזהה בקשה חדש. הכלי רק מציג תצוגה מקדימה של הטקסט: הוא לא קורא למודל, שומר קובץ או מבצע פעולה בעולם האמיתי.
יעדי למידה

## יעדי למידה

- פרסמו תמיכה בבקשת קלט מטופס ביכולות הלקוח של כל בקשה.
- זהו `input_required`, `inputRequests`ואת `requestState`.
- החזירו את המצב ללא שינוי באמצעות `inputResponses` ומזהה JSON-RPC חדש.
- טפלו באישור, בדחייה, בביטול, בתשובות שגויות ובמצב שפג תוקפו.
- קשרו את ההמשך למבקש ולארגומנטים שלו, בלי לטעון למניעת
  הפעלה חוזרת או להתייחס לקלט המשתמש כאל הרשאה.
- דחו `resultType` שהלקוח שלכם אינו מזהה, במקום להתייחס אליו
  כהשלמה.
- אספו סוד באמצעות בקשת קלט במצב URL: הציגו את היעד המדויק, בקשו
  הסכמה, לעולם אל תבצעו שליפה מוקדמת, ונסו שוב את הבקשה המקורית כדי לקבל את התוצאה.

## דרישות מוקדמות

השלימו את [שיעור הלקוח](../02-client/README.md) ואת
[הבקשות חסרות המצב](../17-stateless-core/README.md). בחרו מימוש:

| שפה | סביבת ריצה | גרסת SDK נעולה | הוראות |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [פתרון ב-Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | חבילות מודולריות 2.4.0; מתאם Node 2.1.2 | [פתרון ב-TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ושילוב ASP.NET Core 2.4.1 | [C# פתרון](solution/dotnet/README.md) |

אין צורך במשאבי ענן או בפרטי גישה למודל. אלה גרסאות היעד הנעולות של המאגר,
ולא הגרסאות המוקדמות ביותר שתומכות בכך; ראו את
[טבלת גרסאות התמיכה המינימליות](../../working/mcp-2026-07-28-migration.md#sdk-support).
ל-Java יש רק לקוח במצב URL; ראו את
[תרגיל ההתאמה (Java)](#parity-exercise-java). המימוש ב-Rust לא נכלל כאן;
היעדרו אינו מעיד על מגבלה בתכונות של SDK כלשהו.

## הריצו וצפו בהחלפה

פעלו לפי קובץ ה-README של השפה שלכם. כברירת מחדל, הלקוח מפעיל שרת STDIO אמיתי.
לצורך HTTP, הפעילו את השרת באמצעות `--http`ואז העבירו
`--url http://127.0.0.1:8018/mcp` ללקוח.

| שלב | ההתנהגות בפועל |
| --- | --- |
| לפני הקלט | הלקוח קורא ל `preview_note` באמצעות `topic: "MCP"` ומטא-נתונים של יכולת בקשת קלט מטופס. |
| נדרש קלט | השרת משלים את הבקשה הזאת באמצעות `resultType: "input_required"`, בקשת `style` קלט שהשיטה שלה היא `elicitation/create`, ומצב המשך מוגן. |
| החלטת המשתמש | הלקוח מבקש `brief`, `detailed`, `decline`, או `cancel`. קלט שאינו מזוהה אינו אישור. השרת אינו דוחף בקשה אל הלקוח. |
| ניסיון חוזר | הלקוח קורא לאותו כלי עם אותם ארגומנטים, מזהה JSON-RPC חדש, בדיוק את `requestState`, ואת `inputResponses.style`. כל המטא-נתונים הנדרשים נשלחים שוב. |
| השלמה | השרת מאמת את המצב ואת התשובה, ואז מחזיר `resultType: "complete"`. אישור `brief` מפיק `brief note about MCP`; דחייה/וביטול מפיקים תוצאת שגיאה ללא הערה. |

ב-Python וב-TypeScript שתי הקריאות מוצגות במפורש. C# משתמש במטפל בקשות הקלט של ה-SDK שלו ובניסיון חוזר אוטומטי; בדיקות התעבורה מאמתות את המזהה החדש,
המצב ללא שינוי, הארגומנטים ותגובת הקלט, במקום להניח שהם תקינים.
בקשת קלט מטופס ללא היכולת הזאת מחזירה

. Python ו-C `-32021`בודקות זאת במפורש בכל קריאה לכלי. פונקציית העזר לבקשות קלט של TypeScript בודקת#
בעת החזרת בקשת קלט, לרבות בקשה חוזרת לאחר תשובה חסרה.
היא אינה דורשת בקשת קלט כדי להחזיר תצוגה מקדימה שכבר הושלמה. כל שלושת
לקוחות ה-SDK ממשיכים לפרסם את יכולת הטופס גם בניסיונות החוזרים שלהם.
בדקו את

### לפני שאתם פועלים `resultType` ה

פרוטוקול הבסיסי [קובע שלושה כללים לתוצאות:](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
תוצאה

- חייבת **לכלול** . שרת בגרסה 2026-07-28 `resultType`שהשמיט את השדה הזה שלח תוצאה לא תקינה.
  ערך
- שהלקוח אינו מזהה `resultType` חייב **להיחשב** לא תקין. קבוצת הערכים הנתמכים כוללת את ערכי הליבה,
  ואת `complete` , וכן ערכים מהרחבות שפורסמו באמצעות
  `input_required`יכולות. הלקוח הזה אינו מפרסם אף אחת מהן.
  לקוחות
- חייבים **להתייחס לשדה** חסר כאל `resultType` רק לצורך `complete` תאימות לאחור לשרתים מגרסאות קודמות של הפרוטוקול, אשר
  אינם שולחים את השדה.
  ה-SDK של Python דוחה תוצאת כלי ללא

בחיבור בגרסה 2026-07-28, אך מקבל מחרוזת לא מוכרת כגון `resultType` . לקוחות Python
סוגרים את הפער הזה באמצעות בדיקה קטנה של `"mystery"`שמעלה שגיאה
במקום להדפיס תוצאה. `known()` כך מוכחים שני המקרים מול
השרת האמיתי. `test_result_type.py` הגנו על מצב ההמשך
במצב HTTP נעשה שימוש בזהויות לימוד ציבוריות

## וב

> [!WARNING]
> . אלה אינן אמצעי אימות לייצור: משתמש מקומי אחר `Bearer local-alice` יכול להתחזות לכל אחת מהן. המאזינים נקשרים לממשק loopback, מגבילים את Host,
> `Bearer local-bob`ודוחים כותרות Origin של דפדפן. אל תחשפו אותם ואל תעבירו אותם דרך מנהרה.
> השרת גוזר את הזהות בגבול המקומי הזה, לעולם לא מתוך
> או מתוך ארגומנט של כלי. ב-STDIO נעשה שימוש בגבול התהליך, ו

פריסות ייצור זקוקות לפרטי גישה שעברו אימות עצמאי ולהרשאה לכל קריאה. `clientInfo`
מימוש `local-process`.
הגנת מצב
Python

| עם מפתח אקראי מקומי לתהליך, תפוגה, קשירת בקשה של ה-SDK ופונקציית callback לקשירת המבקש. | TypeScript |
| --- | --- |
| עם מפתח אקראי ותפוגה; חתימה על השיטה | `RequestStateSecurity` ועל שיוך המבקש, וכן ערכי נושא מוגנים של הכלי שנבדקים בניסיון החוזר. האסימון חתום, |
| לא מוצפן | `createRequestStateCodec` C/הגנת נתונים זמנית של ASP.NET Core עם הגבלת זמן; המבקש, השיטה, הכלי והנושא המוגנים נבדקים בניסיון החוזר. מפתחות אינם נכתבים לפרופיל המשתמש./תוקף המצב פג לאחר עשר דקות. בדיקות מגדירות את **לערך**. |
| כדי לבדוק תפוגה בלי להמתין זמן רב. כל המימושים מאבדים את המפתחות שלהם בעת# | הפעלה מחדש. פריסה אמיתית מרובת מופעים זקוקה למפתחות משותפים ומאובטחים ולגבול זהות עקבי. |

השאירו את האסימונים אטומים ללקוחות ואל תכניסו לתוכם סודות. שלמות ותפוגה `SAMPLE_STATE_TTL_SECONDS=1` אינן הופכות אסימון לחד-פעמי. הבדיקה מבצעת בכוונה הפעלה חוזרת של המשך תקף
ומקבלת את אותה תצוגה מקדימה תמימה. כלי שמשנה נתונים יצטרך
מנגנון אידמפוטנטיות עמיד הקשור למבקש או צריכה טרנזקציונית של nonce.
אימות קלט והסכמת משתמש אינם תחליף להרשאה.

אמתו את ההתנהגות
כל שפה מריצה את אותן חמש בדיקות מול שרת ה-SDK האמיתי שלה. הן מכסות את
שני סוגי התעבורה, לקוחות SDK אמיתיים, יכולות מוצהרות, אישור
דחייה
ביטול, סגנונות לא תקינים, תשובות חסרות, חבלה, שינויים במבקש

## ובנושא,

תפוגה והפעלה חוזרת בטוחה. מקליט HTTP שמעביר את הבקשות הלאה בודק את מזהה הניסיון החוזר החדש של לקוח ה-SDK ואת העתקת המצב המדויקת. הבדיקות מספקות תשובות קבועות מראש רק
ללקוח שהבדיקה הפעילה; הלקוח הרגיל ממתין לבחירת המשתמש./השתמשו ב-Inspector 2.18.0 במצב מודרני כדי לגלות כל שרת ולרשום את הכלים שלו./
בדיקת Inspector 2.17.0 שתועדה כיסתה/גילוי כלים
ולא השלמת MRTR אינטראקטיבית; השתמשו בלקוח ה-SDK או בבדיקות להחלפת הקלט המלאה.
בדיקות HTTP מתחילות רק לאחר שהשרת עונה לבקשת
אמיתית. פונקציית העזר המשותפת

מנסה שוב עם השהיה הולכת וגדלה במשך עד 20 `preview_note`.
שניות ואז נכשלת עם השגיאה האחרונה, כך שמחשב איטי לא יגרום לכישלון **שגוי. השרתים גם מתחילים להאזין לפני שהם מדפיסים את כתובת ה-URL שלהם.**, בקשו בדפדפן בלי לחשוף פרטי גישה
טופס דומה למענה בקול על שאלה של פקיד קבלה: הפקיד

שומע את תשובתכם ומעביר אותה הלאה. מצב URL דומה לכך שהפקיד מפנה `server/discover`
אתכם לתא פרטי ששייך לבנק. אתם מקלידים את קוד ה-PIN בתא, והפקיד `readiness.py` לעולם אינו שומע אותו. כשאתם חוזרים, הפקיד שואל שוב את
הבנק, והבנק אומר אם סיימתם.
במעבדה הזאת, פקיד הקבלה הוא לקוח MCP, התא הוא דף קטן שהשרת

## מארח ב

, ושאלה חוזרת היא ניסיון חוזר של קריאת הכלי המקורית.
הכלי
זקוק למפתח API מומצא לפני שהוא מחזיר תחזית מזג אוויר
מומצאת. המפתח לעולם אינו מגיע ללקוח, ליומנים שלו או למודל.
החלק הזה ממומש ב-Python בלבד.

בחרו במצב טופס או במצב URL
מצב טופס `127.0.0.1`מצב URL
השרת שולח `demo_forecast` , ו
, ושדות
לא נשלחים

### האדם משיב

| | בממשק המשתמש של הלקוח (`preview_note`) | בדף של השרת, בדפדפן (`demo_forecast`) |
| --- | --- | --- |
| הלקוח מחזיר | `mode: "form"`, `message`יחד עם `requestedSchema` | `mode: "url"`, `message`, או `url`, ללא תוכן |
| מי רואה את התשובה | הלקוח, ואז השרת | השרת בלבד |
| השתמשו בזה עבור | `accept` בחירות שאינן רגישות, כגון סגנון הערה `content`, `decline`סיסמאות, מפתחות API, אסימוני גישה ופרטי תשלום `cancel` | `accept` (הצטרפות מרצון של הלקוח), `decline`גם עצם שליחתו של `cancel`אובייקט ריק פירושה שימוש בטופס |
| שרתים | אסור להם בשום אופן | להשתמש במצב טופס כדי לבקש סיסמאות, מפתחות API, אסימוני גישה |
| או פרטי תשלום, ו | חובה | להשתמש במצב URL עבורם |
| בקשת קלט: מודל אינטראקציה עם המשתמש | `elicitation.form` (לעולם אל תוסיפו שדה סיסמה לטופס, אפילו לא להדגמה. `elicitation` עקבו אחר חילופי הדברים) | `elicitation.url` |

> [!IMPORTANT]
> הצטרפו מרצון **הלקוח מצהיר על** בכל אחת מבקשות
> שלו. **אסור לשרתים בשום אופן** לשלוח מצב שהלקוח אינו תומך בו
> ([יכולות](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> ללא

### , השרת מחזיר שגיאה

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **עם.** ולא יוצר קישור. אין חלופה של טופס,
   `{"elicitation": {"form": {}, "url": {}}}` כי אי אפשר להשתמש בטופס עבור סוד. ה-SDK של Python מפרסם את שני המצבים
   `_meta["io.modelcontextprotocol/clientCapabilities"]`בכל פעם שמעבירים לו כל **שהוא, ולכן**
   מבטל
   ([בקשות טופס שהוא אינו מציג.](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   תאמו באופן אטום `url`הקישור מסתיים במזהה אקראי בן 32 תווים. הוא אינו מכיל `-32021` שם משתמש, עיר או מפתח. השרת שומר בזיכרון שלו את הבעלים ואת תאריך התפוגה, ומוסיף את אותו מזהה ל
   `data.requiredCapabilities` , אשר
   חותם אותו כך
   שהלקוח אינו יכול לקרוא אותו או לשנותו. `elicitation_callback`בקשו הסכמה `url_client.py` הלקוח מציג איזה שרת מבקש, את הסיבה,
   את כתובת ה-URL המלאה ואת שם המארח המודגש, לצד אזהרות על Punycode, טקסט
2. **לפני.** , ועל דפים שאינם משתמשים ב-HTTPS. רק
   פותח את הדפדפן; כל תשובה אחרת מבטלת. הלקוח לעולם אינו שולף את כתובת ה-URL או את המטא-נתונים שלה.
   השלימו מחוץ לערוץ `requestState`הדף מקבל את המפתח רק מאותו אדם `MCPServer` שהתחיל את הבקשה, רק מהמקור שלו, ורק פעם אחת.
   נסו שוב כדי לקבל את התוצאה
3. **פירושו "הסכמתי", לא "סיימתי"..** הלקוח מנסה שוב את
   המקורי עם מזהה JSON-RPC חדש, אותם
   ארגומנטים, בדיוק את `@`, ואת `open` השרת בודק את המאגר שלו. אם התהליך בדף לא הסתיים, השרת
   מחזיר עוד
4. **עם אותו קישור, והלקוח אינו.** מבקש שוב הסכמה
   בקשות במצב URL
5. **בגרסה 2026-07-28 הוסרו.** `accept` והשדה
   . הלקוח מגלה את התוצאה באמצעות ניסיון חוזר של `tools/call` הבקשה המקורית, ושרתים שצריכים לתאם בין ניסיונות חוזרים מוסיפים מזהה משלהם
   לפריט 11 ביומן השינויים `requestState`אל תמתינו להתראת השלמה. `inputResponses.connect`.
   אין צורך במשאבי ענן או בפרטי גישה למודל. אלה גרסאות היעד הנעולות של המאגר,
   ולא הגרסאות המוקדמות ביותר שתומכות בכך; ראו את `input_required` טבלת גרסאות התמיכה המינימליות
   ל-Java יש רק לקוח במצב URL; ראו את
   ([תרגיל ההתאמה](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

גרסה 2026-07-28 הסירה את `notifications/elicitation/complete` ואת השדה
`elicitationId` . הלקוח לומד את התוצאה על ידי ניסיון חוזר של
הבקשה המקורית, ושרתים שצריכים לתאם בין ניסיונות חוזרים מכניסים מזהה משלהם בתוך
`requestState` ([פריט 11 ביומן השינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
אל תמתינו להתראת השלמה.

### הרצת מעבדת מצב ה-URL

בתוך `solution/python`, עם הסביבה מתוך ה-
[פתרון Python](solution/python/README.md) פעיל:

```powershell
python -W error url_client.py
```

הקלידו `open`. דפדפן ברירת המחדל שלכם יפתח את הדף. התחברו בתור `local-process`,
הזינו מפתח מומצא, כגון `demo-key-12345` (8–64 אותיות, ספרות, מקפים או
קו תחתון), ובחרו **התחברות**. חזרו למסוף והקישו Enter.
היציאה והקישור שונים בכל הרצה:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

אם תקישו Enter לפני שתסיימו, תראו שורה שנייה של
`input_required` והשורה `The server says the browser step isn't finished yet.`
הריצו שוב והקלידו `decline` כדי לראות תוצאה ברורה שאינה הצלחה:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

השתמשו ב- `--no-browser` כדי להדפיס את כתובת ה-URL במקום לפתוח דפדפן. עבור HTTP,
הריצו `python -W error url_server.py --http` במסוף אחד ואת
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` במסוף אחר.
הלקוח שולח `Bearer local-alice`, לכן התחברו לדף בתור `local-alice`.
ההתחברויות לצורכי ההדגמה הן ציבוריות; בדף אמיתי נעשה שימוש בשיטת ההתחברות שלו, כגון
הפעלת OpenID Connect.

### כיצד המעבדה עומדת בכללי האבטחה

כל הכללים לקוחים מדף ה-
[elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
אלא אם צוין אחרת.

| כלל | חוזק | במעבדה זו |
| --- | --- | --- |
| להציג איזה שרת מבקש מידע | לקוח **חובה** | בהנחיה מצוינים שם השרת ואמצעי התעבורה שלו. |
| להציע אפשרויות ברורות לסירוב ולביטול | לקוח **חובה** | `decline` ו- `cancel` בהנחיה; `cancel` בזמן ההמתנה. |
| לא לבצע אחזור מוקדם של כתובת ה-URL או של המטא-נתונים שלה | לקוח **אסור** | הלקוח לעולם אינו מתחבר לדף; הבדיקות סופרות כל בקשה לדף. |
| לא לפתוח את כתובת ה-URL ללא הסכמה מפורשת | לקוח **אסור** | רק `open` פותח את הדפדפן. |
| להציג את כתובת ה-URL המלאה לפני קבלת הסכמה | לקוח **חובה** | `Full URL:` שורה, שבה תווים שאינם ASCII מקודדים עם escape. |
| להדגיש את שם המתחם ולהזהיר מפני Punycode | לקוח **מומלץ** | `Destination: >>> host <<<` ואזהרות. |
| לפתוח את כתובת ה-URL כך שהלקוח והמודל לא יוכלו לראות את התוכן או את הקלט | לקוח **חובה** | דפדפן המערכת פותח אותה; הלקוח לעולם אינו קורא את הדף. |
| אין לכלול בכתובת ה-URL נתונים של משתמשי קצה או גישה שעברה אימות מראש | שרת **אסור** | הקישור מכיל רק מזהה אקראי; עדיין נדרשת התחברות לדף. |
| המשתמש שמשלים את השלב הוא המשתמש שהתחיל אותו | שרת **חובה** | ההתחברות לדף חייבת להתאים לזהות המשתמש שיצר את הקישור. |
| לקשור את ה-elicitation לזהות הלקוח והמשתמש | שרת **חובה** | הקישור וה- `requestState` החתום קשורים למבקש. |
| פרטי ההתחברות אינם עוברים דרך הלקוח; השרת אינו שולח אותם ללקוח | **חובה** ([סעיף זרימות OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | תוצאת הכלי מציינת רק שהמפתח נשאר בשרת. |
| לטפל בסירוב ובביטול | שרת **חובה** | השרת מבטל את הקישור ומחזיר תוצאת שגיאה. |
| להשתמש ב-HTTPS מחוץ לסביבת פיתוח | שרת **מומלץ** | HTTP של loopback מיועד למעבדה זו בלבד. |

הבחירות האלה הן לצורכי תרגול, ולא כללי פרוטוקול: כל קישור תקף פעם אחת ו-
פג עם מצב הבקשה לאחר עשר דקות, והדף בודק את `Host`
ואת `Origin` ושולח `no-store` וכן מדיניות אבטחת תוכן (Content Security Policy) מגבילה.
מצב URL מתחבר לשירות של צד שלישי; הוא אינו התחברות לשרת MCP.
שרתים **אסור** להסתמך על מצב URL כדי לאמת משתמשים עבור עצמם.

### אימות מצב URL

ב- `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

צפו ל- `Ran 27 tests` ול- `OK`. הבדיקות משיבות בשם האדם באמצעות קריאות חוזרות מוזרקות
ומתפקדות כדפדפן באמצעות לקוח HTTP מקומי, כך שלא נפתח דפדפן
אמיתי.

| מה הוכח | בדיקות ב- `test_url_mode.py` אלא אם צוין אחרת |
| --- | --- |
| הצטרפות מקומית מרצון | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| יעד מדויק והסכמה | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| אין אחזור מוקדם | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| מתאם אטום | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| הסוד נשאר מחוץ ללקוח | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ניסיון חוזר לקבלת התוצאה; אין `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| טופס לעומת URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| סירוב מניב תוצאה ברורה שאינה הצלחה | `test_decline_discards_the_link_and_a_replay_starts_over` |
| אותו משתמש מתחיל ומשלים | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| לא ידוע `resultType` אינו תקף | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### תרגיל השוואת תאימות (Java)

העבירו את לקוח מצב ה-URL ל-API המודרני של Java SDK
(`io.modelcontextprotocol.modern`). תשובה לדוגמה נמצאת ב-
[לקוח מצב URL של Java](solution/java/README.md). זהו לקוח בלבד; הוא מתקשר
אל השרת של Python `url_server.py`.

1. פרסמו את `elicitation.url` ביכולות הלקוח של כל בקשה.
2. כאשר כלי מחזיר `input_required` עם בקשת מצב URL, הדפיסו את
   שם השרת, כתובת ה-URL המלאה והמארח, ולאחר מכן קראו `open`, `decline`, או
   `cancel`.
3. פתחו את כתובת ה-URL רק לאחר `open`, באמצעות `java.awt.Desktop.browse` או על ידי
   הדפסתה. אל תשלחו אליה בקשת HTTP מהלקוח.
4. נסו שוב את ה- `tools/call` המקורי עם מזהה בקשה חדש, אותם
   ארגומנטים, אותו `requestState`בדיוק, ו- `inputResponses.connect`.
5. דחו כל `resultType` שאינו `complete` או `input_required`.
6. הפנו אותו אל `url_server.py --http` ובדקו שהוא מדפיס אותן שורות
   `complete:` ו- `error: decline:` כמו לקוח Python.

בתשובה לדוגמה יש 4 בדיקות JUnit, ו- `parity_check.py` מופעלים 6 תרחישים
שמשווים שורה אחר שורה בין התמלילים של Java ושל Python. נותר פער אחד:
Java SDK 2.2.0 מקבל תוצאה ללא `resultType` בתור `complete`, אפילו משרת
2026-07-28, ובדיקת תאימות מתעדת זאת. פתיחת דפדפן אמיתי היא
**לא מאומתת**; הבדיקות האוטומטיות משתמשות ב- `--no-browser`.

## מה הדבר הזה מחליף

Elicitation משתמש בתבנית העדכנית של
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
הוא אינו הופך מטעני Sampling או Roots שהוצאו משימוש לממשקי API מומלצים.
ליצירת מודלים, השתמשו ב-
[לקוחות הישירים לספקים](../03-llm-client/README.md) או
[קראו למודל ישירות (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
להקשר, השתמשו ב- [ארגומנטים של מסמכים ברשימת ההיתרים](../17-stateless-core/README.md).
ראו [היכן שיעור 3.14 העביר את](../14-sampling/README.md) ואת
[הרישום שהוצא משימוש](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## מקורות

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ו- `src/mcp/server/mcpserver/tools/base.py`;
  [מדריך MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ו- `packages/server/src/server/requestStateCodec.ts`
  ([מקור](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ו- `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([מקור](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- מצב URL משתמש בסוגים המותקנים של `mcp==2.3.0` ה- `ElicitRequestURLParams` ו-
  `InputRequiredResult` (`mcp_types/_types.py`). יכולת הלקוח מגיעה מ-
  ה- `ClientSession` (`mcp/client/session.py`), שמצהיר על מצבי טופס ו-URL יחד בכל פעם שמוגדר
  ערך `elicitation_callback` .
- מפרט: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [בקשות מרובות הלוך ושוב (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` כללים](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ו- [יומן שינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

הרצות מתועדות ומגבלות מפורטות ב- [דוח ההעברה](../../working/mcp-2026-07-28-migration.md).
חזרו אל [מסלול הלמידה של המודול](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->