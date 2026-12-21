# שרת MCP עם תעבורת stdio

השיעור הזה מתייחס ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל התקנה.
**דרישות קדם:** [השרת הראשון שלך](../01-first-server/README.md).

**מסלול:** [הקודם: VS Code](../04-vscode/README.md) |
[הבא: Streamable HTTP](../06-http-streaming/README.md).

השתמשו ב- **stdio** כאשר לקוח מפעיל תהליך שרת מקומי. השתמשו ב-
**Streamable HTTP** עבור שרת שמתארח בנפרד, עם אימות
ואמצעי אבטחה של HTTP. אף אחת מהתעבורות אינה מאובטחת יותר באופן גורף
או מהירה יותר; בחרו לפי גבולות הפריסה שלכם.

תעבורת stdio מעבירה הודעות MCP דרך הקלט והפלט הסטנדרטיים של תהליך הבן.
תעבורת HTTP+SSE מדור קודם הוצאה משימוש; אין בכך כדי להוציא משימוש
תגובות SSE במסגרת Streamable HTTP הנוכחית.

## סקירה כללית

השיעור הזה מסביר כיצד לבנות שרתי MCP ולצרוך אותם באמצעות תעבורת stdio.

## יעדי למידה

בסוף השיעור תוכלו:

- לבנות שרת MCP באמצעות תעבורת stdio.
- לנפות שגיאות בשרת MCP באמצעות Inspector.
- להשתמש בשרת MCP באמצעות Visual Studio Code.
- לבחור ב-stdio עבור תהליך מקומי שמנוהל בידי לקוח, וב-HTTP עבור שרת מתארח.


## תעבורת stdio — איך היא פועלת

תעבורת stdio היא אחת משתי התעבורות התקניות במפרט MCP
`2026-07-28`. כך היא פועלת:

- **תקשורת פשוטה**: השרת קורא הודעות JSON-RPC מהקלט הסטנדרטי (`stdin`) ושולח הודעות לפלט הסטנדרטי (`stdout`).
- **מבוססת תהליך**: הלקוח מפעיל את שרת MCP כתהליך משנה.
- **פורמט הודעה**: ההודעות הן בקשות, התראות או תגובות JSON-RPC נפרדות, המופרדות באמצעות ירידות שורה.
- **רישום ביומן**: השרת רשאי לכתוב מחרוזות UTF-8 לזרם השגיאות הסטנדרטי (`stderr`) לצורכי רישום ביומן.

### דרישות מרכזיות:
- ההודעות חייבות להיות מופרדות בירידות שורה ואסור שיכילו ירידות שורה פנימיות
- אסור לשרת לכתוב אל `stdout` תוכן שאינו הודעת MCP תקינה
- אסור ללקוח לכתוב אל `stdin` תוכן שאינו הודעת MCP תקינה

### TypeScript

