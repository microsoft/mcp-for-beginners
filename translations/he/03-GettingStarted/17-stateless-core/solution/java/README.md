# ליבה חסרת מצב עם Java

> השיעור הזה תואם למפרט [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על גילוי, מטא-נתונים לכל בקשה, מזהים מפורשים והרשאה
באמצעות ה-SDK הרשמי של MCP ל-Java. קראו את
[השיעור ואת האזהרה לגבי זהות מקומית בלבד](../../README.md) לפני הפעלת מצב HTTP
.

הפורט הזה משתמש רק ב-API המודרני של ה-SDK, `io.modelcontextprotocol.modern`. הוא
אינו משתמש ב- `io.modelcontextprotocol.server` הישנים או בחבילות
`io.modelcontextprotocol.client` או ב-Spring. הוא מתנהג כמו הפתרונות של Python,
TypeScript ו-C# ועובר את אותן בדיקות שאינן תלויות בשפה.

## דרישות קדם והגדרה

השתמשו ב-Eclipse Temurin JDK 25.0.5.1+2, ב-Apache Maven 3.9.x וב-Python 3.13.17 עבור
מריצי הבדיקות של הספרייה הסטנדרטית. בתיקייה הזו:

```powershell
mvn -B -ntp clean verify
```

הפקודה מקמפלת באמצעות `--release 25`, מריצה שלוש בדיקות JUnit ובונה שני קובצי JAR
ניתנים להרצה: `target\server.jar` ו- `target\client.jar`. הקומפילציה מתייחסת אל
אזהרות כשגיאות.

הגרסאות המקובעות הן:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` בתוספת מיפוי JSON של Jackson 3
  למיפוי).
- `tomcat-embed-core` 11.0.29, מכולת ה-servlet שמריצה את ה-SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, שרושמת ל-stderr כדי ש-STDIO יישאר נקי.
- JUnit 6.1.3.

ה-SDK עצמו כולל את `reactor-core` 3.9.0-RC1, שהיא הגרסה ש-
`mcp-core` 2.2.0 מצהיר עליה. הדוגמה הזו אינה גוברת עליה.

קובצי המקור נמצאים ב- `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` יש את שני הכלים ואת מאגר הסלים המשותף:
  מזהים שהשרת מנפיק ומשייך למתקשר, תפוגה לאחר 300 שניות, ומגבלה של
  100 סלים.
- `StatelessServer.java` מריץ SDK אחד `McpServer` ב-STDIO, או באמצעות `--http`
  מריץ שתי שכפולות של Tomcat מאחורי שער.
- `LocalBoundary.java` הוא מסנן servlet שבודק Origin, Host ו-
  אסימוני ההדרכה. הוא מעביר את המתקשר ל-SDK דרך הקשר
  התעבורה.
- `Gateway.java` הוא שער HTTP בשיטת round-robin שמוסיף `X-Replica` כותרת
  לכל תגובה.
- `StatelessClient.java` הוא לקוח ה-SDK: גילוי, בדיקת גרסה לא נתמכת,
  רמזים למטמון ומזהה שממשיך לפעול בשכפולה אחרת.

## הרצה

```powershell
java -jar target\client.jar
```

הלקוח מפעיל את `target\server.jar` באמצעות STDIO ומדפיס:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

הלקוח מקבע את גרסת הפרוטוקול ומבצע גילוי אמיתי, ללא נסיגה לתאימות
לאחור.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
java -jar target\server.jar --http
```

הוא מדפיס `{"url":"http://127.0.0.1:8017/mcp"}`. השתמשו ב- `--port 0` כדי לבחור
יציאה פנויה. בטרמינל אחר:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

צפו ל- `Created on A; continued on B` (או `B` ולאחר מכן `A`) וגם
`Documents: guide`. עצרו את השרת באמצעות Ctrl+C.

## אימות

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

צפו ל:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **בדיקת פרוטוקול:** חמש בדיקות שעברו.
- **בדיקת תמליל:** בדיקה אחת שעברה ומשחזרת את כל תשעת השלבים של
  תמליל התקשורת המשותף.
- **מפקח:** שני כלים רשומים, לפי הסדר: `create_basket` ואז
  `add_document`.

הבדיקות מפעילות ועוצרות שרתים משלהן. המקור של ה-API ומגבלות הראיות
מפורטים ב- [שיעור](../../README.md#inspector-and-source-provenance).

## מה ה-SDK של Java עושה ומה הוא לא עושה כאן

ה-SDK מטפל בליבת הפרוטוקול. בדוגמה הזו הוא משמש עבור:

- `server/discover` והמעטפת לכל בקשה. `_meta` בקשה ללא
  `_meta` מקבלת Invalid Params (`-32602`). גרסה לא נתמכת מקבלת
  `-32022`, ובו מפורטות הגרסאות הנתמכות `data.supported`.
- רמזים למטמון. `ToolsFeature.ofSync` ברירת המחדל היא `tools/list` ל- `ttlMs=0` ו-
  `cacheScope=private`. המאגר מחזיר את הכלים בסדר קבוע.
- בדיקה שה- `Mcp-Method` ו- `Mcp-Name` כותרות תואמות לגוף הבקשה, עם
  `-32020` במקרה של אי-התאמה.
- אימות ארגומנטים של כלים ותוצאות מובנות מול סכמות הקלט
  והפלט שלהם.
- בדיקות כותרת Host באמצעות `DefaultServerTransportSecurityValidator`.
- ב-HTTP אין כותרת session. כל בקשה מטופלת בנפרד, ולכן
  השער יכול לנתב אותה לכל אחת משתי השכפולות.

הדוגמה מוסיפה כמה דברים בעצמה, ויש גם חלקים שאינם ממומשים:

- **אימות Origin.** השיעור מקבל רק `http` Origins עבור
  `localhost` או `127.0.0.1`; Origins ריקים וכאלה שאינם מקומיים מקבלים 403.
- **זהות המתקשר.** המיפוי מאסימון bearer למתקשר הוא קוד לדוגמה ו-
  מקבל רק את שני אסימוני ההדרכה המקומיים המתועדים. ה-SDK מספק את
  `contextExtractor` ה-hook שמעביר את המתקשר לכלים. ב-STDIO אין
  כותרות, ולכן המתקשר הוא `local-process`.
- **בדיקת גרסה לא נתמכת.** לקוח ה-SDK שולח תמיד את גרסת הפרוטוקול שלו. הלקוח בונה את
  מעטפת הבקשה `1900-01-01` באופן ידני ו-
  שולח אותה באמצעות מתודת ה- `exchange` של תעבורת ה-SDK.
- **שכפולות ושער.** שתי השכפולות פועלות באותו JVM ומשתפות את מאגר הסלים
  ואת המפתח שאוטם את מצב הבקשה הרב-שלבי. מערך של
  תהליכים נפרדים יצריך מסד נתונים ומפתח משותף מוגדר. ה-
  שער הוא קוד לדוגמה, ולא חלק מה-SDK.
- **לא נבדק.** בקשות רב-שלביות (`input_required`),
  `subscriptions/listen`, ומשאבים נתמכים על ידי ה-SDK אך אינם בשימוש
  בשיעור הזה, ולכן הבדיקות אינן בודקות אותם.
- **לא נתמך.** הרחבת Tasks אינה נתמכת ב-Java SDK 2.2.0
  ([שרת](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [לקוח](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  הדוגמה הזו אינה טוענת לתמיכה בהרחבות.
- **יציבות ה-API.** ה-API המודרני עשוי להשתנות במהדורות משניות עד לגרסה 3.0.
- **ספריות עבודה זמניות.** Tomcat יוצר ספריות עבודה זמניות ריקות תחת
  `%TEMP%\mcp-for-beginners-17-java`. אפשר למחוק אותן לאחר הרצה.

## ההבדלים בעקבות המעבר

אלה השינויים ביחס לשרת Java שנכתב עבור גרסת 2025-11-25.
מקורות:
[הערות המהדורה של Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[שרת MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[לקוח MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
וכן [יומן השינויים של המפרט](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
לשינויים ב-API בתוך סדרת 2.x, ראו את
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **בחירת ה-API.** שרת מתקופת 2025-11-25 משתמש ב-API הישן
  `io.modelcontextprotocol.server.McpServer`. השרת הזה משתמש ב-
  `io.modelcontextprotocol.modern.server.McpServer`. את הפרוטוקול בוחרים על ידי
  בחירת החבילה; שום דבר אינו מתחלף אוטומטית.
- **לחיצת יד.** ה- `initialize` וה- `notifications/initialized` הוחלפו. לחיצת היד
  אינה קיימת עוד. השרת המודרני דוחה `initialize` עם שגיאת גרסה לא נתמכת. לקוחות קוראים ל-
  , או שולחים בקשה ישירות. `server/discover`יכולות וגרסה
- **יכולות וגרסה.** אלה נוהלו במשא ומתן פעם אחת בכל חיבור. כעת
  כל בקשה כוללת אותן ב- `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, וב-
  `clientInfo`).
- **מושבים.** אין עוד `Mcp-Session-Id` כותרת ואין מצב לפי מושב.
  השרת אינו שולח כותרת session. המצב נשמר במזהים שהשרת מנפיק
  ומשייך למתקשר.
- **כותרות HTTP.** לקוחות שולחים `Mcp-Method` ו- `Mcp-Name`, והשרת
  בודק אותם מול גוף הבקשה.
- **קטלוגים.** מפרטים שנרשמו בשרת מוחלפים ב-
  מאגרים שאתם מממשים, כגון `McpSyncToolRepository`, עם רמזים
  למטמון.
- **בקשות מהשרת ללקוח.** דגימה, בקשת הבהרה, roots ו-ping
  מוחלפים בתוצאות `input_required` . roots, דגימה ורישום ביומן הוצאו משימוש.
  האפשרות הישנה לחוסר מצב

האפשרות הישנה לחוסר מצב (`McpStatelessSyncServer` עם
`HttpServletStatelessServerTransport`) אינה פרוטוקול 2026-07-28. היא עדיין
מדברת בפרוטוקול 2025-11-25 ובגרסאות קודמות. בהערות המהדורה של 2.2.0 נכתב שהחבילה המודרנית
קיימת "כדי להבחין בין הפרוטוקול ה'מודרני וחסר המצב' הזה לבין
המימוש ה'ישן וחסר המצב'". אם אתם משתמשים ב-Spring AI 2.1.0, בחרו את
`MODERN` המצב במפורש; ברירת מחדל ישנה אינה הופכת שרת לתואם ל-
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->