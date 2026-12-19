# דוגמה לתצורה של VS Code

השיעור הזה מתמקד ב־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הגדירו שרת מקומי עבור Copilot ב־VS Code, ולאחר מכן השוו לתבנית התצורה הישנה המנוהלת על ידי
עורך.

## מה תלמדו

להוסיף שרת stdio ולבדוק את התוצאה של קריאה לכלי.

## דרישות קדם

השתמשו ב־VS Code עם Copilot וב־ [השרת הראשון ב־TypeScript](../../01-first-server/solution/typescript/README.md)
שנבנה בשכפול מלא של המאגר.

## הגדרת Copilot הנוכחית

בנו את [השרת הראשון ב־TypeScript](../../01-first-server/solution/typescript/README.md).
במהלך הפעלת Copilot, הריצו את **MCP: Add Server**, בחרו **Command (stdio)**,
והזינו `node` ולאחר מכן את הנתיב המוחלט אל ה־ `build/index.js`.
תנו לו את השם `hello-mcp` ובחרו באפשרות **Global** > **Copilot Global**. בקשו מ־Copilot
להשתמש ב־ `add` שלו ובדקו את תוצאת הכלי. עיינו ב־ [שיעור](../README.md)
לקבלת השלבים המלאים.

## דוגמה לתצורה מדור קודם

התצורה שלהלן היא דוגמה ישנה יותר המנוהלת על ידי העורך עבור ה־
Local harness שהוצא משימוש. ניתן להעביר רשומות מתאימות אל Copilot, אך את בקשת הקלט הספציפית ל־Local שבדוגמת .NET אי אפשר להעביר. עיינו ב־
לפני שימוש חוזר בה.
[מדריך התצורה](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
לפני שימוש חוזר בה.

### mcp.json המנוהל על ידי העורך מדור קודם

הנה קובץ לעיון, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). העתיקו אותו לתיקיית `.vscode` בתוך סביבת העבודה שפתחתם ב־VS Code.

שנו את רשומת השרת לפי הצורך כדי שתצביע על השרת שלכם, כולל הפקודה המלאה להפעלתו. השתמשו בנתיב מוחלט או ב־ `${workspaceFolder}`: נתיב יחסי כגון `build/index.js` פועל רק כאשר סביבת העבודה שפתחתם היא תיקיית השרת עצמו.

בקובץ הדוגמה שהוזכר לעיל, רשומת השרת נראית כך. היא מניחה שפתחתם את המאגר הזה כסביבת העבודה, ומפעילה את שרת TypeScript מתוך [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), לכן בנו את השרת הזה תחילה:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

ייתכן שתצטרכו להזין את תיקיית השורש של מאגר GitHub, שאפשר לאחזר באמצעות הפקודה, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

רשומת node.js תואמת להפעלת `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. רשומת .NET פועלת גם עם `${workspaceFolder}` במקום `${input:repository-root}` כאשר פתחתם את המאגר כסביבת העבודה.

- שנו את רשומת השרת הזו כך שתתאים למיקום קובץ השרת שלכם או לדרישות ההפעלה של השרת, בהתאם לסביבת הריצה ולמיקום השרת שבחרתם.

## שימוש בתכונות של השרת מדור קודם

- לחצו על סמל ה־ `play` לאחר שהוספתם את *mcp.json* לתיקיית *.vscode* ,

    שימו לב שסמל הכלים משתנה ומספר הכלים הזמינים גדל. סמל הכלים נמצא ממש מעל שדה הצ'אט ב־GitHub Copilot.

## הפעלת כלי בממשק מדור קודם

- הקלידו בחלון הצ'אט הנחיה שתואמת לתיאור הכלי שלכם. לדוגמה, כדי להפעיל את הכלי `add` הקלידו משהו כמו "add 3 to 20".

    אמור להופיע כלי מעל תיבת הטקסט של הצ'אט, עם אפשרות לבחור ולהפעיל אותו, כמו בתמונה הזו:

    ![ממשק הצ'אט הישן, המבקש אישור להפעלת כלי החיבור.](../../../../../translated_images/he/vscode-agent.d5a0e0b897331060.webp)

    בחירת הכלי אמורה להציג תוצאה מספרית של "23" אם ההנחיה שלכם הייתה כפי שתואר קודם.

## פתרון בעיות

אם Copilot לא מצליח להפעיל את השרת, בדקו שהשרת נבנה ושהנתיב המוחלט
שהוגדר מצביע אל `build/index.js`.

## בדיקת ההבנה

למה מתייחס `${workspaceFolder}` בדוגמה המנוהלת על ידי העורך? זו תיקיית ה־
שפתחתם ב־VS Code, ולכן נתיב השרת חייב להיות יחסי לתיקייה הזו. תצורת Copilot המקורית משתמשת בתבנית אחרת.
תיקייה. תצורת Copilot המקורית משתמשת בתבנית אחרת.

## סיכום

הגדרת Copilot הנוכחית והתצורה הישנה המנוהלת על ידי העורך משתמשות בתבניות שונות
לרישום שרת.

## מה הלאה

המשיכו עם תעבורת [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->