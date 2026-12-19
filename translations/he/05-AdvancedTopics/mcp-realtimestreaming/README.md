# עיבוד נתונים בזמן אמת באמצעות MCP

> השיעור הזה מתמקד ב [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

דוגמאות הניתנות להרצה משתמשות ב-Python **3.13.17** ובגרסה `mcp` **2.3.0** מתוך
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**שלב 5 · מתקדם · זמן משוער: 60–120 דקות**, לא כולל הגדרה, הורדות,
והקצאת משאבי ענן. יש להשלים את [מודול 09](../../09-CaseStudy/README.md)
ולהכין את [סביבת הבדיקה המקומית](../README.md#run-and-validate).
מתווך הודעות הוא שירות שמקבל אירועים ומפיץ אותם בין יישומים.
מינוי של Pulsar מגדיר כיצד צרכנים משתפים הודעות ומאשרים את קבלתן.
אירועים שנשלחים מהשרת (SSE) הם דרך שבה שרת יכול לשלוח אירועים באמצעות HTTP.

## יעדי למידה

- להבחין בין הזרמת נתונים דרך מתווך הודעות לבין הזרמת תגובות MCP.
- לעבד אצווה מוגבלת של אירועים עם דיווח התקדמות בהיקף הבקשה.
- להחיל מדיניות של בקרת עומס, ביטול, סדר וניגון חוזר.
- לבחור בין מזהה משימה, מינוי ודיווח התקדמות של בקשה, ולדעת כיצד
  להתאושש מכשל של כל אחד מהם.
- לתכנן שילוב של Kafka/או Pulsar מאחורי נקודת קצה של MCP שתומכת בפעולה הדדית.

## הרצת הדוגמה

התחילו עם `stream_observations` שנמצא ב-
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). הוא מעבד בין 1 ל-10
תצפיות סינתטיות, מדווח על התקדמות אחרי כל אחת מהן ומחזיר תוצאה
מובנית סופית. הערכים הסינתטיים הם נתוני בדיקה מפורשים, ולא מנגנון חלופי
לסביבת ייצור במקרה של כשל במתווך הודעות.

מתוך `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

הבדיקה שולחת קריאות באמצעות ה-SDK הרשמי, מאמתת את סדר התצפיות ואת שלושת
עדכוני ההתקדמות, ובודקת את ה- `resultType: "complete"`.
בפלט של הלקוח, חפשו תוצאה שמכילה שלוש תצפיות עם ערכי
רצף `0`, `1`, וכן `2`. אם ייבוא Python נכשל, הפעילו את
הסביבה לפי [הוראות ההגדרה של המודול](../README.md#run-and-validate).
מתאם [התור](../../../../05-AdvancedTopics/samples/queue_transport.py) מדגים תורים מוגבלים של הודעה אחת וניקוי דטרמיניסטי של התעבורה.
תורים של הודעה אחת וניקוי דטרמיניסטי של התעבורה.

## שלושה זרמים שונים

| זרם | מטרה | משך חיים |
| --- | --- | --- |
| נושא במתווך ההודעות | אירועים מתמידים ונקודות ביקורת | בלתי תלוי ב-MCP |
| תגובת כלי/התקדמות | דיווח על עבודה של פעולה אחת | אותה בקשה |
| `subscriptions/listen` | התראות על שינויים שנרשמת אליהן במפורש | זרם POST אחד |

אל תשלחו נתוני טלמטריה שרירותיים כהתראות על שינויי משאבים של MCP, ואל תשאירו
בקשת כלי פתוחה ללא הגבלת זמן כמינוי כללי למתווך הודעות. חשפו שאילתות
מוגבלות, תמונות מצב או מזהי סמן שהשרת מנפיק, בהתאם ליישום.
על המזהים לפוג, לאפשר ביטול ולהיות מורשים בכל שימוש.

ל-MCP אין אתחול ברמת החיבור או הפעלת פרוטוקול. זרם תגובה שנקטע
מאבד את הבקשה שבמהלכה; HTTP Streamable הנוכחי אינו ממשיך
מחדש באמצעות מזהי אירוע SSE או `Last-Event-ID`. סמן יישומי יכול
לתמוך בניגון חוזר יזום, אך הוא אינו מאפשר חידוש של התעבורה.

## לשאול שוב מאוחר יותר, להודיע לי כשיחול שינוי או לומר לי מה מצב ההתקדמות

כשלקוח אינו יכול פשוט להמתין לתשובה, הוא שואל אחת משלוש
השאלות. MCP 2026-07-28 משיב לכל אחת מהן באמצעות מנגנון אחר, וכל אחד
מהם נכשל בצורה שונה. בחרו לפי השאלה שאתם שואלים, ולא לפי המילה
"הזרמה":

| תבנית | מנגנון MCP | הזרם שבו הוא משתמש | מי יוזם | מה קורה במקרה של כשל | מה הלקוח עושה לאחר מכן | מעבדה |
| --- | --- | --- | --- | --- | --- | --- |
| **לשאול שוב מאוחר יותר** | הרחבת Tasks, `io.modelcontextprotocol/tasks`. זו הרחבת Beta שצריך לבחור להצטרף אליה, ולא חלק מליבת הפרוטוקול. קריאה מחזירה מזהה משימה; לאחר מכן משתמשים ב- `tasks/get`, `tasks/update`, וב- `tasks/cancel`. | לא נשאר זרם פתוח. כל תשאול הוא בקשה קצרה עם תגובה משלו. | הלקוח מצהיר על ההרחבה. השרת מחליט, עבור כל בקשה, אם להחזיר מזהה. | קריאה של משתמש אחר ל- `tasks/get` מקבלת `-32602`. בקשה ל- `tasks/cancel` מקבלת אישור בעוד המשימה עדיין `working`. | שמרו את מזהה המשימה באחסון מתמיד, ובצעו תשאול כל `pollIntervalMs` עד שהמשימה מגיעה למצב סופי. | [מעבדת Tasks](../mcp-tasks/README.md#run-the-lab) |
| **להודיע לי כשקטלוג משתנה** | ליבת הפרוטוקול `subscriptions/listen`, עם מסננים כגון `toolsListChanged` או `resourceSubscriptions`, אישור והתראות המתויגות במזהה המינוי. | זרם התגובה המתמשך של בקשת ההאזנה עצמה. | הלקוח, באמצעות ציון סוגי ההתראות שהוא מעוניין לקבל. | הזרם מסתיים בלי `subscriptions/listen` תוצאה. שינוי שהתרחש בזמן שהזרם לא פעל אינו מנוגן מחדש. | האזינו שוב באמצעות מזהה בקשה חדש, המתינו לאישור החדש ואז קראו מחדש את המידע שעליו אתם מסתמכים. | [מעבדת המינויים](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **לספר לי מה מצב ההתקדמות של הבקשה הזאת** | ליבת הפרוטוקול `notifications/progress`, בהתאמה ל- `progressToken` שהבקשה שלחה ב- `_meta`. | זרם התגובה של אותה בקשה. | הלקוח, באמצעות שליחת `progressToken`. השרת מחליט אם לדווח. | התשובה אובדת אחרי שההתקדמות הגיעה ל-2 מתוך 2. שום דבר אינו מחדש את הזרם או שולח את התשובה שוב. | קראו שוב כדי לגלות מה התוצאה, או שלחו בקשה חדשה עם מזהה בקשה חדש. בכתיבה, שלחו מפתח פעולה. | [מעבדת המינויים, זרם קריאות](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

אפשר להשתמש בהם יחד. מעבדת המינויים משאירה זרם האזנה פתוח
בזמן שהיא קוראת לכלי שמדווח על התקדמות, והלקוח מבחין בין השניים
באמצעות `subscriptionId` ו- `progressToken`.

### לכידת המעקבים ובדיקתם

כל מעקב כשל שלהלן נוצר בהרצה אמיתית של קוד השרת של המעבדות עצמן,
ולא מדוגמה שנכתבה ידנית. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) מריץ
כל תרחיש בתהליך Python נפרד, מתעד כל הודעה ומחדיר
כשל אחד. מתוך `05-AdvancedTopics/mcp-realtimestreaming/traces`, הריצו:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` מריץ מחדש את שתי המעבדות ומשווה לכידה חדשה ל-
נתוני הבדיקה. הוא מדפיס `Checked 3 fixtures: a fresh capture of each lab matches.`
הריצו את הסקריפט בלי `--check` כדי לשכתב את נתוני הבדיקה לאחר שינוי במעבדה.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) קורא רק את נתוני הבדיקה השמורים, ולכן
אינו זקוק לרשת. הוא מסתיים עם `Ran 19 tests` ו- `OK`, וכל בדיקה
נקראת על שם הטענה שהיא בודקת, כגון
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

