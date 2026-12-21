# .NET: סוכן מתארח לדוגמה עם Foundry Toolbox

**אופציונלי – נדרש ענן.** הדוגמה הזו שייכת ל
[שיעור 5.18](../README.md), שנמצא מחוץ למסלול החינמי למתחילים.

> [!WARNING]
> **נדרש Azure (משאבים בתשלום).** נדרשים מינוי Azure,
> פרויקט Microsoft Foundry עם ארגז כלים ומודל שנפרס. המשאבים האלה
> עלולים לעלות כסף כל עוד הם קיימים. בצעו את השלבים שב
> [ניקוי](#clean-up) כשתסיימו.

<!-- Separate callouts. -->

> השיעור הזה מכוון ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**הסתייגות לגבי נקודת הקצה המתארחת:** היעד הזה חל על הקוד המקומי של הקורס
והכלים שלו, ולא על נקודת הקצה המתארחת של Foundry Toolbox. הדוגמה הזו אינה
מאשרת איזו גרסת MCP נקודת הקצה הזו תומכת בה. קראו את ההסתייגות ב
[שיעור 5.18](../README.md) לפני שתסתמכו על התנהגות כלשהי, ו `2026-07-28` עקבו אחר ההתקדמות ב
עקבו אחר ההתקדמות ב [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## מה כלול כאן

| פרויקט | מטרה |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | סוכן מתארח ב `http://localhost:8088`. מקבל את הכלים שלו מארגז כלים עם `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | שולח שאלה לסוכן ומבקש מכם אישור לפני הפעלה של כל כלי שדורש אישור. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | בדיקת האישור. אין תלות בחבילות, ולכן קל לבדוק אותה. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | בדיקות עשן לא מקוונות של בדיקת האישור. אין צורך ב-Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | תבנית להגדרות שלכם. העתיקו אותה אל `.env`; לעולם אל תבצעו commit של `.env`. |

`HostedAgent` משתמש ב `Microsoft.Agents.AI.Foundry` וב
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, שהן
חבילות קדם-הפצה.

## דרישות מוקדמות

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- מינוי Azure, פרויקט Foundry, מודל צ'אט שנפרס ו
  ארגז כלים. להדגמת האישור, סמנו כלי אחד בארגז הכלים ככזה שדורש אישור
  `require_approval=always`. ראו
  [קבלת נקודת הקצה של ארגז הכלים](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ה [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  מחובר באמצעות `az login`, עם גישה לפרויקט.

## הגדרה

הריצו את הפקודות האלה מתוך `dotnet` התיקייה הזו:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

ערכו את `.env` והגדירו:

- `FOUNDRY_PROJECT_ENDPOINT`: נקודת הקצה של הפרויקט שלכם,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: שם הפריסה של המודל שלכם.
- `TOOLBOX_NAME`: שם ארגז הכלים שלכם.

הסוכן ייעצר עם שגיאה אם אחד מהערכים האלה חסר. `AddFoundryToolboxes`
מתחבר לנקודת הקצה לצרכנים של ארגז הכלים, ולכן הדוגמה הזו משתמשת תמיד בגרסת ברירת המחדל של
ארגז הכלים. כדי להשתמש בגרסה חדשה, קדמו אותה; ראו
[הצמדת גרסה של ארגז כלים](../README.md#pin-a-toolbox-version).

## הרצת הבדיקות הלא מקוונות

```bash
dotnet run --project tests
```

ההרצה מציגה `PASS` עבור כל בדיקה ויוצאת עם קוד שאינו אפס אם אחת מה
בדיקות נכשלת.

## הרצת הסוכן והלקוח

1. הפעילו את הסוכן המתארח במסוף אחד:

   ```bash
   dotnet run --project HostedAgent
   ```

2. במסוף שני, שאלו שאלה שדורשת שימוש בכלי האישור שלכם:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. כשהסוכן רוצה להשתמש בכלי שדורש אישור, הלקוח מציג את שם הכלי
   ואת הארגומנטים, ושואל `Approve this MCP tool call? (y/N):`. הקלידו `n`
   (או הקישו Enter) ואשרו שהכלי לא מופעל. הפעילו את הלקוח
   שוב והקלידו `y` כדי לאפשר לו לפעול.

אם תנתבו קלט אל הלקוח, הוא ידחה כל בקשת אישור
בלי לשאול. הלקוח לעולם לא שולח `"store": false`, מפני שהמארח זקוק ל
מצב שמור כדי להתאים את תשובתכם לבקשה שלו. ראו
[האישור הוא באחריות הקוד שלכם](../README.md#approval-is-your-codes-job).

## ניקוי

1. עצרו את הסוכן באמצעות Ctrl+C ומחקו את `.env`.
2. מחקו את ארגז הכלים וכל משאב אחר שיצרתם. בצעו את השלבים שב
   [ניקוי כשתסיימו](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->