# הגדרת לקוחות מארחים פופולריים של MCP

שיעור זה מתמקד ב [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים; אופציונלי. **הערכת זמן:** 45–90 דקות, לא כולל
ההתקנה. **דרישת קדם:** [השרת הראשון שלך](../01-first-server/README.md).

**מסלול אופציונלי:** מ [השרת הראשון שלך](../01-first-server/README.md);
ואז חזור אל [מסלול הלמידה](../README.md#your-learning-path).

> [!NOTE]
> דוגמאות HTTP במדריך זה משתמשות בתעבורת **Streamable HTTP** המוגשת בנקודת הקצה
> של השרת `/mcp` נקודת קצה (למשל `http://localhost:8080/mcp`). ה
> תעבורת HTTP+SSE הישנה (`/sse` נקודת קצה) הוצאה משימוש במפרט MCP
> `2025-03-26`; יש להשתמש בה רק עבור שרתים ישנים שטרם עברו הסבה.
> ה `localhost` דוגמאות אלה מיועדות לשימוש מקומי בלבד. שרתים מרוחקים דורשים HTTPS ו
> אימות והרשאה מתאימים.

מדריך זה מסביר כיצד להגדיר שרתי MCP ולהשתמש בהם עם יישומי מארח AI פופולריים
יישומים. לכל מארח יש גישת תצורה משלו. בדקו את
התיעוד שלו כדי לוודא תמיכה בגרסת הפרוטוקול ובתכונות של השרת.

## מה תלמדו

לזהות מארח ואת לקוחות MCP שלו, לבחור חיבור מקומי או HTTP, וכן
לבדוק אילו הרשאות דרושות לשרת לפני החיבור.

## מהו מארח MCP?

מארח **MCP** הוא יישום AI שיוצר לקוח MCP עבור כל
שרת שאליו הוא מתחבר. המארח הוא הממשק שבו משתמשים; הלקוחות
מחליפים הודעות עם שרתים, המספקים כלים ונתונים.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## דרישות קדם

- שרת MCP שאליו אפשר להתחבר (ראו [מודול 3.1 - השרת הראשון](../01-first-server/README.md))
- יישום המארח מותקן במערכת שלכם
- היכרות בסיסית עם קובצי תצורה של JSON

---

## 1. Claude Desktop

**Claude Desktop** הוא יישום שולחני רשמי של Anthropic עם תמיכה מובנית ב-MCP.

### התקנת Claude Desktop

1. הורידו את Claude Desktop מ- [claude.ai/הורדה](https://claude.ai/download)
2. התקינו והתחברו באמצעות חשבון Anthropic שלכם

### הגדרת Claude Desktop

Claude Desktop משתמש בקובץ תצורה של JSON כדי להגדיר שרתי MCP.
הנתיבים ושמות השרתים לדוגמה שלהלן הם מצייני מקום; החליפו אותם ב
פקודות עבור שרתים שהתקנתם. בדקו כל פקודה לפני הפעלתה.

**מיקום קובץ התצורה:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**תצורה לדוגמה:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### אפשרויות תצורה

| שדה | תיאור | דוגמה |
|-------|-------------|---------|
| `command` | קובץ ההפעלה שיש להריץ | `"python"`, `"node"`, `"npx"` |
| `args` | ארגומנטים של שורת הפקודה | `["-m", "my_server"]` |
| `env` | משתני סביבה | `{"API_KEY": "xxx"}` |
| `cwd` | ספריית עבודה | `"/path/to/server"` |

> **שרתים מרוחקים:** `claude_desktop_config.json` מפעיל שרתי (stdio)
> מקומיים. כדי לחבר את Claude Desktop לשרת Streamable HTTP מרוחק, פתחו את
> **הגדרות ← מחברים ← הוספת מחבר מותאם אישית** והזינו את
> `https://.../mcp` כתובת ה-URL של השרת. ראו [התחברות לשרתי MCP מרוחקים](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### בדיקת ההגדרה

1. שמרו את קובץ התצורה
2. הפעילו מחדש את Claude Desktop לחלוטין (סגרו ופתחו מחדש)
3. פתחו שיחה חדשה
4. חפשו את סמל 🔌 המציין שרתים מחוברים
5. נסו לבקש מ-Claude להשתמש באחד מהכלים שלכם

### פתרון בעיות ב-Claude Desktop

**השרת לא מופיע:**
- בדקו את תחביר קובץ התצורה באמצעות מאמת JSON
- ודאו שנתיב הפקודה נכון
- בדקו את יומני Claude Desktop: עזרה ← הצגת יומנים

**השרת קורס בעת ההפעלה:**
- בדקו תחילה את השרת באופן ידני במסוף
- בדקו שמשתני הסביבה מוגדרים כראוי
- ודאו שכל התלויות מותקנות

---

## 2. VS Code עם GitHub Copilot

VS Code תומך ב-MCP באמצעות הרחבות של GitHub Copilot Chat.

### דרישות קדם של VS Code

1. מותקן VS Code 1.99 ומעלה
2. מותקנת ההרחבה GitHub Copilot
3. מותקנת ההרחבה GitHub Copilot Chat

### הגדרת VS Code

עבור הפעלה חדשה של Copilot, פעלו לפי [השיעור על VS Code](../04-vscode/README.md)
והשתמשו בתצורת Copilot המקורית. הדוגמאות שלהלן משתמשות בתבנית הישנה
המנוהלת על ידי העורך עבור Local harness שהוצא משימוש; ניתן להעביר אל Copilot
ערכים קיימים מתאימים. ראו את [מדריך התצורה](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
לקבלת מידע על התבניות והמגבלות השונות.

**תצורת סביבת עבודה מדור קודם** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

השתמשו ב- `"type": "http"` עבור שרתים המשתמשים בתעבורת Streamable HTTP, וב- `"type": "sse"` רק עבור שרתים שעדיין משתמשים בתעבורת HTTP+SSE הישנה.

**תצורת משתמש מדור קודם:** רשומות משתמש המנוהלות על ידי העורך משתמשות באותה
`servers` תבנית, למשל:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

ראו [שימוש בשרתי MCP ב-VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) לקבלת כל האפשרויות.

### שימוש ב-MCP ב-VS Code

1. פתחו הפעלת צ'אט ובחרו ב- **Copilot** כיעד ההפעלה.
2. בחרו **הגדרת כלים** בשדה הקלט של הצ'אט כדי לראות את כלי MCP ולהפעיל או להשבית אותם
3. השתמשו בשפה טבעית כדי להפעיל כלים: "חשבו 25 * 48 באמצעות המחשבון"

### פתרון בעיות ב-VS Code

**שרתי MCP לא נטענים:**
- בדקו בחלונית Output ← "MCP" אם מופיעות הודעות שגיאה ביומן
- טענו מחדש את החלון: Ctrl+Shift+P ← "Developer: Reload Window"
- ודאו תחילה שהשרת פועל באופן עצמאי

---

## 3. Cursor

**Cursor** הוא עורך קוד המיועד בראש ובראשונה ל-AI, עם תמיכה מובנית ב-MCP.

### התקנת Cursor

1. הורידו את Cursor מ- [cursor.com](https://cursor.com)
2. התקינו והתחברו

### הגדרת Cursor

Cursor משתמש בתבנית תצורה דומה לזו של Claude Desktop.

**מיקום קובץ התצורה:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**תצורה לדוגמה:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

ה `github` רשומה משתמשת בשרת MCP המרוחק הרשמי של GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); חבילת npm הישנה `@modelcontextprotocol/server-github` הוצאה מהארכיון ואינה מתוחזקת. `${env:GITHUB_PAT}` קוראת אסימון גישה אישי ל-GitHub ממשתני הסביבה שלכם, כך שהאסימון אינו נשמר בקובץ.

### שימוש ב-MCP ב-Cursor

1. פתחו את צ'אט ה-AI של Cursor (Ctrl+L / Cmd+L)
2. כלי MCP מופיעים אוטומטית בהצעות
3. בקשו מה-AI לבצע משימות באמצעות שרתים מחוברים

---

## 4. Cline

**Cline** הוא סוכן קוד פתוח הפועל כהרחבה של VS Code, כתוסף של JetBrains וככלי שורת פקודה. בכולם יש תמיכה זהה ב-MCP. הסעיפים שלהלן מתייחסים ל-CLI.

### התקנת Cline

```bash
npm install -g cline
```

### הגדרת Cline

התחברו או הגדירו תחילה ספק מודל:

```bash
cline auth
```

הוסיפו שרתי MCP באמצעות אשף אינטראקטיבי. עבור שרת stdio, כל מה שמופיע אחרי `--` הוא הפקודה והארגומנטים שלה; בשרתים מרוחקים יש לציין תעבורה וכתובת URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

האשף דורש מסוף אינטראקטיבי (TTY).

### שימוש ב-Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ראו `cline --help` וגם [cline.bot](https://cline.bot) לקבלת כל האפשרויות.

---

## 5. Windsurf

**Windsurf** הוא עורך קוד נוסף המבוסס על AI ותומך ב-MCP.

### הגדרת Windsurf

Windsurf הוא כעת חלק מ-Devin Desktop, ותהליך ההגדרה של MCP השתנה. שרתי MCP מוגדרים בקובץ `mcp_config.json` עבור פרויקט, או (שנשמר במאגר) או עבור המשתמש. מיקומי הקבצים והתבנית מתוארים ב [תיעוד MCP](https://docs.windsurf.com/windsurf/cascade/mcp). יש תמיכה בתעבורות stdio, Streamable HTTP ו-SSE.

---

## השוואה בין סוגי תעבורה

בדקו בתיעוד העדכני של המארח אילו תעבורות וגרסאות פרוטוקול
נתמכות. MCP מגדיר שתי תעבורות תקניות:

- **stdio** (קלט תקני/ופלט) מחברת מארח לתהליך מקומי שהוא מפעיל.
- **Streamable HTTP** יכולה להתחבר לשרת מקומי או מרוחק (נקודת קצה בדרך כלל
  `/mcp`).

HTTP+SSE מדור קודם (`/sse`) הוצאה משימוש. חלק מהמארחים עדיין מקבלים אותה עבור
שרתים ישנים, אך על שרתים חדשים להשתמש ב-Streamable HTTP.

---

## פתרון בעיות נפוצות

### השרת לא מופעל

1. **בדקו תחילה את השרת באופן ידני:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **בדקו את נתיב הפקודה:**
   - השתמשו בנתיבים מוחלטים במידת האפשר
   - ודאו שקובץ ההפעלה נמצא ב-PATH

3. **בדקו את התלויות:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### השרת מתחבר אך הכלים אינם פועלים

1. **בדקו את יומני השרת** - ברוב המארחים יש אפשרויות לרישום ביומן
2. **ודאו שהכלים רשומים** - השתמשו ב-MCP Inspector לבדיקה
3. **בדקו את ההרשאות** - כלים מסוימים זקוקים לגישה לקבצים או/לרשת

### משתני הסביבה לא מועברים

- חלק מהמארחים מסננים משתני סביבה
- השתמשו בשדה `env` התצורה במפורש
- הימנעו מנתונים רגישים בקובצי תצורה (השתמשו בניהול סודות)

---

## שיטות עבודה מומלצות לאבטחה

1. **לעולם אל תשמרו מפתחות API** בקובצי תצורה
2. **השתמשו במשתני סביבה** לנתונים רגישים
3. **הגבילו את הרשאות השרת** לנחוץ בלבד
4. **בדקו את קוד השרת** לפני מתן גישה למערכת שלכם
5. **השתמשו ברשימות היתרים** לגישה למערכת הקבצים ולרשת

## בדקו את הבנתכם

מדוע חשוב לבדוק שרת לפני הוספתו למארח? לכלים של שרת עשויה להיות גישה אל
קבצים או רשתות באמצעות ההרשאות שניתנו במחשב שלכם.

## סיכום

מארח MCP מתחבר לכל שרת באמצעות לקוח. בחרו תעבורה
הנתמכת בשני הצדדים, ובדקו את הרשאות השרת לפני החיבור.

---

## השלב הבא

חזרו אל [מסלול הלמידה](../README.md#your-learning-path). לחומרים קשורים
עיינו ב- [MCP Inspector](../13-mcp-inspector/README.md),
[השרת הראשון שלכם](../01-first-server/README.md), או ב-
[נושאים מתקדמים](../../05-AdvancedTopics/README.md).

---

## משאבים נוספים

- [תיעוד MCP של Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [שימוש בשרתי MCP ב-VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [מפרט MCP - תעבורות](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [תיעוד MCP של Cursor](https://cursor.com/docs/context/mcp)
- [מרשם השרתים הרשמי של MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->