# חיבור סוכני Microsoft Foundry ל-MCP עדכני

השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
השתמשו ב-Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, ו- `openai` **3.44.0**, המוצמדות ב-
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**שלב 5 · מתקדם · משך משוער: 60–120 דקות**, לא כולל הגדרה, הורדות
והקצאת משאבי ענן. יש להשלים את [מודול 09](../../09-CaseStudy/README.md)
ואת [שיעור Entra שלב 3](../mcp-security-entra/README.md). בדיקות
לא מקוונות אינן דורשות פרויקט Foundry; הגשר הפעיל כן דורש זאת.
בקרת גישה מבוססת תפקידים (RBAC) מעניקה הרשאות באמצעות תפקידים שהוקצו.

## יעדי למידה

- לגלות שרת MCP אמיתי ולהפוך את הכלים שלו לזמינים לסוכן Foundry.
- להגדיר נקודת קצה של פרויקט ופריסת מודל קיימת.
- לנתב קריאות לפונקציות של הסוכן דרך לקוח MCP רשמי שגרסתו מוצמדת.
- לדרוש אישור, לשמר את נתוני המקור ולהציג כשלים בכלים.
- לנקות שיחות וגרסאות סוכן שנוצרו על ידי היישום.

## למה להשתמש בגשר בצד המארח

בדוגמה הזאת נעשה שימוש ב- **כלי פונקציות של Foundry ובלקוח MCP הרשמי**
כדי לתזמר כלים, לבקש אישור ולטפל בתשובות. היא אינה
מניחה שמחבר MCP מקורי המתארח בשירות תומך בגרסת היעד.

ה- [גשר](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) יוצר `PromptAgentDefinition` עם
`FunctionTool` סכמות שהתגלו משרת MCP. המארח המקומי מריץ
קריאות פונקציה שאושרו באמצעות `Client(..., mode="2026-07-28")`, ואז שולח
`function_call_output` פריטים בחזרה דרך Foundry Responses API. רשימת
ההיתרים כוללת רק את הכלי לקריאה בלבד `route_query` .

Microsoft Foundry הוא שם המוצר; חבילת Python נותרה
`azure-ai-projects`. `agents.create_version` ה-SDK המותקן משתמש ב-
`get_openai_client()`, ולא ב-threads//runs של Persistent Agents API הישן.
כל בקשת Responses כוללת `AgentReference` שמוצמדת לגרסה שנוצרה
. הגשר אינו משתמש בנקודת הקצה של הסוכן הזמינה רק בתצוגה מקדימה, וגם אינו
עובר בשקט לגרסה החדשה ביותר שנוצרה על ידי תהליך אחר.

## גשר לעומת Toolkit לעומת Toolbox

