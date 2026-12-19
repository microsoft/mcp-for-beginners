# תרגול מול עמית ישן ב-Java

> השיעור הזה מכוון ל [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

זוהי גרסת Java של תרגיל העמית הישן/מול עמית מודרני. אתם
מחברים את
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
לאותם עמיתים קפואים שבהם משתמש [פתרון Python](../python/README.md) ואז
מוכיחים מתוך התעבורה איזו גרסת פרוטוקול פעלה. הוא מכסה רק תכונות ליבה
אין ב-Java תרגילי הרחבה.

ל-Java SDK 2.2.0 אין מנגנון נסיגה אוטומטי. הלקוח המודרני שלו
(`io.modelcontextprotocol.modern.client`) מדבר רק 2026-07-28 ואינו שולח לעולם
את `initialize`. הלקוח הישן שלו (`io.modelcontextprotocol.client`)
מדבר בגרסאות 2025 ומתחיל תמיד עם `initialize`. אף אחד מהם אינו
עובר לשני. לכן הפתרון הזה הופך את ההנמכה לבחירה מפורשת,
לפי בחירה, והבדיקות מראות שלקוח שדורש 2026-07-28
נכשל באופן ברור מול עמית ישן במקום לפעול בשקט לפי 2025-11-25.

קראו תחילה את [השיעור](../../README.md) ואת
[כרטיס המעבר ל-Java](../../cards/java.md) . הם מסבירים את הכללים ש
החבילה הזאת בודקת.

## דרישות קדם

- Temurin JDK 25 (נבדק עם 25.0.5.1+2) ו-Maven 3.9.x (נבדק עם
  3.9.11).
- Python 3.10 ואילך במערכת שלך `PATH` כ `python`. העמיתים משתמשים רק בספרייה הסטנדרטית של
  Python, לכן אין צורך להתקין דבר עבורם. אם ל
  מפרש שלך יש שם אחר, הגדר את משתנה `PYTHON` הסביבה
  למשל `$env:PYTHON = "python3"`.

הפרויקט מקבע את הגרסה `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 עבור יומנים, ואת JUnit 6.1.3.

## הרצת הבדיקות

מתיקייה זו:

```powershell
mvn -B -ntp verify
```

צפו ל `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ול
`BUILD SUCCESS` תוך כ-20 שניות. כל בדיקה מפעילה תהליך עמית משלה
ועוצרת אותו בסיום הבדיקה. כדי להריץ מחלקה אחת, הוסיפו
`-Dtest=SilentDowngradeTest`.

ההרצה גם מדפיסה בכוונה כמה שורות יומן של ה-SDK. אלה צפויות:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: עמית ישן השיב לגישוש באמצעות `{}`.
- `Ignoring a malformed message from the server` ו
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  העמית הפגום, כפי שנצפה תחילה בתעבורה המודרנית ולאחר מכן בתעבורה הישנה.
- `Tool call result validation failed`: הלקוח הישן דוחה את
  `--bad-output`.
- `MCP server process failed with code 1`: ב-Windows קוד היציאה הזה מציין
  כאשר הלקוח הישן עוצר עמית.

## איך החבילה פועלת

החבילה אינה כוללת שרת MCP. הבדיקות מפעילות את עמיתי Python
מתוך `../python` עם `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| עמית | מהו |
| --- | --- |
| `auth_error_peer.py` | שרת stdio קפדני של 2026-07-28. `get_forecast` דורש `WEATHER_TOKEN=let-me-in`, אחרת הוא מחזיר `-32010`. הוא משיב `initialize` עם `-32022`. עם האסימון, זהו העמית המודרני. |
| `legacy_peer.py` | שרת stdio קפוא של 2025-11-25. `--discover-error` בוחר כיצד להשיב `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, או לשתוק. |
| `broken_peer.py` | עמית מת שאינו מגיב או כותב נתונים פגומים. |
| `http_peer.py` | שרת Streamable HTTP קפוא של 2025-11-25 שמשיב `server/discover` בקוד 400, 401 או 403. |
<!-- markdownlint-enable MD013 -->

המחלקות ב `src/main/java/com/microsoft/mcp/sample/migration` מבצעות את עבודת
המעבדה:

- `Negotiator` הוא מדיניות החיבור. הוא מגשש באמצעות `server/discover`
  דרך הלקוח המודרני וקובע את התקופה לפי התשובה. הוא עובר
  ללקוח הישן רק כאשר `Options.allowLegacy()` הוא true.
  `Options.strict()` לעולם אינו עובר לגרסה הישנה.
- `RecordingTransport` ו `RecordingLegacyTransport` עוטפות את ה
  תעבורות של ה-SDK עצמו ומתעדות כל הודעת JSON-RPC ביומן אחד `WireTrace`.
- `RevisionProof.prove()` קובע לפי המעקב בלבד איזו גרסה פעלה.
  `requireModern()` זורק חריגה `SilentDowngrade` אלא אם המעקב מציג
  הצלחה `server/discover` וכל בקשה מאוחרת יותר כללה `2026-07-28`
  בתוך `_meta`. השתמשו בו כאמצעי הגנה ב-CI.
- `Exercise.tryTool()` ו `tryResources()` מחזירות `Outcome`:
  `unsupported` כאשר העמית אינו מפרסם יכולת או אינו מציג כלי
  (לא נשלח דבר), `failed` כאשר בקשה נשלחה ונכשלה, או `ok`.
- `NegotiationException` יש תת-מחלקה אחת לכל תוצאה של המדיניות:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ו `SilentDowngrade`. הבדיקות בודקות את הסוג, ולא רק
  שמשהו נכשל.

### איך מתבצע תיעוד התעבורה

שני לקוחות ה-SDK מקבלים תעבורה שאתם בונים ומעבירים להם. ללקוח המודרני
`McpClientTransport` יש שיטה אחת, `exchange()`, ולכן `RecordingTransport`
מתעדת כל בקשה לפני שהיא מוסרת אותה לתעבורה בפועל, וכן
מתעדת כל הודעה שמתקבלת בחזרה. `RecordingLegacyTransport` מבצע את
אותו הדבר עבור הלקוח הישן `sendMessage()` ושיטות `connect()` .

כל הודעה שלקוח שולח עוברת דרך העוטף, ולכן רשימת השיטות שנשלחו
מלאה. כשבדיקה מאמתת שהלקוח שלח בדיוק
`server/discover`, `tools/list`, ו `tools/call`, הדבר מוכיח שלא נשלחה
`initialize` . העמית אינו צריך לשתף פעולה.

## מה כל בדיקה מוכיחה

שמות הבדיקות מוצגים בתור `Class.method`. כל מחלקה משקפת את המחלקה המקבילה ב-Python
ב [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ששמה מסתיים ב
`Tests` במקום ב `Test`. לדוגמה, `StdioCompatibilityTest` משקפת את
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| בדיקה | מה היא מוכיחה | כלל |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | מול העמית המודרני, לקוח קפדני מנהל משא ומתן על `2026-07-28`. הלקוח שולח בדיוק `server/discover`, `tools/list`, `tools/call`, ולכן אין `initialize`. `structuredContent` תואם ל `outputSchema`, ו `requireModern()` עובר. | לקוח התומך בשתי התקופות "**צריך** לגשש באמצעות `server/discover` לפני שליחת בקשה אחרת כלשהי" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | תשובה `-32022` שמפרטת `2026-07-28` גורמת ל-SDK לנסות שוב `server/discover` פעם אחת. התוצאה היא מודרנית, ללא נסיגה, גם כשהשימוש בגרסה הישנה מותר. משתמשת בתעבורת דמה. | "הלקוח **צריך** לבחור גרסה שנתמכת בידי שני הצדדים מתוך הרשימה `supported` ולנסות שוב את הבקשה" ([ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | תשובה `-32022` שמפרטת רק `2099-01-01` גורמת להשלכת חריגה `NoMutualVersion`, גם כשהשימוש בגרסה הישנה מותר. משתמשת בתעבורת דמה. | ניהול גרסאות: "או להציג למשתמש שגיאה אם אין גרסה תואמת"; stdio: "אין **ל** עבור ל `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ו `-32021` לזרוק חריגה `ModernPeer`. משתמשת בתעבורת דמה. | "שגיאת JSON-RPC מודרנית מזוהה ... מזהה שרת מודרני" ([ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ו `{}` כולם עוברים ל `initialize` במצב שבו `2025-11-25` השימוש בגרסה הישנה מותר. המעקב הוא `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, ו `requireModern()` דוחה אותו כ `legacy`. | "הנסיגה לאחור **אסור לה** יותנה בקוד שגיאה מסוים אחד" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | היעדר תשובה בתוך פסק הזמן של הגישוש, שנייה אחת, גורם למעבר לגרסה הישנה כשהדבר מותר. לקוח קפדני זורק `DowngradeRefused` ("לא התקבלה תשובה לשרת/במהלך גילוי בתוך שנייה אחת") במקום זאת. | "אינו מגיב בתוך פרק זמן סביר: השרת ישן" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | עמית שותק או פגום גורם לזריקת חריגה `PeerUnavailable` בתוך 7 שניות, גם לאחר מעבר לגרסה הישנה. המעקב נותר `unproven`. | תרגול: הגבילו את משך ההמתנה |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | לקוח קפדני מול `legacy_peer` (`-32601` ו `-32000`) זורק חריגה `DowngradeRefused` עם ההודעה "גילוי השרת/נכשל עם ‎-32601 (השיטה לא נמצאה). ייתכן שהעמית הוא שרת 2025-11-25, אבל הלקוח הזה דורש 2026-07-28 ולא יעבור לגרסה הישנה לצורך אתחול." רק `server/discover` נשלח. | לקוח מודרני מול שרת ישן: "ב-stdio, לקוחות **צריכים** לשלוח `server/discover` תחילה כדי להיכשל באופן צפוי; לאחר מכן הלקוח מציג למשתמש שגיאה שמאפשרת לפעול" ([ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | לקוח מודרני בסיסי, ללא גישוש, שולח `tools/call` אל `legacy_peer`. העמית מפעיל אותו לפי כללי 2025, וה-SDK מחזיר את התחזית ללא שגיאה. רק `requireModern()` מבחין בכך: "המעקב מציג מצב לא מאומת: הבקשות קיבלו מענה, אך לא הצליחו לחיצת יד או גילוי". | "גישוש עדיין **מומלץ**: שרתים ישנים מסוימים ... יעבדו שיטה שעמימות התקופה שלה לא הוכרעה (כמו `tools/call`) לפי סמנטיקה של גרסה ישנה" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | הלקוח הישן של ה-SDK שולח `initialize` ו `notifications/initialized` ומקבל `2025-11-25`. אפשר לקבל התנהגות של 2025 רק על ידי בחירה בחבילה הזאת. `requireModern()` עדיין דוחה את המעקב כ `legacy`. | תרגול: הפכו את ההנמכה לבחירה גלויה |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | מעקב שבו גם `server/discover` וגם `initialize` הצליחו מוכיח `conflict`, ו `requireModern()` דוחה אותו. | תרגול: שומר המעקב של המעבדה |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` בגישוש (`--guard-discover`) גורם לזריקת חריגה `PermissionDenied`, גם כשהשימוש בגרסה הישנה מותר. | הסטייה המכוונת של המעבדה מלשון המפרט; ראו [קביעה מתי לעבור לגרסה הישנה](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | ללא האסימון, התקופה נשארת מודרנית, ו `get_forecast` הוא `failed` עם ההודעה "שגיאת JSON-RPC -32010: ההרשאה נדחתה: יש להגדיר את WEATHER_TOKEN". `requireModern()` עדיין עובר. | תרגול: תקנו את פרטי האימות, לעולם אל תנמיכו גרסה |
| `PermissionTest.http401And403NeverTriggerDowngrade` | גישוש שמחזיר HTTP 401 או 403 גורם לזריקת חריגה `PermissionDenied`, ורק `server/discover` נשלח. ה `McpHttpStatusException` של ה-SDK שומר את ה `WWW-Authenticate` אתגר (`resource_metadata=` או `insufficient_scope`). | תרגול: 401 ו-403 נובעים מ [הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ולא מניהול גרסאות |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | תגובה ריקה עם 400 גורמת ללקוח המחמיר לזרוק חריגה `DowngradeRefused`. כשמצב התאימות לאחור מופעל, לקוח ה-HTTP הישן עובר לאותה כתובת URL, ו `get_forecast` עובד ללא פרטי אימות כלל. לכן המעבר לחלופה מחייב הפעלה מפורשת. | "ב `400 Bad Request`, הלקוח **חייב** לבדוק את גוף התגובה לפני המעבר לחלופה"; "אם הגוף ריק או אינו שגיאת JSON-RPC מודרנית מוכרת, יש לעבור אל `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | תקין `structuredContent` קיים `ok` בשתי התקופות. | "שרתים **חייבים** לספק תוצאות מובנות שתואמות לסכמה הזו" ([כלים](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | עם `--bad-output`, הלקוח המודרני מחזיר את התוכן הפגום ללא בדיקה, ולכן `Exercise` מאמת אותו ומדווח על `failed` ("תוכן מובנה לא תקין: ..."). הלקוח הישן דוחה אותו בעצמו ("אימות תוצאת קריאת הכלי נכשל"). התוכן הפגום נמצא בתעבורה, ולכן הכלי אכן הופעל. | "לקוחות **אמורים** לאמת תוצאות מובנות מול הסכמה הזו" (כלים) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | בשתי התקופות, `resources` ו- `get_alerts` הכלי `unsupported`לאחר ההתחברות, הבקשה היחידה שנשלחת היא `tools/list`; לא `resources/list` ולא `tools/call` נשלחים. | הנחיה: טיפול בלא נתמך ובכישלון דורש פתרונות שונים; ראו [לא נתמך אינו כישלון](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | שומר העקבה של Java תואם לזה של Python בתמלילים שב- `../python/traces`: `before` קיים `legacy` ב- `2025-11-25`, `after` עובר `requireModern()` ללא `initialize`, ו- `fallback` מופיע `legacy` אחרי תשובת בדיקה. `-32601` תשובת בדיקה. | הנחיה: בדקו כל שפה מול תמליל אחד |
<!-- markdownlint-enable MD013 -->

## התנהגות SDK שנצפתה

אלה התוצאות מהרצות בדיקה ב-2026-12-05 עם Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ו-Python 3.13.14 ב-Windows.

- **אין מעבר אוטומטי לחלופה.** הלקוח המודרני לעולם אינו שולח `initialize`, ואי אפשר לשנות את רשימת הגרסאות שלו: שיטת ה-
  בונה `protocolVersions()` שלו
  אינה ציבורית (`McpClient.java` L165), וברירת המחדל של הרשימה היא
  `[2026-07-28]` (L91). הלקוח הישן תמיד שולח `initialize`. כדי
  לתמוך בשתי התקופות, הקוד שלכם בוחר את הלקוח, כפי שגם `Negotiator` עושה.
- **אין בדיקה מקדימה אוטומטית.** הלקוח המודרני קורא ל- `server/discover` רק כש
  אתם קוראים ל- `discover()`. בלעדיו, קריאה לעמית ישן עשויה להצליח
  בלי שתבחינו בכך, כפי ש- `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` מראה.
- **היעדר `resultType` נחשב ל- `complete`.** בתשובת 2025 אין
  `resultType`, והלקוח המודרני מקבל אותה. ה-
  [README של שיעור 18 ב-Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  מתאר את אותו פער.
- **תשובת `{}` מפוענחת כ- `DiscoverResult`.** ה-SDK ממלא ערכי ברירת מחדל
  ורושם אזהרה ביומן. `Negotiator` בודק את התשובה הגולמית עבור
  `supportedVersions`, ולכן `{}` נחשב לתשובה מדור קודם.
- **הלקוח המודרני אינו בודק `outputSchema`.** `Exercise` מאמת
  `structuredContent` באמצעות ה- `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **הלקוח הישן בודק `outputSchema`** כשמפעילים את
  `enableCallToolSchemaCaching(true)`. לאחר מכן הוא זורק
  `IllegalArgumentException` ("אימות תוצאת קריאת הכלי נכשל"). כאשר
  שמירת מטמון מופעלת, הוא גם שולח `tools/list` בתוך `initialize()`, ולכן
  עקבת המעבר לחלופה מסתיימת ב- `tools/list`.
- **`-32022` מבוצע ניסיון חוזר פעם אחת** עם הגרסה הראשונה מבין הגרסאות של הלקוח ש-
  רשימת `supported` השגיאה כוללת. אחרת הלקוח זורק חריגה
  `McpException`. `-32021` מגיע בתור `McpMissingClientCapabilityException`,
  תת-מחלקה של `McpException`.
- **שגיאות HTTP שומרות את הפרטים שלהן.** `McpHttpStatusException` כוללת
  `statusCode()`, `headers()`, ו- `body()`, כך שאפשר לקרוא את
  `WWW-Authenticate` האתגר ולהתחיל את תהליך האימות.
- **תעבורת stdio המודרנית משליכה שורות שאינן JSON-RPC**, כך ש-
  עמית פגום נראה כמו עמית שקט: בדיקת הקישור מסתיימת ב-
  `McpTimeoutException`.
- **מעבר לחלופה ב-stdio מפעיל מחדש את העמית.** לשני הלקוחות אין תעבורת
  משותפת, ולכן הלקוח הישן מפעיל תהליך חדש. דרך HTTP הוא
  משתמש שוב בכתובת ה-URL.

## מה לא נתמך כמצופה

אלה דברים ש-Java SDK 2.2.0 אינו מציע. הבדיקות מתייחסות אליהם כאל
מצב צפוי ולא כאל כישלונות:

- **מצב אוטומטי לתמיכה בשתי התקופות.** ל- `mode="auto"` של Python ול-
  `versionNegotiation: { mode: 'auto' }` של TypeScript אין מקבילה ב-Java; ה-
  ראיות נמצאות ב- [התנהגות SDK שנצפתה](#observed-sdk-behavior). לכן
  ל- `test_sdk_auto_mode_downgrades_on_a_bare_401` אין מקבילה ב-Java
  : אין מצב אוטומטי שמבצע מעבר לגרסה ישנה יותר.
- **בחירת גרסת פרוטוקול בלקוח המודרני.**
- **אימות סכמת פלט בלקוח המודרני.** `Exercise` מבצע זאת.
- **דחיית היעדר `resultType`.** התוצאה המפוענחת אינה מציינת
  אם השדה חסר, ולכן שומר העקבה הוא הבדיקה היחידה.
- **הרחבות, לרבות Tasks.** ראו את
  [כרטיס](../../cards/java.md#tier-and-extensions).

## ה-SDK הרשמי, לא LangChain4j

החבילה הזו משתמשת ב- `io.modelcontextprotocol.sdk:mcp`, ה-SDK הרשמי של Java ב-
רשימת ה- [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j אינו
ה-SDK הרשמי של MCP, ודוגמה של LangChain4j אינה מוכיחה תאימות נכון ל-2026-07-28
. Spring AI 2.1.0 מתבסס על ה-SDK הרשמי, אך נשאר בפרוטוקול
הישן אלא אם מגדירים `protocol: MODERN`; ראו את
[כרטיס](../../cards/java.md#choose-the-library).

## לא מאומת

- **CI לדוגמה.** התיקייה רשומה ב- `.github/samples.json`, ו-
  `python .github/scripts/samples_ci.py --run` עברה בהצלחה באופן מקומי (19 בדיקות).
  היא עדיין לא הורצה ב-GitHub Actions. משימת Maven זקוקה ל-Python ב-
  סביבת הריצה כדי להפעיל את העמיתים.
- **macOS ו-Linux.** ההרצה בוצעה רק ב-Windows. העמיתים ומגבלות הזמן אינם
  תלויים במערכת ההפעלה, אך שורות היומן עשויות להיות שונות.
- **Spring AI `protocol: MODERN`.** החבילה משתמשת ישירות ב-SDK.
- **`-32022`, `-32020`, ו- `-32021` מעמית אמיתי.** אף עמית מוקפא אינו שולח
  אותם, ולכן הבדיקות האלה משתמשות בתעבורת דמה.
- **שגיאות HTTP 5xx,‏ 405,‏ 3xx ופסקי זמן של HTTP.** `Negotiator` מתייחס אליהם כאל
  השבתה (`PeerUnavailable`), אך אף עמית מוקפא אינו שולח אותם, ולכן שום בדיקה אינה
  מכסה אותם.
- **השורה הפגומה בעקבה.** תעבורת stdio המודרנית משליכה אותה
  לפני ש- `RecordingTransport` רואה אותה, ולכן העקבה אינה יכולה להציג אותה.
- **`modern_peer.py`.** היא זקוקה ל-SDK של Python. החבילה הזו משתמשת ב-
  הספרייה הסטנדרטית `auth_error_peer.py` עם האסימון כעמית המודרני, ולכן
  אין צורך להתקין שום דבר עבור Python.
- **בדיקות Python האחרות.** `RegistrationTests` בודקות את ה-
  `x-mcp-header` של שרת Python, ו-
  `test_fresh_captures_match_the_committed_traces` מקליטות מחדש את התמלילים
  באמצעות ה-SDK של Python. החבילה הזו היא בצד הלקוח בלבד, ואין בה אף אחד מהדברים האלה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->