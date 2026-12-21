# צריכת שרת באמצעות Microsoft Foundry Toolkit for Visual Studio Code

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים; אפשרי. **זמן משוער לתכנון:** 45–90 דקות, לא כולל
ההתקנה. **דרישות קדם:** [השרת הראשון שלך](../01-first-server/README.md).

**מסלול אופציונלי:** התחל מ [השרת הראשון שלך](../01-first-server/README.md);
ואז חזור אל [מסלול הלמידה](../README.md#your-learning-path).

כשבונים סוכן AI, לא מדובר רק ביצירת תשובות חכמות; צריך גם לאפשר לסוכן לפעול. כאן נכנס לתמונה פרוטוקול הקשר המודל (MCP) מאפשר לסוכנים לגשת בקלות לכלים ולשירותים חיצוניים באופן עקבי. אפשר לחשוב עליו כמו על חיבור הסוכן לארגז כלים שהוא יכול *באמת* להשתמש בו.
זו רק אנלוגיה, לא המוצר Microsoft Foundry Toolbox; ראו
[Toolkit לעומת Toolbox לעומת גשר](#toolkit-vs-toolbox-vs-bridge).

נניח שאתם מחברים סוכן לשרת MCP של מחשבון. לפתע, הסוכן יכול לבצע פעולות חשבון רק באמצעות קבלת הנחיה כמו „כמה זה 47 כפול 89?” — בלי צורך לקודד לוגיקה באופן קשיח או לבנות ממשקי API מותאמים אישית.

## סקירה כללית

בשיעור הזה נלמד כיצד לחבר שרת MCP של מחשבון לסוכן באמצעות
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
וכך לאפשר לסוכן לבצע פעולות חשבון באמצעות שפה טבעית.

Microsoft Foundry Toolkit מייעל את הפיתוח והבדיקה של יישומי בינה מלאכותית גנרטיבית
עם מודלים מקומיים ומודלים המתארחים בענן.

*הערה*: בשלב זה, Toolkit תומך בתבניות MCP של Python ושל TypeScript.

## Toolkit לעומת Toolbox לעומת גשר

שלושה שמות דומים מציינים דברים שונים
([מילון מונחים](../../00-Introduction/glossary.md#foundry-toolkit)).

| שם | מה זה | מתי משתמשים בו | מידע נוסף |
| --- | --- | --- | --- |
| **Foundry Toolkit** | הרחבה ל-VS Code, שבה נשתמש בשיעור הזה | מפתחים סוכנים ושרתי MCP בעורך שלכם | [סקירה של Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | נקודת קצה מנוהלת של MCP בפרויקט Foundry, שמרכזת כלים רבים: שרתי MCP, ‏OpenAPI, ‏A2A, חיפוש באינטרנט ועוד | כמה סוכנים זקוקים לנקודת קצה משותפת ומנוהלת; נדרש Azure (משאבים בתשלום) | [סקירה של Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **גשר MCP** | תבנית בקורס: קוד המארח שלכם מציע לסוכן Foundry כלי MCP בתור כלי פונקציה | אתם רוצים שהקוד שלכם יאשר ויבצע כל קריאה | [שיעור 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) וגם [קריאה לפונקציות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit יכול ליצור שלד קוד התחלתי עבור toolbox. כלי Toolbox שמסומן כ
`require_approval=always` אינו חוסם `tools/call`לכן קוד הסוכן שלכם חייב
[לבקש תחילה את אישור המשתמש](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **הערה לגבי הפרוטוקול:** התאימות של Toolbox ל-MCP 2026-07-28 לא
> נבדקה; הקורס הזה אינו טוען לתאימות. עקבו אחר הנושא ב
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## יעדי למידה

בסיום השיעור תוכלו:

- להשתמש בשרת MCP באמצעות Microsoft Foundry Toolkit.
- להגדיר תצורת סוכן כך שתאפשר לו לגלות ולהשתמש בכלים שמספק שרת MCP.
- להשתמש בכלי MCP באמצעות שפה טבעית.

## הגישה

כך ניגשים לתהליך ברמה כללית:

- יוצרים סוכן ומגדירים את הנחיית המערכת שלו.
- יוצרים שרת MCP עם כלי מחשבון.
- מחברים את Agent Builder לשרת MCP.
- בודקים את הפעלת הכלים של הסוכן באמצעות שפה טבעית.

מצוין, עכשיו כשאנחנו מבינים את התהליך, נגדיר סוכן AI שישתמש בכלים חיצוניים באמצעות MCP וכך נרחיב את יכולותיו!

## דרישות קדם

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 ופרויקט Microsoft Foundry עם פריסת מודל.
  בקשות למודל עשויות לגרור חיובים.

## תרגיל: צריכת שרת

בתרגיל הזה תבנו, תפעילו ותשפרו סוכן AI עם כלים מתוך
שרת MCP ב-Visual Studio Code באמצעות Microsoft Foundry Toolkit.

### -0- שלב מקדים: הוספת פריסת Microsoft Foundry של GPT-5.1

צרו משאב Microsoft Foundry, פרסו את **GPT-5.1**, והוסיפו את הפריסה
אל **My Models**. עיינו ב
[לוח הזמנים להוצאה משימוש של מודלים](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
בעת בחירת פריסה.

1. פתחו את **Microsoft Foundry Toolkit** מתוך **Activity Bar**.
1. במקטע **Catalog** בחרו **Models** כדי לפתוח את **Model Catalog**. בחירה באפשרות **Models** פותחת את **Model Catalog** בלשונית עורך חדשה.
1. התחברו לפרויקט Microsoft Foundry ובחרו את פריסת **GPT-5.1** שלכם.
1. לחצו על **+ Add** כדי להוסיף את הפריסה לרשימת **My Models** .
1. בסרגל **Activity Bar**, ודאו שהפריסה מופיעה ברשימה.

### -1- יצירת סוכן

ה **Agent (Prompt) Builder** מאפשר לכם ליצור ולהתאים אישית סוכנים משלכם המבוססים על בינה מלאכותית. במקטע הזה תיצרו סוכן חדש ותשייכו לו מודל שיניע את השיחה.

1. פתחו את **Microsoft Foundry Toolkit** מתוך **Activity Bar**.
1. במקטע **Tools** בחרו **Agent (Prompt) Builder**. בחירה באפשרות **Agent (Prompt) Builder** פותחת את **Agent (Prompt) Builder** בלשונית עורך חדשה.
1. לחצו על הלחצן **+ New Agent** . התוסף יפעיל אשף הגדרה דרך **Command Palette**.
1. הזינו את השם **Calculator Agent** ולחצו על **Enter**.
1. ב **Agent (Prompt) Builder**, בחרו את פריסת Foundry של **GPT-5.1** שלכם.

### -2- יצירת הנחיית מערכת עבור הסוכן

לאחר יצירת שלד הסוכן, הגיע הזמן להגדיר את האישיות והמטרה שלו. במקטע הזה תשתמשו בתכונה **Generate system prompt** כדי לתאר את ההתנהגות הרצויה של הסוכן — במקרה הזה, סוכן מחשבון — ולבקש מהמודל לכתוב עבורכם את הנחיית המערכת.

1. במקטע **Prompts** לחצו על הלחצן **Generate system prompt** . הלחצן פותח את בונה ההנחיות, שמשתמש בבינה מלאכותית כדי ליצור הנחיית מערכת עבור הסוכן.
1. בחלון **Generate a prompt** הזינו את הטקסט הבא: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. לחצו על הלחצן **Generate** . בפינה הימנית התחתונה תופיע הודעה המאשרת שהנחיית המערכת נמצאת בתהליך יצירה. כשהיצירה תסתיים, ההנחיה תופיע בשדה **System prompt** של **Agent (Prompt) Builder**.
1. בדקו את **System prompt** וערכו אותה במידת הצורך.

### -3- יצירת שרת MCP

כעת, לאחר שהגדרתם את הנחיית המערכת של הסוכן — המנחה את התנהגותו ואת תשובותיו — הגיע הזמן לצייד אותו ביכולות מעשיות. במקטע הזה תיצרו שרת MCP של מחשבון עם כלים לביצוע חיבור, חיסור, כפל וחילוק. השרת יאפשר לסוכן לבצע פעולות חשבון בזמן אמת בתגובה להנחיות בשפה טבעית.

![צילום מסך של החלק התחתון בממשק Calculator Agent ב-Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/he/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit כולל תבניות ליצירת שרתי MCP. נשתמש
בתבנית Python עבור שרת MCP של מחשבון.

בתרגיל המקומי הזה, השאירו את השרת קשור ל-loopback. אל תשלחו מידע רגיש
בהנחיות ואל תשתפו פרטי כניסה; ספק המודל מקבל את ההנחיות.

*הערה*: בשלב זה, Toolkit תומך בתבניות MCP של Python ושל TypeScript.

1. במקטע **Tools** של **Agent (Prompt) Builder**, לחצו על הלחצן **+ MCP Server** . התוסף יפעיל אשף הגדרה דרך **Command Palette**.
1. בחרו באפשרות **+ Add Server**.
1. בחרו באפשרות **Create a New MCP Server**.
1. בחרו באפשרות **python-weather** בתור התבנית.
1. בחרו באפשרות **Default folder** כדי לשמור את תבנית שרת MCP.
1. הזינו את השם הבא עבור השרת: **Calculator**
1. ייפתח חלון חדש של Visual Studio Code. בחרו באפשרות **Yes, I trust the authors**.
1. באמצעות הטרמינל (**Terminal** > **New Terminal**), צרו סביבה וירטואלית: `python -m venv .venv`
1. באמצעות הטרמינל, הפעילו את הסביבה הווירטואלית:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. פתחו את **pyproject.toml** וודאו שהתלות מוצמדת ל-SDK של Python בגרסה 2.x שבו משתמשים בשיעור הזה: `mcp` התלות `"mcp[cli]>=2.3.0,<3"`.
1. באמצעות הטרמינל, התקינו את התלויות: `pip install -e .[dev]`
1. בתצוגת **Explorer** של **Activity Bar**, הרחיבו את הספרייה **src** ובחרו בקובץ **server.py** כדי לפתוח אותו בעורך.
1. החליפו את הקוד שבקובץ **server.py** בקוד הבא ושמרו:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. פתחו את **src/\_\_init\_\_.py**. ב-mcp 2.x, `host` ו `port` מועברים אל `server.run()` במקום להיות מוגדרים ב `server.settings`. אם התבנית מכילה את `server.settings.port = port` ו `server.settings.host = "127.0.0.1"`, הסירו את שתי השורות האלה ושנו את הקריאה אל `server.run(...)` באותו ענף, כדי שהשרת ישתמש בתעבורת Streamable HTTP (נקודת הקצה `/mcp`) במקום בתעבורת SSE שהוצאה משימוש:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. פתחו את **.aitk/mcp.json**. אם רשומת השרת משתמשת ב `"type": "sse"` עם כתובת URL שמסתיימת ב `/sse`, שנו אותה כך ש-Agent Builder יתחבר לנקודת הקצה של Streamable HTTP (השאירו את שם השרת ואת היציאה שנוצרו על ידי התבנית):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- הפעלת הסוכן עם שרת MCP של מחשבון

עכשיו, לאחר שהוספתם כלים לסוכן, הגיע הזמן להשתמש בהם! במקטע הזה תשלחו לסוכן הנחיות כדי לבדוק ולאמת אם הוא משתמש בכלי המתאים משרת MCP של המחשבון.

![צילום מסך של Calculator Agent שמפעיל כלי מחשבון של MCP ב-Microsoft Foundry Toolkit.](../../../../translated_images/he/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

תפעילו את שרת MCP של המחשבון במחשב המקומי שלכם. ה **Agent
Builder** מארח לקוח MCP שמתחבר אליו.

1. לחצו על `F5` כדי להתחיל לנפות באגים בשרת MCP. ה **Agent (Prompt) Builder** ייפתח בלשונית עורך חדשה. מצב השרת מוצג בטרמינל.
1. בשדה **User prompt** של **Agent (Prompt) Builder**, הזינו את ההנחיה הבאה: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. לחצו על הלחצן **Run** כדי ליצור את תשובת הסוכן.
1. בדקו את פלט הסוכן. התוצאה החשבונית הנכונה היא **$55**.
1. בדקו את פרטי הקריאה לכלים. המודל עשוי לבחור כלים אחרים או להשיב
   בלי להשתמש בכלי. הרצה שמבוססת על כלים עשויה לפעול כך:
    - הסוכן בוחר בכלים **multiply** ו **subtract** .
    - הערכים המתאימים של `a` ו `b` מוקצים לכלי **multiply** .
    - הערכים המתאימים של `a` ו `b` מוקצים לכלי **subtract** .
    - התשובה מכל כלי מוצגת במקטע המתאים של **Tool Response**.
    - הפלט הסופי של המודל מוצג במקטע הסופי של **Model Response**.
1. שלחו הנחיות נוספות כדי לבדוק את הסוכן עוד. אפשר לשנות את ההנחיה הקיימת בשדה **User prompt** על ידי לחיצה בשדה והחלפת ההנחיה הקיימת.
1. לאחר שתסיימו לבדוק את הסוכן, תוכלו לעצור את השרת דרך ה **טרמינל** על ידי הזנת **CTRL/CMD+C** כדי לצאת.

## פתרון בעיות

אם התקנת התלויות נכשלת, בדקו את גרסת Python ואת הפלט
בטרמינל, ואז נסו שוב לאחר הפעלת הסביבה הווירטואלית. אם הסוכן
לא מצליח להתחבר, בדקו את היציאה שנוצרה ואת הפלט בטרמינל של השרת.

## משימה

נסו להוסיף רשומת כלי נוספת לקובץ **server.py** שלכם (לדוגמה: החזרת השורש הריבועי של מספר). שלחו הנחיות נוספות שידרשו מהסוכן להשתמש בכלי החדש שלכם (או בכלים הקיימים). הקפידו להפעיל מחדש את השרת כדי לטעון כלים שנוספו.

## פתרון

[פתרון](./solution/README.md)

## נקודות עיקריות

אלה הנקודות העיקריות מהפרק:

- Microsoft Foundry Toolkit יכול להשתמש בשרתי MCP ובכלים שלהם.
- אפשר להוסיף כלים חדשים לשרתי MCP ולהרחיב את יכולות הסוכן כדי לענות על צרכים משתנים.
- Microsoft Foundry Toolkit כולל תבניות של שרתי MCP ליצירת כלים מותאמים אישית.

## בדקו את הבנתכם

מה צריך לעשות לאחר הוספת כלי לשרת פועל? הפעילו מחדש את
השרת, ואז בדקו שהמארח מגלה את הכלי החדש ומפעיל אותו.

## משאבים נוספים

- [תיעוד Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## מה הלאה

חזרו אל [מסלול הלמידה](../README.md#your-learning-path) כדי להמשיך את
לקחים מרכזיים ושלב האבטחה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->