כל קטע מוצג בשורה אחת לכל הודעה:

- `->` הוא מלקוח לשרת, `<-` הוא משרת ללקוח, ו- `XX` היא הודעת שרת
  שממסר הבדיקה השמיט.
- `#` שורות מציגות את מה שיישום הלקוח ראה, או שלב שהמעבדה ביצעה.
- הקטעים משמיטים את `jsonrpc`, את גרסת הפרוטוקול לכל בקשה, `_meta` (פרטי הלקוח והיכולות
  שלו), רמזי מטמון, זמני TTL, חותמות הזמן של המשימות,
  `isError: false`, תוכן `type`, ואת ה- `uri` ו- `mimeType` של משאב בתוצאות
  קריאה. הם גם משמיטים את חילופי `server/discover` ואת `tools/list`
  . הם שומרים את `progressToken` ואת מזהה המינוי. נתוני הבדיקה
  כוללים כל הודעה, ו- `test_readme_excerpts_come_from_the_fixtures`
  בודק כל שורת קטע מולם.

### מעקב כשל: לשאול שוב מאוחר יותר

מקור: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
נלכד מתוך [מעבדת Tasks ב-Python](../mcp-tasks/solution/python/README.md)
באמצעות Streamable HTTP בזיכרון. כל זוג של `->` ו- `<-` הוא בקשת POST אחת ותגובת ה-HTTP שלה. אליס ובוב הם לקוחות נפרדים עם אסימוני bearer משלהם, ולכן כל אחד מהם מתחיל במזהה בקשה 1, ו-
מחליף את מזהה המשימה האקראי, ונתוני הבדיקה אף פעם אינם מתעדים את כותרת
. `server/discover`. `<taskId>`
כותרת `Authorization`
אינה נרשמת בנתוני הבדיקה.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**מה זה מראה:** מזהה משימה אינו אמצעי אימות, ואישור ביטול
אינו סוף העבודה. בקשתו של בוב נדחית, והמשימה של אליס נשארת
במצב `working` עד שתשאול מאוחר יותר יציג `cancelled`.

