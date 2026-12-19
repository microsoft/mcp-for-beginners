# מהו Foundry Toolbox?

**אופציונלי – נדרש ענן.** השיעור הזה אינו חלק ממסלול המתחילים החינמי.

**רמה:** בינונית; אופציונלי. **הערכת זמן:** 15 דקות עבור
השלבים המעשיים אם כבר יש לכם ארגז כלים, 30–45 דקות כולל
הקריאה. **דרישות קדם:** [יצירת לקוח](../02-client/README.md),
[בדיקה וניפוי באגים של שרת](../13-mcp-inspector/README.md), וגם
[Toolkit לעומת Toolbox לעומת bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**מסלול אופציונלי:** לאחר [בדיקה וניפוי באגים של שרת](../13-mcp-inspector/README.md);
חזרו אל [מסלול הלמידה](../README.md#your-learning-path).

> [!WARNING]
> **נדרשים משאבים בתשלום של Azure (משאבים בתשלום).** נדרש מינוי Azure, פרויקט
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> עם ארגז כלים ומודל שנפרס. המשאבים האלה עלולים לעלות כסף
> כל עוד הם קיימים. דלגו על השיעור הזה אם אתם לומדים במסלול המתחילים
> החינמי; שום דבר בהמשך הקורס אינו תלוי בו.

<!-- Separate callouts. -->

> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**הסתייגות לגבי נקודת הקצה המתארחת:** היעד הזה חל על הקוד המקומי ועל
הכלים של הקורס, לא על השירות המתארח של Microsoft. השיעור הזה אינו מאשר איזו גרסת MCP
נקודת הקצה המתארחת של Foundry Toolbox תומכת בה, והקורס לא
בדק את נקודת הקצה הזאת מול `2026-07-28`. לפני שתסתמכו על התנהגות כלשהי, `2026-07-28`
בדקו את
[התיעוד של Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ואת גרסת הפרוטוקול שהלקוח שלכם מנהל בפועל; הסקריפט של
[שלב 3](#step-3-list-tools-with-python) מדפיס אותה. עקבו אחר ההתקדמות ב
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ניקוי בסיום

השיעור הזה קורא נתונים מארגז כלים בלבד, ולכן אינו יוצר משאבים. אם
יצרתם ארגז כלים או פרויקט במיוחד עבור השיעור הזה, מחקו אותם אחר כך כדי
להפסיק לשלם עליהם:

1. ניקוי אסימון הגישה מה־shell (ראו [שלב 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` ב־PowerShell, או `unset TOKEN` ב־bash.
2. מחיקת ארגז הכלים באמצעות
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` גרסה 1.25 ואילך עם ההרחבה `microsoft.foundry` ההרחבה), או מחיקתו
   מהכרטיסייה Toolboxes ב־Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   לאחר מחיקת ארגז כלים, נקודת הקצה שלו מפסיקה לפעול.
3. אם יצרתם קבוצת משאבים במיוחד עבור השיעור הזה, מחקו את קבוצת המשאבים
   בפורטל Azure, או הריצו `azd down` מתיקיית הפרויקט ש
   יצרה אותה. `azd down` מוחק לצמיתות את כל מה שנמצא בקבוצת המשאבים הזאת, ולכן אל תריצו אותו מול פרויקט
   משותף או קיים. ראו
   [ניקוי משאבים](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## מה תלמדו

בסיום השיעור הזה תוכלו:

- להסביר מהו ארגז כלים של Foundry ואילו סוגי כלים אפשר לקבץ בו.
- לתאר כיצד סוכנים מתחברים לארגז כלים.
- להיכנס באמצעות Microsoft Entra ID ולפרט את הכלים של ארגז כלים באמצעות MCP Inspector
  ובאמצעות לקוח MCP ב־Python.
- להסביר מדוע `require_approval=always` אינו עוצר קריאה לכלי בפני עצמו.

## Toolkit, Toolbox ו־bridge הם דברים שונים

**Foundry Toolkit** הוא הרחבה של VS Code. **Foundry Toolbox** הוא נקודת קצה מנוהלת של
MCP בפרויקט Foundry; זהו הנושא של השיעור הזה. ה
**גשר MCP** ב [שיעור 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
הוא דפוס לקורס שבו הקוד שלכם מעביר כלי MCP לסוכן. ראו
את [טבלת ההשוואה](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ואת
מילון המונחים [מילון המונחים](../../00-Introduction/glossary.md#foundry-toolbox).

## מהו ארגז כלים?

A [ארגז כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
הוא אוסף כלים שנבחר בקפידה וש־Foundry חושפת באמצעות **נקודת קצה אחת התואמת ל־MCP
נקודת קצה**. בונים אותו פעם אחת בפרויקט Foundry, וכל סוכן או לקוח MCP
עם גישה אליו יכולים לגלות את הכלים שלו ולהשתמש בהם. פרטי הכניסה לכל כלי נשמרים
בחיבורים של הפרויקט, ולא בקוד של הסוכן שלכם.

כל שינוי בארגז כלים יוצר גרסה **בלתי ניתנת לשינוי**. הגרסה הראשונה
הופכת ל `default_version`; יש לקדם גרסאות מאוחרות יותר לפני שהסוכנים
רואים אותן.

### סוגי הכלים שאפשר לקבץ בארגז כלים

לפי [רשימת הכלים הנתמכים](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ארגז כלים אחד יכול לשלב:

- [שרתי MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  כולל [שרתי MCP מנוהלים שמופעלים באמצעות מרחבי שמות של מחברים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**תצוגה מקדימה**)
- [כלי OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [סוכן-לסוכן (A2A) כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [חיפוש באינטרנט](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), מפרש קוד, חיפוש קבצים, דפדפן
  אוטומציה, Fabric IQ, Work IQ וכלי התזכורות
- [חיפוש כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  שמוסיף `tool_search` ו `call_tool` כלי עזר לארגזי כלים גדולים
- [מיומנויות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**תצוגה מקדימה**)

אי אפשר להוסיף לארגז כלים כמה כלי סוכן, למשל
[קריאה לפונקציות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
לא כל סוג כלי זמין בכל אזור או עם כל מודל.

## כיצד ארגז כלים מתחבר לסוכנים

ארגז הכלים הוא שרת MCP שאליו ניגשים באמצעות Streamable HTTP. הקוראים שולחים
אסימון Bearer של Microsoft Entra עבור היקף `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*חלופה טקסטואלית:* סוכן או לקוח MCP שולח בקשות MCP עם אסימון Entra אל
נקודת קצה אחת של ארגז הכלים. ארגז הכלים מעביר כל קריאה לשרת ה־MCP המתאים,
לכלי OpenAPI, לסוכן A2A או לכלי מובנה, תוך שימוש בפרטי הכניסה
השמורים בחיבורי הפרויקט.

דרכים נפוצות להתחבר:

- **סוכנים מתארחים** עם התחזוקה של Microsoft
  [שילובי Python ו־.NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (ראו [סוכנים מתארחים](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** עם [שימוש ב־Foundry Toolbox עם LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **כל לקוח MCP**, כמו MCP Inspector או לקוח Python שבשיעור
  הזה, כדי לבדוק אילו כלים ארגז כלים חושף.

לארגז כלים יש שתי תבניות [של נקודות קצה](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| תפקיד | נקודת קצה | שימוש |
| --- | --- | --- |
| צרכן | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | חיבור סוכנים; תמיד משרת את `default_version` |
| מפתח | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | בדיקת גרסה מסוימת לפני קידומה |

`{project_endpoint}` נראה כך
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### האישור הוא באחריות הסוכן שלכם

ארגז כלים יכול לסמן כלי כ `require_approval=always`. נקודת הקצה **אינה
חוסמת** `tools/call` את השימוש בכלי הזה: סוכן עדיין יכול לקרוא לו בלי שאיש
יתבקש לאשר זאת. הקוד של הסוכן שלכם חייב להציג למשתמש את שם הכלי ואת
הארגומנטים, להמתין לאישור ורק אז לבצע את הקריאה. הנחיית מערכת לבדה
אינה אוכפת זאת. ראו
[אכיפת אישור לשימוש בכלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
הנחיות האישור ב [הוספת LLM ללקוח שלכם](../03-llm-client/README.md),
ואת האישור הטיפוסי ב`yes` האישור ב
[שיעור 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

רישום הכלים אינו מפעיל אותם. הדוגמאות בשיעור הזה רק מציגות את הכלים.

## לפני שמתחילים

דרושים לכם:

- פרויקט Foundry קיים שכבר יש בו ארגז כלים. כדי ליצור אחד, פעלו לפי ההוראות ב
  [יצירה וניהול של ארגז כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  או במדריך המהיר של [ארגז הכלים](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- תפקיד **Foundry User** בפרויקט
  ([דרישות קדם](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ה [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  מחובר באמצעות `az login` לדייר שמחזיק בבעלות על הפרויקט.
- Node.js 26.14.0 LTS עבור MCP Inspector, ו־Python 3.13 עבור לקוח Python.

### קבלת נקודת הקצה של ארגז הכלים

השתמשו בנקודת הקצה של **הצרכן** . אחת מהאפשרויות:

- ב־VS Code, בחרו **Foundry Toolkit** בסרגל הפעילות. תחת
  **המשאבים שלי**, הרחיבו את הפרויקט שלכם, ואז את **הכלים**. בכרטיסייה **Toolboxes**
  , העתיקו את הערך בעמודה **Endpoint URL** .
- או הריצו `azd ai toolbox show <toolbox-name>` ובנו את כתובת ה־URL לפי תבנית הצרכן
  שלמעלה.

שמרו אותה במשתנה סביבה. ב־PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

ב־bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## שלב 1: כניסה וקבלת אסימון

Inspector זקוק לאסימון Bearer. קבלו אסימון Entra קצר־מועד עבור Foundry ו
שמרו אותו במשתנה סביבה. לעולם אל תכניסו אסימון לכתובת URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> התייחסו לאסימון כמו לסיסמה. אל תציגו אותו, אל תשתפו אותו ואל תבצעו לו commit.
> אסימונים שמוקלדים בשורת הפקודה עלולים להישמר בהיסטוריית ה־shell או ברשימות
> התהליכים, לכן נקו את המשתנה בסיום (ראו
> [ניקוי](#clean-up-when-you-finish)).

## שלב 2: הצגת כלים באמצעות MCP Inspector

הריצו את ה־CLI של Inspector בגרסה הקבועה מול ארגז הכלים. הוא שולח `tools/list` ו
מדפיס את התוצאה.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

לכל כלי בתוצאה יש `name`, `description`, `inputSchema`, וכן,
עבור כלי ארגז הכלים, ערך `_meta.tool_configuration.require_approval` . ה
Inspector משחיר כותרות רגישות בעת הדפסתן. לאפשרויות נוספות של Inspector, ראו
מידע נוסף על Inspector זמין ב [בדיקה וניפוי באגים של שרת](../13-mcp-inspector/README.md).

## שלב 3: הצגת כלים באמצעות Python

ה [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) הסקריפט מתחבר באמצעות
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
שמשתמש מחדש ב `az login` ההפעלה שלכם. הוא מתחבר לארגז הכלים, מציג את כל
הכלים ומדפיס את שם כל כלי, הגדרת האישור והתיאור שלו. הוא לעולם אינו
מפעיל כלי ואינו מדפיס את האסימון.

מתיקיית ה `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

הסקריפט קורא את `TOOLBOX_ENDPOINT` מהסביבה. לחלופין, אפשר להעתיק את
`.env.example` אל `.env` ולהדביק שם את נקודת הקצה; `.env` מתעלם מ
Git. אם המשתנה חסר, הסקריפט נעצר לפני הכניסה.

הליבה של הסקריפט שולחת את האסימון ככותרת ומבקשת את רשימת הכלים:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` מאפשר ללקוח לחזור ללחיצת היד הישנה יותר לחיבור כאשר
שרת זקוק לה. הסקריפט מדפיס את גרסת הפרוטוקול שהלקוח ניהל בפועל, כך
שאפשר לראות באיזו גרסה השתמש ארגז הכלים.

פלט לדוגמה (להמחשה בלבד; שמות הכלים, הגרסה והתיאורים שלכם
יהיו שונים):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

אם נעשה שימוש ב `send_email` על ידי סוכן, הקוד של הסוכן יצטרך לבקש מה
משתמש אישור לפני הקריאה לכלי.

## שפות אחרות

Microsoft מתחזקת שילובים עם ארגז כלים עבור **Python ו־.NET** בלבד, ולכן השיעור הזה
אינו כולל דוגמאות ל־TypeScript, Java או Rust. כדי לקרוא לארגז כלים משפה
אחרת, יש להשתמש בלקוח MCP Streamable HTTP רגיל, לקבל אסימון Entra משלכם עבור
ולממש בעצמכם את `https://ai.azure.com/.default`חוזה סביבת הריצה של הסוכן המתארח
בעצמכם
([שימוש בארגז כלים עם סוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
מתוכננות דוגמאות לשפות אחרות, לאחר שניתן יהיה להציג זאת ללא
קוד כניסה מותאם אישית.

## פתרון בעיות

| תסמין | מה לבדוק |
| --- | --- |
| HTTP 401 | תוקף האסימון פג או שנעשה בו שימוש בהיקף שגוי. קבלו אסימון חדש עבור `https://ai.azure.com/.default`. |
| HTTP 403 | יש שתי בדיקות גישה: הזהות שלכם שניגשת לארגז הכלים, וארגז הכלים שניגש לכל כלי בהמשך. בדקו תחילה את הפרויקט, הגרסה והתפקיד שלכם; ראו [אימות של ארגז הכלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| אין כלים, או שיש פחות מהצפוי | בדקו את שם ארגז הכלים ושהגרסה המוגדרת כברירת מחדל כוללת את הכלים. עבור כלי MCP, A2A או OpenAPI, בדקו את החיבורים וההרשאות שלהם. ייתכן שכלים מובנים עדיין בתהליך ההקצאה; המתינו כמה שניות ונסו שוב. |
| הכלים של גרסה חדשה לא מופיעים | נקודת הקצה לצרכנים מגישה רק את גרסת ברירת המחדל. [קדם את הגרסה](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), או בדוק אותה באמצעות נקודת הקצה למפתחים. |
| משהו נוסף | קרא את [פתרון בעיות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ו [אבחון כשלים בגילוי](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). לעולם אל תכלול אסימונים בבקשות תמיכה. |

## בדוק את הבנתך

1. מהי נקודת הקצה המנוהלת של MCP: Foundry Toolkit או Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit היא הרחבת VS Code.*
2. כלי מסומן כ־ `require_approval=always`. האם ארגז הכלים יסרב ל
   `tools/call` שאיש לא אישר? *לא. הקוד של הסוכן שלך חייב לבקש מהמשתמש
   תחילה.*
3. למה להשתמש בנקודת הקצה לצרכנים בסוכנים? *היא תמיד מגישה את גרסת
   ברירת המחדל, כך שתוכל לקדם גרסה חדשה בלי לשנות את קוד הסוכן.*

## סיכום והשלב הבא

ארגז כלים של Foundry מרכז סוגים רבים של כלים מאחורי נקודת קצה אחת של MCP, כשהוא מחובר
באמצעות Microsoft Entra ID. רשמת את הכלים שלו באמצעות Inspector ו-Python
בלי להפעיל אף אחד מהם. זכור [לנקות](#clean-up-when-you-finish),
ואז לחזור אל [מסלול הלמידה.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->