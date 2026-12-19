# הרץ את אותה קריאה על שני העתקים אמיתיים

> השיעור הזה מתמקד ב [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

קורס בחירה זה מרחיב את [מעבדה 10, אסטרטגיות פריסה](../README.md). מתחילים בהפעלת
שני שרתי MCP כתהליכים נפרדים של מערכת ההפעלה, מציבים פרוקסי round-robin
לפניהם ונותנים להם מאגר משותף אחד. אחר כך משביתים אחד מהם בכוונה
ובודקים שהלקוח הקורא אינו מבחין בכך.

דמיינו מלתחה עם שני סדרנים ומתלה אחד. מספר הכרטיס שלכם נמצא
על המתלה, ולא בזיכרון של אחד הסדרנים, ולכן כל אחד מהם יכול להביא את
המעיל. הסדרן עדיין בודק שהכרטיס שייך לכם. אם אחד הסדרנים
יוצא להפסקה, השני ממשיך לעבוד עם אותו מתלה.

הקדישו 45–60 דקות לחלק המקומי. חלק Azure הוא אופציונלי.

## מה תלמדו

- למה שרת בתקן 2026-07-28 אינו זקוק להצמדת הפעלה, ומה מחליף אותה.
- איך מזהה שהשרת מנפיק נשאר קשור למתקשר שיצר אותו, בכל
  העתק.
- איך לבצע ניסיון חוזר בבטחה אם העתק קורס לאחר ביצוע השמירה: מזהה JSON-RPC
  `id`, אותו מפתח פעולה של היישום, וללא תופעות לוואי כפולות.
- איך כותרת `traceparent` W3C `_meta` מאפשרת לצרף מקטעי מעקב מהעתקים שונים.
  שונים.
- איך למדוד זמן השהיה קר וחם, מספר קריאות לכל העתק ופעולות במאגר, ואז להפוך את הספירות להערכת
  עלות *משוערת*.
- למה זרם `subscriptions/listen` ארוך ומגבלות זמן של שירותים ללא שרת מושכים
  לכיוונים שונים.

## דרישות קדם

- השלימו את [בקשות חסרות מצב ומזהים מפורשים](../../../03-GettingStarted/17-stateless-core/README.md).
  במעבדה זו מעבירים את ההעתקים שבתוך התהליך לתהליכים אמיתיים.
- קראו על [מינויים ואירועי שינוי](../../../03-GettingStarted/19-subscriptions/README.md)
  כדי לראות את טבלת ההשוואה בהמשך המעבדה.
- CPython 3.13.17 (יעד הקורס) ו `mcp==2.3.0`. ההרצות המתועדות
  להלן השתמשו ב-CPython 3.13.14 ב-Windows.
- לחלק המקומי לא נדרשים Docker, חשבון ענן, API של מודל או פרטי גישה.

## איך רכיבי התרגיל מתחברים זה לזה

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| קובץ | תפקיד |
| --- | --- |
| `server.py` | העתק אחד. HTTP ניתן להזרמה חסר מצב `MCPServer` עם תגובות JSON. כלים `create_basket`, `add_item`, וכן `view_basket`. ממפה אסימון bearer למשתמש, מוסיף `x-replica` ו `x-replica-pid` כותרות תגובה וחושף `/healthz`. |
| `balancer.py` | פרוקסי reverse קטן מסוג round-robin. הוא אף פעם לא מצמיד מתקשר להעתק. אם אינו מצליח להתחבר, הוא מנסה את ההעתק הבא. אם העתק קורס לאחר שליחת הבקשה, הוא מחזיר `502` עם `x-upstream-error: after-send`, כי הוא אינו יכול לדעת אם הכלי השלים את השמירה. |
| `fleet.py` | מפעיל את שני ההעתקים ואת מאזן העומסים ביציאות loopback זמניות, ממתין ל `/healthz` עם מגבלת זמן, והורג או מפעיל מחדש העתק. |
| `client.py` | מריץ את התרחיש, מתעד איזה העתק טיפל בכל בקשה, מנסה שוב בבטחה ומציג את המדידות. |
| `cost_estimate.py` | הופך את הספירות שנמדדו להערכת עלות מסומנת. |
| `test_two_replicas.py` | שבע בדיקות שמוכיחות את האינווריאנטים. |
| `Dockerfile`, `../infra/` | פריסה אופציונלית של Azure Container Apps. מחברי הקורס לא הריצו אותה. |

מאזן העומסים הוא תהליך נפרד ולא מנגנון round-robin בצד הלקוח. לולאה
בצד הלקוח יכולה לבחור בעצמה העתקים, אבל אז הלקוח שלכם יכיר את קיומם של
העתקים, וזה בדיוק מה שמאזן עומסים אמיתי מסתיר. עם פרוקסי,
הלקוח רואה כתובת URL אחת, כמו ב-Azure.

## הפעלה

משורש המאגר:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

ב-macOS או Linux, השתמשו ב `python3` אם `python` אינה נמצאת בנתיב החיפוש שלכם.

### פלט צפוי

מזהי תהליכים, יציאות, מזהי מעקב וזמני מדידה משתנים בכל הרצה. סדר ההעתקים
עשוי להתחיל ב- `B`. זהו פלט מהרצה מתועדת:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

כל `[A#9:502 -> B#10:200]` עקבה מציגה את ההעתק, את בקשת JSON-RPC `id`, ואת
מצב ה-HTTP של כל ניסיון. קוד היציאה ב-Windows עבור תהליך שהופסק הוא
`1`. קוד היציאה `70` מגיע מנקודת הבדיקה שמקריסה העתק לאחר שהוא
מבצע את השמירה.

## למה אין צורך בהצמדת הפעלה

המפרט מגדיר את MCP כפרוטוקול חסר מצב. לפי
[היעדר מצב](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
שרתים **לא אמורים** לדרוש מלקוח להשתמש שוב באותו חיבור או
תהליך, ומצב שנמשך בין בקשות **חייב** להיות מצוין באמצעות מזהה מפורש שהלקוח מעביר בכל בקשה. תעבורת
HTTP הניתנת להזרמה
[הסירה את ההפעלות ברמת הפרוטוקול, ולכן אין](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
שצריך לנתב לפיו. `Mcp-Session-Id` נותר לקוד שלכם לטפל בשתי משימות:

החזיקו את המצב מחוץ לתהליך:

1. **שמרו את המצב מחוץ לתהליך.** שני ההעתקים פותחים את אותו קובץ SQLite.
   כל קריאת כלי פותחת טרנזקציה קצרה משלה, והכתיבות משתמשות ב-
   `BEGIN IMMEDIATE`, כך ששני התהליכים אף פעם לא משלבים חלקי כתיבה.
2. **אשרו כל שימוש במזהה.** `create_basket` מחזיר
   בלתי צפוי `basket_id`, והמאגר מתעד את המשתמש שבבעלותו
   הוא. `view_basket` וגם `add_item` מחפשים את הסל *ואת* הבעלים. bob
   מקבל את אותה `Basket unavailable` תשובה עבור סל של מישהו אחר כמו עבור סל
   שאינו קיים, כך שהשגיאה אינה מאשרת שמזהה כלשהו
   תקף.

מכיוון ששתי המשימות מטופלות בקוד ובנתונים, הגדרת Azure Container Apps עבור
[הצמדת הפעלה](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
נשארת בערך ברירת המחדל שלה, `none`.

## מחזרים העתק ושומרים על המצב

`fleet.kill("A")` מסיימים את התהליך של העתק A. ניסיון החיבור של מאזן העומסים
נכשל, ולכן הוא שולח את הבקשה ל-B, שקורא את הסל מהמאגר.
`fleet.restart("A")` מפעיל תהליך חדש עם מזהה תהליך חדש ו
יציאה חדשה, ומעדכנים את מאזן העומסים בכתובת החדשה. לאחר מכן A שהופעל מחדש מטפל בסל
שמעולם לא ראה את יצירתו. זו התכונה שמאפשרת הגדלה אופקית: אף העתק
אינו הבעלים של שום דבר.

## נסו שוב בלי לגרום לתופעת לוואי כפולה

הכשל המסוכן הוא העתק שמבצע שמירה ואז קורס לפני שהוא
משיב. נקודת הבדיקה עושה בדיוק את זה עבור הקריאה `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

שני כללים הופכים את הניסיון החוזר לבטוח:

- **מזהה JSON-RPC חדש `id` לכל ניסיון.** המזהה `id` מקשר רק תגובה
  לבקשה שלה. המפרט דורש שהוא יהיה שונה מכל בקשה שהשולח עדיין ממתין
  לה, ואינו אומר דבר על השאלה אם העבודה
  כבר התבצעה. ה-SDK מקצה מזהה `id` חדש לכל ניסיון, לכן אל תשתמשו ב-
  כדי לזהות כפילויות. `id` לזיהוי כפילויות.
- **אותו מפתח פעולה לאותה כוונה.** `add_item` וגם
  `create_basket` דרשו `operation_key`. המאגר שומר כל מפתח, לכל
  משתמש, יחד עם טביעת אצבע של הארגומנטים והתוצאה, באותה טרנזקציה
  שבה מתבצע השינוי. חזרה עם אותם ארגומנטים מחזירה את
  התוצאה השמורה עם `replayed: true`. חזרה עם *ארגומנטים שונים* נדחית עם
  . `Operation key already used for a different request`.

`client.py` מבצע ניסיונות חוזרים רק לכלים לקריאה בלבד או לקריאות שכוללות מפתח פעולה.
מפתחות וסלים פגים, כך שהמאגר נשאר מוגבל בגודלו.

## תאמו עקבות בין העתקים

המפרט שומר את `traceparent`, `tracestate`, ואת `baggage` המפתחות
בתוך [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
עבור W3C Trace Context. `client.py` שולח מזהה מעקב אחד לכל הפעולה `cheese`
ומזהה מקטע חדש לכל ניסיון:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

מאזן העומסים מתעד את מזהה המעקב שהעביר הלאה, וכל העתק כותב שורת
`tool_call` יומן `trace_id`, `parent_span_id`, `jsonrpc_id`, וכן
`operation_key`. בפלט הצפוי, העתק A תיעד את הניסיון שביצע את השמירה
והעתק B תיעד את ההשמעה החוזרת, שניהם תחת מזהה המעקב
`ba68082fee58d280957fa593d06a6a0d`. חפשו את המזהה הזה ותמצאו את שני מקטעי המעקב.
כותרת `traceparent` פגומה מתעלמים ממנה, וההעתק מתחיל מעקב חדש.

המעבדה הזו כותבת שורות יומן במקום לייצא מקטעי OpenTelemetry, כך שאפשר
לקרוא אותן בלי רכיב איסוף. שמות השדות תואמים למה ש
מייצא היה שולח.

## מדדו זמן השהיה, קריאות ופעולות במאגר

בטבלת זמן ההשהיה יש שורה לכל תהליך *העתק*, כך שלאחר הפעלה מחדש של העתק
מתווספת שורה חדשה:

- **זמן הפעלה במילישניות**: מהפעלת התהליך ועד למצב תקין של `/healthz`.
- **זמן קר במילישניות**: בקשת MCP הראשונה שהתהליך טיפל בה.
- **אחוזון 50 של זמן חם במילישניות**: החציון של שאר הבקשות.
- **בקשות** ו **פעולות במאגר**: נספרות על ידי הלקוח, על ידי כל
  נקודת קצה של `/stats` העתק, ועל ידי שורות היומן. הבדיקות מוודאות ש-
  שלושת המקורות תואמים.

אלה מדידות loopback במחשב אחד. הן מראות לאן הולך הזמן,
למשל להפעלת המפרש, אך הן אינן מדידות של זמן השהיה בענן. הבדיקות בודקות
אינווריאנטים, לא ספי זמן: שני ההעתקים טיפלו בבקשות, והמצב נשמר.

## העריכו עלות על סמך המדידות שלכם

`cost_estimate.py` היא **הערכה**, המסומנת כשיטה הנדסית. היא
אינה חשבון, מחירון או דרישת פרוטוקול:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

הקורס אינו כולל מחירים, כי הם משתנים ותלויים באזור וב
מטבע. העתיקו את `prices.example.json` אל `prices.json`, מלאו את מחירי היחידות מתוך דפי התמחור המקושרים של Azure, והריצו:
ההערכה משתמשת בגדלי vCPU וזיכרון שתואמים ל-

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. היא `infra/main.bicep`אינה מפחיתה את המכסה החינמית החודשית, כי המכסה הזו משותפת לכל
האפליקציות במינוי שלכם. הגדלה ליניארית מפריזה בהערכת עלות המחשוב באפליקציה עמוסה, ו
ממעיטה בה כשהשירות
משאיר העתקים לא פעילים פועלים, לכן השוו את ההערכה `minReplicas` לנתונים אמיתיים אם תפרסו.
אם תפרסו.

## זרמים ארוכי־חיים לעומת מגבלות אירוח

קריאות כלי קצרות מתאימות כמעט לכל שירות אירוח. זרם `subscriptions/listen` שונה: זו
בקשה אחת שהתגובה שלה נשארת פתוחה.

| שאלה | `subscriptions/listen` (הפרוטוקול) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| כמה זמן יכולה בקשה אחת להימשך? | אין מגבלה בפרוטוקול. הזרם נשאר פתוח עד שהלקוח מבטל אותו, השרת מסיים אותו או התעבורה נסגרת. | הגבלת הכניסה [לבקשה היא 240 שניות](https://learn.microsoft.com/azure/container-apps/ingress-overview). הכניסה בתוכנית Premium, הפועלת בפרופיל עומסי עבודה ייעודי בתשלום, מוסיפה [מגבלת זמן של 4–30 דקות לבקשה לא פעילה](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ברירת המחדל היא 4). | פונקציה שמופעלת באמצעות HTTP חייבת להשיב בתוך [230 שניות](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) בכל תוכנית. לאחר מכן המתקשר מקבל `502` בעוד הפונקציה ממשיכה לפעול. |
| מגבלת ביצוע נפרדת | אין. | אין מגבלה לכל בקשה מלבד מגבלת הכניסה. העתקים פועלים עד להקטנת קנה המידה. | מגבלת זמן לפונקציה: בתוכנית Consumption ברירת המחדל היא 5 דקות והמקסימום הוא 10. בתוכניות Flex Consumption, Premium ו-Dedicated ברירת המחדל היא 30 דקות. |
| מה קורה כשהזרם מסתיים באופן בלתי צפוי? | התעבורה [נסגרת ללא תוצאת השלמה](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). הלקוח עשוי להתחבר מחדש, חייב לשלוח שוב `subscriptions/listen` ועליו להביא את המצב הנוכחי, כי הודעות שהוחמצו אינן מופעלות מחדש. | אותם כללי פרוטוקול. הקטנת קנה מידה או גרסה חדשה עשויות גם הן לסיים זרמים פתוחים. | אותם כללי פרוטוקול, אך התופעה מתרחשת לעיתים קרובות הרבה יותר. |
| התאמה למעבדה הזו | לא בשימוש. הכלים במעבדה הזו מבצעים קריאות קצרות. | מתאים לקריאות קצרות. זרמים ארוכים דורשים לקוח שמתחבר מחדש ומביא את המצב שוב. | קריאות קצרות מתאימות. זרם האזנה ארוך־חיים אינו עומד במגבלת HTTP. |

מגבלות האירוח הן עובדות הנוגעות לפלטפורמה. ההחלטה אם לקבל חיבורים חוזרים תכופים היא
שיטה הנדסית, ולא דרישת פרוטוקול. לא אומת אם מגבלת 240 השניות של
Container Apps קוטעת זרם שממשיך לשלוח אירועים
במקרה הזה. בדקו זאת בפריסה שלכם לפני שאתם מסתמכים על כך.

## אופציונלי: פריסה ב-Azure Container Apps בתקציב מוגבל

> [!IMPORTANT]
> **פריסה לא מאומתת.** מחברי הקורס הידרו ובדקו עם linter את
> `infra/main.bicep` באמצעות Bicep CLI 0.49.2, אך לא בנו את תמונת המכולה או
> פרוס אותו. השלבים יוצרים משאבים כרוכים בתשלום: מאגר
> מכולות בסיסי, חשבון אחסון, סביבת עבודה של Log Analytics ואפליקציית
> מכולות. תקציב שולח התראות אך אינו עוצר את ההוצאות, ונתוני העלויות
> עשויים להתעכב ב־8–24 שעות. כשתסיים, מחק את כל המשאבים.

`infra/main.bicep` שומר על הפריסה קטנה:

- `minReplicas: 0` כברירת מחדל, כך שהאפליקציה [מצטמצמת לאפס](https://learn.microsoft.com/azure/container-apps/scale-app)
  ואינה כרוכה בחיובים על שימוש בזמן חוסר פעילות.
- `maxReplicas: 2`— המקסימום שהתבנית מאפשרת.
- זיקה להפעלה `none`, מצב גרסה יחידה ו־0.25 vCPU עם 0.5 GiB לכל
  עותק.
- מגבלת קליטה יומית של Log Analytics ושמירה למשך 30 יום.
- תקציב חודשי עם התראות ב־50% וב־90% מהעלות בפועל, וב־100% מהעלות
  החזויה.
- התמונה נמשכה באמצעות זהות מנוהלת, ואסימוני bearer אקראיים הועברו בתור
  סוד. השרת מסרב להתחיל מחוץ לכתובת loopback כאשר משתמשים באסימוני
  הבדיקה הציבוריים.

> [!WARNING]
> התבנית מעגנת את קובץ SQLite משיתוף Azure Files. כך התרגיל נשאר עם
> רכיב משתנה אחד בלבד, אבל שימוש ב־SQLite דרך מערכת קבצים ברשת
> בטוח רק במקביליות נמוכה, לפי
> [ההנחיות של SQLite עצמה](https://www.sqlite.org/useovernet.html). עבור
> תעבורה אמיתית, הצב את אותו חוזה אחסון במסד נתונים מנוהל.

פרוס באמצעות PowerShell 7 ו־Azure CLI. `az acr build` בונה את התמונה ב־
Azure, כך שאין צורך ב־Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

הסקריפט מציג את כתובת ה־MCP ומגדיר את `TWO_REPLICAS_TOKEN` ואת
`TWO_REPLICAS_BOB_TOKEN` ב־PowerShell, בלי להציג אותם.

כדי למדוד שני עותקים חמים, הגדל את המינימום רק בזמן המדידה:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

כדי למדוד הפעלה קרה, המתן עד שהאפליקציה תצטמצם לאפס. צמצום מספר העותקים
מתרחש לאחר תקופת השהיה, לכן בדוק באמצעות
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
לאחר מכן הרץ שוב את הלקוח. הבקשה הראשונה שלו כוללת את הפעלת העותק.

שמות העותקים מגיעים ממשתנה הסביבה `CONTAINER_APP_REPLICA_NAME` .
פעולות האחסון והמתאם בין המעקב מגיעים מ־
[יומני המסוף ב־Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

מדוד את העלות בפועל בפורטל Azure: פתח את **ניהול עלויות** > **עלות
ניתוח**, הגדר את קבוצת המשאבים כהיקף, וקבץ לפי **מדד**, והשתמש ב
רזולוציה יומית. השווה אותה לפלט של `cost_estimate.py` וכוונן את
ההנחות שלך. המתן יום עד שהנתונים יגיעו.

מחק את כל המשאבים:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

הפקודה השנייה מציגה את `false` לאחר השלמת המחיקה.

## אימות

הרץ את הבדיקות מתוך `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

התוצאה הצפויה: `7 passed`. כל בדיקה מפעילה זוג עותקים משלה, לכן
החבילה נמשכת דקה או שתיים. הוסף `-s` כדי לראות את טבלת ההשהיה.

| קריטריון | בדיקה |
| --- | --- |
| הקריאות מתחלפות בין שני תהליכים, וידית מעותק אחד פועלת גם באחר ללא כותרת הפעלה | `test_calls_alternate_and_handle_works_on_both_replicas` |
| ישות אבטחה אחרת נדחית בשני העותקים, ובקשה ללא אסימון מקבלת `401` | `test_other_principal_is_denied_on_either_replica` |
| הרוג את העותק שיצר ידית, המשך לעבוד בעותק השני, הפעל אותו מחדש וקרא את אותו מצב בשניהם; bob עדיין נדחה | `test_recycling_a_replica_preserves_authorized_state` |
| קריסה לאחר ביצוע commit גורמת לניסיון חוזר עם בקשת JSON-RPC חדשה `id` ואותו מפתח פעולה, ללא פריט כפול; שימוש חוזר במפתח עם ארגומנטים שונים נדחה | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| מזהה מעקב אחד מקשר בין מאזן העומסים לשני העותקים; בקשת `traceparent` לא תקינה מתחילה מעקב חדש | `test_traceparent_correlates_spans_across_replicas` |
| ההשהיה הקרה והחמה, מספר הבקשות לכל עותק ופעולות האחסון נמדדים, נספרים בשלוש דרכים ומשמשים להפקת אומדן מסומן | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| עותק שקשור מעבר לכתובת loopback מסרב לקבל את אסימוני הבדיקה הציבוריים | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

בדוק את עצמך:

- מדוע מאזן העומסים יכול לעבור לעותק אחר במקרה של שגיאת חיבור, אך לא לאחר שהוא
  שלח את הבקשה?
- מה ישתבש אם ניסיון חוזר ישתמש באותו מפתח פעולה אך ישנה את
  הפריט?
- אילו מספרים בטבלה ישתנו ב־Azure, ואילו יישארו
  זהים?

## מקור המידע

מפרט (2026-07-28):

- [חוסר מצביות](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ו [`_meta` הקשר מעקב](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [תעבורת HTTP ניתנת להזרמה](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [מינויים וביטול](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

ערכת פיתוח התוכנה של Python `mcp==2.3.0`
([גרסה](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, וכן `streamable_http_app()` עם
  `stateless_http=True` ו `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` מעביר את ה־ `_meta`של הלקוח, כולל
  `traceparent`: `src/mcp/server/mcpserver/context.py` ו
  `src/mcp/server/context.py`.
- בקשת JSON-RPC חדשה `id` לכל בקשה: `src/mcp/shared/jsonrpc_dispatcher.py`.
- שגיאת `502` ממאזן העומסים מוצגת כ־ `MCPError` עם הקוד `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, באתר Microsoft Learn:

- [סקירה כללית של כניסה](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [זיקה להפעלה](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ו [הגדרות כניסה לסביבה](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [כללי שינוי גודל ומגבלות על מספר העותקים](https://learn.microsoft.com/azure/container-apps/scale-app),
  [בדיקות תקינות](https://learn.microsoft.com/azure/container-apps/health-probes),
  ו [עיגון אחסון Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [חיוב והקצבה בחינם](https://learn.microsoft.com/azure/container-apps/billing)
  ו [משתני סביבה מובנים](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [מגבלות זמן של Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ו [מגבלות של מפעילי HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [יצירת תקציבים](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ו [מגבלה יומית של Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- מחירים: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ו
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

מחברי הקורס הידרו ובדקו באמצעות linter את `infra/main.bicep` (Bicep CLI 0.49.2,
ללא אזהרות) וניתחו את `infra/deploy.ps1` ללא שגיאות. לא אומתו:
פריסת התבנית, בניית התמונה, הרצת סקריפט הפריסה,
נעילת SQLite ב־Azure Files, מחיקת תקציב, שאילתות KQL, העלות בפועל,
ואופן הטיפול של Container Apps או Functions בזרם `subscriptions/listen`
ארוך.

## מה הלאה

חזור אל [מעבדה 10, אסטרטגיות פריסה](../README.md), או קרא על
[הרחבת אפליקציית MCP חסרת מצב](../../../05-AdvancedTopics/mcp-scaling/README.md)
עבור דפוסי עבודה בסביבת ייצור.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->