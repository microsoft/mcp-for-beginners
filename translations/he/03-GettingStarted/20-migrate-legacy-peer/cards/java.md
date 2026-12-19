# כרטיס מעבר Java

> השיעור הזה מיועד למפרט [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

השתמשו בכרטיס הזה כדי להעביר עמית MCP ב-Java מהגרסת 2025-11-25 אל
2026-07-28. הוא מכסה רק התאמה בתכונות הליבה ואינו כולל תרגילים להרחבות.

## בחירת הספרייה

- **ה-SDK הרשמי.** השתמשו ב-MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  ממשק ה-API של 2026-07-28 נמצא בחבילות `io.modelcontextprotocol.modern.server` (כניסה
  ונקודת `McpServer`) וגם `io.modelcontextprotocol.modern.client` (כניסה
  `McpClient`). החבילות הישנות `io.modelcontextprotocol.server` וגם
  `io.modelcontextprotocol.client` לא השתנו ועדיין תומכות
  בגרסאות ישנות יותר. בוחרים את הפרוטוקול באמצעות בחירת החבילה. ראו את
  [הערות הגרסה 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ואת
  [המדריך לשרת מודרני](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** בחרו במפורש בפרוטוקול המודרני. ללא ההגדרה
  שרת או חיבור נשארים בפרוטוקול הישן:
  - שרת: `spring.ai.mcp.server.protocol=MODERN`. ראו
    [MCP 2026-07-28 ("מודרניים") שרתים](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - לקוח: הגדירו את `protocol: MODERN` בכל
    `spring.ai.mcp.client.streamable-http.connections.<name>` נקודת כניסה. ראו
    [MCP 2026-07-28 ("מודרניים") חיבורים](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** אינו ה-SDK הרשמי של MCP. רשימת ה-
  [SDK](https://modelcontextprotocol.io/docs/sdk) מציינת את
  `modelcontextprotocol/java-sdk` עבור Java. דוגמה של LangChain4j אינה מוכיחה
  תאימות ל-2026-07-28.

## Stateless ישן אינו Stateless של יולי

שרת Stateless הישן של ה-SDK (`McpStatelessSyncServer` עם
`HttpServletStatelessServerTransport`) תומך בגרסת 2025-11-25 ובגרסאות קודמות
. הרצה שלו ללא Sessions אינה הופכת אותו לשרת 2026-07-28.
בהערות הגרסה 2.2.0 מצוין שהפרוטוקול החדש נמצא בחבילה משלו "כדי
להבדיל בין הפרוטוקול הזה, 'מודרני ו-stateless', לבין המימוש 'הישן וה-stateless'
".

## מה משתנה

- אין `initialize` לחיצת יד. השרת המודרני דוחה `initialize`
  עם שגיאת גרסה שאינה נתמכת. לקוחות שולחים קריאה ל- `server/discover`, או שולחים בקשת
  ישירות.
- כל בקשה נושאת את גרסת הפרוטוקול, יכולות הלקוח ופרטי הלקוח
  בתוך `_meta`. מעטפת חסרה גורמת לשגיאת Invalid Params (`-32602`), וגרסה
  שאינה נתמכת גורמת ל- `-32022`.
- אין `Mcp-Session-Id` כותרת. המצב נשמר במזהים שהשרת מנפיק
  ומקושרים למבצע הקריאה.
- לקוחות HTTP שולחים `Mcp-Method` וגם `Mcp-Name`, והשרת מאמת אותם
  מול גוף הבקשה (`-32020` במקרה של אי-התאמה).
- בקשות ביוזמת השרת מוחלפות בבקשות מרובות הלוך ושוב: השרת מחזיר תוצאה עם
  . Roots, `resultType: "input_required"`דגימה
  ורישום הם
  [מיושנים](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  ראו את
  [יומן השינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## רמות ותוספים

Java נמצא ברמה 2 ברשימת ה- [SDK](https://modelcontextprotocol.io/docs/sdk).
בדף [רמות ה-SDK](https://modelcontextprotocol.io/community/sdk-tiers) נכתב ש-
SDK ברמה 2 "מתוחזקים באופן פעיל ופועלים להשגת תמיכה מלאה במפרט". רמה
כלשהי אינה מבטיחה תמיכה בתוספים: באותו דף מצוין ש"תוספי פרוטוקול כגון Tasks
אינם נדרשים באף רמה". ב-Java SDK
2.2.0 מצוין ש-Tasks נמצאות תחת "עדיין לא נתמכות" עבור ה-
[שרת](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ושמצוינים בו "תוספים, כולל Tasks" עבור ה-
[לקוח](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
אל תטענו שכרטיס זה מעיד על תמיכה בתוספים ב-Java.

## הרצת בדיקת ההתאמה

ההסבה ל-Java של
[שיעור הליבה של Stateless](../../17-stateless-core/solution/java/README.md) מריצה
את אותן בדיקות שאינן תלויות בשפת תכנות כמו הפתרונות ב-Python, TypeScript ו-C# .
השתמשו ב-Temurin JDK 25.0.5.1+2, ב-Maven 3.9.x וב-Python 3.13.17. מתוך
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

צפו ל:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **בדיקת פרוטוקול:** `Ran 5 tests` וגם `OK`.
- **בדיקת Transcript:** `Ran 1 test` וגם `OK`. הבדיקה משחזרת את כל תשעת השלבים
  של תמליל התקשורת המשותף.

הבדיקות האלה מכסות גילוי, את המעטפת לכל בקשה ואת שגיאות הגרסה,
רמזים למטמון עם סדר כלים קבוע, ומזהה שמקושר למבצע הקריאה גם בין
שני עותקים. הן אינן מכסות בקשות מרובות הלוך ושוב,
`subscriptions/listen`, משאבים או תוספים כלשהם.

## הרצת התרגיל עם עמית ישן

התרגיל [לעמית Java ישן](../solution/java/README.md) מחבר את הלקוחות המודרניים והישנים של SDK 2.2.0
לאותם עמיתי Python קפואים שבהם משתמש הפתרון ב-Python, ובודק את התעבורה. השתמשו באותו JDK ובאותה גרסת Maven, וב-Python 3.10 או
גרסה מאוחרת יותר, בתור
גרסה `python`. מתוך
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

צפו `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. הבדיקות
הראו את הדברים הבאים לגבי SDK 2.2.0:

- **אין מעבר אוטומטי לגרסה ישנה.** הלקוח המודרני לעולם אינו שולח
  `initialize`, והלקוח הישן תמיד שולח אותו. בחירת החבילה היא
  בחירת התקופה, ולכן הפתרון עובר לגרסה ישנה רק אם בוחרים בכך במפורש.
- **הלקוח המודרני אינו מבצע בדיקה מקדימה בעצמו.** קראו ל- `discover()` תחילה.
  בלעדיו, בקשת `tools/call` לעמית מגרסת 2025-11-25 מצליחה בלי שגיאה,
  מכיוון שהלקוח מתייחס ל- `resultType` חסר כאילו הושלם. רק מעקב
  תופס זאת.
- **הלקוח המודרני אינו מאמת את `structuredContent`** מול ה-
  `outputSchema`. הפתרון מבצע אימות באמצעות ה-
  `JsonSchemaValidator`של ה-SDK. הלקוח הישן מבצע אימות רק כשקוראים ל-
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 ו-403 מתקבלים כ- `McpHttpStatusException`** עם הסטטוס,
  הכותרות וגוף הבקשה, כך שה- `WWW-Authenticate` challenge נשמר. ה-
  הפתרון לעולם אינו שולח `initialize` אחריהם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->