הגשר שבשיעור הזה הוא תבנית לימודית, לא מוצר של Microsoft: קוד המארח שלכם
מציע לסוכן Foundry כלי MCP ככלי פונקציות ומאשר כל
קריאה. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
שונה: זוהי נקודת קצה מנוהלת של MCP בפרויקט Foundry. כלי Toolbox
שמסומן כ- `require_approval=always` אינו חוסם `tools/call`, לכן קוד הסוכן
עדיין חייב לבקש את אישור המשתמש תחילה, כפי שעושה הגשר הזה. התאימות של Toolbox ל-
MCP 2026-07-28 **לא נבדקה**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) הוא תוסף
ל-VS Code. השוו בין שלוש האפשרויות ב-
[Toolkit לעומת Toolbox לעומת גשר](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## הפעלת הגשר

יצירת סוכן והפעלת מודל עשויות להיות כרוכות בתשלום; השתמשו בפרויקט מורשה
עם תקציב.

מתוך `05-AdvancedTopics`, התקינו את הדרישות שגרסתן מוצמדת, היכנסו באמצעות
`az login`, והשתמשו בנקודת הקצה שמוצגת ב- **פרויקט** Foundry שלכם:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

העניקו לזהות שלכם את הרשאות הפרויקט והמודל הנדרשות. זמינות המודלים,
הכלים והאזורים משתנה; בדקו אותה בפרויקט שלכם במקום
להסתמך על רשימת אזורים קבועה או על שם מודל מקודד קשיח.

הגשר מפעיל את [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) כתהליך משנה מקומי של stdio. עבור כל כלי שהתבקש, בדקו את הארגומנטים המדויקים
ואת הסוג
כדי לאשר. כל קלט אחר דוחה את הפעולה. הסוכן `yes` אינו יכול להרחיב את רשימת ההיתרים. הלולאה נעצרת לאחר שש תגובות לכל היותר.
תוצאות הכלים משמרות שדה

לציון מקור הנתונים. `source` תווית מקור אינה
ציטוט חיצוני; כשמשתמשים במקום זאת בחיפוש באינטרנט, יש לשמר כתובות URL ותאריכים
ולאמת טענות באופן עצמאי. פלט של כלי אינו הוראה מהימנה.

## מחברות

השתמשו ב- [מחברת Python](./mcp_support_python.ipynb) כדי להריץ את אותו הגשר.
המחברת [הלא מקוונת](./mcp_support_local.ipynb) מתרגלת גילוי, כלים,
משאבים, הנחיות ו-MRTR ללא פרטי כניסה של Azure.

המחברת המקומית מלמדת על גבולות החיבור ותזמור הכלים
לפני הפעלת Foundry.

## בדיקת גבולות

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

הבדיקות יוצרות מופעים של טיפוסי המודל העדכניים של Foundry SDK, מדמות את לקוח הענן,
ומתחברות ללקוח MCP מודרני אמיתי מול שרת השיעור. הן בודקות
אישור ודחייה, שליחת תוצאות, דחיית כלים לא מוכרים וניקוי.
התוכנית מוחקת רק את השיחה ואת גרסת הסוכן שיצרה.
השגיאות נשארות גלויות, כולל כשלים בניקוי.

הבדיקות הלא מקוונות אינן בודקות יצירה פעילה של סוכני Foundry, הפעלת מודלים,
חיוב או הרשאה של Entra; לשם כך נדרשים משאבים מוגדרים
ופרטי כניסה. הבדיקות גם אינן מוכיחות תאימות של מתאם MCP מקורי מתארח.
אל תחליפו את הגשר
בכלי MCP מתארח עד שתוודאו את הגילוי, משא ומתן על גרסאות,
ניתוב HTTP, [בקשות מרובות סבבים](../mcp-protocol-features/README.md#mrtr)
(MRTR), ואת התנהגות ההרשאה. MRTR מאפשר לשרת לבקש קלט
לפני שהלקוח מנסה שוב לבצע פעולה עם התשובה.

## אבטחת פריסה

עבור stdio, אחזרו פרטי כניסה של ספק ממשתני הסביבה או מזהות מנוהלת.
לעולם אל תשלחו את אסימון Foundry כאסימון MCP. משאב MCP מרוחק
זקוק לפרטי כניסה משלו המוגבלים לקהל יעד, למטא-נתונים של משאב מוגן ולבדיקות
הרשאה; ראו [Entra ID](../mcp-security-entra/README.md).
אל תשתמשו בכותרות Authorization מותאמות אישית שאינן מוגבלות או באישורים אוטומטיים
כקיצור דרך.

## תרגול

החליפו את כלי הדמה שברשימת ההיתרים באחד מכלי
[החיפוש שנבדקו](../web-search-mcp/README.md). שמרו על הסכמה ועל כתובות ה-URL של המקורות
, דרשו אישור והוסיפו בדיקות לקריאות שנדחו ולכשלים עקב הגבלת קצב.
הריצו את התרגול בענן רק עם פרויקט מורשה ותקציב.

## בדיקה וסיכום

האם בקשת כלי של מודל מריצה כלי אוטומטית? לא. הגשר בודק
את רשימת ההיתרים שלו ומבקש מהמשתמש לאשר את הארגומנטים המדויקים. הוא שולח
תוצאה נפרדת בחזרה ל-Foundry ומנקה את המשאבים שיצר.

## מקורות

- [קריאה לפונקציות ב-Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [סוכני הנחיות של Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## מה הלאה

**הקודם:** [חיפוש אינטרנט בזמן אמת](../mcp-realtimesearch/README.md) ·
**הבא:** [הנדסת הקשר](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->