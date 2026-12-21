# דוגמה למחשבון ב-JavaScript

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הודעות האתחול
נשלחות אל stderr; stdout שמור להודעות MCP JSON-RPC. השתמשו ב-
Node.js 26.14.0 LTS.

הדוגמה האופציונלית הזו מלווה את [השרת הראשון שלך](../../01-first-server/README.md).
היא חושפת כלי חשבון ללקוח MCP מקומי, ללא שירות AI או מפתח API.

## מה תלמדו

להריץ ולבדוק מחשבון מקומי שחושף כלי חשבון באמצעות stdio.

## דרישות מקדימות

עיינו בשיעור „השרת הראשון” שלמעלה והשתמשו ב-Node.js 26.14.0 LTS.
‏Stdio פירושו קלט ופלט סטנדרטיים; השרת מקבל בקשות מ
לקוח מקומי דרך הזרמים האלה.

הנה המימוש של המחשבון ב [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## התקנה

מתוך `03-GettingStarted/samples/javascript`, הריצו:

```bash
npm install
```

## הרצה

```bash
npm start
```

השרת ממתין להודעות MCP בקלט הסטנדרטי; הוא אינו שרת אינטרנט.
לחצו על Ctrl+C כדי לעצור אותו. מארח MCP תואם חייב להפעיל אותו כתהליך משנה.

## בדיקה

הריצו את בדיקת ה-smoke המקומית באמצעות stdio. היא מפעילה את השרת, מציגה את כל הכלים של המחשבון וקוראת להם,
ובודקת חלוקה באפס:

```bash
npm test
```

הבדיקה בוחנת גילוי, את ארבע פעולות החשבון ושגיאה בעת חלוקה באפס.
אם חסרות תלויות, הריצו את שלב ההתקנה בתיקייה הזו;
אם השרת לא מופעל, בדקו שנבחרה הגרסה Node.js 26.14.0.

## בדיקת הבנתכם

למה `npm start` לא פותח דף אינטרנט? השרת הזה ממתין להודעות MCP
דרך stdio מלקוח.

## סיכום

המחשבון חושף כלי חשבון ללקוח מקומי באמצעות stdio.

## מה הלאה

המשיכו עם [הלקוח הראשון שלך](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->