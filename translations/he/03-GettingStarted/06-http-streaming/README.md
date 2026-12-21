# HTTP זורם עם Model Context Protocol (MCP)

השיעור הזה מתמקד ב [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל התקנה.
**דרישות קדם:** [תעבורת stdio](../05-stdio-server/README.md) ו
היכרות בסיסית עם HTTP.

**מסלול למידה:** [הקודם: תעבורת stdio](../05-stdio-server/README.md) |
[הבא: MCP Inspector](../13-mcp-inspector/README.md).

בשיעור הזה נציג הזרמה באמצעות Streamable HTTP. הדוגמאות המקומיות משתמשות ב
HTTP בממשק loopback; פריסה מרוחקת דורשת HTTPS והרשאות מתאימות
ובקרות רשת. נעסוק בתעבורות, בהתראות על התקדמות ובמעבר
מתעבורת HTTP+SSE הישנה.

## מה תלמדו

- לבחור בין stdio לבין Streamable HTTP לצורך פריסה.
- להסביר התראות על התקדמות המשויכות לבקשה.
- להריץ דוגמת HTTP מקומית ולזהות את הבקרות הנדרשות לפריסה מרוחקת.

> [!NOTE]
> הפתרונות שבמאגר מיועדים ל **מפרט MCP `2026-07-28`**.
> בקשות Streamable HTTP העדכניות הן עצמאיות
> בקשות POST עם `MCP-Protocol-Version` ו `Mcp-Method` כותרות, וכן
> `Mcp-Name` כשנדרש. ראו את
> [מה השתנה ב-MCP: מפרט 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> לפני השימוש בדוגמאות האלה במימוש חדש.

## מנגנוני תעבורה והזרמה ב-MCP

בחלק הזה נבחן את מנגנוני התעבורה השונים הזמינים ב-MCP ואת תפקידם באפשרות לתקשורת זורמת בזמן אמת בין לקוחות לשרתים.

### מהו מנגנון תעבורה?

מנגנון תעבורה מגדיר כיצד נתונים מועברים בין הלקוח לשרת. MCP תומך בכמה סוגי תעבורה, המתאימים לסביבות ולדרישות שונות:

- **stdio**: קלט/ופלט סטנדרטיים, מתאימים לכלים מקומיים וכלי CLI. פשוט, אך לא מתאים לאינטרנט או לענן.
- **HTTP+SSE**: תעבורה מרוחקת מדור קודם, שהוצאה משימוש ב-MCP `2025-03-26`
    והוחלפה ב-Streamable HTTP. אין להשתמש בה במימושים חדשים.
- **Streamable HTTP**: תעבורת הזרמה מודרנית מבוססת HTTP, התומכת בהתראות ומאפשרת מדרגיות טובה יותר. מומלצת לרוב תרחישי הייצור והענן.

### טבלת השוואה

עיינו בטבלת ההשוואה שלהלן כדי להבין את ההבדלים בין מנגנוני התעבורה האלה:

| תעבורה | מצב | התראות | שימוש נפוץ |
|---|---|---|---|
| stdio | נוכחית | כן | תהליכי משנה מקומיים |
| HTTP+SSE | הוצאה משימוש | כן | מימושים מרוחקים מדור קודם |
| Streamable HTTP | נוכחית | כן | שרתים מרוחקים ושרתי ענן |

> **טיפ:** בחירת התעבורה הנכונה משפיעה על הביצועים, המדרגיות וחוויית המשתמש. **Streamable HTTP** מומלצת ליישומים מודרניים, מדרגיים ומוכנים לענן.

התעבורות התקניות הן stdio ו-Streamable HTTP. HTTP+SSE מופיעה רק
בדוגמאות ישנות יותר.

## הזרמה: מושגים והמניעים לשימוש בה

הבנת המושגים הבסיסיים והמניעים לשימוש בהזרמה חיונית למימוש מערכות תקשורת יעילות בזמן אמת.

**הזרמה** היא טכניקה בתכנות רשת שמאפשרת לשלוח ולקבל נתונים במקטעים קטנים ונוחים לניהול, או כרצף אירועים, במקום להמתין עד שתשובה מלאה תהיה מוכנה. היא שימושית במיוחד עבור:

- קבצים או מערכי נתונים גדולים.
- עדכונים בזמן אמת (למשל, צ'אט וסרגלי התקדמות).
- חישובים ממושכים שבהם רוצים לעדכן את המשתמש.

הנה הדברים שחשוב לדעת על הזרמה באופן כללי:

- הנתונים מועברים בהדרגה, ולא בבת אחת.
- הלקוח יכול לעבד נתונים כשהם מגיעים.
- מפחיתה את זמן ההמתנה הנתפס ומשפרת את חוויית המשתמש.

### למה להשתמש בהזרמה?

אלה הסיבות לשימוש בהזרמה:

- המשתמשים מקבלים משוב מיד, ולא רק בסיום
- מאפשרת יישומים בזמן אמת וממשקי משתמש תגובתיים
- שימוש יעיל יותר במשאבי הרשת והמחשוב

### דוגמה: הזרמת MCP עדכנית והזרמת HTTP כללית

דוגמת Python משתמשת ב-MCP עדכני. ההשוואה הקצרה ב-Java WebFlux
שלהלן היא HTTP כללי, **ולא מימוש של MCP**: נקודת הקצה שלה מסוג GET
אינה מממשת גילוי, כלים או מטא-נתונים של בקשות. למימושי MCP מלאים ועדכניים ב-
Java, השתמשו במדריך [לשרת וללקוח](solution/java/README.md),
שמדווח על התקדמות במהלך `calculate` קריאה לכלי.

#### Python

**שרת (Python, באמצעות אפליקציית HTTP הרשמית של MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**לקוח (Python, באמצעות לקוח MCP הרשמי):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

השרת שולח שלוש התראות התקדמות לפני שהוא מחזיר תוצאת כלי מלאה אחת. ה-SDK מנהל את זרם התגובה של בקשת POST ומשייך את ההתקדמות
לקריאה החוזרת של הבקשה. אין צורך ב-
או בתלות ב-FastAPI. `requests` מתקבלת אוטומטית.

#### Java

**שרת (Java, באמצעות Spring Boot ו-Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**לקוח (Java, באמצעות Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**הערות על מימוש ב-Java:**

- משתמש במחסנית התגובתית של Spring Boot עם `Flux` לצורך הזרמה
- `ServerSentEvent` מספק הזרמת אירועים מובנית עם סוגי אירועים
- `WebClient` באמצעות `bodyToFlux()` מאפשר צריכה תגובתית של זרם
- `delayElements()` מדמה זמן עיבוד בין אירועים
- לאירועים יכולים להיות סוגים (`info`, `result`) לטיפול טוב יותר מצד הלקוח

### השוואה: הזרמה קלאסית לעומת הזרמה ב-MCP

אפשר להציג את ההבדלים בין אופן הפעולה של הזרמה "קלאסית" לבין אופן פעולתה ב-MCP כך:

| תכונה                | הזרמת HTTP קלאסית         | הזרמת MCP (התראות)      |
|------------------------|-------------------------------|-------------------------------------|
| תגובה עיקרית          | במקטעים                       | יחידה אחת בסיום                      |
| עדכוני התקדמות       | נשלחים כמקטעי נתונים           | נשלחים כהתראות               |
| דרישות מהלקוח    | חייב לעבד את הזרם           | קריאה חוזרת של התקדמות ב-SDK לכל בקשה      |
| שימוש               | קבצים גדולים, זרמי אסימונים של AI | התקדמות המשויכת לבקשה             |

### המלצות

בחרו בנקודת קצה כללית של HTTP, כמו בדוגמת ההשוואה ב-Java, `/calculate`
או ב-MCP, בהתאם לחוזה מול הלקוח. נקודת קצה כללית עשויה להתאים
לזרמי נתונים פשוטים; התראות התקדמות של MCP מסייעות לדווח על מצב
של קריאות כלי ממושכות, תוך שמירה על תוצאה סופית נפרדת.

## הזרמה ב-MCP

ב-MCP, תגובת הכלי הסופית נשארת תוצאת JSON-RPC מלאה.
בזמן שהבקשה מתבצעת, זרם התגובה שלה יכול להעביר
`notifications/progress` הודעות המשויכות לאסימון ההתקדמות של אותה בקשה.

### איך זה עובד

התוצאה העיקרית עדיין נשלחת כתגובה יחידה. עם זאת, במהלך העיבוד אפשר לשלוח התראות כהודעות נפרדות, וכך לעדכן את הלקוח בזמן אמת. הלקוח צריך להיות מסוגל לטפל בהתראות האלה ולהציג אותן.

### תרגיל: צריכת התקדמות המשויכת לבקשה

הפעילו את [שרת Python המקומי](./solution/python/README.md). לקוח זה
משתמש בכלי שכלול במאגר במקום להניח ששירות חיצוני `process_files` מתארח תומך במפרט העדכני. הנתונים אינם יוצאים מממשק loopback.
והשירות התומך במפרט העדכני. הנתונים אינם יוצאים מממשק loopback.

כאשר CPython 3.13.17 מותקן וסביבה וירטואלית מופעלת, התקינו את ה-SDK:

```sh
python -m pip install "mcp==2.3.0"
```

שמרו את הקוד הזה בשם `progress_client.py` והריצו את `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

צפו לשלושה עדכוני התקדמות עולים, ואחריהם לתוצאת הקובץ המלאה.
הסקריפט בודק את `is_error` מכיוון שכלי עלול להיכשל גם כאשר בקשת HTTP מצליחה.
ההתקדמות שייכת לתגובת POST זו; אין צורך בהפעלת פרוטוקול מתמשך,
זרם GET עצמאי או מזהה הפעלה.

## מהי התראה?

אמרנו "התראה". מה פירוש הדבר בהקשר של MCP?

התראה היא הודעת JSON-RPC שאין לה `id` ואינה
מקבלת תגובה. MCP משתמש בהתראות לצורך התקדמות, ביטול
ואירועים חד-כיווניים אחרים.

ל-MCP `2026-07-28` אין לחיצת יד לאתחול או
`notifications/initialized`. ה-SDK שולח מטא-נתונים של בקשה בנפרד
בכל פעולה.

כך נראית התראה כהודעת JSON:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

הלקוח מספק את אסימון ההתקדמות במטא-נתונים של הבקשה היוזמת.
השתמשו בקריאות חוזרות של התקדמות ב-SDK במקום ליצור אסימונים ידנית.
ההתקדמות אינה ערוץ מחוץ לפס: היא שייכת לבקשה הפעילה.
לצורכי אבחון, השתמשו ב-stderr עם stdio או באמצעי ניטור מובנים כמו
OpenTelemetry, ולא בתכונת הרישום ליומן של הפרוטוקול שהוצאה משימוש.

## מימוש התראות ב-MCP

כדי לממש התראות ב-MCP, צריך להגדיר הן את צד השרת והן את צד הלקוח כך שיטפלו בעדכונים בזמן אמת. כך היישום יכול לספק למשתמשים משוב מיידי במהלך פעולות ממושכות.

### צד השרת: שליחת התראות

נתחיל בצד השרת. ב-MCP מגדירים כלים שיכולים לשלוח התראות במהלך עיבוד בקשות. השרת משתמש באובייקט ההקשר (בדרך כלל `ctx`) כדי לשלוח הודעות ללקוח.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

הכלי `process_files` מדווח על התקדמות בעת עיבוד קבצים.
`ctx.report_progress(...)` שולח `notifications/progress`; הוא אינו משתמש ב
בקריאה החוזרת של הרישום ליומן שהוצאה משימוש.

השאירו את הזרמת תגובת HTTP מופעלת לצורך התקדמות, וספקו
`progress_callback` בעת קריאה לכלי. השרת שכלול במאגר מופעל כך:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

בדוגמת .NET הזאת, הכלי `ProcessFiles` מסומן במאפיין `[McpServerTool]` ושולח ללקוח שלוש התראות התקדמות תוך כדי עיבוד כל קובץ. ה-SDK מזריק את הפרמטר `IProgress<ProgressNotificationValue>` באופן אוטומטי (הוא אינו מופיע בסכמת הקלט של הכלי), וכל קריאה ל `progress.Report(...)` שולחת הודעת `notifications/progress` ללקוח.

כדי לאפשר התראות בשרת MCP שלכם ב-.NET, ודאו שאתם משתמשים בתעבורת Streamable HTTP מתוך החבילה `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### צד הלקוח: קבלת התראות

הלקוח צריך לממש מטפל הודעות שיעבד ויציג התראות כשהן מגיעות.

#### Python

ב [לקוח התרגיל](#exercise-consume-request-scoped-progress),
`show_progress` מטפל בהתקדמות של הקריאה. גילוי מפורש על גבי החוט מתקין את היכולות
של השרת לפני `call_tool`; ה-SDK משייך עדכונים
לבקשה היוזמת.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

בדוגמת .NET הזאת, הלקוח מעביר מטפל `IProgress<ProgressNotificationValue>`
אל `CallToolAsync`. ה-SDK מצרף אסימון התקדמות לבקשה
ומנתב הודעות `notifications/progress` תואמות לאותו מטפל.
תזמון קריאות חוזרות עשוי להשפיע על מועד הופעת הפלט. עבור סוגי התראות אחרים,
אפשר לרשום מטפל באמצעות `client.RegisterNotificationHandler(...)`.

ב-Streamable HTTP, השאירו את הזרמת התגובה מופעלת וספקו קריאה חוזרת של התקדמות
בבקשה. גם stdio תומכת בהתראות.

## התראות התקדמות ותרחישי שימוש

בחלק הזה מוסברים המושג של התראות התקדמות ב-MCP, חשיבותן ואופן המימוש שלהן באמצעות Streamable HTTP. כמו כן תמצאו משימה מעשית שתסייע לבסס את הבנתכם.

התראות התקדמות הן הודעות בזמן אמת שנשלחות מהשרת ללקוח במהלך פעולות ממושכות. במקום להמתין לסיום התהליך כולו, השרת ממשיך לעדכן את הלקוח על המצב הנוכחי. כך משתפרים השקיפות וחוויית המשתמש, ונעשה קל יותר לאתר תקלות.

**דוגמה:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### איך לממש התראות התקדמות

כך אפשר לממש התראות התקדמות ב-MCP:

- **בשרת:** השתמשו ב `ctx.report_progress(progress, total, message)` כאשר כל פריט מעובד, לפני החזרת התוצאה הסופית.
  לכל פריט תוך כדי עיבודו, לפני החזרת התוצאה הסופית.
- **בלקוח:** ממשו מטפל הודעות שמאזין להתראות ומציג אותן כשהן מגיעות. המטפל הזה מבחין בין התראות לבין התוצאה הסופית.

ה [תרגיל](#exercise-consume-request-scoped-progress) כולל לקוח מלא ב-Python וקישור
לשרת שלו.

## שיקולי אבטחה

האבטחה צריכה להיות בראש סדר העדיפויות בעת מימוש שרת כלשהו, במיוחד כשמשתמשים בתעבורות מבוססות HTTP כמו Streamable HTTP ב-MCP.

בעת מימוש שרתי MCP עם תעבורות מבוססות HTTP, האבטחה היא שיקול מרכזי המחייב תשומת לב קפדנית למגוון וקטורי תקיפה ולאמצעי הגנה.

### סקירה כללית

אבטחה חיונית כשחושפים שרתי MCP דרך HTTP. Streamable HTTP מציגה משטחי תקיפה חדשים ומחייבת הגדרה זהירה.

הנה כמה שיקולי אבטחה מרכזיים:

- **אימות Host ו-Origin**: אמתו את מארח ה-HTTP ואת כל כותרת `Origin`
  כפי שנדרש בתעבורה, כדי לסייע בהגנה מפני DNS rebinding.
  בדיקות Origin אינן אימות; לקוחות שאינם דפדפנים יכולים להשמיט את הכותרת.
- **קישור לממשק loopback**: במהלך פיתוח מקומי, קשרו לכתובת loopback
  כמו `127.0.0.1` במקום לממשק ציבורי.
- **אימות**: ממשו אימות (למשל, מפתחות API או OAuth) בפריסות ייצור.
- **CORS**: הגדירו שיתוף משאבים בין מקורות (CORS) כדי להגביל גישה.
- **HTTPS**: השתמשו ב-HTTPS בסביבת ייצור כדי להצפין את התעבורה.

### שיטות מומלצות

בנוסף, הנה כמה שיטות מומלצות שכדאי לפעול לפיהן בעת מימוש אבטחה בשרת הזרמת MCP:

- לעולם אל תסמכו על בקשות נכנסות בלי לאמת אותן.
- נטרו גישה ושגיאות בלי לרשום פרטי כניסה או קלטים רגישים.
- עדכנו תלויות באופן קבוע כדי לתקן פרצות אבטחה.

### אתגרים

בעת מימוש אבטחה בשרתי הזרמת MCP, תיתקלו בכמה אתגרים:

- איזון בין אבטחה לבין נוחות הפיתוח
- הבטחת תאימות לסביבות לקוח שונות

## מעבר מ-SSE ל-Streamable HTTP

עבור יישומים המשתמשים בתעבורת HTTP+SSE הישנה, עברו ל-Streamable
HTTP. אירועים שנשלחים מהשרת (SSE) נותרים פורמט תגובה בתוך Streamable HTTP.

### למה לשדרג?

השתמשו ב-Streamable HTTP המודרני עבור שרתי MCP מרוחקים. עדיין אפשר לקודד באמצעות SSE
התקדמות בתגובת POST; זו אינה סיבה להשאיר את תעבורת HTTP+SSE העצמאית שהוצאה משימוש
או הפעלת פרוטוקול עם ניהול מצב.

### שלבי ההעברה

כך מעבירים מ-HTTP+SSE ל-Streamable HTTP:

- **עדכנו את השרת** ליישום HTTP חסר־מצב שמוצג בפתרון שנכלל במאגר.
- **קבעו את גרסת הלקוח** ל- `2026-07-28` וגלו במפורש יכולות אמיתיות.
- **צרפו פונקציית callback להתקדמות** לכל קריאה לכלי ארוכת־טווח.
- **בדקו את חוזה התקשורת**: מטא־נתונים של בקשות, כותרות ניתוב, תוצאות מלאות,
  שגיאות של גרסה לא נתמכת ובדיקות Host/ו-Origin.

### שמירה על תאימות

הדוגמאות האלה דוחות משא ומתן מדור קודם במקום לעבור בשקט לגרסה ישנה יותר.
העבירו לקוחות ושרתים יחד. אם נדרשת נקודת קצה נפרדת לתאימות בסביבת ייצור,
בודדו אותה ותעדו את מועד הוצאתה משימוש; היא אינה חלק
מהדוגמאות האלה, התואמות למפרט הנוכחי.

### אתגרים

ודאו שאתם מתמודדים עם האתגרים הבאים במהלך ההעברה:

- וידוא שכל הלקוחות עודכנו
- טיפול בהבדלים בהעברת התראות

### משימה: בנו אפליקציית MCP זורמת משלכם

**תרחיש:**
בנו שרת ולקוח MCP שבהם השרת מעבד רשימה של פריטים (למשל, קבצים או מסמכים) ושולח התראה עבור כל פריט שעובד. הלקוח צריך להציג כל התראה עם הגעתה.

**שלבים:**

1. ממשו כלי שרת שמעבד רשימה ושולח התראות עבור כל פריט.
2. ממשו לקוח עם פונקציית callback להתקדמות לכל קריאה, כדי להציג עדכונים.
3. בדקו את המימוש על ידי הפעלת השרת והלקוח, וצפו בהתראות.

[פתרון](./solution/README.md)

## סיכום

Streamable HTTP שולח בקשות עצמאיות ויכול להחזיר התראות התקדמות
בזמן שבקשה מתבצעת. דוגמאות של לולאה מקומית דורשות
אמצעי אבטחה נוספים לפני פריסה מרוחקת.

## בדקו את הבנתכם

היכן מגיעות התראות התקדמות המשויכות לבקשה? בזרם התגובה
של הבקשה שיצרה אותן, לפני התגובה הסופית שלה.

## קריאה נוספת ומה הלאה?

כדי להמשיך במסע שלכם עם הזרמת MCP ולהרחיב את הידע שלכם, סעיף זה מספק משאבים נוספים והצעדים הבאים המומלצים לבניית יישומים מתקדמים יותר.

### קריאה נוספת

- [Microsoft: קריאת זרמי תגובת HTTP ב-.NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: אירועים שנשלחים מהשרת (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS ב-ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: בקשות זורמות](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### מה הלאה?

- נסו לבנות כלי MCP מתקדמים יותר המשתמשים בהזרמה לניתוח נתונים בזמן אמת, לצ'אט או לעריכה משותפת.
- בדקו את האפשרות לשלב הזרמת MCP עם מסגרות פיתוח לממשק קדמי (כגון React, Vue וכו׳) לעדכוני ממשק משתמש בזמן אמת.
- הבא: [ניפוי באגים באמצעות MCP Inspector](../13-mcp-inspector/README.md).
- אופציונלי: [השתמשו ב-Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->