# העברת עמית מגרסת נובמבר באמצעות ה־C# SDK

> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הפעילו את אותם עמיתי MCP ישנים וחדשים, שהוקפאו, כמו ב
[פתרון Python](../python/README.md) עם ה־C# SDK,
`ModelContextProtocol` 2.4.1, והוכיחו מתוך התעבורה איזו גרסה פעלה. קראו תחילה את
את [סקירת השיעור](../../README.md) ואת [כרטיס# ה־C](../../cards/csharp.md)
תחילה.

הבדיקה העצמית עונה על אותן שאלות עבור C# שעליהן עונות בדיקות Python
עבור Python:

- האם הלקוח מגיע ל־2026-07-28 בלי `initialize` לחיצת יד?
- האם הוא חוזר ל־2025-11-25 רק כשמתירים זאת?
- האם הורדה שקטה לאחור נכשלת באופן ברור?
- האם נשמרת ההבחנה בין "לא נתמך" ל"נכשל"?

## דרישות מקדימות

- **..NET SDK 10.0.404.** הפרויקט מכוון ל `net10.0`.
- **Python 3.10 ואילך** במחשב שלך `PATH` כמו `python`. CI משתמש ב־3.13.17. העמיתים משתמשים רק בספרייה הסטנדרטית של Python, כך שאין צורך להתקין דבר
  באמצעות pip. כדי להשתמש במפרש אחר, הגדירו את
  משתנה הסביבה, `PYTHON` לדוגמה
  החבילה היחידה מ־NuGet היא `$env:PYTHON = "py"`.

החבילה היחידה מ־NuGet היא `ModelContextProtocol` 2.4.1. אחרי `dotnet restore`,
הבדיקה העצמית אינה זקוקה לרשת: כל עמית פועל במחשב שלך, ועמית ה־HTTP
מאזין בכתובת `127.0.0.1`.

## מה יש בתיקייה הזאת

| קובץ | תפקיד |
| --- | --- |
| `MigrationLab.csproj` | יישום מסוף. אזהרות נחשבות לשגיאות. |
| `Program.cs` | נקודת הכניסה. מריצה את הבדיקה העצמית. `--trace-dir <folder>` גם כותבת מעקב JSON Lines אחד לכל תרחיש. |
| `SelfTest.cs` | שבע הבדיקות. מדפיסה `PASS` או `FAIL` עבור כל אחת ויוצאת בקוד 1 אם בדיקה כלשהי נכשלת. |
| `LabPolicy.cs` | כללי המעבדה, בנוסף ל־SDK: `ProveRevision`, ה־ `RequireModern` שומר של המעקב, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, ו־ `outputSchema` בודק קטן. |
| `Wire.cs` | מקליטי התעבורה ומפעילי העמיתים. |

העמיתים אינם מועתקים. הבדיקה העצמית מפעילה את העמיתים שהוקפאו מתוך
[`../python`](../python/README.md) באמצעות `python`, כך שכל שפה מתקשרת באמצעות
אותם בתים:

| עמית | משמש כ־ |
| --- | --- |
| `auth_error_peer.py` | העמית המודרני: שרת קפדני לפי 2026-07-28. עם `WEATHER_TOKEN=let-me-in`, `get_forecast` זה עובד. בלעדיו, הקריאה נכשלת עם `-32010`. `--guard-discover` גם דוחה את הגישוש. |
| `legacy_peer.py` | שרת מוקפא לפי 2025-11-25. `--discover-error` קובע כיצד הוא משיב `server/discover`. |
| `broken_peer.py` | עמית מת שאינו משיב (`--mode silent`) או כותב JSON לא תקין (`--mode garbage`). |
| `http_peer.py` | שרת Streamable HTTP מוקפא לפי 2025-11-25, שמשיב `server/discover` בקוד 400, 401 או 403. |

## הרצה

מתיקיית השורש של המאגר:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

פלט צפוי. השורה הראשונה מציגה את הנתיב המלא במחשב שלך, וה
זמנים משתנים:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

ההרצה אורכת כ־10 שניות, בעיקר בגלל הפעלת תהליכי Python. כל המתנה
מוגבלת בזמן: לעמיתים שקטים יש פסק זמן של 0.5 שניות לגישוש, עמיתים מתים נכשלים
בתוך 6 שניות, ולכל תרחיש יש מגבלת זמן של 30 שניות.

כדי לשמור את מעקבי התעבורה, העבירו תיקייה:

```powershell
dotnet run --no-build -- --trace-dir traces
```

כל קובץ מכיל אובייקט JSON אחד לכל הודעה, עם `seq`, `dir`
(`client->server` או `server->client`), קוד מצב ה־HTTP בתרחישי HTTP,
ואת ה־JSON-RPC `message`. מעקבי ה־C# אינם נכללים במאגר, כי בכל הרצה
נבדקות אותן עובדות. מחקו את התיקייה כשתסיימו.

## איך מתעדים את התעבורה

ה־SDK אינו מתעד את התעבורה עבורך, לכן המעבדה מתעדת אותה מתחת ללקוח:

- **stdio.** `RecordingClientTransport` עוטף את `StdioClientTransport`. הוא
  מתעד כל `JsonRpcMessage` שהלקוח שולח וכל הודעה שה־SDK
  קורא בחזרה.
- **HTTP.** `RecordingHandler`, א `DelegatingHandler` על גבי ה `HttpClient` שבהם הוא משתמש, ומתעד כל גוף בקשה ואת קוד
  `HttpClientTransport` המצב והגוף של התשובה.
  ואז קובע את התקופה על סמך ההודעות האלה בלבד. הצלחה של

`ProveRevision` מוכיחה שימוש במורשת. הצלחה של
`initialize` , ואחריה רק `server/discover`בקשות שנושאות את
בתוך `io.modelcontextprotocol/protocolVersion` מוכיחה שימוש בגרסה המודרנית. כל דבר אחר אינו מוכח. `_meta`,
המעקב המודרני, בגרסה מקוצרת. לא נשלח

אל `initialize` יוצאת, וכל בקשה
נושאת את הגרסה:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

מעקב החזרה לאחור מול `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## מה מוכיחה כל בדיקה

הכללים ב **מודגש** מצטטים את המפרט. שורות המסומנות כ *נוהג* הן בחירות הנדסיות של
המעבדה, ולא דרישות של המפרט.

| בדיקה | מה היא מוכיחה | כלל |
| --- | --- | --- |
| 1. עמית מודרני, ללא `initialize` | כאשר `ProtocolVersion` נותר `null`, הלקוח מנהל משא ומתן על 2026-07-28 באמצעות `auth_error_peer.py`. התעבורה היא בדיוק `server/discover`, `tools/list`, `tools/call`. כל בקשה נושאת את הגרסה בתוך `_meta`. `structuredContent` תואם ל `outputSchema`, ו `RequireModern` עובר. | לקוח שתומך בשתי התקופות **צריך** לשלוח גישוש באמצעות `server/discover` לפני כל בקשה אחרת ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. עמית ישן גורם לחזרה לאחור | `-32601`, `-32602`, וכן `-32000` בגישוש, כל אחד מהם מוביל ל `initialize`. `NegotiatedProtocolVersion` עדיין עובד, `2025-11-25`, `get_forecast` מדווח על גרסה ישנה, ו `ProveRevision` זורק `RequireModern` . תוצאת גילוי ריקה גורמת לזריקת `SilentDowngradeException`ואינה שולחת `{}` החזרה לאחור `JsonException` אסור `initialize`. | שתהיה תלויה בקוד שגיאה מסוים אחד **stdio** 3. לקוח מקובע דוחה את ההורדה לאחור ([עם](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , הלקוח זורק | "אינו תומך בגרסת הפרוטוקול המבוקשת '2026-07-28'" `ProtocolVersion = "2026-07-28"`אחרי הגישוש ולפני `McpException` (. התעבורה מכילה רק) , וההוכחה אינה מוכחת. `initialize`לקוח שתומך רק בגרסה מודרנית `server/discover`צריך | לשלוח גישוש תחילה, כדי להיכשל באופן דטרמיניסטי ו"להציג למשתמש שגיאה שאפשר לפעול לפיה" **ניהול גרסאות** 4. עמיתים שקטים ומתים מוגבלים בזמן ([עמית שמתעלם מהגישוש מקבל](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| לאחר פסק הזמן של 0.5 שניות ל | , ואז `notifications/cancelled` , ומסיים ב־2025-11-25. כשהלקוח מקובע, אותו עמית נכשל עם `DiscoverProbeTimeout`. עמית מת, בין שהוא שקט ובין שהוא כותב נתונים לא תקינים, נכשל `initialize`בתוך 6 שניות, והמעקב שלו נשאר ללא הוכחה. `McpException`שרתים ישנים משיבים ב"שגיאות המוגדרות על ידי המימוש, `TimeoutException` בדרך כלל | או (או בכלל לא" `-32601` stdio `-32602`) . מגבלת 6 השניות היא ([נוהג](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))5. אימות אינו קובע את התקופה *מעל HTTP, קודי 401 ו־403 בגישוש גורמים לזריקת*. |
| , ונשלח רק | . תשובת 400 ריקה גורמת לחזרה ל־2025-11-25, ולקוח מקובע דוחה אותה. מעל stdio, ה־SDK משיב ל `HttpRequestException`גישוש באמצעות שליחה של `server/discover` חוסם את ה `-32010` לפני שהוא מגיע לתעבורה, ועדיין מאפשר ל `initialize`. `LabPolicy.ConnectAsync` עמית לחזור לאחור. `initialize` לקוח שתומך בשתי התקופות `-32601` רשאי | לנסות תחילה בקשה מודרנית, ובמקרה של **הוא** צריך `400 Bad Request` לבדוק את הגוף **Streamable HTTP** . קודי 401 ו־403 נובעים מ ([הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)), ולא מניהול גרסאות. הסירוב לחזור לאחור לאחר [הוא](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)נוהג `-32010` הסטייה המכוונת של המעבדה מנוסח המפרט. *6. לא נתמך אינו נכשל*: מול העמית הישן, |
| אינו נתמך כי | הוא `resources` , ולא נשלח `ServerCapabilities.Resources` . `null`אינו נתמך כי `resources/list` אינו כולל אותו, ולא נשלח `get_alerts` . קריאה `tools/list` ללא האסימון נכשלת עם `tools/call` , והלקוח נשאר ב־2026-07-28 בלי `get_forecast` נוהג `-32010`לא נתמך פירושו לבחור נתיב אחר. נכשל פירושו לבדוק את הסיבה. `initialize`. | *7. מקרה שלילי בסכמת הפלט.* עם |
| , שני העמיתים מחזירים | ואין `--bad-output`מחזירה את התוצאה הזאת ללא שגיאה בשתי התקופות. `"temperature_c": "warm"` בודקת אותה מול ה `conditions`. `CallToolAsync` ומדווחת על `TryToolAsync` שרתים `outputSchema` חייבים `failed`. | להחזיר תוצאות מובְנות שתואמות לסכמת הפלט, ולקוחות **צריכים** לאמת אותן **tools** כל בדיקה נכשלת מהסיבה הנכונה. כאשר בדיקת ההרשאות ב ([ובדיקת הסכמה הושבתו, בדיקות 5 ו־7](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

נכשלו וההרצה הסתיימה בקוד 1:
`RefusePermissionDowngrade` מה עושה SDK 2.4.1
ההתנהגויות האלה נובעות מההרצות שלמעלה ומ

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## בגרסה v2.4.1

הבדיקה העצמית מאמתת כל אחת מהן, כך ששינוי ב־SDK שמשנה אותן יגרום לכישלון ה
[`McpClientImpl.cs` הרצה.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
כל שגיאת JSON-RPC בגישוש גורמת לחזרה לאחור
למעט

- **ו,** L380-L392 `-32020`, `-32021`,
  זה כולל את `-32022`
  ([. ה־SDK אינו מתייחס לשגיאת הרשאה כמקרה מיוחד,](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ולכן המעבדה עוטפת את `-32010`קודי HTTP 400 ו־404 גורמים לחזרה לאחור. סטטוסים אחרים לא
  L393-L408 `ConnectAsync`.
- **401 או 403 מוצגים כ**
  ([, ולכן מעל HTTP ה־SDK](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  כבר מסרב להתייחס לשגיאת הרשאה כאילו הייתה תקופה. `HttpRequestException`פסק זמן בגישוש גורם לחזרה לאחור
  L409-L414
- **הלקוח גם שולח**
  ([עבור הגישוש.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  לקוח מקובע עדיין שולח גישוש `notifications/cancelled` ואז זורק
- **לפני,** L437-L449 `McpException` בהודעה נכתב שהשרת "נראה כאילו הוא דורש לחיצת יד של initialize",
  `initialize`
  ([גם כאשר הגישוש נדחה עם](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  . קראו את המעקב כדי למצוא את
  הסיבה האמיתית. `-32010`תוצאת גילוי ריקה אינה אות לחזרה לאחור
  זורק
- **כי חסרים איברים נדרשים. טבלת stdio של.** `{}` השיעור מתייחסת אל "תוצאה שאינה
  `JsonException` " כאל `DiscoverResult` גרסה ישנה, ומעבדת Python חוזרת לאחור. לקוח ה־C
  נכשל באופן ברור במקום זאת. `DiscoverResult`המעבדה אינה מחזירה תשובה כזאת.
  לקוח ה־C# נכשל באופן ברור במקום זאת.
- **הלקוח אינו מאמת `structuredContent`.** `CallToolAsync`
  מחזיר תוכן ששובר את `outputSchema` ללא שגיאה. אמתו אותו
  בעצמכם, כפי ש `TryToolAsync` עושה.
- **קורא ה־stdio משליך שורות שאינן JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  עמית שכותב ג'יבריש נראה כמו עמית שותק, והמקליט
  אינו יכול לראות את השורות האלה משום שהוא נמצא מעל המנתח.

`SchemaCheck` ב־ `LabPolicy.cs` מכסה רק את מילות המפתח שבהן משתמשות הסכמות של המעבדה:
`type`, `enum`, `required`, `properties`, `items`, ואת `false` סכמת
בסביבת ייצור, השתמשו במאמת JSON Schema 2020-12 מלא.

## לא מאומת

המקרים האלה אינם נבדקים, ולכן קובץ README זה אינו טוען לגביהם דבר מעבר ל
מה שנאמר בקוד המקור של ה־SDK:

- **`-32022` עם גרסה משותפת, או ללא גרסה משותפת.** העמיתים הקפואים
  תומכים רק בגרסה מודרנית אחת, ולכן אינם יכולים להפעיל את נתיב
  הניסיון החוזר
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ו־ `-32021` בבדיקה.** אף עמית קפוא אינו שולח אותם. ה
  קוד המקור זורק מחדש את שניהם ללא מנגנון חלופי
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, הפניות מחדש ופסקי זמן של HTTP.** `http_peer.py` בלבד
  משיב עם 400, 401 ו־403.
- **Linux ו־macOS.** הבדיקה העצמית עברה רק ב־Windows. CI מריץ אותה ב־
  `ubuntu-24.04`, שעדיין לא נבדק בפרויקט הזה.
- **הפעלות קרות.** העמיתים המשיבים מקבלים זמן של 10 שניות
  `DiscoverProbeTimeout`, כפי שה [C# כרטיס](../../cards/csharp.md) מציע.
  הבדיקה העצמית לא נמדדה על סוכן build עמוס.
- **OAuth ו־ `subscriptions/listen`.** המעבדה אינה מכסה אף אחד מהם.

חזרה אל [סקירת השיעור](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->