ה [דוגמת TypeScript](#typescript-stdio-server-example) משתמשת בנקודת הכניסה המודרנית של הגשה במקום בחיבור לחיצת יד מדור קודם.
במקום בחיבור לחיצת יד מדור קודם.

### Python

ה [מעבדת Python](#step-1-create-a-basic-stdio-server) יוצרת `MCPServer`
(שנקרא `FastMCP` ב-SDK 1.x), רושמת כלים באמצעות מעטרים ומפעילה את
תעבורת stdio עם `server.run(transport="stdio")`.

### .NET

קטע זה מגדיר את התעבורה; הדוגמה המלאה שלהלן גם
מגדירה את המחלקה `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

בניגוד לשרתים המשתמשים בתעבורת HTTP+SSE מדור קודם, שרתי stdio:

- אינם דורשים הגדרת שרת אינטרנט או נקודות קצה של HTTP
- מופעלים כתהליכי משנה בידי הלקוח
- מתקשרים דרך זרמי stdin/ו-stdout
- פשוטים יותר למימוש ולניפוי שגיאות

## תרגיל: יצירת שרת stdio

כדי ליצור את השרת שלנו, צריך לזכור שני דברים:

- הלקוח מפעיל את השרת כתהליך משנה ומתקשר איתו דרך stdin/ו-stdout, ולכן אין צורך בשרת אינטרנט או בנקודות קצה של HTTP.
- stdout מיועד להודעות JSON-RPC, ולכן כל הרישום ביומן חייב להתבצע דרך stderr.

## מעבדה: יצירת שרת MCP פשוט באמצעות stdio

במעבדה הזאת תיצרו שרת stdio מקומי עם כלים שלקוח MCP יכול להפעיל.

### דרישות קדם

- Python 3.10 ואילך
- ערכת הפיתוח MCP ל-Python: `pip install "mcp[cli]>=2.3.0,<3"`
- הבנה בסיסית של תכנות אסינכרוני

## הבדלים מרכזיים מגישת SSE שהוצאה משימוש

כאן, הגישה שהוצאה משימוש מתייחסת לתעבורת HTTP+SSE מדור קודם, ולא לפורמט תגובת
SSE שבו משתמשת Streamable HTTP.

**תעבורת Stdio (תקן נוכחי):**

- מודל פשוט של תהליך משנה — הלקוח מפעיל את השרת כתהליך בן
- תקשורת באמצעות stdin/ו-stdout, עם הודעות JSON-RPC
- אין צורך בהגדרת שרת HTTP
- אין מאזין רשת עבור תהליך השרת המקומי
- ניפוי שגיאות ופיתוח קלים יותר

**תעבורת HTTP+SSE** (הוצאה משימוש מאז
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- נדרש שרת HTTP עם נקודות קצה של SSE
- הגדרה מורכבת יותר עם תשתית שרת אינטרנט
- שיקולי אבטחה נוספים עבור נקודות קצה של HTTP
- הוחלפה כעת ב-Streamable HTTP עבור תרחישים מבוססי אינטרנט

### יצירת שרת עם תעבורת stdio

כדי ליצור את שרת ה-stdio שלנו, עלינו:

1. **לייבא את הספריות הנדרשות** - אנחנו צריכים את רכיבי שרת MCP ואת תעבורת stdio
2. **ליצור מופע שרת** - להגדיר את השרת ואת היכולות שלו
3. **להגדיר כלים** - להוסיף את הפונקציונליות שנרצה לחשוף
4. **להגדיר את התעבורה** - להגדיר תקשורת stdio
5. **להפעיל את השרת** - להפעיל את השרת ולטפל בהודעות

נבנה את זה שלב אחר שלב:

### שלב 1: יצירת שרת stdio בסיסי

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### שלב 2: הוספת כלים נוספים

הוסיפו את הפונקציות האלה אל `server.py` לפני בלוק ה- `if __name__ == "__main__"`
. אחרת השרת יופעל לפני שהן יירשמו.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### שלב 3: הפעלת השרת

שמרו את הקוד בשם `server.py` והפעילו אותו משורת הפקודה:

```bash
python server.py
```

השרת יופעל וימתין לקלט מ-stdin. הוא מתקשר באמצעות הודעות JSON-RPC דרך תעבורת stdio.

### שלב 4: בדיקה באמצעות Inspector

אפשר לבדוק את השרת באמצעות MCP Inspector:

1. הפעילו את Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. בחרו בעידן הפרוטוקול **המודרני** והתחברו לשרת שלכם
3. בדקו את הכלים שיצרתם

## ניפוי שגיאות בשרת stdio שלכם

### שימוש ב-MCP Inspector

MCP Inspector הוא כלי שימושי לניפוי שגיאות ולבדיקת שרתי MCP. כך תשתמשו בו עם שרת ה-stdio שלכם:

1. **הפעילו את Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **בחרו במצב הפרוטוקול המודרני והתחברו**, ואז בדקו את השרת שלכם:
   - הציגו את יכולות השרת
   - בדקו כלים עם פרמטרים שונים
   - עקבו אחר הודעות JSON-RPC
   - נפו שגיאות בחיבור

אם מרשם ה-npm שלכם אינו מספק את Inspector 2.18.0, עיינו בחלופה של
[בניית קוד המקור של ה-CLI](../13-mcp-inspector/README.md#installation).

### שימוש ב-VS Code

Inspector מפעיל תהליך שרת משלו. הפעלת ניפוי שגיאות נפרדת של VS Code
מפעילה תהליך אחר, ולכן נקודות העצירה שלה לא יצפו בשרת של Inspector.
השתמשו ביומני stderr או חברו מנפה שגיאות לתהליך שהופעל בידי
הלקוח.

### עצות נפוצות לניפוי שגיאות

- השתמשו ב- `stderr` לרישום ביומן — לעולם אל תכתבו אל `stdout` כי הוא מיועד להודעות MCP
- ודאו שכל הודעות JSON-RPC מופרדות בירידות שורה
- בדקו תחילה כלים פשוטים לפני הוספת פונקציונליות מורכבת
- השתמשו ב-Inspector כדי לאמת את פורמטי ההודעות

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## חיבור שרת ה-stdio שלכם ל-Claude Desktop

לאחר שבניתם את שרת MCP stdio שלכם, תוכלו לחבר אותו ל-Claude Desktop
כמארח נפרד, אם לקוח ה-MCP שלו תומך בגרסת הפרוטוקול של השרת.
עבור VS Code עם Copilot, פעלו לפי
[השיעור של VS Code](../04-vscode/README.md) במקום זאת.

### הגדרה

1. **הוסיפו רשומת שרת MCP** אל `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) או `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). צרו את הקובץ אם הוא לא קיים, ושמרו על הרשומות הקיימות.
   החליפו את נתיב הדוגמה בנתיב המוחלט לשרת שלכם:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   הגדירו את `command` לקובץ ההפעלה של Python בסביבה שבה
   התקנתם את התלויות של השרת. בנתיבי Windows יש להוסיף תווי escape ללוכסנים ההפוכים
   כמו `\\` ב-JSON.

2. **הפעילו מחדש את Claude**: סגרו את Claude ופתחו אותו מחדש כדי לטעון את הגדרת השרת החדשה.

3. **בדקו את החיבור**: פתחו שיחה עם Claude ונסו להשתמש בכלים של השרת שלכם:
   - "האם תוכל לברך אותי באמצעות כלי הברכה?"
   - "חשב את הסכום של 15 ו-27"
   - "מה פרטי השרת?"

### דוגמת שרת stdio ב-TypeScript

הפתרון שנמצא במאגר [פתרון TypeScript](solution/typescript/README.md) מממש את ארבעת הכלים האלה. נקודת הכניסה המלאה שלו היא:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### דוגמת שרת stdio ב-.NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## סיכום

בשיעור המעודכן הזה למדתם כיצד:

- לבנות שרתי MCP מקומיים באמצעות תעבורת **stdio הנוכחית**
- להבחין בין תעבורת HTTP+SSE שהוצאה משימוש לבין stdio ו-Streamable HTTP
- ליצור כלים שלקוחות MCP יכולים להפעיל
- לנפות שגיאות בשרת שלכם באמצעות MCP Inspector
- לשלב את שרת ה-stdio שלכם עם VS Code ו-Claude

stdio מונעת פתיחת מאזין HTTP עבור תהליך בן מקומי. היא אינה
מחליפה הרשאות, תכנון בטוח של כלים או את תעבורת HTTP המודרנית עבור
פריסות מרוחקות.


## תרגיל: בדיקת שרת ה-stdio שלכם

כעת, לאחר שבניתם את שרת ה-stdio שלכם, נבדוק שהוא פועל כראוי.

### דרישות קדם

1. ודאו ש-Node.js ו-npm זמינים עבור Inspector 2.18.0.
2. שמרו את קוד השרת בשם `server.py`.

### בדיקה באמצעות Inspector

1. **הפעילו את Inspector עם השרת שלכם**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **פתחו את ממשק האינטרנט**, בחרו במצב הפרוטוקול המודרני והתחברו.

3. **בדקו את הכלים**: 
   - נסו את הכלי `get_greeting` עם שמות שונים
   - בדקו את הכלי `calculate_sum` עם מספרים שונים
   - הפעילו את הכלי `get_server_info` כדי לראות את המטא-נתונים של השרת

4. **עקבו אחר התקשורת**: Inspector מציג את הודעות JSON-RPC המוחלפות בין הלקוח לשרת.

### מה אמור להופיע

כשהשרת מופעל כראוי, אתם אמורים לראות:
- יכולות השרת המוצגות ב-Inspector
- כלים זמינים לבדיקה
- החלפות מוצלחות של הודעות JSON-RPC
- תגובות הכלים המוצגות בממשק

### בעיות נפוצות ופתרונות

**השרת לא מופעל:**
- בדקו שכל התלויות מותקנות: `pip install "mcp[cli]>=2.3.0,<3"`
- ודאו שתחביר Python וההזחה תקינים
- חפשו הודעות שגיאה במסוף

**הכלים אינם מופיעים:**
- ודאו שמעטרי `@server.tool()` קיימים
- בדקו שפונקציות הכלים מוגדרות לפני `main()`
- ודאו שהשרת מוגדר כראוי

**בעיות בחיבור:**
- ודאו שהשרת משתמש כראוי בתעבורת stdio
- בדקו שאין תהליכים אחרים שמפריעים
- ודאו שתחביר הפקודה של Inspector תקין

## מטלה

הוסיפו לשרת שלכם כלי מקומי ובדקו אותו עם כמה קלטים. אם
תבחרו לקרוא ל-API חיצוני, הימנעו משליחת נתונים רגישים והתייחסו לתגובה שלו
כאל נתון שאינו מהימן.
## פתרון

[פתרון](./solution/README.md) הנה פתרון אפשרי עם קוד פעיל.

## נקודות מרכזיות

אלה הנקודות המרכזיות מהפרק:

- תעבורת stdio היא המנגנון המומלץ לשרתי MCP מקומיים.
- תעבורת Stdio מאפשרת תקשורת חלקה בין שרתי MCP ללקוחות באמצעות זרמי הקלט והפלט הסטנדרטיים.
- אפשר להשתמש הן ב-Inspector והן ב-Visual Studio Code כדי לצרוך שרתי stdio ישירות, וכך לפשט את ניפוי השגיאות ואת האינטגרציה.

## בדקו את הבנתכם

היכן שרת stdio צריך לכתוב יומני אבחון? השתמשו ב-stderr; stdout מעביר
הודעות MCP ללקוח.

## דוגמאות 

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../../../../03-GettingStarted/samples/csharp)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../../../../03-GettingStarted/samples/python) 

## מה הלאה

כעת, לאחר שלמדתם לבנות שרתי MCP עם תעבורת stdio, תוכלו להעמיק בנושאים מתקדמים יותר:

- **הבא**: [הזרמת HTTP עם MCP (Streamable HTTP)](../06-http-streaming/README.md) - למדו על מנגנון התעבורה הנתמך הנוסף עבור שרתים מרוחקים
- **מתקדם**: [שיטות מומלצות לאבטחת MCP](../../02-Security/README.md) - הטמיעו אבטחה בשרתי MCP שלכם
- **ייצור**: [אסטרטגיות פריסה](../09-deployment/README.md) - פרסו את השרתים שלכם לשימוש בסביבת ייצור

## משאבים נוספים

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - המפרט הנוכחי
- [תיעוד SDK של MCP](https://github.com/modelcontextprotocol) - הפניות ל-SDK בכל השפות
- [דוגמאות מהקהילה](../../06-CommunityContributions/README.md) - דוגמאות נוספות לשרתים מהקהילה

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->