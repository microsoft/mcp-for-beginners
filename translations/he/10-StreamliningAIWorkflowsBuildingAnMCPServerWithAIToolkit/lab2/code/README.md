# דוגמת סוכן דפדפן

השתמשו ב־CPython **3.13.17**, ב־MCP SDK **2.3.0**, ב־Playwright **1.65.2**,
ב־OpenAI SDK **3.59.0**, וב־debugpy אופציונלי **1.8.22**.
השיעור הזה מיועד ל־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
השרת עוטף ישירות את Playwright במקום להפעיל שרת חיצוני
של MCP ללא גרסה מקובעת.

זהו המלווה הניתן להרצה של [מעבדה 2](../README.md). הוא מפעיל שרת MCP
עבור דף מצורף ולקוח שקורא לכלי היחיד שלו, לקריאה בלבד.
התקינו את Python 3.13.17 לפני הרצת הפקודות שלהלן.

## התקנה והפעלה

מתוך ספרייה זו ב־PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ברירת המחדל, שאינה דורשת פרטי גישה, משתמשת ב־stdio. היא מאתרת במפורש את השרת,
מדפיסה את הפרוטוקול `2026-07-28`, ומחזירה סיכום של הדף הכולל את הכותרת
`MCP browser lesson` ושלוש כותרות. Chromium מנווט אל
`https://lesson.invalid/`, אך Playwright מספק את הבקשה הזו מתוך
`lesson.html`; כל בקשת רשת אחרת מבוטלת.

עבור uv, הגדירו את `UV_PROJECT_ENVIRONMENT` לנתיב ייעודי קצר
`$env:TEMP\mcp10-browser-uv` לפני הסנכרון. הריצו את הפקודות האלה:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ראו את
[הערות ההגדרה והפלטפורמה של המודול](../../README.md#install-and-test-the-complete-module).

## שימוש ב־Streamable HTTP

במסוף אחד, חזרו לספריית הדוגמה הזו והגדירו את `$python` ל־
המפרש של הסביבה שיצרתם. עבור pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

עבור uv, הגדירו את סביבת הפרויקט לאותו נתיב שבו השתמשתם עבור `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

הפעילו את השרת:

```powershell
& $python .\browser_server.py http
```

במסוף שני, חזרו לספריית הדוגמה הזו והגדירו את `$python` ל־
המפרש של הסביבה שיצרתם. עבור pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

עבור uv, הגדירו את סביבת הפרויקט לאותו נתיב שבו השתמשתם עבור `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

לאחר מכן הפעילו את הלקוח עם אחת מהסביבות:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` משנה יחד את המאזין ואת רשימת ההיתרים של Host/ו־Origin. עדכנו גם את כתובת ה־URL של
הלקוח. השרת מאזין רק בממשק loopback; אל תחשפו את שרת ההדרכה הזה
לציבור ללא אימות. לאחר הסיום, עצרו אותו באמצעות Ctrl+C.

## הסקה אופציונלית באמצעות Microsoft Foundry

השתמשו בפריסה קיימת שתומכת בכלים. נקודת הקצה חייבת להיות כתובת הבסיס של משאב HTTPS,
ולא כתובת URL של פרויקט או כתובת URL שמסתיימת כבר ב־ `/openai/v1/`.
הגדירו פרטי גישה במסוף או במנהל סודות מאושר, לעולם לא בקוד המקור
של בקרת הגרסאות. לדוגמה:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

כך מופעלת הסקה בתשלום. הלקוח קורא ל־
[ממשק ה־API של v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
עם שם הפריסה שלכם, קריאות אסינכרוניות, ללא ניסיונות חוזרים אוטומטיים להסקה,
ועם לולאת כלים מוגבלת. הוא לא משתמש ב־MCP Sampling או בנקודת קצה ישנה של GitHub Models.
דווחו על שגיאות ספק במקום להחליף פרטי גישה חסרים
או פריסות שאינן זמינות במודל שהוגדר בקוד.

## בדיקה, ניפוי באגים ובחינה

השתמשו ב־ [ההוראות המשותפות ל־Inspector](../../inspector/README.md) עם
`browser_server.py stdio` או עם נקודת הקצה של HTTP. קראו ל־ `inspect_lesson_page`
עם `{}`. אם Chromium חסר, תופיע שגיאה בכלי: הריצו את פקודת התקנת הדפדפן
במקום להניח שדפדפן מערכת תואם.

כדי להשתמש בנקודות עצירה של Python, בחרו בסביבת העבודה הווירטואלית הזו ב־VS Code ו־
הפעילו את הסקריפט דרך Python Debugger, או הריצו:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

חברו את מאתר הבאגים ליציאה 5678 וחברו את הלקוח בנפרד.
לא כלול פרופיל ניפוי באגים מוגדר מראש של Toolkit.

לכל הבדיקות, צרו את [סביבת האימות שבשורש המודול](../../README.md#install-and-test-the-complete-module),
ואז הריצו מתוך ספריית המודול:

```powershell
& $python -m pytest -q tests
```

כך נבדקים הרצה בפועל של דפדפן, גילוי HTTP מודרני דרך stdio/ומטא־נתונים של התעבורה, הודעות כלים מוקלדות של הספק וקריאות לא תקינות לספק. בדיקה חיה של
הסקה באמצעות Foundry ומארחים חזותיים דורשת אימות אינטראקטיבי נפרד.
הסקה באמצעות Foundry ומארחים חזותיים דורשת אימות אינטראקטיבי נפרד.

## פתרון בעיות

- אם כלי הדפדפן מדווח ש־Chromium חסר, הריצו את
  `& $python -m playwright install chromium` באותה סביבה.
- אם החיבור ל־HTTP נכשל, הפעילו תחילה את השרת, בדקו את כתובת ה־URL ואת היציאה,
  ועצרו כל שרת אחר שמשתמש באותה יציאה.
- אם `server/discover` פג הזמן הקצוב, בדקו את גרסת Python שנבחרה ואת סביבת
  העבודה, וחפשו שגיאות שרת. פקיעת זמן קצוב פירושה שהגילוי לא
  הושלם; אל תתייחסו לכך כריצה מוצלחת ואל תשתמשו בשקט בפרוטוקול ישן יותר.
  אם stdio עדיין אינו זמין, נסו במקום זאת את שלבי
  [ה־Streamable HTTP המקומי](#use-streamable-http) .
- אם `--model` מדווח שחסרים משתני סביבה, הגדירו את שלושת
  `AZURE_OPENAI_...` הערכים שתוארו לעיל. בדקו את הגישה לפריסה ואת
  פרטי השגיאה של הספק במקום לשים פרטי גישה בקובצי המקור.

חזרה אל [מעבדה 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->