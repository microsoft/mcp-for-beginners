# בדיקת דוגמאות ‎.NET‎ באופן מקומי

השיעור הזה מיועד ל־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
הוא משתמש ב־C הרשמי# SDK 2.4.1.

## מה תלמדו

השתמשו בחומר העזר האופציונלי הזה, ברמת ביניים, יחד עם
[בדיקה וניפוי שגיאות](../../08-testing/README.md).
הוא נכלל בהערכת הזמן של 45–90 דקות לשיעור הזה, לא כולל התקנה.
תבנו את הדוגמאות, תריצו בדיקה מקומית אחת על פני חמישה שרתים ותבחינו בין
תוצאת כלי לבין בדיקה של מודל פעיל.

## דרישות מוקדמות

השלימו את [השרת הראשון ב־.NET](../../01-first-server/solution/dotnet/README.md).
לרענון בנושא לקוחות, כלים ותעבורות, עיינו ב־
[מושגי יסוד](../../../01-CoreConcepts/README.md).
השתמשו בשכפול מלא של המאגר, ב־PowerShell 7 וב־
[‎.NET 10 SDK 10.0.404‎](https://dotnet.microsoft.com/download/dotnet/10.0)
(זמן ריצה 10.0.15). זמן הריצה לבדו אינו מספיק לבניית הדוגמאות.

אם ה־SDK אינו נמצא ב־ `PATH`, הגדירו את `DOTNET_HOST_PATH` לנתיב אל `dotnet`
קובץ ההפעלה שלו ואת `DOTNET_ROOT` לספריית ההתקנה שלו.

## איך הבדיקה פועלת

בדיקת *עשן* בודקת כמה פעולות חיוניות מקצה לקצה. הבדיקה הזו מפעילה את
קובצי ה־DLL של גרסת Debug שעברו הידור (קובצי DLL), מגלה את היכולות של כל שרת ו־
מפעילה את הכלים שלו. תחליף מקומי משיב לבקשת המודל; אין צורך בפרטי גישה ל־Cloud
.

## בנייה והפעלה

### שלב 1: בניית הדוגמאות

מתיקיית השורש של המאגר, הריצו את בלוק PowerShell הזה:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### שלב 2: הרצת בדיקת העשן

באותו חלון מסוף, הריצו:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

שתי השורות האחרונות של הרצה מוצלחת הן:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

אם PowerShell אינו מצליח למצוא SDK, הריצו את `& $dotnet --list-sdks` וחפשו את
`10.0.404`. אם חסר קובץ DLL, הריצו שוב את שלב 1 מתיקיית השורש של המאגר:
המריץ מחפש את `bin/Debug/net10.0`, ולא גרסת Release.

## מה הבדיקות מכסות

הלקוח מבקש את `2026-07-28` מבלי לחזור לגרסה ישנה יותר.
הוא משתמש ב־ `server/discover` כדי לגלות במה תומך כל שרת, `tools/list`
כדי להציג את רשימת הכלים שלו, ו־ `tools/call` כדי להפעיל כל אחד מהם. הבדיקות בודקות גם את
סוגי התוצאות, פרטי המטמון, סדר עקבי ואת השגיאה עבור גרסה לא נתמכת
שגיאת גרסה (`-32022`). בקשות HTTP כוללות את פרטי הניתוב שלהן;
הן אינן זקוקות ללחיצת יד ישנה לאתחול או לכותרת הפעלה.

בדיקות יחידה לחשבון בודקות ישירות את המחשבון, לרבות מספרים ראשוניים
וחלוקה באפס. הלקוח הבסיסי חייב להדפיס `Result: Sum 4`. עבור לקוח
המודל, התחליף מבקש להפעיל את `add`; ללא אישור אינטראקטיבי
הלקוח דוחה את הקריאה לפני שליחתה לשרת MCP.

המריץ גם מהדר את הקובץ `02-client/client_example_csharp.cs`
האמיתי בפרויקט זמני ומפעיל אותו מול שרת stdio אמיתי.

שלוש בדיקות חוזה מקבעות התנהגות של ה־SDK ששדרוג גרסה עלול לשנות.
כל אחת מפעילה שרת ולקוח בתוך התהליך וקוראת את ה־JSON שעובר ברשת:

- **קיבוע פרוטוקול.** לקוח עם `McpClientOptions.ProtocolVersion` שמוגדר ל־
  `2026-07-28` שולח את הגרסה הזו בכל בקשה, בשדה `_meta`. מול שרת
  שתומך רק ב־ `2025-11-25`, הוא נכשל במקום לחזור לגרסה
  `initialize`.
- **פלט מובנה שניתן לאיפוס לערך ריק.** חבר `null` שהסכימה של פלט הכלי מחייבת נכתב כ־
  ‎null‎ `null`, ותוצאה סקלרית `null` מתקבלת. סכימה שאינה מתירה
  ‎null‎ `null` דוחה אותה.
- **תוכן עם הערות.** תוכן `annotations` (קהל יעד ורמת עדיפות) וגם
  קישור למשאב `icons` עוברים הלוך ושוב. תפקיד קהל יעד לא מוכר נדחה.

בדיקות הערכים הריקים והתוכן עם ההערות נכשלות ב־C# SDK 2.4.0, שהפסיק לכלול חברים
נדרשים `null` והחזיר `-32603` עבור תוכן עם הערות. גרסה
2.4.1 תיקנה את שתיהן.

השרתים האלה מצהירים על כלים, ולא על משאבים או הנחיות. חבילת הבדיקות אינה
בודקת קריאות פעילות ל־Cloud, את Docker, פריסה, עורכים אינטראקטיביים או פרסום
בקומפילציה מקדימה (בנייה של קובץ הפעלה עצמאי).
אין צורך בפרטי גישה או בשירותים בתשלום.

## בדיקות Inspector CLI

כדי לבדוק בעצמכם תוצאה מסוימת, השתמשו ב־Node.js 26.14.0 LTS וב־
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
השלב האופציונלי הזה נפרד מבדיקות ה־SDK.

העבירו את `--protocol-era modern` כדי לבדוק את הפרוטוקול של השיעור הזה. הפעילו קובץ
DLL שעבר הידור, במקום את `dotnet run` כדי שפלט הבנייה לא יופיע
בחיבור. אם ב־registry שלכם אין את גרסת Inspector המקובעת, השתמשו במהדורת המקור התואמת במקום בגרסה ישנה יותר.
בגרסה ישנה יותר.

פעלו לפי [המדריך לבניית Inspector מקוד המקור](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
עד לבדיקת הגרסה. באותו חלון PowerShell, `$inspector` מכיל את
הנתיב המוחלט של קובץ ה־CLI שנבנה. חזרו לתיקיית השורש של המאגר הזה,
ואז הציגו את רשימת הכלים של השרת הראשון והפעילו את `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

הרשימה מכילה את `add`; הקריאה מחזירה טקסט `Sum 6`. עבור HTTP, הפעילו תחילה את דוגמת
HTTP והחליפו את ארגומנטים של קובץ ההפעלה וה־DLL ב־
`http://127.0.0.1:3001/mcp --transport http`. השתמשו בשם הכלי `add_numbers`;
הטקסט בתוצאה שלו הוא `6`. פלט ה־JSON של ה־CLI עוטף את נתוני הכלי בתוך `result`.
הפקודות האלה אינן בודקות את ממשק Inspector האינטראקטיבי.

## סריקת תלויות מקוריות

כדי לבדוק את הפרויקטים ואת החבילות שבהן הם תלויים, השתמשו באותו חלון
PowerShell כמו בשלב 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

קראו גם את פלט הסורק וגם את קוד היציאה שלו. גם פקודה שהסתיימה בהצלחה יכולה
עדיין לדווח על חבילות פגיעות; מקור ייעוץ שאינו זמין אינו מעיד על סריקה
נקייה.

## בדקו את הבנתכם

למה קריאת המודל המדומה אינה מפעילה את הכלי? הבדיקה רצה ללא
אישור אינטראקטיבי, ולכן הלקוח דוחה את הקריאה המוצעת.

## סיכום והשלב הבא

הבדיקות המקומיות מחברות לקוח אמיתי לדוגמאות בלי לקרוא למודל פעיל. חזרו אל
בדיקה וניפוי שגיאות [בדיקה וניפוי שגיאות](../../08-testing/README.md) כדי
לבחור בדיקה עבור השרת שלכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->