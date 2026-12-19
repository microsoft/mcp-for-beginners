# ניפוי באגים באמצעות MCP Inspector

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 30–45 דקות, לא כולל התקנה והגדרה.
**דרישות קדם:** [השרת הראשון שלך](../01-first-server/README.md) ו-
[Streamable HTTP](../06-http-streaming/README.md).

**מסלול הלמידה:** [הקודם: Streamable HTTP](../06-http-streaming/README.md) |
[הבא: אבטחת MCP](../../02-Security/README.md).

> [!NOTE]
> הדוגמאות ברשת במדריך הזה משתמשות בתעבורת **Streamable HTTP** של
> (`--transport http`) ובנקודת הקצה של השרת `/mcp` . תעבורת HTTP+SSE הישנה יותר
> נקודת הקצה (`/sse` הוצאה משימוש במפרט MCP) ; השתמשו ב- `2025-03-26`רק כדי לבדוק שרתים ישנים שעדיין לא עברו לתעבורה החדשה.
> `--transport sse` MCP Inspector הוא כלי חיוני לניפוי באגים, המאפשר לבדוק ולפתור בעיות בשרתי MCP באופן אינטראקטיבי, בלי להזדקק ליישום מארח AI מלא. אפשר לחשוב עליו כעל "Postman ל-MCP" — הוא מספק ממשק חזותי לשליחת בקשות, לצפייה בתשובות ולהבנת התנהגות השרת.

מה **MCP Inspector** מאפשר לך לבדוק אינטראקטיבית את שרתי ה-MCP שלך ולפתור בהם בעיות, בלי להזדקק ליישום מארח AI מלא. אפשר לחשוב עליו כעל "Postman ל-MCP" — הוא מספק ממשק חזותי לשליחת בקשות, לצפייה בתשובות ולהבנת התנהגות השרת.

## מה תלמדו

להתחבר לשרת באמצעות Inspector, לבדוק את הכלים והתשובות שלו ולהשתמש בפרטי שגיאה
כדי לפתור בעיות בבקשה.

## למה להשתמש ב-MCP Inspector?

בעת בניית שרתי MCP, תיתקלו לעיתים קרובות באתגרים הבאים:

- **"האם השרת שלי בכלל פועל?"** — Inspector מציג את מצב החיבור
- **"האם הכלים שלי נרשמו כראוי?"** — Inspector מציג את כל הכלים הזמינים
- **"מהו פורמט התשובה?"** — Inspector מציג את תשובות ה-JSON המלאות
- **"למה הכלי הזה לא עובד?"** — Inspector מציג הודעות שגיאה מפורטות

## דרישות קדם

- Node.js 26.14.0 LTS (לבדיקות בשורת הפקודה)
- npm (מגיע עם Node.js)
- שרת MCP לבדיקה (ראו [מודול 3.1 — השרת הראשון](../01-first-server/README.md))

## התקנה

