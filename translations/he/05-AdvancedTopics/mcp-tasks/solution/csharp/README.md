# משימות ב־C# (.NET)

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הגרסה הזו משתמשת בחבילה הרשמית
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
במקום לכתוב את ההרחבה ידנית. קראו תחילה את
[סקירת השיעור](../../README.md) תחילה. פתרון ה- [Python](../python/README.md)
הוא המעבדה המלאה. הדוגמה הזו מצומצמת יותר. היא מדגימה הפעלה מפורשת, את מזהה
המשימה, polling, ביטול, וכיצד לקשור כל משימה למתקשר ש
יצר אותה.

## דרישות קדם

| כלי או חבילה | גרסה |
| --- | --- |
| ערכת הפיתוח של ‎.NET | 10.0.404 (יעד `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks היא הרחבה, ולכן היא מופצת בחבילה נפרדת. חבילת הליבה
`ModelContextProtocol` אינה כוללת אותה.

## קבצים

| קובץ | תפקיד |
| --- | --- |
| `TasksReport.csproj` | הפרויקט והגרסאות המוגדרות בחבילות שלו. |
| `ReportTools.cs` | הכלי האיטי `generate_report` הזה. הוא לא מכיר משימות. |
| `OwnedTaskStore.cs` | מעטפת `IMcpTaskStore` שקושרת כל משימה למתקשר שיצר אותה. |
| `Program.cs` | שרת stdio. `AddReportServer` רושם את הכלי ומפעיל את `WithTasks(store)`. |
| `SelfTest.cs` | חמש בדיקות קבלה מול ה-SDK האמיתי, המורצות באמצעות `--self-test`. |

## הרצת הבדיקה העצמית

בתיקייה הזו:

```powershell
dotnet run -- --self-test
```

קוד היציאה הוא `0` רק אם כל הבדיקות עוברות. כך אמור להיראות הפלט. מזהי המשימות
משתנים בכל הרצה.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ארבע הבדיקות הראשונות מחברות בין שני מתקשרים, Alice ו-Bob, באמצעות זרמי
זיכרון. לכל מתקשר יש מופע שרת משלו, אך שניהם חולקים מאגר משימות אחד,
כמו שני משתמשים מחוברים בפריסה אחת. בבדיקה האחרונה התוכנית מופעלת כשרת
stdio בתהליך צאצא.

כל לקוח ננעל על גרסת `McpClientOptions.ProtocolVersion` מול `2026-07-28`, ולכן שרת
שמדבר רק במהדורה ישנה יותר נכשל בהרצה. הוא לא חוזר
לגרסה ישנה יותר.

## הרצת השרת

בלי `--self-test`, התוכנית היא שרת MCP מסוג stdio. כוונו אליה מארח MCP
כך:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

היומנים נשלחים אל stderr, מכיוון ש-stdout משמש להודעות JSON-RPC.

## איך זה עובד

השרת מפעיל את ההרחבה פעם אחת:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` מפרסם את `io.modelcontextprotocol/tasks` ההרחבה וגם
מטפל ב־ `tasks/get`, `tasks/update`וגם ב־ `tasks/cancel`. כברירת מחדל, כל כלי
יכול לפעול כמשימה. קריאה הופכת למשימה רק כשהבקשה מבקשת זאת במפורש:

- `CallToolAsync` אינו מבקש הפעלה כמשימה, ולכן התוצאה מוחזרת כחלק מהתגובה יחד עם
  `resultType: "complete"`.
- `CallToolAsTaskAsync` מוסיף את ההרחבה לבקשה. השרת מחזיר
  תשובה מסוג `CreateTaskResult` עם `resultType: "task"`, מזהה משימה ומרווח זמן ל-polling, ואז
  מריץ את הכלי ברקע.
- `GetTaskAsync(taskId)` מחזיר `working` עד שהמשימה מגיעה למצב
  `completed`, `failed`או `cancelled`. יש להמתין `PollIntervalMs` בין קריאות.
- `CancelTaskAsync(taskId)` רק מציין שרוצים לעצור את המשימה. יש להמשיך
  לעקוב כדי לראות את המצב הסופי. משימה שכבר הסתיימה שומרת על
  המצב שלה.

## קשירת משימות למתקשר

`InMemoryMcpTaskStore` לא עוקב אחרי מי שיצר משימה. כשלעצמו, כל
לקוח שמגלה מזהה משימה יכול לקרוא את המשימה או לבטל אותה. `OwnedTaskStore`
עוטף את המאגר המשותף פעם אחת לכל מתקשר:

- `CreateTaskAsync` רושם את המתקשר כבעלים.
- `GetTaskAsync` מחזיר `null` עבור משימה של מתקשר אחר. ה-SDK משיב לאחר מכן
  ב־ `-32602 Unknown task`, אותה שגיאה שמוחזרת עבור מזהה חסר, כך ש
  איש לא יכול לבדוק אם קיימים מזהי משימות של מתקשרים אחרים.
- `SetCancelledAsync` וגם `ResolveInputRequestsAsync` זורקים את אותה שגיאה
  עבור משימה של מתקשר אחר.

סירוב הביטול חייב **לזרוק שגיאה**. ב-SDK 2.4.1, ה- `tasks/cancel` מטפל
מתעלם מ- `bool` ש `SetCancelledAsync` מחזיר. לאחר מכן הוא מבטל את
העבודה שעדיין מתבצעת, אם היא מתבצעת באותו מופע שרת, ותמיד
מאשר את הבקשה. בדיקת `different caller denied` נכשלת אם המאגר מתעלם מ-
המתקשר או מחזיר `false` במקום לזרוק שגיאה.

## מגבלות

- **מאגר בזיכרון.** משימות אינן נשמרות לאחר הפעלה מחדש. פתרון ה-
  [Python](../python/README.md) מדגים מאגר SQLite עמיד, ש
  ממשיך משימה בתהליך חדש.
- **זהות המתקשר היא מחרוזת קבועה.** ל-stdio יש משתמש מקומי אחד, ולכן ה
  שרת משתמש ב- `local:stdio`. ב-HTTP, יש לגזור את המתקשר מהישות המאומתת. הקישור הזה ל-HTTP הוא
  לא מאומת **הדוגמה הזו**: אינה מיישמת אותו ואינה בודקת אותו.
  שדרגו את שתי החבילות יחד
- **2.4.1 תלויה בדיוק בגרסה.** `ModelContextProtocol.Extensions.Tasks`
  זו, לכן יש לנעול את `ModelContextProtocol` 2.4.1 (`[2.4.1]`)שתיהן לאותה גרסה. קראו את
  לפני השדרוג.
  [הערות הגרסה](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  לפני השדרוג.
- **שדרגו את הלקוחות תחילה.** החל מגרסה 2.4.1, תוצאות Tasks כוללות תמיד את
  `ttlMs`, ואורך חיים בלתי מוגבל נשלח כ- `"ttlMs": null`. לקוחות Tasks
  בגרסה 2.4.0 אינם יכולים לקרוא זאת. השרת הזה מגדיר את `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ל-15 דקות, ולכן הוא שולח מספר. `DefaultTimeToLive` משך החיים

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->