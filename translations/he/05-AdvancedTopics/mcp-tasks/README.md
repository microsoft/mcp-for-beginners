# הרחבת Tasks: להחזיר משימה, לא הבטחה

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

יש קריאות לכלים שנמשכות יותר מכפי שלקוח אמור להמתין. באמצעות הרחבת Tasks,
שרת יכול להשיב ל `tools/call` עם מזהה משימה במקום
תוצאה. הלקוח שומר את המזהה, מתנתק ושואל שוב מאוחר יותר.
הוא עדיין יכול לשאול גם לאחר הפעלה מחדש.

חשבו על משימה כמו על פתק ממלתחה. אתם מוסרים את המעיל ומקבלים
פתק במקום להמתין ליד הדלפק. אתם יכולים ללכת, לחזור כעבור זמן רק עם
הפתק ולשאול אם המעיל מוכן. אבל הפתק לא מוכיח שהמעיל שלכם,
ולכן העובד עדיין בודק מי אתם.

> [!IMPORTANT]
> Tasks היא **הרחבה**, רשמית של MCP, ולא חלק מפרוטוקול הליבה. ה
> [סקירה של ההרחבות](https://modelcontextprotocol.io/extensions/overview)
> מציינת אותה כ **בטא**, בדרך לליבה (נבדק ב-2026-12-04; העמוד
> לא מציין תאריך למעבר לשלב). לקוחות ושרתים משתמשים בה רק לאחר
> שהם מנהלים משא ומתן לגביה. ב-Python SDK 2.3.0 אין מימוש מובנה של Tasks.
> סוגי המשימות היחידים בו הם הסוגים הניסיוניים הישנים מ-2025-11-25. במעבדה הזו
> מממשים בעצמנו את חוזה התקשורת של ההרחבה, באמצעות נקודות ההרחבה של ה-SDK:
> בשרת: `Extension` וגם `MethodBinding` ; ובשרת `ClientExtension`
> וב `ResultClaim` בצד הלקוח.

## מטרות הלמידה

- להצטרף ל- `io.modelcontextprotocol/tasks` לכל בקשה, ולהראות ש
  שרת לעולם אינו משתמש ב-Tasks עבור לקוח שלא הצטרף.
- לטפל בשתי צורות התוצאה של כלי אחד: תוצאה מיידית `CallToolResult` ו
  משימה `CreateTaskResult` עם `resultType: "task"`.
- לשמור מזהה משימה, להפעיל מחדש את הלקוח ואת השרת, ולבצע סקר של אותו
  מזהה עד להשלמה באמצעות `tasks/get`.
- לכבד את מרווח ההמתנה המוצע על ידי השרת, `pollIntervalMs`וכאשר השרת אינו מציע מרווח, להשתמש בהשהיה מעריכית
  עם ריצוד.
- להשיב לבקשת קלט שמתקבלת במהלך משימה באמצעות `tasks/update`.
- לקרוא תוצאות ושגיאות סופיות, ולהתייחס אל `tasks/cancel` כאל בקשה
  ולא כהבטחה.
- למנוע ממבקש אחר להשתמש במזהה משימה.
- להחיל את כללי המשא ומתן הכלליים של הרחבות מ-SEP-2133 על כל
  הרחבה, ולא רק על Tasks.

## דרישות קדם

השלימו את [הבקשות חסרות המצב](../../03-GettingStarted/17-stateless-core/README.md),
[הבקשות מרובות הסבבים](../../03-GettingStarted/18-multi-round-trip/README.md),
ואת [תכונות הפרוטוקול המתקדמות](../mcp-protocol-features/README.md). ה
שיעור על בקשות מרובות סבבים מסביר את `inputRequests` ו `inputResponses`, שבהם
Tasks עושה שימוש חוזר.

| שפה | סביבת ריצה | גרסת SDK נעולה | הוראות |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [פתרון Python](solution/python/README.md) |

אין צורך במשאבי ענן או בפרטי גישה למודל. ההדגמה משתמשת בתעבורת
stdio. הבדיקות גם מריצות את השרת באמצעות Streamable HTTP, בזיכרון,
עם שני לקוחות הדגמה. הקצו לכך כ-60 עד 75 דקות.

## מתי להשתמש במשימה

כמה תכונות MCP עוסקות בשאלה "זה לוקח זמן". הן עונות על שאלות שונות.
שונות.

| מנגנון | על איזו שאלה הוא עונה | כמה זמן הוא נמשך |
| --- | --- | --- |
| התראות על התקדמות | "איך מתקדמת הבקשה?" | רק כל עוד זרם התשובה של הבקשה פתוח. ראו [תכונות הפרוטוקול המתקדמות](../mcp-protocol-features/README.md#progress-and-cancellation). |
| מינויים | "הודיעו לי כשהקטלוג משתנה." | רק כל עוד `subscriptions/listen` זרם פתוח. ראו [מינויים](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "אשאל שוב מאוחר יותר." | השרת מחזיק את מצב המשימה, ולכן הוא נשמר גם לאחר ניתוק, עד שתוקף ה-TTL שלה פג. |
| מפתח אידמפוטנטיות או מפתח פעולה | "האם כבר ביצעתם את הפעולה?" | כל עוד היישום שלכם שומר אותו. זו בחירת תכנון של היישום, ולא תכונת MCP. |

מפתח אידמפוטנטיות מונע מקריאה שנשלחה שוב לחזור על תופעת לוואי. מזהה
משימה שכלי מחזיר כטקסט הוא רק תוכן בתוצאה רגילה. בשני
המקרים, לקוח MCP כללי אינו יכול לשלוח שאילתה לקבלת התוצאה, והשרת לעולם אינו
מחזיר `resultType: "task"`. עם Tasks, הפרוטוקול עצמו מגדיר את
המזהה, את שיטת הסקר, את חילופי הקלט ואת המצבים הסופיים, כך ש
כל לקוח שתומך בהרחבה יכול לעקוב אחר המשימה.

## ניהול משא ומתן על הרחבה

אותם כללים חלים על הרחבות, בלי קשר להרחבה שבה משתמשים. בדף
[ניהול הגרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
נכתב:

- מזהי הרחבות **חייבים** לפעול לפי `_meta` כללי מתן השמות למפתחות, עם קידומת
  חובה. מזהה כמו `tasks` לבדו אינו תקף.
- אם צד אחד תומך בהרחבה והצד השני לא, הצד התומך
  חייב **או** לחזור להתנהגות של פרוטוקול הליבה או לדחות את
  הבקשה עם שגיאה מתאימה.
- הרחבות **צריכות** לתעד את התנהגות הנסיגה הצפויה שלהן.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) מוסיף ש
קידומת הספק **צריכה** להיות שם תחום הפוך, כגון
`io.modelcontextprotocol` או `com.example`. ההרחבות הרשמיות משתמשות בקידומת
`io.modelcontextprotocol` .

ב-2026-07-28 אין לחיצת יד, ולכן ניהול המשא ומתן מתבצע בכל בקשה.
לקוח מצהיר על ההרחבה בבקשתו ב- `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

השרת מפרסם את אותו מזהה תחת `capabilities.extensions` ב
תוצאה `server/discover` שלו. הערך `{}` פירושו "נתמך, ללא הגדרות".

במעבדה הזו התנהגות הנסיגה מתועדת כך:

| הלקוח אינו מצהיר על Tasks וקורא ל... | השרת... | הסיבה |
| --- | --- | --- |
| `generate_report` | מריץ את הדוח באופן סינכרוני ומחזיר תוצאה רגילה שהושלמה. | חזרה להתנהגות הליבה פועלת, ולכן השרת ממשיך לפעול באופן תקין גם במצב מצומצם. |
| `generate_report` עם `require_approval: true` | מחזיר שגיאה `-32021` עם `data.requiredCapabilities.extensions`. | אישור במהלך ביצוע דורש משימה, ולכן השרת חייב לדחות את הבקשה. |
| `tasks/get`, `tasks/update`, או `tasks/cancel` | מחזיר שגיאה `-32021`. | מפרט Tasks מחייב זאת עבור לקוחות שלא הצהירו על ההרחבה. |

ה-SDK גם אוכף את כלל הקידומת. הגדרת `Extension` מחלקת משנה של
מזהה ללא קידומת מעלה `TypeError` ברגע ש-Python קורא את
המחלקה.

## איך משימה פועלת

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

משימה נמצאת תמיד באחד מחמישה מצבים.

| מצב | סופי | מה `tasks/get` הוא כולל |
| --- | --- | --- |
| `working` | לא | `pollIntervalMs` כאשר השרת מציע כזה |
| `input_required` | לא | `inputRequests`, ומחזיק את כל הבקשות שעדיין פתוחות |
| `completed` | כן | `result`, תוצאת הבקשה המקורית, גם אם יש לה `isError: true` |
| `failed` | כן | `error`, שגיאת JSON-RPC שסיימה את המשימה |
| `cancelled` | כן | אין מידע נוסף |

## הרצת המעבדה

הגדירו את [פתרון Python](solution/python/README.md), ואז הריצו את הפקודה הזו מתוך
`solution/python`:

```powershell
python -W error client.py
```

הלקוח מפעיל שלושה תהליכי שרת נפרדים באמצעות stdio. שלושתם משתמשים באותו
קובץ SQLite. תראו פלט כגון זה:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| פלט | מה הוא מדגים |
| --- | --- |
| `protocolVersion` | הלקוח והשרת השתמשו ב-2026-07-28. |
| `withoutExtension` | ללא הצטרפות, אותו כלי החזיר תוצאה רגילה. לא נוצרה משימה. |
| `approvalWithoutExtension` | קריאה שלא ניתן להשלים ללא משימה נדחתה עם `-32021`. |
| `handle` | לאחר ההצטרפות, השרת החזיר מזהה משימה. הלקוח שמר אותו והתנתק. |
| `input requested` | לקוח חדש, שדיבר עם תהליך שרת חדש, ביצע סקר עם המזהה השמור וגילה שהמשימה דורשת אישור. |
| `resumed` | לאחר האישור, המשימה הושלמה עם אותו טקסט של הדוח. |

### קריאת עקבת התקשורת

ריצה באמצעות Streamable HTTP נשמרת ב-
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
היא מציגה שמונה חילופי הודעות: `server/discover`, ה `tools/call` שמחזיר
משימה, ארבעה `tasks/get` סקרים, `tasks/update`ו `tasks/get`.
כל בקשה כוללת את `io.modelcontextprotocol/protocolVersion: 2026-07-28`
בתוך `_meta`. מזהי המשימות מוחלפים ב- `<taskId>`. הנה הסקר שמגלה ש
המשימה ממתינה לקלט:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

בקטע הזה הושמטו כמה שדות, כגון `createdAt`, `ttlMs`, ה
של בקשת האינטראקציה `requestedSchema`ושל השרת `_meta`. שימו לב ש
`tasks/get` התוצאה משתמשת ב- `resultType: "complete"`. רק ה `CreateTaskResult`
של `tools/call` משתמש ב- `"task"`.

כדי לבדוק את העקבה שנשמרה במאגר, הריצו `python -W error wire_trace.py --check`
מתוך `solution/python`.

## היכרות עם הכללים

הכללים האלה לקוחים מ-
[מפרט Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
אלא אם צוין אחרת בטבלה. מילות המפתח תואמות בדיוק למפרט.

| כלל | מילת מפתח | היכן רואים זאת במעבדה | מקור |
| --- | --- | --- | --- |
| שרת מחזיר `CreateTaskResult` ללקוח שלא כלל את ההרחבה בבקשה הזו | **אסור לו** | `intercept_tool_call` הבדיקה בוחנת קודם את ההרחבות שהוצהר עליהן בבקשה. | [משא ומתן על יכולות][spec-negotiation] |
| שרת מחזיר `CreateTaskResult` לפי שיקול דעתו, בכל בקשה | **רשאי** | `word_count` תמיד משיב מיד. `generate_report` מחזיר משימה. | [משא ומתן על יכולות][spec-negotiation] |
| לקוח שהצהיר על ההרחבה ערוך לטפל ב- `CallToolResult` או ב- `CreateTaskResult` | **חייב** | `TasksClientExtension` מצהיר על כך `resultType: "task"`. | [משא ומתן על יכולות][spec-negotiation] |
| שרת שאינו יכול לשרת לקוח שלא הצהיר על ההרחבה ללא משימה מחזיר `-32021` ומציין את ההרחבה | **חייב** | `require_approval` ללא הצטרפות | [משא ומתן על יכולות][spec-negotiation] |
| `resultType` נמצא `"task"` ב- `CreateTaskResult` ולעולם לא בתוצאה אחרת | **חייב**, **אסור** | מזהים משתמשים ב- `"task"`. `tasks/*` תוצאות משתמשות ב- `"complete"`. | [תוצאות פולימורפיות][spec-polymorphic] |
| שרת מחזיר `CreateTaskResult` רק לאחר יצירה עמידה של המשימה | **אסור לו** | הוספת הרשומה ל-SQLite מתבצעת לפני החזרת המזהה. | [יצירת משימה][spec-creation] |
| לקוחות מכבדים את `pollIntervalMs`, שעשוי להשתנות במהלך משימה | **צריכים**, **רשאים** | `TaskClient.wait` משתמש במרווח העדכני: 250 אלפיות השנייה בזמן עבודה, 1000 אלפיות השנייה בזמן המתנה לקלט. | [סקר משימות][spec-polling] |
| לקוחות שומרים מזהי משימות כדי שסקר יוכל להתחדש לאחר הפעלה מחדש | **צריכים** | `save_handle` ו `load_handle` | [סקר משימות][spec-polling] |
| עבור `input_required`, `inputRequests` כולל כל בקשה שעדיין פתוחה | **חייבים** | `tasks/get` מחזיר `approval-1` עד שנענית. | [סקר משימות][spec-polling] |
| לקוחות מתייחסים לכל רשומת `inputRequests` כמו אל הבקשה העצמאית המקבילה | **חייבים** | מדיניות ברירת המחדל למענה, `decline_all`, מסרבת לכל דבר שאדם לא בדק. | [בקשות לעדכון משימה][spec-update] |
| כל מפתח `inputRequests` ייחודי לאורך חיי המשימה | **חייב להיות** | `approval-1` נשלח פעם אחת. הלקוח משיב לכל מפתח פעם אחת. | [בקשות לעדכון משימה][spec-update] |
| שרת מאשר קבלה `tasks/update` בתוצאה ריקה, ומתעלם ממפתחות שאינם ממתינים לטיפול | **חייב**, **רצוי** | מפתחות לא מוכרים ומפתחות חוזרים מקבלים אישור, אך אין להם השפעה. | [בקשות לעדכון משימה][spec-update] |
| הביטול משתמש ב- `tasks/cancel`, לעולם לא ב- `notifications/cancelled` | **אסור** | `TaskClient.cancel` | [ביטול משימה][spec-cancel] |
| לאחר אישור הביטול, הסטטוס יכול להישאר `working` ויכול להסתיים במצב שאינו `cancelled` | **רשאי** | משימה שפועלת נעצרת בצעד הבא שלה. משימה שהושלמה נשארת `completed`. | [ביטול משימה][spec-cancel] |
| `failed` אינו משמש לעולם עבור תוצאת כלי עם `isError: true`. משימה שנכשלה כוללת `error`, ורצוי שתכלול `statusMessage` | **אסור**, **חייב**, **רצוי** | אישור שנדחה הוא `completed` עם `isError`. תקלה במעבד התצוגה היא `failed` עם `-32603`. | [שגיאות בביצוע משימה][spec-exec-errors] |
| ב-Streamable HTTP, הלקוח מגדיר את `Mcp-Name` ל- `params.taskId` עבור `tasks/get`, `tasks/update`, וכן `tasks/cancel` | **חייב** | מודלי הבקשות מגדירים את `name_param = "taskId"`, ולכן ה-SDK ממלא את הכותרת. | [כותרות ניתוב][spec-routing] |
| ערך `taskId` לא תקף או לא מוכר מחזיר `-32602` | **חייב** עבור `tasks/get`, **רצוי** עבור עדכון וביטול | כל שלוש השיטות מחזירות `-32602` "נכשל באחזור המשימה: המשימה לא נמצאה". | [שגיאות פרוטוקול][spec-protocol-errors] |
| לקוח שלא הצהיר על ההרחבה ושולח `tasks/get`, `tasks/update`, או `tasks/cancel` מקבל `-32021` | **חייב** | `_load` השיחות קוראות ל- `require_client_extension`. | [שגיאות פרוטוקול][spec-protocol-errors] |
| למזהי משימות יש מספיק אנטרופיה כדי שצד שלישי לא יוכל לנחש אותם | **חייב** | `secrets.token_urlsafe(32)` | [שיקולי אבטחה][spec-security] |
| שרת מאמת ומאשר כל בקשת משימה | **חייב** | כל משימה נשמרת יחד עם הבעלים שלה ונטענת רק עבור אותו בעלים. | [שיקולי אבטחה][spec-security] |
| לאחר ה-TTL, שרת יכול לסמן משימה כ- `failed` ולמחוק אותה | **רשאי** | המעבדה מוחקת משימה שפג תוקפה ומחזירה `-32602` "תוקף המשימה פג". | [תשאול משימות][spec-polling] |
| ב-HTTP, שרת דוחה כותרת `Mcp-Name` שאינה תואמת לגוף הבקשה, עם HTTP 400 ו- `-32020` | **חייב** (הליבה) | `check_routing_header` | [אימות שרת של Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### תרגול במעבדה זו

הבחירות האלה אינן דרישות של המפרט. אלה שיטות הנדסיות ש
הופכות את המעבדה לבטוחה יותר או לקלה יותר למעקב.

- **אותה שגיאה עבור משימה של מתקשר אחר.** המפרט דורש
  בדיקת הרשאות בכל בקשת משימה, אך אינו מגדיר שגיאה עבור מתקשר
  שגוי. המעבדה מחזירה את אותה שגיאת `-32602` "המשימה לא נמצאה" כמו
  עבור משימה חסרה, כך שמתקשר אינו יכול לגלות אם המשימה של מישהו אחר
  קיימת.
- **השהיה מדורגת עם רעידה אקראית.** כשהשרת מציע מרווח, הלקוח
  ממתין למשך הזמן הזה, בתוספת רעידה אקראית של עד 10%, וכך מפזר את העומס בין לקוחות רבים. ללא הצעה, ההשהיה גדלה משנייה אחת ועד לכל היותר 30
  שניות.
  שניות.
- **`Mcp-Name` אימות עבור `tasks/*`.** טבלת הכותרות של הליבה מציינת
  `Mcp-Name` רק עבור `tools/call`, `resources/read`, וגם `prompts/get`, וגם
  ה-SDK בודק רק את השיטות האלה. מכיוון שמפרט Tasks מחייב לקוחות
  לשלוח `Mcp-Name` לצורך ניתוב, המעבדה מחילה את כלל אימות השרת של הליבה
  גם על `tasks/*` כדי שנתב והשרת לעולם לא יחלקו ביניהם על
  המשימה שאליה הבקשה מיועדת.
- **עובד עצל.** הדוח המדומה מתקדם צעד אחד בכל פעם ש-
  המשימה נטענת, בהתאם לשעון. כך הבדיקות נשארות דטרמיניסטיות.
  שרת אמיתי מריץ את העבודה ברקע או בתור.
- **אחסון SQLite.** SQLite מספיק כדי להוכיח שמשימה שורדת
  הפעלה מחדש. פריסה עם כמה מופעי שרת זקוקה לאחסון משותף,
  או לניתוב לפי `Mcp-Name` אל המופע שמחזיק במשימה.
- **ישות מקומית ב-stdio.** ל-stdio אין אימות, ולכן כל משימת
  stdio שייכת למשתמש המקומי. ב-HTTP, המשימות שייכות למתקשר
  המאומת.
- **אסימוני הדגמה קבועים.** בדיקות ה-HTTP מקבלות את `alice-token` ואת
  `bob-token`. שרת אמיתי מאמת אסימונים ששרת הרשאות
  מנפיק.

> [!WARNING]
> מזהה משימה אינו הוכחה לכך שלמתקשר מותר לראות את המשימה. המפרט
> מאפשר לשרת להתייחס למזהי משימות כאסימוני bearer עבור המצב שהוא מאחסן, אך
> הוא עדיין מחייב בדיקת אימות והרשאות בכל בקשת משימה.
> יש לקשר כל משימה למתקשר שיצר אותה.

## הבנת השרת

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) מגדיר מחלקת הרחבה אחת.
`intercept_tool_call` פועל לפני הטיפול הרגיל של ה-SDK בכלים, ולכן הוא יכול
לבחור את צורת התוצאה:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` רושם `tasks/get`, `tasks/update`, ו- `tasks/cancel` בתור
`MethodBinding` אובייקטים שה-SDK מגיש רק בגרסת הפרוטוקול
2026-07-28. כל שיטת משימה טוענת את המשימה באותו אופן, בסדר הבא:

1. בדקו ש- `Mcp-Name` תואם ל- `params.taskId` ב-HTTP.
2. בדקו שהבקשה הזאת הצהירה על ההרחבה.
3. טענו את המשימה רק עבור המתקשר שהוא הבעלים שלה.
4. מחקו את המשימה והחזירו שגיאה אם ה-TTL שלה חלף.
5. קדמו את העבודה המדומה עד לזמן הנוכחי.

`tasks/cancel` רק מתעד את הכוונה. משימה שפועלת נעצרת בגבול הצעד הבא שלה.
למשימה שממתינה לקלט אין עבודה בתהליך, ולכן היא מתבטלת מיד. משימה שכבר הסתיימה שומרת על המצב הסופי שלה.
משימה שכבר הסתיימה שומרת על המצב הסופי שלה.

המעבדה אינה מממשת את `tasks/result` או את `tasks/list`. הם שייכים ל-API
הניסיוני הישן של משימות, ואינם קיימים בהרחבה.

## הבנת הלקוח

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) מספק שתי דרכים להשתמש במשימה.

- **שקוף.** `TasksClientExtension` מצהיר על ההרחבה ומבקש
  תוצאות עם `resultType: "task"`. `Client.call_tool` ואז מתשאל את המשימה
  עבורך ומחזיר את ה- `CallToolResult`הסופית, כך שהקוד שלך נראה זהה
  לקריאה שלא השתמשה במשימה.
- **מפורש.** `session.call_tool(..., allow_claimed=True)` מחזיר את ה-
  הגולמי. שמרו אותו, ובהמשך העבירו אותו אל `TaskClient.wait`, שמתשאל, משיב
  לכל בקשת קלט פעם אחת, ומחזיר את המצב הסופי.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ממיר משימה סופית למה ש- `tools/call` היה
מחזיר. הוא מעלה את `MCPError` עבור `failed` ואת `TaskCancelledError` עבור
`cancelled`.

> [!NOTE]
> ההדגמה מאשרת אוטומטית את בקשת הקלט כדי שתוכל לפעול בלי
> מעורבות שלך. במארח אמיתי, הצג את בקשת האיסוף לאדם, כפי שהיית עושה עם
> בקשת `elicitation/create` ישירה. משימה אינה ערוץ בעל רמת אמון גבוהה יותר.

## אימות ההתנהגות

מתוך [`solution/python`](solution/python/README.md), הריצו את 21 הבדיקות שב-
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

רוב הבדיקות בודקות גם מקרה שלילי, ולכן הן נכשלות מהסיבה הנכונה אם
ההתנהגות משתבשת.

| בדיקה | מה היא מוכיחה |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ללא הצטרפות מפורשת, הקריאה מחזירה תוצאה מלאה ומאגר המשימות נשאר ריק. אותה קריאה עם הצטרפות מפורשת יוצרת משימה אחת. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, ו- `tasks/cancel` מלקוח שלא הצהיר על ההרחבה מחזירות `-32021` ומציינות את ההרחבה. לביטול שנדחה אין השפעה. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | קריאה שאינה יכולה לפעול ללא משימה נדחית, ולא נוצרת משימה. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` מפרסם את ההרחבה בגרסה 2026-07-28. מזהה ללא תחילית נדחה. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | לקוח שהצטרף מקבל תוצאה מיידית מ- `word_count` ומשימה מ- `generate_report`. ארגומנטים לא תקפים מחזירים שגיאת כלי, ולא משימה. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` מחזיר את התוצאה הסופית של משימה. |
| `test_task_survives_client_and_server_restart` | שרת חדש ולקוח חדש באותו קובץ SQLite ממשיכים את ה-handle השמור עד להשלמה. ה-handle השמור אינו מכיל בעלים. מאגר ריק מחזיר "המשימה לא נמצאה". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | כשהרעידה האקראית כבויה ומשתמשים בשעון מזויף, הלקוח ממתין בדיוק למשכי הזמן שהוצעו (250 אלפיות השנייה, ואז 1000 אלפיות השנייה בזמן המתנה לקלט). כל `tasks/*` בקשה נושאת את מזהה המשימה שלה ב- `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | בפועל: הרעידה האקראית מוסיפה זמן בלבד ונשארת מתחת ל-10%. ללא הצעה, ההשהיה מוכפלת עד ל-30 שניות. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ערך `Mcp-Name` שגוי או חסר מחזיר HTTP 400 ו- `-32020`. הערך הנכון מחזיר את המשימה. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` משיב ל- `approval-1`, והמשימה מתחדשת ומושלמת. מפתחות לא מוכרים ומפתחות חוזרים נזנחים. |
| `test_declined_input_completes_with_tool_error_not_failed` | אישור שנדחה מסתיים כ- `completed` עם `isError: true`, ולא כ- `failed`. |
| `test_completed_task_carries_the_tool_result` | משימה שהושלמה מכילה את תוצאת הכלי. למשימה שפועלת עדיין אין תוצאה. |
| `test_failed_task_carries_the_json_rpc_error` | משימה שנכשלה מכילה `-32603` והודעת סטטוס. `final_result` מעלה אותה. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | לאחר אישור הביטול, המשימה עדיין `working`. היא `cancelled` רק אחרי הצעד הבא שלה. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ביטול משימה שהסתיימה משאיר אותה `completed`. משימה שממתינה לקלט מתבטלת מיד. |
| `test_different_principal_is_denied_the_handle` | מתקשר אחר עם מזהה המשימה הנכון מקבל "המשימה לא נמצאה" מכל שלוש שיטות המשימה. המשימה של הבעלים עדיין מושלמת. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | מזהי משימות לא מוכרים שפג תוקפם מחזירים `-32602`, ומשימה שפג תוקפה נמחקת. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | העקבה שנשמרה שלחה 2026-07-28 בכל בקשה. גרסה ישנה יותר או היעדר `Mcp-Name` מתגלים. |
| `test_fresh_capture_matches_the_committed_trace` | לכידה חדשה תואמת לעקבה שנשמרה. |
| `test_documented_client_resumes_in_new_processes` | `client.py` פועל בתהליכי משנה אמיתיים, מדפיס את הדוח שהוצג קודם ומסיר את תיקיית המצב שלו. |

## פתרון בעיות

| תסמין | סיבה ופתרון |
| --- | --- |
| `-32021` "הלקוח לא הצהיר על ההרחבה הנדרשת" | הבקשה לא הצהירה על `io.modelcontextprotocol/tasks`. העבירו את `extensions=[TasksClientExtension()]` אל `Client`. ההצהרה היא לכל בקשה, ולכן כל בקשת משימה חייבת לכלול אותה. |
| `-32602` "נכשל באחזור המשימה: המשימה לא נמצאה" | המזהה שגוי, המשימה שייכת למתקשר אחר, או שהשרת הופעל עם קובץ `--db` אחר. |
| `-32602` "נכשל באחזור המשימה: תוקף המשימה פג" | ה-TTL של המשימה, בן 15 דקות, חלף. התחילו משימה חדשה. |
| HTTP 400 עם `-32020` | `Mcp-Name` אינו תואם ל- `params.taskId`. שלחו את מודלי בקשות המשימה מתוך `client.py`, שמגדירים עבורכם את הכותרת. |
| `UnexpectedClaimedResult` | קראתם ל- `session.call_tool` בתוצאת משימה ללא `allow_claimed=True`. השתמשו ב- `Client.call_tool`, או העבירו את `allow_claimed=True` וטפלו ב-handle בעצמכם. |
| `test_fresh_capture_matches_the_committed_trace` נכשל לאחר שדרוג SDK | העקבה מתעדת את שם הלקוח והגרסה של ה-SDK. יש ליצור אותה מחדש באמצעות `python -W error wire_trace.py` ולבדוק את ההבדלים. |

## מה זה מחליף

במפרט מ-2025-11-25 הייתה גרסה ניסיונית של
[כלי עזר למשימות](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
בפרוטוקול הליבה. היא השתמשה בפרמטר `task` בבקשה, במתודה חוסמת
`tasks/result` מתודה `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) העביר
את המשימות לתוסף הזה ושינה את התכנון:

- השרת מחליט, לכל בקשה, אם להחזיר משימה. הלקוח רק
  מצהיר שהוא מסוגל לטפל באחת.
- `tasks/get` מחזירה את התוצאה הסופית בתוך התשובה, ולכן אין `tasks/result`.
- אין `tasks/list`, ולכן מתקשר אחד לא יכול לגלות את המשימות של מתקשר אחר
  משימות.
- קלט במהלך הביצוע משתמש ב `inputRequests` וב `tasks/update`, באותן צורות
  כמו בקשות מרובות סבבים.

התוסף אינו תואם ברמת התעבורה לגרסה הניסיונית. אל
תעתיקו ישנים `tasks/result` או `tasks/list` דוגמאות למימוש
עדכני. השרת במעבדה הזו משיב לשתי המתודות עם `-32601` שיטה
לא נמצאה.

המעבדה הזו היא המשך מעשי לפסקת המשימות שב
[תכונות פרוטוקול מתקדמות](../mcp-protocol-features/README.md#logging-and-extensions),
שאינו מפרסם בכוונה את Tasks. לתוספי Beta אחרים, ראו
[תוספי Beta](../mcp-beta-extensions/README.md).

## מגבלות

החלקים האלה לא נבדקו. התייחסו אליהם כאל **UNVERIFIED**.

- שפות אחרות. כאן מתועד רק הפתרון ב-Python.
- OAuth, TLS ומאזיני רשת אמיתיים. בדיקות HTTP משתמשות ב
  תעבורת ASGI בזיכרון ובאסימוני הדגמה קבועים.
- `notifications/tasks` בתדירות גבוהה מ `subscriptions/listen`. שרת **רשאי** לדחוף
  את מצב המשימה בדרך זו, אבל המעבדה הזו מבצעת רק שאילתות מחזוריות.
- הגבלת קצב בצד השרת ללקוחות שמבצעים שאילתות מחזוריות בתדירות גבוהה מ
  `pollIntervalMs`.
- ניתוב לפי `Mcp-Name` בין כמה מופעי שרת.
- ה `-32601` תגובות עבור `tasks/result` ו `tasks/list` נבדקו
  באמצעות בקשה ידנית, ולא באמצעות בדיקה.

## מקור המקורות

- [סקירת התוסף Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  ו [סקירת התוספים](https://modelcontextprotocol.io/extensions/overview),
  שמציינת את שלב Beta. השלבים מוגדרים ב
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- מפרט Tasks והסכמה, נעולים לקומיט `modelcontextprotocol/ext-tasks`
  הקומיט `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ו
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: תוסף Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ו [SEP-2133: תוספים](https://modelcontextprotocol.io/seps/2133-extensions).
- דפי Core מ-2026-07-28:
  [משא ומתן על תוספים](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [קודי שגיאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ו [אימות שרת Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (חבילת wheel מותקנת): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` טיפול),
  `mcp/server/request_state.py` (`authenticated_principal`), ו
  `mcp_types/_types.py` (סוגי המשימות שקיימים רק ב-2025-11-25).

חזרה אל [מסלול הלמידה של המודול](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->