# דוגמת מחשבון ב-TypeScript

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## מה תלמדו

להפעיל ולבדוק מחשבון מקומי שחושף כלי חשבון באמצעות stdio.

## דרישות מוקדמות

המחשבון הזה משתמש ב-SDK מודולרי 2.4.0 וב-stdio מודרני לכל בקשה. הודעות האתחול
נשלחות אל stderr; stdout שמור להודעות MCP JSON-RPC. השתמשו ב
Node.js 26.14.0 LTS.

דוגמה אופציונלית זו נלווית אל [השרת הראשון שלכם](../../01-first-server/README.md).
היא חושפת כלי חשבון ללקוח MCP מקומי, ללא שירות AI או מפתח API.
stdio הוא קלט ופלט סטנדרטיים; השרת מקבל בקשות מלקוח
מקומי דרך הזרמים האלה.

הנה מימוש המחשבון בקובץ [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

מתוך `03-GettingStarted/samples/typescript`, הריצו:

```bash
npm install
```

## הפעלה

```bash
npm start
```

השרת ממתין להודעות MCP בקלט הסטנדרטי; הוא אינו שרת אינטרנט.
לחצו על Ctrl+C כדי לעצור אותו. מארח MCP תואם חייב להפעיל אותו כתהליך משנה.

## בנייה ובדיקה

בנו בלי להפעיל שרת שפועל לאורך זמן:

```bash
npm run build
```

הריצו את בדיקת ה-smoke המקומית של stdio, שבונה את הדוגמה, מציגה את כל הכלים של המחשבון ומפעילה כל אחד מהם,
ובודקת חלוקה באפס:

```bash
npm test
```

הבדיקה מאמתת גילוי, את ארבע פעולות החשבון ושגיאה של חלוקה באפס.
אם חסרות תלויות, הריצו את שלב ההתקנה בתיקייה הזו;
אם הבנייה נכשלת, בדקו שנבחרה גרסת Node.js 26.14.0.

## בדקו את הבנתכם

למה `npm start` לא פותח דף אינטרנט? השרת הזה ממתין להודעות MCP
דרך stdio מלקוח.

## סיכום

מחשבון אופציונלי זה חושף כלי חשבון ללקוח מקומי דרך stdio.

## מה הלאה

המשיכו אל [הלקוח הראשון שלכם](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->