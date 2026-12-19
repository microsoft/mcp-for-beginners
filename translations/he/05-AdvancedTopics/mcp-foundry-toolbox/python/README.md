# דוגמת Python: סוכן מתארח עם Foundry Toolbox

**אופציונלי – נדרש ענן.** הדוגמה הזאת שייכת ל
[שיעור 5.18](../README.md), שנמצא מחוץ למסלול המתחילים החינמי.

> [!WARNING]
> **נדרשים משאבי Azure (בתשלום).** נדרשים מנוי Azure, פרויקט
> Microsoft Foundry עם ארגז כלים ומודל שנפרס. המשאבים האלה
> עלולים לעלות כסף כל עוד הם קיימים. פעלו לפי ההוראות של
> [ניקוי משאבים](#clean-up) כשתסיימו.

<!-- Separate callouts. -->

> השיעור הזה מתמקד ב [מפרט MCP מ־2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**הסתייגות לגבי נקודת הקצה המתארחת:** היעד הזה חל על הקוד והכלים המקומיים
של הקורס, ולא על נקודת הקצה המתארחת של Foundry Toolbox. הדוגמה הזאת אינה
מאשרת באיזו גרסת MCP נקודת הקצה הזאת משתמשת. קראו את ההסתייגות ב
[שיעור 5.18](../README.md) לפני שתסתמכו על התנהגות כלשהי, ו `2026-07-28` עקבו אחר ההתקדמות ב
עקבו אחר ההתקדמות ב [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## מה כלול כאן

| קובץ | מטרה |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | סוכן מתארח ב־ `http://localhost:8088`. הוא מקבל את הכלים שלו מארגז כלים עם `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | שולח לסוכן שאלה ומבקש את אישורך לפני הפעלת כל כלי שדורש אישור. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | בדיקת האישור: הספרייה הסטנדרטית בלבד, כך שקל לבדוק אותה. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | בדיקות לא מקוונות של בדיקת האישור. אין צורך ב־Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | תבנית להגדרות שלכם. העתיקו אותה אל `.env`; לעולם אל תכללו אותו במאגר הקוד `.env`. |

## דרישות מוקדמות

- Python 3.13 ואילך.
- מנוי Azure, פרויקט Foundry, מודל צ'אט שנפרס ו
  ארגז כלים. להדגמת האישור, סמנו כלי אחד בארגז הכלים כ
  `require_approval=always`. ראו
  [קבלת נקודת הקצה של ארגז הכלים](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ה [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  מחובר באמצעות `az login`, עם גישה לפרויקט.

## הגדרה

הריצו את הפקודות האלה מתוך התיקייה הזאת `python` :

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ערכו את `.env` והגדירו את:

- `FOUNDRY_PROJECT_ENDPOINT`: נקודת הקצה של הפרויקט שלכם,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: שם פריסת המודל שלכם.
- `TOOLBOX_NAME`: שם ארגז הכלים שלכם. הסוכן משתמש בברירת המחדל של ארגז הכלים
  גרסה.
- אופציונלי `TOOLBOX_ENDPOINT`: הגדירו אותו לנקודת קצה עם גרסה
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) כדי להצמיד גרסה אחת
  גרסה. היא קודמת ל `TOOLBOX_NAME`.

## הרצת הבדיקות הלא מקוונות

הבדיקות האלה בודקות את כללי האישור ללא Azure:

```bash
python -m pytest -q
```

## הרצת הסוכן והלקוח

1. הפעילו את הסוכן המתארח בחלון מסוף אחד:

   ```bash
   python main.py
   ```

2. בחלון מסוף שני (כאשר אותה סביבה וירטואלית פעילה), שאלו
   שאלה שדורשת שימוש בכלי האישור שלכם:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. כשהסוכן רוצה להשתמש בכלי שדורש אישור, הלקוח מציג את שם הכלי
   ואת הארגומנטים, ומבקש `Approve this MCP tool call? (y/N):`. הקלידו `n`
   (או הקישו Enter) ואשרו שהכלי אינו מופעל. הריצו את הלקוח
   שוב והקלידו `y` כדי לאפשר לו לפעול.

אם תעבירו קלט ללקוח באמצעות צינור או תריצו אותו ללא מסוף, הוא ידחה כל בקשת
אישור בלי לשאול. הלקוח לעולם אינו שולח `"store": false`,
מכיוון שהמארח זקוק למצב שמור כדי להתאים את תשובתכם לבקשה שלו. ראו
[האישור הוא באחריות הקוד שלכם](../README.md#approval-is-your-codes-job).

## ניקוי משאבים

1. עצרו את הסוכן באמצעות Ctrl+C, מחקו את `.env`, וגם
   השביתו את הסביבה הווירטואלית ומחקו את `.venv` אם אינכם זקוקים לה.
2. מחקו את ארגז הכלים ואת כל המשאבים האחרים שיצרתם. פעלו לפי ההוראות של
   [ניקוי משאבים כשתסיימו](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->