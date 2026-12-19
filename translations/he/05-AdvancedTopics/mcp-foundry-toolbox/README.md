# בניית סוכן מתארח עם Foundry Toolbox

**אופציונלי – נדרש ענן.** השיעור הזה אינו חלק ממסלול המתחילים החינמי.

**שלב 5 · מתקדם · אופציונלי.** **הערכת זמן:** 60–90 דקות,
לא כולל הקצאת משאבי ענן. **דרישות קדם:**
[מהו Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(שיעור 3.16) ו-
[שילוב MCP עם סוכני Foundry](../mcp-foundry-agent-integration/README.md)
(שיעור 5.13).

> [!WARNING]
> **נדרש Azure (משאבים בתשלום).** דרושים לכם מינוי Azure, פרויקט
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> עם toolbox ומודל שנפרס. המשאבים האלה עשויים לעלות כסף
> כל עוד הם קיימים. דלגו על השיעור הזה אם אתם לומדים במסלול המתחילים
> החינמי; שום דבר בהמשך הקורס אינו תלוי בו. כשתסיימו, פעלו לפי ההוראות
> [ניקוי המשאבים בסיום](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> השיעור הזה מכוון ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**הסתייגות לגבי נקודת הקצה המתארחת:** יעד זה חל על הקוד המקומי ועל
הכלים של הקורס, ולא על השירות המתארח של Microsoft. השיעור הזה אינו מציין איזו גרסת MCP
נקודת הקצה המתארחת של Foundry Toolbox תומכת בה, והקורס לא
בדק את נקודת הקצה הזו מול `2026-07-28`. הדוגמאות כאן קוראות ל-toolbox
דרך ספריות הסוכנים של Microsoft, ולכן הן אינן מציגות גרסת פרוטוקול.
לפני שתסתמכו על התנהגות כלשהי, `2026-07-28` בדקו את
[התיעוד של Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
והריצו את
[סקריפט הרשימה של שיעור 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
שמציג את הגרסה שה-toolbox שלכם מנהל במשא ומתן. עקבו אחר ההתקדמות ב-
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## מה תלמדו

בסיום השיעור תוכלו:

- להריץ סוכן מתארח ב-Python או ב-.NET שמקבל את הכלים שלו מ-Foundry
  toolbox.
- להראות ש- `require_approval=always` אינו מונע קריאה לכלי בפני עצמו, ולהוסיף
  בדיקת אישור בצד הקורא שמבקשת תחילה את אישור המשתמש.
- להצמיד סוכן לגרסה אחת של toolbox ולהסביר כיצד מתבצע הקידום.
- להסביר מתי להפעיל חיפוש כלים עבור toolbox גדול.
- לתאר כיצד toolbox מבצע אימות מול כלי במורד הזרם בשם משתמש.

## Toolkit,‏ Toolbox ו-bridge הם דברים שונים

**Foundry Toolkit** היא הרחבה ל-VS Code שיכולה ליצור קוד התחלתי עבור
toolbox. **Foundry Toolbox** היא נקודת הקצה המנוהלת של MCP שבה משתמש השיעור. ה-
**גשר MCP** שבשיעור [5.13](../mcp-foundry-agent-integration/README.md) הוא
תבנית של הקורס שבה הקוד שלכם מעביר כלי MCP לסוכן. ראו את
[טבלת ההשוואה](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ואת הערכים במילון המונחים עבור
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ו-
[גשר MCP](../../00-Introduction/glossary.md#mcp-bridge).

## כיצד הדוגמה בנויה

כל דוגמה כוללת שתי תוכניות:

- א **סוכן מתארח** שמגיש את פרוטוקול Responses בכתובת
  `http://localhost:8088`. הוא מתחבר ל-toolbox שלכם דרך MCP באמצעות אסימון Microsoft Entra ומאפשר למודל לבחור כלים.
  ומאפשר למודל לבחור כלים.
- תוכנית **קוראת** קטנה ששולחת שאלה לסוכן. כשהסוכן רוצה
  להריץ כלי שדורש אישור, הקוראת מציגה את שם הכלי ואת
  הארגומנטים ומבקשת את אישורכם `y/N` לפני שמשהו מופעל.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*תיאור טקסטואלי:* אתם שואלים את הקוראת שאלה, והיא שולחת אותה אל
הסוכן המתארח. הסוכן מציג את הכלים של ה-toolbox. כשהמודל בוחר כלי
שדורש אישור, הסוכן מחזיר בקשת אישור במקום
להפעיל אותו. הקוראת מציגה את שם הכלי ואת הארגומנטים ומבקשת את אישורכם. היא שולחת את תשובתכם בחזרה באותה השיחה. הסוכן מפעיל את הכלי `y`.
רק אם אישרתם; אחרת הוא משיב בלי הכלי.
רק אם אישרתם; אחרת הוא משיב בלי הכלי.

| שפה | סוכן מתארח | קוראת | בדיקת אישור |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

הוראות ההגדרה וההרצה מופיעות בקובץ [README של Python](python/README.md) ובקובץ
[README של .NET](dotnet/README.md).

## האחריות לאישור היא של הקוד שלכם

ב-toolbox אפשר לסמן כלי בתור `require_approval=always`
([הגדרה require_approval בכלי](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
ההגדרה הזו היא **מטא-נתונים**. נקודת הקצה של MCP ב-toolbox **אינה חוסמת**
`tools/call` עבור הכלי הזה, ולכן סוכן עדיין יכול להפעיל אותו בלי שאיש
יתבקש לאשר. גם משפט בהנחיית המערכת, כגון "תמיד בקש אישור תחילה", אינו
אוכף זאת. הקוד שמריץ את הסוכן חייב לעצור, לבקש את
אישור המשתמש ולהמשיך רק לאחר קבלת תשובה חיובית. ראו
[אכיפת אישור לכלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

מסגרות העבודה של הסוכנים עוזרות, אבל הן אינן מבצעות את הבדיקה:

- ב-Python, `FoundryToolbox` קורא את `require_approval` המטא-נתונים
  של הכלי כשלא מגדירים את `approval_mode`, והופך קריאה לכלי הזה ל-
  `mcp_approval_request`.
- ב-.NET, `AddFoundryToolboxes` עוטף `always` כלים כך שהם יוצרים
  בקשת אישור במקום לפעול.

שניהם רק **יוצרים** את הבקשה. עדיין צריך להציג אותה לאדם
ולהחזיר תשובה. בדוגמאות האלה זו הקוראת, וההחלטה
מתקבלת באמצעות פונקציה קטנה אחת שאפשר לבדוק:

- היא מאשרת רק אם מקלידים `y` או `yes`.
- היא **דוחה** כל דבר אחר, כולל שורה ריקה.
- היא **דוחה** כשאין מי שאפשר לבקש ממנו אישור (לדוגמה, כשהקלט מנותב בצינור או כשה
  תוכנית רצה ב-CI).
- היא **דוחה** בקשה שלא התקבלה, או בקשה שחסר בה שם כלי או
  שהארגומנטים שלה אינם אובייקט JSON.
- היא שולחת את התשובה בתור `mcp_approval_response` עם ה-
  `approval_request_id`המתאים, באותה השיחה (`previous_response_id`).

Python (`approval.py`, גרסה מקוצרת; הגרסה המלאה מציגה גם את סיבת הדחייה):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) פועל לפי אותם כללים ב- `ApprovalGate.Decide`.

> [!IMPORTANT]
> **אל תשביתו את אחסון התגובות.** הסוכן המתארח שומר כל בקשת
> אישור ממתינה כדי שיוכל להתאים לה את תשובתכם. אם הקוראת שולחת
> `"store": false`, מארח Python אינו שומר את המצב הזה, ואת ה-
> `mcp_approval_response` שלכם לא ניתן להתאים לבקשה. בדוגמאות אין הגדרה של `store`.

Learn ממליץ להשתמש ב- `require_approval: never` אלא אם סביבת הריצה שלכם יכולה להשהות,
לאסוף תשובה ולהמשיך. הדוגמאות האלה יכולות לעשות זאת, ולכן הן משאירות את
`always`. השוו זאת לחומר אחר בקורס בנושא אישורים:

- ההנחיות לאישור מתוך [הוספת LLM ללקוח שלכם](../../03-GettingStarted/03-llm-client/README.md).
- האישור המוקלד ב-`yes` שיעור 5.13 [שיעור 5.13](../mcp-foundry-agent-integration/README.md).
- [האחריות לאישור היא של הסוכן שלכם](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  בשיעור 3.16.
- מודול [האבטחה](../../02-Security/README.md).

## הצמדת גרסה של toolbox

כל שינוי ב-toolbox יוצר גרסה חדשה ובלתי ניתנת לשינוי **גרסה**
([ניהול גרסאות של toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
הגרסה הראשונה הופכת ל- `default_version`. גרסאות מאוחרות יותר אינן
מגיעות לסוכנים עד ש-
[מקדמים אחת מהן לברירת המחדל](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

ל-toolbox יש שתי נקודות קצה
([קבלת נקודת הקצה של MCP ב-toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| תפקיד | נקודת קצה | התנהגות |
| --- | --- | --- |
| צרכן | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | מגישה תמיד את הגרסה הנוכחית `default_version` |
| מפתח | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | מגישה בדיוק את הגרסה הזו |

בחרו את האפשרות המתאימה
([בחירת נקודת הקצה של toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **שימוש בברירת המחדל** (נקודת הקצה לצרכנים). קידום גרסה חדשה משנה את
  הכלים של הסוכן שלכם בלי לפרוס אותו מחדש. כברירת מחדל, שתי הדוגמאות פועלות כך.
- **הצמדת גרסה** (נקודת הקצה למפתחים). הכלים של הסוכן נשארים זהים
  עד שמשנים את התצורה שלו. השתמשו באפשרות הזו כדי לבדוק גרסה לפני שאתם
  מקדמים אותה, או כדי לפרוס שינויים בהדרגה, סוכן אחד בכל פעם.

בדוגמת Python, הצמידו גרסה על ידי הגדרת `TOOLBOX_ENDPOINT` ל-
נקודת הקצה למפתחים; היא קודמת ל- `TOOLBOX_NAME`. דוגמת .NET
משתמשת ב- `AddFoundryToolboxes` עם שם toolbox, שמתחבר לנקודת הקצה לצרכנים
ועוקב אחר גרסת ברירת המחדל.

## איתור כלים ב-toolbox גדול

כאשר toolbox מכיל כלים רבים, שליחת כל התיאורים שלהם למודל
מבזבזת הקשר ומגדילה את הסיכוי לבחירות שגויות.
[חיפוש כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
פותר זאת. הוסיפו `{"type": "toolbox_search"}` ל-toolbox, או בחרו באפשרות **חיפוש
כלים** ב-Foundry Toolkit. לאחר מכן `tools/list` מסתיר את כלי ה-toolbox ומחזיר
במקומם שני כלי עזר
([כיצד פועל חיפוש כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` מקבל טקסט בשפה טבעית `query` ו- `limit`
  (ברירת מחדל 5, לכל היותר 10) ומחזיר את הגדרות הכלים המתאימות ביותר,
  מדורגות לפי BM25.
- `call_tool` מפעיל כלי שאותר לפי שמו.

Learn ממליץ על חיפוש כלים כאשר יש ב-toolbox יותר מ-10–15 כלים. כדי לשמור על
קלות האיתור של כלים חשובים, הגדירו `pin` או `additional_search_text` בכלי
([כוונון עדין של גילוי כלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

האישור עדיין חל: הבדיקה של הקוראת רואה את שם הכלי **האמיתי** ואת
הארגומנטים שבבקשת האישור, לכן קראו אותם בקפידה לפני שאתם מאשרים בקשה. הדוגמאות אינן דורשות שינויי קוד כדי להשתמש בחיפוש כלים.
`call_tool` בקשה. הדוגמאות אינן דורשות שינויי קוד כדי להשתמש בחיפוש כלים.

## התחברות בשם המשתמש

הסוכן שלכם תמיד מתחבר ל-toolbox באמצעות זהות Entra משלו (אישורי
המפתח שלכם בעת הרצה מקומית). חלק מהכלים במורד הזרם גם צריכים
לדעת **איזה משתמש** מבקש את הגישה, למשל כדי לקרוא רק את הדואר או את
הקבצים של אותו משתמש. מגדירים זאת ב- **חיבור הפרויקט**, של הכלי, ולא בקוד
של הסוכן ([הגדרת האצלת משתמש של Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

בחירת סוג אימות עבור החיבור
([בחירת סוג אימות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| סוג האימות | מי פועל | הערות |
| --- | --- | --- |
| `UserEntraToken` | Foundry או זהות הסוכן, בשם המשתמש | משתמש בהקשר המשתמש מתוך בקשת הסוכן הנכנסת |
| `AgentOnBehalfOfUser` (**תצוגה מקדימה**) | זהות הסוכן, בשם המשתמש | דורש את `AgentBlueprint` סכמת נקודת הקצה |
| `OAuth2` | המשתמש מתחבר לכלי במהלך השיחה | המשתמש משלים הסכמה נפרדת של OAuth |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*תיאור טקסטואלי:* המשתמש מתחבר לאפליקציית הלקוח, ששולחת את ה-
בקשה לסוכן המתארח. הסוכן קורא ל-toolbox באמצעות האסימון שלו ואת מזהה הקריאה של הבקשה. ה-toolbox מאתר את החיבור של הכלי, מקבל
אסימון מואצל עבור אותו משתמש וקורא לכלי במורד הזרם. הכלי מחזיר
רק נתונים שהמשתמש רשאי לראות.
רק נתונים שהמשתמש רשאי לראות.

חשוב לזכור את הכללים האלה:

- האינטגרציות של הסוכן המתארח מעבירות ל-toolbox את מזהה הקריאה של הבקשה
  עבורכם (ב- `x-agent-foundry-call-id` כותרת). לעולם אל תקודדו אותו בקוד או תשתמשו מחדש באחד
  מבקשה אחרת.
- [כלי OpenAPI אינם תומכים בהעברת זהות OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  גם בתוך toolbox. השתמשו באימות אנונימי, מבוסס מפתח או באמצעות זהות מנוהלת
  עבורם.
- בדקו עם שני משתמשים שונים וודאו שכל אחד מהם רואה רק את הנתונים שלו.
  אל תרשמו אסימונים או קישורי הסכמה ביומן.

למידע על המושגים, ראו
[אפשרויות האצלת משתמש](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ו-
[חיבור הסוכן ל-toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## תכונות בתצוגה מקדימה

התכונות האלה של toolbox נמצאות ב- **תצוגה מקדימה**. הן עשויות להשתנות, וייתכן שהן לא
יהיו זמינות בכל אזור:

- **מיומנויות** (**תצוגה מקדימה**):
  [מיומנויות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **מחברים מנוהלים** (**תצוגה מקדימה**): שרתי MCP מנוהלים המופעלים באמצעות
  [מרחבי שמות של מחברים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **משימות ממושכות** (**תצוגה מקדימה**):
  [פעולות ממושכות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn מקשר בין תכונה זו למפרט MCP `2025-11-25`. הקורס הזה
  לא נבדק מול `2026-07-28`; ראו
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** אימות (**תצוגה מקדימה**): ראו
  [התחברות בשם המשתמש](#sign-in-on-the-users-behalf).

הדוגמאות אינן תלויות בתכונות תצוגה מקדימה כלשהן.

## הרצת הדוגמאות

1. צרו ארגז כלים או השתמשו בארגז קיים ובו כלי אחד לפחות. כדי לראות את בדיקת האישור
   פועלת, סמנו כלי אחד `require_approval=always`. פעלו לפי
   [קבלת נקודת הקצה של ארגז הכלים](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   בשיעור 3.16.
2. פעלו לפי ההוראות בקובץ [Python README](python/README.md) או בקובץ
   [.NET README](dotnet/README.md) כדי להגדיר את הסביבה, `.env`, להפעיל את הסוכן ולהריץ את
   הלקוח הקורא.
3. שאלו שאלה שמצריכה את כלי האישור. השיבו `n` תחילה ואשרו שהכלי
   אינו מופעל. לאחר מכן שאלו שוב והשיבו `y`.
4. הריצו את הבדיקות הלא מקוונות. הן בודקות את כללי האישור בלי Azure.

## שפות אחרות

Microsoft מתחזקת שילובים של ארגז הכלים עבור **Python ו-.NET** בלבד, ולכן
השיעור אינו כולל דוגמאות ל-TypeScript, ל-Java או ל-Rust. שפה אחרת
תצריך לקוח MCP Streamable HTTP פשוט, התחברות Entra משלה עבור
`https://ai.azure.com/.default`, ומימוש משלה של חוזה סביבת הריצה של הסוכן המתארח
חוזה סביבת הריצה
([שימוש בארגז כלים עם סוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
דוגמאות לשפות אחרות מתוכננות. ממתינים לבדיקה מול
מפרט MCP `2026-07-28`; עקבו אחר ההתקדמות ב-
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ניקוי לאחר סיום

מחקו את מה שיצרתם כדי להפסיק לשלם עליו. השתמשו ב-
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` גרסה 1.25 ואילך, עם `microsoft.foundry` ההרחבה):

1. עצרו את הסוכן המקומי (Ctrl+C) ומחקו את `.env`
   הקובץ. אם הפעלתם את מארח Python, תוכלו למחוק גם את תיקיית המצב המקומית שלו
   (`~/.agentserver/state_stores`, או את התיקייה שב- `AGENTSERVER_STATE_ROOT`).
2. מחקו את ארגז הכלים. נקודת הקצה שלו תפסיק לפעול לאחר מכן:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   אם ארגז הכלים מוגדר ב- `azure.yaml`, `azd deploy --all`
   יוצר אותו מחדש; הסירו אותו גם מ- `azure.yaml` גם כן.
3. מחקו חיבורים שיצרתם רק עבור השיעור הזה:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. אם `azd` יצרתם את פרויקט Foundry עבור השיעור הזה, הריצו את `azd down` מתוך
   התיקייה הזו. הפעולה מוחקת לצמיתות את קבוצת המשאבים של הפרויקט ואת
   כל מה שנמצא בה, לכן אל תריצו אותה עבור פרויקט משותף. אם בחרתם
   בפרויקט **קיים** , `azd down` משאיר את הפרויקט ואת קבוצת המשאבים שלו
   ואת כל הסוכנים המתארחים שפרסתם ללא שינוי; מחקו בנפרד את אלה שאינכם זקוקים להם עוד
   בנפרד (למשל, בפורטל Foundry).
5. אם יצרתם קבוצת משאבים במיוחד עבור השיעור הזה, תוכלו למחוק אותה ב-
   במקום זאת, בפורטל Azure.

ראו [ניקוי משאבים](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## פתרון בעיות

| תסמין | מה לבדוק |
| --- | --- |
| הסוכן נסגר עם שגיאה על הגדרה חסרה | העתיקו את `.env.example` אל `.env` ומלאו את כל הערכים. |
| שגיאת HTTP 401 או 403 מארגז הכלים | התחברו שוב באמצעות `az login`, ובדקו את התפקיד שלכם בפרויקט. ראו [אימות הסוכן מול ארגז הכלים](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| הסוכן מופעל, אך אין לו כלים | בדקו את `TOOLBOX_NAME` ושהגרסה המוגדרת כברירת מחדל כוללת כלים. ראו [פתרון בעיות בחיבור](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| לא מופיעה בקשת אישור | הכלי אינו מסומן כ- `require_approval=always` בגרסה שבה משתמש הסוכן. בדקו את הגרסה או הצמידו אליו גרסה מסוימת. |
| תשובת האישור נדחית | הלקוח שלח את התשובה בשיחה חדשה, או שהאחסון היה כבוי. שלחו אותה עם `previous_response_id` ואל תגדירו את `store` ל- `false`. |
| הלקוח דוחה בלי לבקש אישור | הקלט אינו אינטראקטיבי (מועבר בצינור או ב-CI). הפעילו את הלקוח במסוף. |
| כל בעיה אחרת | ראו [פתרון בעיות בשיעור 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) וגם [פתרון בעיות](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). לעולם אל תכללו אסימונים בפניות לתמיכה. |

## בדקו את הבנתכם

1. כלי מסומן כ- `require_approval=always`. מה מונע קריאה ללא אישור?
   *הקוד שלכם: הלקוח שואל את המשתמש, ורק תשובת כן מפורשת מאשרת את הפעולה.
   נקודת הקצה של ארגז הכלים אינה חוסמת את הקריאה.*
2. הלקוח שלכם פועל ב-CI ללא מסוף. מה בדיקת האישור צריכה לעשות?
   *לדחות את הקריאה.*
3. יצרתם גרסה 3 של ארגז כלים, אבל הסוכנים עדיין משתמשים בגרסה 2. למה?
   *גרסה 3 לא קודמה לברירת המחדל. קדמו אותה או הצמידו את הסוכנים ל-
   נקודת הקצה למפתחים של גרסה 3.*
4. מתי כדאי להפעיל חיפוש כלים? *כשבארגז כלים יש כלים רבים (המאמר
   ממליץ על יותר מ-10–15).*

## סיכום והשלב הבא

הפעלתם סוכן מתארח שמקבל את הכלים שלו מארגז כלים של Foundry, ו-
הוספתם בדיקת אישור בקוד שלכם, כי ארגז הכלים אינו אוכף
`require_approval`זאת. למדתם גם כיצד להצמיד גרסאות, לחפש בארגזי כלים גדולים,
ולהתחבר בשם משתמש. זכרו [לנקות את המשאבים](#clean-up-when-you-finish),
ואז לחזור אל [סקירת הנושאים המתקדמים](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->