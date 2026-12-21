# שימוש מתקדם בשרת

השיעור הזה מיועד ל [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתקדם; לא חובה. **הערכת זמן:** 60–120 דקות, לא כולל
ההתקנה. **דרישת קדם:** לבנות ולבדוק שרת ב
[מסלול הלמידה המרכזי](../README.md#your-learning-path).

**מסלול אופציונלי:** מתוך [מסלול הלמידה](../README.md#your-learning-path);
ואז לחזור אליו או לעיין ב
[איסוף מידע של MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## מה תלמדו

השוו בין רישום ברמה גבוהה למטפלים ברמה נמוכה ואמתו את
הארגומנטים של הכלים באמצעות Pydantic או Zod.

מקטעי הקוד שלהלן מדגימים חלקים נפרדים של המימוש.
לקבלת הוראות התקנה מלאות ודוגמאות שניתן להריץ, בחרו במדריך
[Python או TypeScript](./code/README.md).

יש שני סוגים שונים של שרתים שנחשפים ב-MCP SDK: שרת רגיל ושרת ברמה נמוכה. בדרך כלל משתמשים בשרת הרגיל כדי להוסיף לו תכונות. עם זאת, במקרים מסוימים כדאי להסתמך על השרת ברמה נמוכה, למשל:

- ארכיטקטורה טובה יותר. אפשר ליצור ארכיטקטורה נקייה גם עם השרת הרגיל וגם עם שרת ברמה נמוכה, אך אפשר לטעון שקצת קל יותר לעשות זאת עם שרת ברמה נמוכה.
- שליטה בפרוטוקול. שרת ברמה נמוכה חושף מטפלי בקשות מטיפוסים מוגדרים
  ישירות. עבור קריאות מודל שבבעלות הלקוח, השתמשו ב
  [לקוחות LLM ישירים מול ספקים](../03-llm-client/README.md), ולא ב
  דגימה. עבור קלט משתמש לא רגיש, השתמשו ב
  [איסוף מידע של MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## שרת רגיל לעומת שרת ברמה נמוכה

כך נראית יצירת שרת MCP באמצעות השרת הרגיל

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

הרעיון הוא שמוסיפים במפורש כל כלי, משאב או הנחיה שרוצים שיהיו בשרת. אין בכך שום פסול.  

### גישת השרת ברמה נמוכה

בגישה ברמה נמוכה, מטפלים ישירות בשיטות הפרוטוקול. עבור
הכלים בדוגמה הזו, מגדירים שני מטפלים:

- רישום כל הכלים. פונקציה אחת תהיה אחראית לכל הניסיונות לרשום כלים.
- טיפול בקריאות לכל הכלים. גם כאן, יש רק פונקציה אחת שמטפלת בקריאות לכלי

זה נשמע כאילו אולי מדובר בפחות עבודה, נכון? כלומר, במקום לרשום כלי, אני רק צריך לוודא שהכלי מופיע כשאני מפרט את כל הכלים, ושהוא נקרא כשמגיעה בקשה לקרוא לכלי. 

בואו נראה איך הקוד נראה עכשיו:

**Python:** ב-SDK 2.x (`mcp>=2.3.0,<3`), העבירו מטפלים אסינכרוניים ל
`Server` בנאי. כל אחד מהם מקבל הקשר בקשה ופרמטרים מטיפוסים מוגדרים
ומחזיר אובייקט תוצאה מלא. התרגיל מציג את
[מטפל הרישום](#-3--handle-tool-listing).

ה [מטפל הרישום ב-TypeScript](#-3--handle-tool-listing) מופיע באותו
תרגיל.

המטפלים האלה מחזירים הגדרות של כלים. לכל כלי יש שם וסכמת קלט
; התרגיל ב-Python כולל גם תיאור. אפשר
לשמור את ההגדרות בתיקייה נפרדת, למשל:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

מצוין, אפשר לבנות ארכיטקטורה נקייה למדי.

ומה לגבי קריאה לכלים, האם הרעיון זהה, כלומר מטפל אחד שקורא לכלי כלשהו? כן, בדיוק, הנה הקוד לכך:

**Python:** ראו את [מטפל הקריאה](#-4--handle-calling-a-tool) בתרגיל.
הוא בוחר את הכלי לפי שמו, מאמת את הארגומנטים שלו ומחזיר תוצאת כלי.

דוגמת ה [TypeScript](#-3--handle-tool-listing) כוללת את שני המטפלים: היא
מוצאת את הכלי לפי שמו, מאמתת את הארגומנטים וקוראת לפונקציית ה-callback שלו.

## שיפור הגישה באמצעות אימות

על מטפלי הכלים לאמת גם את הארגומנטים שהם מקבלים. בדוגמה זו, Python משתמשת ב
Pydantic, ו-TypeScript משתמשת ב-Zod. הרעיון הוא:

- להעביר את הלוגיקה ליצירת תכונה (כלי, משאב או הנחיה) לתיקייה הייעודית שלה.
- להוסיף דרך לאמת בקשה נכנסת, למשל בקשה לקרוא לכלי.

### יצירת תכונה

לתכונות יש שדות נדרשים שונים. ה [תרגיל הכלי](#-2--creating-a-tool)
מגדיר `add` כלי ואת סכמת הקלט שלו. המטפל ב-Python מאמת את
הארגומנטים שלו באמצעות Pydantic; שגיאת אימות מדווחת ללקוח על ידי
מטפל הקריאה.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

ה [מטפל הקריאה ב-TypeScript](#-3--handle-tool-listing) מנתח את הארגומנטים הנכנסים
באמצעות סכמת Zod של הכלי לפני הפעלת פונקציית ה-callback שלו. כך
האימות ולוגיקת הכלי מופרדים ממטפלי הבקשות של השרת.

## תרגיל: יצירת שרת ברמה נמוכה

בתרגיל הזה נעשה את הפעולות הבאות:

1. ניצור שרת ברמה נמוכה שמטפל ברישום כלים ובקריאה לכלים.
1. נממש ארכיטקטורה שאפשר לבנות עליה.
1. נוסיף אימות כדי לוודא שקריאות הכלים שלכם מאומתות כראוי.

### -1- יצירת ארכיטקטורה

הדבר הראשון שעלינו לטפל בו הוא ארכיטקטורה שתאפשר לנו להתרחב ככל שנוסיף תכונות. כך היא נראית:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

כעת הקמנו ארכיטקטורה שמאפשרת להוסיף בקלות כלים חדשים לתיקיית tools. אפשר להמשיך לפי הדוגמה ולהוסיף תיקיות משנה עבור משאבים והנחיות.

### -2- יצירת כלי

עכשיו נראה איך יוצרים כלי. תחילה צריך ליצור אותו בתיקיית המשנה *tool* שלו, כך:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

ה `add` מילון מכיל את השם, התיאור, סכמת הקלט והמטפל.

יש גם את *schema.py* שמשמשת להגדרת סכמת הקלט שבה הכלי שלנו משתמש:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

צריך גם לאכלס את *__init__.py* כדי לוודא שתיקיית tools מטופלת כמודול. בנוסף, צריך לחשוף את המודולים שבתוכה, כך:

```python
from .add import add

tools = {
  add["name"] : add
}
```

אפשר להמשיך להוסיף לקובץ הזה ככל שנוסיף כלים.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

כאן אנחנו יוצרים מילון שמורכב מהמאפיינים הבאים:

- name, זהו שם הכלי.
- rawSchema, זוהי סכמת Zod שתשמש לאימות בקשות נכנסות לקריאה לכלי הזה.
- inputSchema, סכמת JSON שמוצגת ללקוחות כשהם מבקשים לרשום את הכלים.
- callback, משמשת להפעלת הכלי.

ה `schema.ts` הקובץ מגדיר את סכמת הקלט:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ה `index.ts` הקובץ מאגד את הכלים עבור השרת:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

מצוין, עכשיו נמשיך לטפל ברישום הכלים.

### -3- טיפול ברישום כלים

כעת, כדי לטפל ברישום הכלים, עלינו להגדיר מטפל בקשות לכך. זה מה שעלינו להוסיף לקובץ השרת:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

כאן אנחנו מממשים את הפונקציה `handle_list_tools` ובהמשך מעבירים אותה לשרת בתור `on_list_tools=handle_list_tools`. בפונקציה הזו עלינו להפיק רשימה של כלים. שימו לב שלכל כלי צריכים להיות שם, תיאור וסכמת קלט (`input_schema` ב-Python, `inputSchema` בתעבורה). `convert_to_json` ממירה את מודל Pydantic לסכמת JSON, ראו את [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) למימוש שלה.   

**TypeScript**

השתמשו ב `setRequestHandler` עם מחרוזת השיטה `"tools/list"` כדי להתקין את מטפל הרישום:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

מצוין, עכשיו פתרנו את עניין רישום הכלים. בואו נראה איך נוכל לקרוא לכלים.

### -4- טיפול בקריאה לכלי

כדי לקרוא לכלי, עלינו להגדיר מטפל בקשות נוסף, הפעם כזה שמטפל בבקשה המציינת לאיזו תכונה לקרוא ועם אילו ארגומנטים.

**Python**

בואו נממש פונקציה כגון `handle_call_tool` ונעביר אותה לשרת בתור `on_call_tool=handle_call_tool`. בתוך הפונקציה הזו, עלינו לחלץ את שם הכלי ואת הארגומנט שלו ולוודא שהארגומנטים תקפים עבור הכלי הרלוונטי. אפשר לאמת את הארגומנטים בפונקציה הזו או בהמשך, בתוך הכלי עצמו.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

כך זה עובד:

- שם הכלי והארגומנטים שלו מגיעים מפרמטרי הבקשה, `params.name` ו `params.arguments`.

- הכלי נקרא באמצעות `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. אימות הארגומנטים מתבצע במאפיין `handler` שמצביע על פונקציה; אם האימות נכשל, תיזרק חריגה. 

וזהו, כעת יש לנו הבנה מלאה של רישום כלים וקריאה אליהם באמצעות שרת ברמה נמוכה.

ראו את [הדוגמה המלאה](./code/README.md) כאן

## מטלה

הוסיפו כלי לתיקיית tools ולאינדקס שלה. עבור משאבים או הנחיות,
הוסיפו גם את המטפלים והרישומים המתאימים.

השתמשו ב [הדוגמאות המלאות](./code/README.md) כנקודת התחלה.

## סיכום

בפרק הזה ראינו כיצד פועלת גישת השרת ברמה נמוכה וכיצד היא יכולה לעזור לנו ליצור ארכיטקטורה נוחה שאפשר להמשיך לבנות עליה. דנו גם באימות, והוצגו בפניכם דרכים לעבוד עם ספריות אימות כדי ליצור סכמות לאימות קלט.

## בדקו את הבנתכם

מדוע יש לאמת ארגומנטים במטפל ברמה נמוכה? מתקשר יכול לשלוח קלט לא תקף;
על המטפל לדחות אותו במקום להניח שהוא תואם לסכמה שפורסמה.

## מה הלאה

חזרו אל [מסלול הלמידה](../README.md#your-learning-path) או עיינו ב
[איסוף מידע של MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->