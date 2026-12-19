# אפליקציות MCP

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתקדם; לא חובה. **הערכת זמן:** 60–120 דקות, לא כולל
ההכנה. **דרישת קדם:** בנו ובדקו שרת במסגרת
[מסלול הלמידה המרכזי](../README.md#your-learning-path).

**נתיב אופציונלי:** עיינו ב
[הפקת MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) או
חזרו אל [מסלול הלמידה](../README.md#your-learning-path).

MCP Apps מאפשר לשרת לספק ממשק אינטראקטיבי לצד כלי
ותוצאתו. מארח תואם יכול להציג את הממשק הזה, כך שלומד יוכל לעבוד
עם התוצאה בלי לבנות ממשק קדמי נפרד.

## סקירה כללית

השיעור הזה מציג את ההרחבה MCP Apps ומראה כיצד לבנות ול
נסות אפליקציה פשוטה במארח תואם.

## מטרות הלמידה

עבור דוגמת TypeScript המלאה ב־ `code/typescript/my-app`, הריצו
`npm ci` ולאחר מכן `npm test` מאותה ספרייה. הבדיקה בונה את ממשק המשתמש
ומשתמשת בלקוח SDK רשמי דרך stdio כדי לקרוא לכל כלי ולקרוא כל
משאב. הדוגמאות משתמשות ב-SDK מודולרי בגרסה 2.4.0, בהרחבת MCP Apps בגרסה 2.0.4,
ובפרוטוקול `2026-07-28`.

בסוף שיעור זה, תוכלו:

- להסביר מהן אפליקציות MCP.
- מתי להשתמש באפליקציות MCP.
- לבנות ולשלב אפליקציות MCP משלכם.

## אפליקציות MCP - איך זה עובד

הרעיון מאחורי MCP Apps הוא לספק תגובה שהיא למעשה רכיב שמיועד להצגה. רכיב כזה יכול לכלול גם תוכן חזותי וגם אינטראקטיביות, למשל לחיצות על כפתורים, קלט מהמשתמש ועוד. נתחיל בצד השרת ובשרת ה-MCP שלנו. כדי ליצור רכיב MCP App צריך ליצור כלי וגם משאב יישום. שני החלקים האלה מחוברים באמצעות resourceUri. 
הקטעים שלהלן ממחישים את החלקים; השתמשו ב
[דוגמה מלאה](./code/typescript/README.md) עבור כל הייבואים, רישומי משאב
והוראות האתחול.

הנה דוגמה. בואו ננסה לדמיין מה מעורב ואילו חלקים עושים כל דבר:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

תצוגה זו מתארת את הארכיטקטורה ליצירת רכיב ולוגיקתו.

```mermaid
flowchart LR
  subgraph Backend[Backend: שרת MCP]
    T["רישום כלים: registerAppTool()"]
    C["רישום משאב רכיב: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[דף אינטרנט אב]
    H[אפליקציית מארח]
    IFRAME[מיכל IFrame]
    H -->|הזרקת ממשק אפליקציית MCP| IFRAME
  end

  subgraph Frontend[Frontend: אפליקציית MCP בתוך IFrame]
    UI["ממשק משתמש: mcp-app.html"]
    EH["מטפלי אירועים: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|קליק מפעיל קריאה לכלי בשרת| T
  T -->|נתוני תוצאת הכלי| EH
  EH -->|שליחת הודעה לדף האב| H
```

ננסה לתאר אחר כך את תחומי האחריות עבור ה-backend וה-frontend בהתאמה.

### ה-backend

יש שתי משימות שעלינו להשלים כאן:

- רישום הכלים שאנו רוצים לתקשר איתם.
- הגדרת הרכיב.

**רישום הכלי**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

הקוד שלמעלה מתאר את ההתנהגות, שם הוא חושף כלי בשם `get-time`. הוא לא מקבל קלטים אך בסופו של דבר מייצר את השעה הנוכחית. יש לנו אפשרות להגדיר `inputSchema` לכלים שבהם אנחנו צריכים לקבל קלט ממשתמש.

**רישום הרכיב**

בקובץ עצמו, אנחנו גם צריכים לרשום את הרכיב:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// רשום את המשאב, שמחזיר את ה-HTML/JavaScript המאוחד לממשק המשתמש.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

שימו לב איך מציינים את `resourceUri` כדי לחבר את הרכיב עם הכלים שלו. מעניין גם הקריאות שבהן אנחנו טוענים את קובץ הממשק ומחזירים את הרכיב.

### ה-frontend של הרכיב

כמו ב-backend, יש כאן שני חלקים:

- frontend שנכתב ב-HTML טהור.
- קוד המטפל באירועים ומה לעשות, למשל קריאת כלים או שליחת הודעות לחלון האב.

**ממשק משתמש**

בואו נעיף מבט בממשק המשתמש.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**חיבור אירועים**

החלק האחרון הוא חיבור האירועים. זאת אומרת אנחנו מזהים איזה חלק בממשק שלנו צריך מאזיני אירועים ומה לעשות כאשר האירועים מתרחשים:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// קבל הפניות לאלמנטים
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// צור מופע אפליקציה
const app = new App({ name: "Get Time App", version: "1.0.0" });

// טיפול בתוצאות הכלי מהשרת. הגדר לפני `app.connect()` כדי להימנע מ-
// החמצת תוצאת הכלי ההתחלתית.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// חבר לחצן ללחיצה
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` מאפשר ל-UI לבקש נתונים חדשים מהשרת
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// התחבר למארח
app.connect();
```

כפי שניתן לראות מהדוגמה, זה קוד רגיל לחיבור אלמנטים ב-DOM לאירועים. שווה לציין את הקריאה ל-`callServerTool` שמביאה בסופו של דבר לקריאה לכלי ב-backend.

## מארחים עם תמיכה ב-MCP Apps ובלעדיה

MCP Apps היא הרחבה אופציונלית ויציבה בשם `io.modelcontextprotocol/ui`.
מארח שתומך בה מציין את ההרחבה בתוך
`io.modelcontextprotocol/clientCapabilities` בכל בקשה. ה־
[סקירה כללית של ההרחבות](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
מורה להתייחס להרחבה שהושמטה כאל הרחבה שאינה נתמכת, וששרת המציע
כלים משופרים באמצעות ממשק משתמש עדיין צריך להחזיר תוכן טקסטואלי משמעותי ללקוחות ש
אינם תומכים בהרחבת ממשק המשתמש.

| שלב | מארח שמפרסם `io.modelcontextprotocol/ui` | מארח ללא ההרחבה |
| --- | --- | --- |
| הצגת כלים | קורא את `_meta.ui.resourceUri` ועשוי לטעון מראש את `ui://` המשאב. | רואה כלי רגיל ואין לו שימוש במטא-נתונים של ממשק המשתמש. |
| קריאה לכלי | מציג את משאב ממשק המשתמש, בדרך כלל בתוך iframe בסביבת ארגז חול שמחילה `_meta.ui.csp`, ומעביר אליו את התוצאה. | מציג רק את התוכן של הכלי `content`, למשל מחרוזת השעה מתוך `get-time`. |
| פעולות המשך | האפליקציה קוראת ל- `callServerTool()` דרך המארח. | המודל או המשתמש קוראים לכלים ישירות. |
| מה השרת יכול להניח | רק שההרחבה הוכרזה. המארח עדיין יכול לבחור שלא להציג. | לא ניתן להניח דבר לגבי הרינדור. תוצאת הטקסט חייבת לעמוד בפני עצמה. |

כל כלי בדוגמה של השיעור הזה מחזיר תוצאת טקסט, ולכן הוא עדיין פועל ב
מארח שאינו יכול להציג את הממשק. בדיקת השרת של הדוגמה
[בדיקת שרת](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) משתמשת בלקוח SDK פשוט
שאינו מצהיר על תמיכה בהרחבת הממשק, קורא לכל הכלים ובודק את הטקסט
בכל תוצאה. כתרגול, אל תציבו מידע רק בממשק, ו
אל תתייחסו לתמיכה בפרוטוקול `2026-07-28` כתמיכה ב-MCP Apps; בדקו במקום זאת את ההרחבה
המוצהרת.

## התמודדות עם קלט משתמש

עד כה, ראינו רכיב עם כפתור שלחיצה עליו מפעילה כלי. בואו נראה אם נוכל להוסיף עוד אלמנטים לממשק כמו שדה קלט ולראות אם נוכל לשלוח ארגומנטים לכלי. ניישם פונקציונליות של שאלות נפוצות (FAQ). כך זה אמור לעבוד:

- יהיה כפתור ואלמנט קלט שבו המשתמש מקליד מילה לחיפוש, למשל "משלוח". זה יקרא לכלי ב-backend שעושה חיפוש בנתוני השאלות הנפוצות.
- כלי שתומך בחיפוש ה-FAQ שהוזכר.

בואו נוסיף את התמיכה הנדרשת ב-backend קודם:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

מה שאנו רואים כאן זה איך ממלאים את `inputSchema` ונותנים לו סכמת `zod` כך:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

בסכימה למעלה מצהירים שיש לנו פרמטר קלט בשם `query` שהוא אופציונלי עם ערך ברירת מחדל "shipping".

אוקיי, נמשיך ל-*mcp-app.html* לראות איזה ממשק משתמש צריך ליצור:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

התווית הגלויה מזהה את הקלט. לאחר מכן, הגדירו את הטיפול באירועים בתוך
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

בקוד שלמעלה:

- יוצרים הפניות לאלמנטים האינטראקטיביים בממשק.
- מטפלים בלחיצה על כפתור כדי לנתח את ערך השדה ומבצעים קריאה ל-`app.callServerTool()` עם `name` ו-`arguments` כאשר האחרון מעביר את `query` כערך.

מה שבאמת קורה בלחיצה על `callServerTool` הוא שהוא שולח הודעה לחלון האב והחלון הזה בסופו של דבר קורא לשרת ה-MCP.

### נסו את זה

כשננסה זאת, כעת אמור להופיע הדבר הבא:
התמונות האלה ממחישות את הדוגמה; ממשקי המארח עשויים להיות שונים.

![שדה שאילתת שאלות נפוצות עם תגובת טעינה וכפתור לקבלת תשובה לשאלה נפוצה](../../../../translated_images/he/faq.f78abe6b2cc68c83.webp)

וכאן ננסה עם קלט כמו "אחריות"

![שאילתת אחריות המציגה תשובת אחריות לשנה אחת ואת זמן השרת](../../../../translated_images/he/faq-input.3e276f1c3d7e061e.webp)

להריץ את הקוד, עברו ל-[Code section](./code/README.md)

## בדיקות ב-Visual Studio Code

כשהשרת לדוגמה פועל, בחר **Copilot** כהפעלת VS Code עבור
היעד. הפעל **MCP: Add Server**, בחר **HTTP**, והזן
`http://127.0.0.1:3001/mcp`. תן לשרת שם, ואז בחר **גלובלי** >
**Copilot גלובלי**. בדוק את בקשות האמון לפני אישורן. עיין ב
[הפניה לתצורה](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
למידע על יעדי תצורה אחרים.

בקש מהמארח להשתמש ב `get-faq` ולבדוק את פרטי קריאת הכלי. הבחירה של המודל
וממשק המארח עשויים להשתנות:

![‏VS Code מבקש הרשאה להפעיל את הכלי Search FAQ.](../../../../translated_images/he/vscode-run.16cbab9436499f32.webp)

לדוגמה, המארח עשוי להציג את ממשק השאלות והתשובות:

![ממשק שאלות נפוצות ב-VS Code המציג תשובה בנושא אחריות.](../../../../translated_images/he/vscode-ui.f2771dcfce25ca0f.webp)

## מטלה

צרו משחק אבן נייר ומספריים. הוא צריך לכלול את הדברים הבאים:

ממשק משתמש:

- רשימת בחירה נפתחת עם אפשרויות
- כפתור לשליחת הבחירה
- תווית המציגה מי בחר מה ומי ניצח

שרת:

- כלי אבן נייר ומספריים שמקבל "בחירה" כקלט. אמור גם להציג את בחירת המחשב ולקבוע מנצח.

## פתרון

[פתרון](./assignment/README.md)

## סיכום

MCP Apps מאפשר לשרת להציע ממשק לצד הנתונים שלו. מארח יכול
להציג את הממשק בתוך iframe ולהעביר את ההודעות שלו לשרת.
ספריות ל-JavaScript ול-React עוזרות לנהל את התקשורת הזו.

## נקודות עיקריות

הנה מה שלמדתם:

- MCP Apps הוא תקן חדש שעשוי להיות שימושי כשרוצים לספק גם נתונים וגם תכונות של ממשק משתמש.
- בידוד כשלעצמו אינו
  תחליף לבחינת האפליקציה, ההרשאות שלה ואמצעי האבטחה של המארח.

## בדקו את הבנתכם

האם עצם הצבת אפליקציה בתוך iframe הופכת אותה לבטוחה לסמוך עליה? לא. בדקו
גם את האפליקציה, ההרשאות, הטיפול בהודעות ואמצעי האבטחה של המארח.

## מה הלאה

חזרה אל [מסלול הלמידה](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->