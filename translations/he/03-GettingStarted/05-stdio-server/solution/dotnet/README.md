# שרת MCP מסוג stdio — פתרון ‎.NET

השיעור הזה מיועד ל־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) עם ה־C הרשמי# SDK 2.4.1.

## סקירה כללית

הפתרון הזה מתקשר באמצעות קלט ופלט סטנדרטיים, במקום לפתוח מאזין HTTP. ה־SDK מממש גילוי, מטא־נתונים של גרסה ויכולות לכל בקשה, וכן שדות `resultType` .

## מה תלמדו

להפעיל שרת stdio ולבדוק את ארבעת הכלים שלו.

## דרישות מוקדמות

- [‎.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (סביבת זמן ריצה 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) עבור Inspector 2.18.0
- הבנה בסיסית של הזרקת תלויות ב־‎.NET
- עיינו בשיעור [stdio](../../README.md).

## הוראות התקנה

הריצו את הפקודות האלה מהתיקייה הזאת.

### שלב 1: שחזור התלויות

```bash
dotnet restore
```

### שלב 2: בניית הפרויקט

```bash
dotnet build
```

## הפעלת השרת

שרת ה־stdio פועל באופן שונה מהשרת הישן שהתבסס על HTTP. במקום להפעיל שרת אינטרנט, הוא מתקשר באמצעות stdin/ו־stdout:

```bash
dotnet run
```

**חשוב**: נראה שהשרת נתקע — זה תקין! הוא ממתין להודעות JSON-RPC מ־stdin.
השרת כותב ל־stderr את השמות והמספרים שנמסרו לו. השתמשו בדוגמאות שאינן
מכילות מידע רגיש, ובדקו את היומנים לפני שיתוף שלהם.

## בדיקת השרת

לבדיקות אוטומטיות, פעלו לפי [הוראות הבדיקה של ‎.NET](../../../tests/dotnet/README.md) מתוך שיבוט מלא של המאגר. הן מקבעות את גרסת הפרוטוקול `2026-07-28` ובודקות גילוי ואת כל ארבעת הכלים.

### שיטה 1: שימוש ב־MCP Inspector (מומלץ)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

פעולה זו תבצע את הדברים הבאים:
1. תפעיל את השרת כתהליך משנה
2. תפתח ממשק אינטרנט לבדיקות
3. תאפשר לכם לבדוק את כל כלי השרת באופן אינטראקטיבי

### שיטה 2: בדיקה ישירה משורת הפקודה

הציגו את רשימת הכלים בלי לפתוח את ממשק המשתמש האינטראקטיבי:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

אם מאגר npm שלכם אינו מכיל את גרסת Inspector המקובעת,
[הוראות הבדיקה של ‎.NET](../../../tests/dotnet/README.md) מסבירות כיצד
לבנות אותו מקוד המקור. השאירו את `--protocol-era modern` כדי להימנע מברירת המחדל הישנה
של ה־CLI.

### כלים זמינים

השרת מספק את הכלים הבאים:

- **add_numbers(a, b)**: חיבור שני מספרים
- **multiply_numbers(a, b)**: כפל שני מספרים
- **get_greeting(name)**: יצירת ברכה אישית
- **get_server_info()**: קבלת מידע על השרת

מתודות ה־C# נקראות `AddNumbers`, `MultiplyNumbers`, וכן הלאה; ה־MCP C# SDK מפרסם אותן ב־ snake_case, לכן השתמשו בשמות האלה בעת קריאה לכלים.

### בדיקה באמצעות Claude Desktop

כדי להשתמש בשרת הזה עם Claude Desktop, הוסיפו את התצורה הזאת אל `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

בנו תחילה את הפרויקט והשתמשו בנתיב המוחלט לקובץ ה־DLL שעבר קומפילציה, כי Claude
Desktop אינו מפעיל את השרת מהתיקייה הזאת. כך גם נשמר פלט הבנייה
מחוץ לזרם פרוטוקול ה־stdio.

## מבנה הפרויקט

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## בחירת תעבורה

יישום המסוף הזה משתמש ב־ `Host.CreateApplicationBuilder()` וב־ `WithStdioServerTransport()`. עבור שירות רשת, השתמשו בדוגמה הנפרדת של [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), שמשתמשת ב־ASP.NET Core וב־ `app.MapMcp()`.

**הערה לגבי הגרסה הישנה:** ‏HTTP+SSE הוצא משימוש. ‏Streamable HTTP עדיין נתמך; זו אינה אותה תעבורה כמו גישת HTTP+SSE שהוצאה משימוש.

## תכונות פיתוח

- **הזרקת תלויות**: תמיכה מלאה ב־DI עבור שירותים ורישום ליומן
- **רישום מובנה ליומן**: רישום תקין ל־stderr באמצעות `ILogger<T>`
- **מאפייני כלים**: הגדרת כלים ברורה באמצעות `[McpServerTool]` מאפיינים
- **תמיכה אסינכרונית**: כל הכלים תומכים בפעולות אסינכרוניות
- **טיפול בשגיאות**: טיפול בשגיאות ורישום ליומן בצורה מסודרת

## עצות לפיתוח

- השתמשו ב־ `ILogger` לרישום ליומן (לעולם אל תכתבו ישירות ל־stdout)
- בנו באמצעות `dotnet build` לפני הבדיקה
- בדקו באמצעות Inspector לצורך ניפוי שגיאות חזותי
- כל הרישום ליומן מתבצע ב־stderr: `Program.cs` מגדיר את `LogToStandardErrorThreshold = LogLevel.Trace` במתעד של המסוף, שיעד ברירת המחדל שלו הוא stdout
- השרת מטפל באותות כיבוי בצורה מסודרת

הפתרון הזה מדגים תעבורת stdio באמצעות ‎.NET ומפרט MCP
העדכני.

## פתרון בעיות

אם Inspector אינו מצליח להפעיל את השרת, בדקו שהפעולה `dotnet build` הסתיימה וש־
קובץ ה־DLL שעבר קומפילציה קיים בנתיב שמופיע למעלה.

## בדקו את הבנתכם

מדוע יש לכתוב את יומני השרת ל־stderr? ‏stdout נושא את הודעות MCP אל הלקוח.

## סיכום

השרת מטפל בקריאות לכלים באמצעות stdio בלי לפתוח יציאת HTTP.

## השלב הבא

המשיכו אל [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->