גרסה 2.17.0 של Inspector מושפעת מהודעת אבטחה [של הפרויקט במעלה הזרם](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
השתמשו במקום זאת בגרסה המתוקנת 2.18.0.

כדי להריץ את הפקודות האלה, גרסה 2.18.0 צריכה להיות זמינה ברישום npm שלכם.
אם הרישום לא מוצא את הגרסה הזאת, השתמשו ב
[הוראות לבנייה מקוד המקור](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
כחלופה לשימוש ב-CLI בלבד, במקום להתקין גרסה ישנה יותר.

### אפשרות 1: הפעלה באמצעות npx (מומלץ לבדיקה מהירה)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### אפשרות 2: התקנה גלובלית

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### אפשרות 3: הוספה לפרויקט

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

הוסיפו ל- `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## התחברות לשרת

בחרו את דור הפרוטוקול **המודרני** בממשק המשתמש. פקודות CLI צריכות לכלול את
`--protocol-era modern`; ברירת המחדל עבור יעד חד-פעמי יכולה להיות הדור הישן.
החלופה של בנייה מקוד המקור שלמעלה מיועדת ל-CLI, ולא לממשק האינטרנט.

לדוגמה מקומית מלאה, עקבו אחר
[מדריך TypeScript לשרת הראשון](../01-first-server/solution/typescript/README.md):
התקינו ובנו אותו, ולאחר מכן השתמשו בפקודת Inspector CLI שלו כדי להציג את ה `add`
כלי. הפקודות שלהלן משתמשות בנתיבי שרת לדוגמה; החליפו אותם בנתיבים
של השרת שלכם.

### שרתי stdio (תהליך מקומי)

לשרתים שמתקשרים באמצעות קלט תקני/ופלט:

Inspector מפעיל את השרת עם סביבת עבודה מינימלית, ולכן משתני מעטפת
לא מועברים אליו אוטומטית. השתמשו ב- `-e` רק עבור ערכים שאינם רגישים.
עבור שרתים שדורשים פרטי אימות, השתמשו במנגנון מאובטח לפרטי אימות
שמתאים לסביבה שלכם, במקום להעביר סודות כארגומנטים.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

ארגומנטים של פקודות עשויים להופיע ברשימות התהליכים ובהיסטוריית המעטפת. אל
תכללו פרטי אימות אמיתיים בשורת הפקודה.

### שרתי Streamable HTTP (רשת)

לשרתים שפועלים כשירותי HTTP:

1. הפעילו תחילה את השרת:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. הפעילו את Inspector והתחברו:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## סקירה כללית של ממשק Inspector

התרשים הרעיוני הבא מדגים הפעלת Inspector; הוא אינו
צילום מסך מדויק של הממשק הנוכחי:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## בדיקת כלים

### הצגת הכלים הזמינים

סכמת קלט מתארת את הפרמטרים שכלי מקבל.

1. לחצו על הכרטיסייה **כלים** ב-
2. Inspector קורא אוטומטית ל- `tools/list`
3. תראו את כל הכלים הרשומים, יחד עם:
   - שם הכלי
   - תיאור
   - סכמת הקלט (פרמטרים)

### הפעלת כלי

1. בחרו כלי מהרשימה
2. מלאו את הפרמטרים הנדרשים בטופס
3. לחצו על **הפעלת הכלי**
4. צפו בתשובה בחלונית התוצאות

**דוגמה: בדיקת כלי מחשבון**

זוהי תוצאה להמחשה; הנוסח המדויק תלוי בשרת.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### ניפוי שגיאות בכלים

כאשר כלי נכשל, Inspector מציג:

הדוגמה הבאה ממחישה שגיאת פרוטוקול. כשל של כלי עשוי במקום זאת
להחזיר תוצאת כלי עם `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

קודי שגיאה נפוצים:
| קוד | משמעות |
|------|---------|
| -32700 | שגיאת ניתוח (JSON לא תקין) |
| -32600 | בקשה לא תקינה |
| -32601 | השיטה לא נמצאה |
| -32602 | פרמטרים לא תקינים |
| -32603 | שגיאה פנימית |

---

## בדיקת משאבים

### הצגת משאבים

URI מזהה משאב; סוג MIME שלו מתאר את סוג התוכן שהוא
מחזיר, למשל `application/json`.

1. לחצו על הכרטיסייה **משאבים** ב-
2. Inspector קורא ל- `resources/list`
3. תראו:
   - URI של משאבים
   - שמות ותיאורים
   - סוגי MIME

### קריאת משאב

1. בחרו משאב
2. לחצו על **קריאת משאב**
3. צפו בתוכן שהוחזר

**פלט להמחשה:** המשאב והתוכן של השרת שלכם יהיו שונים.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## בדיקת הנחיות

### הצגת הנחיות

1. לחצו על הכרטיסייה **הנחיות** ב-
2. Inspector קורא ל- `prompts/list`
3. צפו בתבניות ההנחיה הזמינות

### קבלת הנחיה

1. בחרו הנחיה
2. מלאו את הארגומנטים הנדרשים, אם יש כאלה
3. לחצו על **קבלת הנחיה**
4. צפו בהודעות ההנחיה לאחר העיבוד

---

## ניתוח יומן ההודעות

יומן ההודעות מציג הודעות של פרוטוקול MCP. `2026-07-28` אין לו
`initialize` לחיצת יד, ואין הכרח שבקשה תישלח תחילה. כל שרת חייב
לממש את `server/discover`; לקוח רשאי לקרוא לו, או לשלוח תחילה
בקשה רגילה, מכיוון שכל בקשה כוללת את הגרסה והיכולות שלה
ב- `_meta`.

שני תמלילי התקשורת שלהלן הם **דוגמאות לשני סדרי פעולות תקינים**, ולא כלל
ש-Inspector או לקוח אחר פועלים לפיו. הם מקוצרים: הושמטו מהם פרטי בקשה ותוכן נדרשים
לשם קריאות. השתמשו בדוגמת ה-HTTP המלאה
[במדריך הידני](../08-testing/README.md#manual-testing) עבור בקשות גולמיות.

**דוגמה א׳: הלקוח הזה מגלה יכולות תחילה.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**דוגמה ב׳: הלקוח הזה מדלג על גילוי היכולות.** `tools/list` היא הבקשה המודרנית הראשונה
והיא מצליחה:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

שלב ה- `first-request-without-discovery` בתמליל המשותף של
[תעבורת 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) בודק את
דוגמה ב׳ מול שרת אמיתי. הפעילו אותה באמצעות
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### מה לחפש

- **בקשה/זוגות של תשובות**: לכל `→` צריכה להיות תשובה תואמת `←`
- **הודעות שגיאה**: חפשו `"error"` בתשובות
- **תזמון**: פערים גדולים עשויים להעיד על בעיות ביצועים
- **גרסת הפרוטוקול**: השדה `_meta` בכל בקשה מצהיר על גרסה מתוך אלה של השרת `supportedVersions`; גרסה שאינה נתמכת מחזירה שגיאה `-32022`

---

## שילוב עם VS Code

אפשר להפעיל את Inspector ישירות מתוך VS Code:

### שימוש ב-launch.json

פתחו את הדוגמה הבנויה של [שרת TypeScript הראשון](../01-first-server/solution/typescript/README.md)
כמרחב העבודה של VS Code. התצורות הבאות משתמשות ב-
`build/index.js`שלו; בנו תחילה את הדוגמה.

תחילה, צרו ערך אקראי חדש עבור `MCP_INSPECTOR_API_TOKEN` בסביבה
שבה אתם מפעילים את VS Code. לדוגמה, במעטפת שבה Node.js זמין:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

הפעילו את VS Code מתוך אותה סביבה, כך שהמשימות ותצורת ההפעלה שלו
יקבלו ממנה את אותו ערך. אל תשתפו את האסימון.

הוסיפו ל- `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### שימוש במשימות

הוסיפו ל- `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

המשימה והדפדפן משתמשים באותו אסימון שסופק דרך הסביבה. המשימה מכבה
את חלון הדפדפן ש-Inspector פותח בעצמו; ה- `endsPattern` ממתין להודעת המוכנות של שירות ה-
אינטרנט. שמרו בסוד את האסימון ואת כתובת ה-URL המקומית.

---

## תרחישי ניפוי באגים נפוצים

### תרחיש 1: אי אפשר להתחבר לשרת

**תסמינים:** Inspector מציג "מנותק" או נתקע ב"מתחבר..."

**רשימת בדיקה:**
1. ✅ האם פקודת השרת נכונה?
2. ✅ האם כל התלויות מותקנות?
3. ✅ האם נתיב השרת מוחלט או יחסי לספרייה הנוכחית?
4. ✅ האם הוגדרו משתני הסביבה הנדרשים?

**שלבי ניפוי באגים:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### תרחיש 2: הכלים לא מופיעים

**תסמינים:** הכרטיסייה "כלים" מציגה רשימה ריקה

**סיבות אפשריות:**
1. הכלים לא נרשמו במהלך אתחול השרת
2. השרת קרס לאחר ההפעלה
3. `tools/list` ה-handler מחזיר מערך ריק

**שלבי ניפוי באגים:**
1. בדקו ביומן ההודעות את תשובת `tools/list` התגובה
2. הוסיפו רישום ליומן בקוד רישום הכלים
3. ודאו שקיימות `@mcp.tool()` ההערות (decorators) (Python)

### תרחיש 3: הכלי מחזיר שגיאה

**תסמינים:** הקריאה לכלי מחזירה תשובת שגיאה

**גישת ניפוי באגים:**
1. קראו בעיון את הודעת השגיאה
2. בדקו שסוגי הפרמטרים תואמים לסכמה
3. הוסיפו try/ו-catch עם הודעות שגיאה מפורטות
4. בדקו ביומני השרת אם מופיעות עקבות מחסנית

**דוגמה לטיפול משופר בשגיאות:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### תרחיש 4: תוכן המשאב ריק

**תסמינים:** המשאב מוחזר, אבל התוכן ריק או null

**רשימת בדיקה:**
1. ✅ נתיב הקובץ או ה-URI נכונים
2. ✅ לשרת יש הרשאה לקרוא את המשאב
3. ✅ תוכן המשאב מוחזר כראוי

---

## תכונות מתקדמות של Inspector

### כותרות מותאמות אישית (HTTP ו-SSE)

הפקודות האלה משתמשות באסימון לדוגמה. הימנעו מהעברת פרטי אימות אמיתיים
בשורת הפקודה, שבה תהליכים אחרים או היסטוריית המעטפת עלולים לחשוף אותם.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### עקבות מחסנית עבור שגיאות Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (או `DEBUG`) גורם ל-Inspector להדפיס עקבות מחסנית מלאות בעת כשל. כדי לראות מה השרת שלכם עושה, עיינו בפלט stderr שלו, שמוצג בידי Inspector בממשק האינטרנט, וכן בהודעות בחלונית ההיסטוריה.

### הקלטת הפעלות

Inspector יכול לייצא יומני הודעות לצורך ניתוח מאוחר יותר:
1. לחצו על **ייצוא יומן** בחלונית ההודעות
2. שמרו את קובץ ה-JSON
3. לפני השיתוף, הסירו פרטי אימות, אסימונים, נתונים אישיים ומידע
   רגיש אחר מהיומן.

---

## שיטות עבודה מומלצות

1. **בדקו מוקדם ולעיתים קרובות** — השתמשו ב-Inspector במהלך הפיתוח, ולא רק כשמשהו מתקלקל
2. **התחילו בפשטות** — בדקו תחילה את החיבור הבסיסי, לפני קריאות מורכבות לכלים
3. **בדקו את הסכמה** — שגיאות רבות נובעות מאי-התאמה בסוגי הפרמטרים
4. **קראו את הודעות השגיאה** — הודעות השגיאה של MCP בדרך כלל מפורטות
5. **השאירו את Inspector פתוח** — כך תוכלו לזהות בעיות תוך כדי הפיתוח

---

## סיכום

Inspector עוזר לגלות ולהפעיל את התכונות של השרת, וכן לחקור
תשובות. השתמשו במצב הפרוטוקול המודרני בדוגמאות שבשיעור הזה.

## בדקו את הבנתכם

1. מה Inspector מציג בעת הצגת רשימת הכלים?
2. האם קריאה מוצלחת לכלי מקומי מוכיחה שפריסה מרוחקת מאובטחת?

רשימת הכלים מתארת את הכלים הזמינים בשרת. קריאה מוצלחת עוזרת
לבדוק את ההתנהגות, אך אינה מוכיחה שפריסה מרוחקת מאובטחת.

## מה הלאה

המשיכו אל [אבטחת MCP](../../02-Security/README.md). לאחר מכן עבדו על
[אימות פשוט](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), וגם על
[אבטחה עם Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
לאחר מכן, חזרו אל [בדיקות](../08-testing/README.md) ו-
[פריסה](../09-deployment/README.md).

---

## משאבים נוספים

- [מאגר GitHub של MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [מפרט MCP — הודעות פרוטוקול](https://modelcontextprotocol.io/specification/2026-07-28/)
- [מפרט JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->