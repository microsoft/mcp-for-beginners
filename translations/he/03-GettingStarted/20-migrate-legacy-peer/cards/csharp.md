# C# כרטיס הגירה

> השיעור הזה מיועד לעמית [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

השתמשו בכרטיס הזה כדי להעביר עמית# של MCP מגרסת 2025-11-25 אל
2026-07-28 עם# גרסה 2.4.1 של ה-SDK. הוא מכסה את תיקון
מגרסה 2.4.0 ל-2.4.1, HTTP חסר מצב, לקוחות שמתחילים בגילוי, ממשקי API שהוצאו משימוש, והמקום שבו נמצאת הרחבת
Tasks.

## בחירת הספרייה

- **ה-SDK הרשמי.** השתמשו ב-C# SDK 2.4.1 ב-.NET SDK 10.0.404 (זמן הריצה 10.0.15),
  המכוון ל `net10.0`. C# נכלל ברמה 1 ברשימת ה-
  [SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: אירוח, הזרקת תלות ו-stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: שרתי Streamable HTTP
    (`WithHttpTransport` וגם `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 מגיע דרך שתי החבילות.
- **חבילה אחת, שתי הגרסאות.** בניגוד ל-Java, אין חבילת "מודרנית" נפרדת. בוחרים את הגרסה באמצעות
  בשרת ובאמצעות `ProtocolVersion` באפשרויות
  של הלקוח.

## מגרסה 2.4.0 ל-2.4.1

[גרסה 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
הופצה ב-2026-12-04. זהו תיקון בסריאליזציה, לא שינוי בפרוטוקול. תצוגת
[ההשוואה](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
אינה נוגעת לקוד הגילוי או המשא ומתן של הלקוח. שלושת השינויים:

- **תוכן עם הערות
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  בגרסה 2.4.0, תוכן עם `annotations` וקישורי משאבים עם `icons`
  לא עברו סריאליזציה. הלקוח קיבל `-32603` "אירעה שגיאה." גרסה 2.4.1
  מתקנת זאת.
- **מאפיינים בעלי ערך null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  אפשרויות הסריאליזציה המוגדרות כברירת מחדל כותבות כעת `null` מאפיינים שהוגדרו על ידי המשתמש,
  ב- `structuredContent` וגם בארגומנטים של כלים שלקוחות שולחים. סוגי
  הפרוטוקול עדיין משמיטים איברים שערכם null. שרת Tasks כותב כעת תמיד `ttlMs`
  (`null` פירושו ללא הגבלה), ולקוח Tasks מגרסה 2.4.0 אינו יכול לקרוא את
  `"ttlMs": null`. שדרגו תחילה את לקוחות Tasks, או הקצו למאגר ערך
  `DefaultTimeToLive`.
- **מדיה של דגימה
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  נתוני תמונה ושמע בדגימה אינם מקודדים עוד ב-base64 פעמיים.

אף אחד מהשינויים האלה אינו משפיע על הקריאות שהדוגמאות בשיעור מבצעות. כל דוגמת C# הדוגמה
שנבנתה עם `0 Warning(s)` וגם `0 Error(s)` ועברה את חבילת הבדיקות שלה בשתי
הגרסאות. בדיקות החוזה שב-
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) מוכיחות את שני ה-
תיקונים. בגרסה 2.4.0 הן נכשלות מהסיבה הנכונה:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## שרת: HTTP חסר מצב הוא ברירת המחדל

`HttpServerTransportOptions.SessionMode` מוגדר כברירת מחדל ל-
`HttpServerSessionMode.Stateless` החל מ-2026-07-28 (SEP-2567). `Stateless` הוא
מאפיין נוחות מעל `SessionMode`: `Stateless = true` בוחר
`HttpServerSessionMode.Stateless`. דוגמאות השיעור מגדירות אותו במפורש כדי שה-
כוונה תהיה ברורה:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | בקשות 2026-07-28 | `initialize` לקוחות |
| --- | --- | --- |
| `Stateless` (ברירת מחדל) | מוגש לכל בקשה. אין `Mcp-Session-Id`; ‏GET, ‏DELETE ו- `/sse` מושבתים. | אין הפעלה; כל בקשה עומדת בפני עצמה. |
| `Stateful` | נדחה עם `-32022`, ולכן לקוח התומך בשני הנתיבים עובר לגרסה קודמת. | יש לקבל הפעלה. |
| `StatefulForInitializeClients` | מוגש לכל בקשה באותה נקודת קצה. | יש לקבל הפעלה. השתמשו בכך כדי להעביר לקוחות בהדרגה. |

מצב חסר מצב אינו יכול לשלוח בקשות מהשרת ללקוח. השתמשו במקום זאת בבקשות
מרובות סבבים (`input_required`) ; ראו את
[שיעור 18](../../18-multi-round-trip/README.md). האפשרויות שיש בהן היגיון רק
בהפעלות, כגון `IdleTimeout`, `MaxIdleSessionCount`, וגם
`EventStreamStore`, מיושנות תחת `MCP9006`.

`McpServerOptions.ProtocolVersion` קובע מה השרת מקבל:

- `null`: כל חמש הגרסאות. `initialize` הלקוחות מקבלים את הגרסה שביקשו
  או `2025-11-25`. לקוחות גילוי מקבלים `2026-07-28`.
- `"2026-07-28"`: השרת דוחה `initialize`.
- ערך מוקדם יותר: השרת דוחה מטא-נתונים לכל בקשה של 2026-07-28.

## לקוח: תחילה גילוי, ואז חזרה לגרסה קודמת

`McpClientOptions.ProtocolVersion` שולט במשא ומתן:

- **`null` (ברירת מחדל).** הלקוח מעדיף את 2026-07-28 ובודק זאת באמצעות
  `server/discover`. אם הבדיקה מחזירה שגיאה או פוקעת, הוא עובר ל-
  `initialize` לחיצת היד ומשתנמך לגרסה שהשרת מציע.
- **`"2026-07-28"`.** זוהי גם הגרסה המבוקשת וגם גרסת המינימום.
  הלקוח לעולם אינו עובר לגרסה קודמת; במקום זאת הוא זורק `McpException` . כל
  בקשה כוללת `io.modelcontextprotocol/protocolVersion` ב- `_meta`.
- **גרסה מוקדמת יותר, כגון `"2025-11-25"`.** הלקוח מדלג על הבדיקה
  ומשתמש ב- `initialize`.

הבדיקה ממתינה `DiscoverProbeTimeout`, חמש שניות כברירת מחדל. תהליך
ילד stdio, כגון `dotnet` טעינת DLL בסוכן בנייה עמוס, עלול לא לעמוד בזמן
הזה. לאחר מכן לקוח עם גרסה מוצמדת זורק "השרת אינו תומך בגרסת הפרוטוקול המבוקשת
'2026-07-28'", ולקוח ללא גרסה מוצמדת עובר בשקט לגרסה
`initialize`. הגדילו את זמן ההמתנה עבור עמיתים שהפעלתם הראשונית איטית:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

זה קרה במהלך אימות גרסה 2.4.1. כשכמה חבילות בדיקה רצו במקביל,
בדיקות לקוח ה-SDK של stdio בשיעורים 17 ו-18 נכשלו עם השגיאה הזאת. בהרצה
נפרדת, שתי חבילות הבדיקה עברו פעמיים.

## אזהרות בזמן קומפילציה לגבי ממשקי API שהוצאו משימוש

Roots, sampling ו-logging חולקים `MCP9005`אבחון. כל הודעה אומרת
"ה- *תכונה* הוצאה משימוש החל מגרסת מפרט 2026-07-28
ועשויה להיות מוסרת בגרסה עתידית. למידע נוסף, ראו SEP-2577."
האיברים המושפעים:

- Roots: `McpClientHandlers.RootsHandler` וגם `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, שניהם `McpServer.SampleAsync`
  עומסי יתר, `McpServer.AsSamplingChatClient`, וגם
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

התייחסו לכל אזהרה כאל משימת הגירה. העבירו בקשות מהשרת ללקוח ל-
בקשות מרובות סבבים, במקום להשתיק את האזהרה. אם חייבים
להשאיר קריאה עבור עמיתים ישנים יותר, השתיקו את `MCP9005` רק סביב אותה קריאה. ממשקי API אחרים
שכדאי לחפש: `MCP9004` (SSE מדור קודם), `MCP9006` (אפשרויות HTTP
שמוגבלות להפעלות), וגם `MCP9007` (`AuthorizationRedirectDelegate`; השתמשו ב-
`AuthorizationCallbackHandler`). ראו את
[רשימת האבחונים](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
דוגמאות ה-C# במאגר הזה נבנות ללא אזהרות, ולכן אף אחת מהן אינה
קוראת לממשקי API אלה.

## Tasks היא חבילה נפרדת

הרחבת Tasks מופצת כ-
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
התלות של החבילה שלה היא בדיוק `ModelContextProtocol [2.4.1]`, ולכן שדרגו את שתיהן
יחד. היא אינה מסומנת כניסיונית.

- שרת: `WithTasks(store)` מפרסם את `io.modelcontextprotocol/tasks` וגם
  מגיש את `tasks/get`, `tasks/update`, וגם `tasks/cancel`.
- לקוח: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, וגם
  `CallToolWithPollingAsync`.

שני פערים שתצטרכו לסגור בעצמכם:

- `InMemoryMcpTaskStore` אינו קושר משימה למי שקרא לה.
- ה- `tasks/cancel` מטפל מאשר את הבקשה גם כאשר המאגר
  דוחה אותה. כדי לדחות ביטול, המאגר חייב לזרוק חריגה.

ה- [דוגמת# Tasks ב-C](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
מדגימה הצטרפות מרצון, תשאול מחזורי, ביטול ומאגר שקושר כל משימה למי שקרא לה.

## הרצה

השתמשו ב-.NET SDK 10.0.404 וב-Python 3.13.17. בדיקות Python משתמשות רק בספרייה
הסטנדרטית. כל מקטע מתחיל משורש המאגר.

הליבה חסרת המצב
([שיעור 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

ריבוי סבבים
([שיעור 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

בדיקות עשן של מודול 03 ובדיקות חוזה של ה-SDK: בנו את שבעת הפרויקטים המפורטים
ב- [מדריך הבדיקות של .NET](../../tests/dotnet/README.md), ואז הריצו:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

צפו לתוצאות האלה בגרסה 2.4.1:

- **נבנה:** `0 Warning(s)` וגם `0 Error(s)` עבור כל פרויקט.
- **בדיקת הפרוטוקול של שיעור 17:** `Ran 5 tests` ו- `OK`.
- **בדיקת תמליל של שיעור 17:** `Ran 1 test` ו- `OK`. הבדיקה משחזרת את כל
  תשעת השלבים בתמליל התקשורת המשותף, החל מ-
  `first-request-without-discovery` ועד `missing-envelope`.
- **בדיקת הפרוטוקול של שיעור 18:** `Ran 5 tests` ו- `OK`.
- **בדיקות העשן:** שלוש `PASS contract` שורות (הצמדת הפרוטוקול, פלט מובנה שניתן להכיל בו null
  ותוכן עם הערות), ואז
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** חמש `PASS` בדיקות, ואז
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

הבדיקות האלה מכסות גילוי, מעטפת לכל בקשה ושגיאות גרסה,
רמזי מטמון, מזהים הקשורים למבצע הקריאה, בקשות מרובות סבבים והרחבת Tasks.
הן אינן מכסות `subscriptions/listen` או הרשאה.

## הרצת הבדיקה מול עמית ישן

בדיקת ה- [C# העצמית להגירה](../solution/csharp/README.md) מפעילה עמיתי Python קפואים מתוך
ב- [`solution/python`](../solution/python/README.md) גרסה 2.4.1 של ה-SDK. היא מתעדת את התעבורה ומוכיחה איזו גרסה הופעלה. דרושה לכם גרסת Python
3.10 ואילך ב-
שלכם `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

צפו לשבע `PASS` בדיקות, ואז
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ההרצה מאשרת את התנהגות הלקוח שתוארה למעלה, ומציגה פרטים שהכרטיס הזה
אינו מכסה במקומות אחרים:

- **כל שגיאת JSON-RPC בבדיקה גורמת למעבר לגרסה קודמת,** כולל `-32601`,
  `-32602`, `-32000`, וגם שגיאת ההרשאה `-32010`. מעל stdio, הלקוח ללא גרסה מוצמדת
  שולח `initialize` לאחר `-32010`. העוטף של המעבדה עוצר את
  `ConnectAsync` הזה `initialize` לפני שהוא מגיע לתעבורה.
- **שגיאות HTTP 401 ו-403 אינן גורמות למעבר לגרסה קודמת.** הן מוצגות בתור
  `HttpRequestException`, ורק `server/discover` נשלחת. תגובת HTTP 400 ריקה גורמת למעבר לגרסה קודמת.
  בדיקה שפג הזמן שהוקצב לה שולחת
- **ואז `notifications/cancelled`,** לקוח עם גרסה מוצמדת עדיין מבצע בדיקה `initialize`.
- **ואז זורק,** לפני `McpException` . אחרי
  `initialize`, ההודעה עדיין אומרת שהשרת "כנראה `-32010`דורש את לחיצת היד של initialize", ולכן בדקו את המעקב כדי להבין את הסיבה האמיתית.
  תוצאת discover ריקה
- **גורמת לזריקת חריגה `{}` במקום למעבר לגרסה קודמת `JsonException`** .
  הלקוח אינו מאמת את
- **מול `structuredContent` . אמתו זאת בעצמכם. `outputSchema`.**
  אמתו זאת בעצמכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->