בתגובת `tasks/get` ל- `resultType: "complete"` מתארת את התגובה עצמה,
ו- `status` מתאר את המשימה. הכללים האלה מגיעים מתוך
[מפרט Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ביטול משימה](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "בהצלחה, השרת **חייב** לאשר את הבקשה באמצעות
  ריק." המצב הנצפה של המשימה "**עשוי** להישאר `working` (או להיות במצב
  אחר שאינו מצב סופי) לאחר האישור." "הביטול הוא
  **שיתופי**: הבקשה מסמנת את הכוונה, והשרת מחליט אם
  ומתי להיענות לה."
- [שיקולי אבטחה](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "שרתים **חייבים** לבצע בדיקות אימות והרשאה בכל בקשה הקשורה
  למשימה, כדי לוודא שללקוח יש הרשאה לגשת אליה."
  "
- [תשאול משימה](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "לקוחות **מומלץ** לשמור מזהי משימות באחסון מתמיד כדי שאפשר יהיה להמשיך בתשאול
  לאחר קריסה או הפעלה מחדש."

עבור "מזהה `taskId`לא תקף או שאינו קיים", סעיף ה-
[שגיאות פרוטוקול](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
קובע ששרתים **חייבים** להחזיר שגיאה זו עבור `tasks/get`", כלומר `-32602`. ה-
מפרט אינו מגדיר שגיאה עבור משימה של משתמש אחר. החזרת אותה
`-32602` שגיאה היא נוהג
[של המעבדה](../mcp-tasks/README.md#practice-in-this-lab), כך שהמשתמש הקורא אינו יכול
לגלות אם המשימה של מישהו אחר קיימת. המפרט גם מאפשר ללקוח להפסיק
לתשאל לאחר שהוא מפעיל את `tasks/cancel`. אם התוצאה חשובה לכם, המשיכו
לתשאל: העבודה עדיין יכולה להסתיים כ- `completed`.

### מעקב כשל: להודיע לי כשקטלוג משתנה

מקור:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
נלכד מתוך [מעבדת המינויים](../../03-GettingStarted/19-subscriptions/README.md)
באמצעות זרמי הזיכרון של ה-SDK הרשמי, שמעבירים את אותן הודעות כמו
stdio. `A`, `writer`, ו- `B` הם שלושה חיבורי לקוח לשרת אחד וללוח אחד.
מזהי הבקשות הם אלה של ה-SDK, ושום דבר אינו מוסתר.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**מה זה מראה:** זרם ההאזנה החדש מקבל מזהה חדש ו-
אישור חדש, אך לא את השינוי שהחמיץ. הלקוח מגלה על
`Missed during disconnect` השינוי רק באמצעות קריאה מחדש של הלוח, שעבר
מגרסה 0 לגרסה 1.

הכללים האלה מגיעים מתוך דף
[המינויים](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [אישור](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "השרת **חייב** לשלוח את `notifications/subscriptions/acknowledged` בתור
  ההודעה הראשונה שנושאת את מזהה המינוי ב- `_meta` מתחת ל-
  `io.modelcontextprotocol/subscriptionId`".
- [סגירה תקינה](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  תעבורה שנסגרת בלי תוצאת השלמה "מצביעה על ניתוק
  בלתי צפוי, שהלקוח **רשאי** להתייחס אליו כאל סיבה ל-
  התחברות מחדש." ב-stdio, "הלקוח **חייב** לשלוח מחדש את `subscriptions/listen` כדי
  ליצור מחדש את המינויים שלו — השרת אינו שומר מצב של מינויים
  בין חיבורים מחדש."

שום דבר בזרם החדש אינו שולח שוב את השינוי שהוחמץ, ולכן קריאה מחדש לאחר
האישור החדש מאפשר ללקוח להתעדכן. המעבדה נרשמת לעדכונים של משאב אחד. ה-
והמסננים `toolsListChanged`, `promptsListChanged`, ו-
`resourcesListChanged` משתמשים באותו זרם האזנה, באישור וב-
התאוששות, אך המעקב הזה אינו בודק אותם.

### מעקב כשל: לספר לי מה מצב ההתקדמות של הבקשה הזאת

מקור: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
נלכד מתוך כלי ה- `import_tasks` ו- `add_task` של מעבדת המינויים באמצעות
אותם זרמים בזיכרון. לחיבור `C` כבר יש זרם האזנה
`listen-1` פתוח. הממסר משמיט שתי תשובות: את ה- `import_tasks` אחרי
שתי התראות ההתקדמות, ואת התשובה ל- `add_task`עם מפתח. פסק הזמן של שנייה אחת ב-SDK
מדווח לאחר מכן על `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**מה זה מראה:** ההתקדמות הגיעה ל-2 מתוך 2, אך התשובה לא הגיעה, ולכן
עדכון ההתקדמות סיפר ללקוח שמתבצעת עבודה, ולא איך היא הסתיימה. הלקוח
לומד את תוצאת הייבוא באמצעות קריאה, ומנסה שוב את הכתיבה כבקשה חדשה
(מזהה 4, ולא 3) עם אותו מפתח פעולה, שהשרת אינו מחיל
פעמיים.

הכללים האלה לקוחים מהמפרט:

- [יומן שינויים, שינוי משמעותי 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „התראות בהיקף של בקשה, כגון `notifications/progress` וכן
  `notifications/message` ממשיכות לזרום בזרם התגובה של
  הבקשה שאליה הן קשורות, ולא בזרם `subscriptions/listen` שלה.”
- [יומן שינויים, שינוי משמעותי 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „זרם תגובה שנקטע מאבד את הבקשה שבטיפול; לקוחות **MUST**
  לשלוח אותה מחדש כבקשה חדשה עם מזהה בקשה חדש.”
- [התקדמות](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „התראות התקדמות **MUST** להיפסק לאחר השלמת הבקשה.”
- [ביטול](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  ב־stdio, „הלקוח **MUST** לשלוח הודעת `notifications/cancelled`
  המתייחסת למזהה הבקשה.” ב־Streamable HTTP, „סגירת זרם התגובה של
  SSE היא אות הביטול.”

בזרמים האלה שבזיכרון, כמו ב־stdio, עדכון ההאזנה ועדכון ההתקדמות
משתפים ערוץ אחד; `subscriptionId` ו־ `progressToken` נשארים נפרדים. ב־
ב־Streamable HTTP, ההתקדמות הייתה עוברת בזרם `tools/call` SSE משלו של בקשת ה־POST.
זרם התגובה `-32001` הוא קוד פסק הזמן של Python SDK, ולא שגיאה במפרט:
יומן השינויים משאיר את `-32000` ל `-32019` להגדרה על ידי המימוש. ה
`operation_key` ארגומנט הוא נוהג הנדסי של המעבדה, ולא תכונה של הפרוטוקול
ראו [נספחי אמינות](../../08-BestPractices/reliability-sidecars/README.md).

## חיבור Kafka או Pulsar מאחורי כלי

השאירו את שרת MCP הסטנדרטי כממשק הציבורי והשתמשו במתווך
כצרכן פנימי. עבור Kafka, הגדירו נושא/הרשאות למחיצות, בעלות על קבוצת צרכנים, אישור היסטים וטיפול בכפילויות. עבור Pulsar,
הגדירו את סוג המינוי, אישורים, אישורים שליליים ומדיניות
מסירה מחדש. אל תשתמשו בנושא או במינוי שסופקו על ידי מודל כדי לעקוף
את רשימת ההיתרים.
רשימת היתרים.

הגבילו תורים פנימיים והשתמשו בבקרת זרימה לאחור במקום בזיכרון בלתי מוגבל.
העבירו מועדי יעד וביטולים, וסגרו צרכנים במסגרת ניקוי מחזור החיים.
הפרידו בין אישור קבלה לבין עיבוד מוצלח.
תעדו נקודת ביקורת בטוחה רק לאחר שאינווריאנט היישום שלכם מתקיים.
לא MCP ולא מתווך מבטיחים אוטומטית שתופעת לוואי תתרחש בדיוק פעם אחת.

ב־IoT, השתמשו בזמן האירוע והביאו בחשבון קריאות מאוחרות. עבור החלטות פיננסיות או תפעוליות,
אל תשוו זמן השהיה נמוך לנכונות; הגדירו מדיניות לנתונים מיושנים ולנתונים
שאינם לפי הסדר. בניתוח נתונים, הפרידו עומסי עבודה של הפעלה חוזרת/ומילוי נתונים היסטוריים מ־
בקשות אינטראקטיביות והגנו על מכסות משותפות.

## תרגול והוכחת מגבלות

החליפו את יצרן התצפיות הסינתטי במתווך שבשליטתכם, תוך שמירה על
ממשק הכלי המוגבל. בדקו אירועים כפולים ולא לפי הסדר, כשל של צרכן,
סמן המשך שפג תוקפו, ביטול ותור פנימי מלא. מדדו
את גיל האירוע מקצה לקצה, לצד זמן ההשהיה של הבקשה.

הדוגמה המקומית מתרגלת את גבול MCP; היא אינה מוכיחה חיבור חי ל־
Kafka/או ל־Pulsar, הפעלה חוזרת עמידה, פריסה בענן, תפוקה או קיום של
פלטפורמה מלאה לעיבוד אירועים. בדקו את אלה מול מתווכים שהוקצו לכך.

עקבות הכשלים משתמשים בתעבורות בזיכרון ובשעון מדומה. הם אינם מציגים
ניתוק רשת אמיתי, שבירה באמצע של זרם תגובה ב־Streamable HTTP
במהלך ההתקדמות, או את מעבדת# C Tasks.

## בדיקה וסיכום

האם זרם ההתקדמות של קריאה לכלי הוא מינוי עמיד למתווך?
לא. הוא שייך לבקשה; הפעלה חוזרת עמידה ונקודות ביקורת הן עניינים נפרדים של
היישום ושל המתווך. הדוגמה המקומית מעבדת אצווה סינתטית מוגבלת,
ולא אירועים בזמן אמת.

שרת אישר את `tasks/cancel`. האם העבודה הסתיימה? לא
בהכרח. הביטול הוא שיתופי, לכן המשיכו לבדוק אם התוצאה חשובה. ואם זרם
ההאזנה שלכם מתנתק, התחילו להאזין שוב וקראו מחדש: הזרם החדש לא ישחזר את מה שהחמצתם.
הזרם החדש לא ישחזר את מה שהחמצתם.

## השלב הבא

**הקודם:** [חיפוש באינטרנט](../web-search-mcp/README.md) ·
**הבא:** [חיפוש באינטרנט בזמן אמת](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->