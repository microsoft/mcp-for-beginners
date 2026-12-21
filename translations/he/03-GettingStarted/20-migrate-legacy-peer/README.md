# העברת עמית מנובמבר והוכחה איזה פרוטוקול הופעל

> השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

שדרוג של SDK לא אומר באיזה פרוטוקול משתמש החיבור שלך.
לקוח שנבנה עבור 2026-07-28 עדיין עשוי לדבר עם שרת ישן באמצעות 2025-11-25,
ושום דבר לא נכשל. במעבדה הזו בודקים עמיתים ישנים וחדשים, וחוזרים
לגרסת נובמבר רק אם התרת זאת, ומתעדים מעקב תעבורה
שמוכיח איזו גרסה הופעלה.

דמיינו שיחת טלפון שבה פותחים בשאלה: "אתה מדבר בניב החדש?" אם התשובה היא כן,
ממשיכים. אם אומרים, "כן, אבל רק בגרסאות האלה", בוחרים אחת מהן וממשיכים בניב החדש. אם הם
מבולבלים או לא עונים, עוברים לניב הישן, אבל רק אם
מותר לכם. ואם אומרים, "אסור לך להתקשר למספר הזה", לא
עוברים לניב אחר. הולכים לקבל רשות.
ואז מתקשרים.

## מטרות הלמידה

- השוו בתעבורה בין חיבור 2025-11-25 לחיבור 2026-07-28.
- בצעו בדיקה באמצעות `server/discover` וטפלו בכל תוצאה שהמפרט מגדיר.
- צרו לקוח שדורש 2026-07-28 ונכשל באופן ברור במקום לרדת לגרסה ישנה.
- אל תכללו שגיאות הרשאה בלוגיקת החזרה לגרסה ישנה.
- דווחו על יכולת לא נתמכת באופן שונה מיכולת שנכשלה.
- מצאו את הבדלי ההגירה עבור Python, TypeScript, C#, Java ו-Rust, ו-
  בדקו כל אחד מהם מול תמליל תעבורה משותף אחד.

## דרישות קדם

השלימו תחילה את [בקשות חסרות מצב ומזהים מפורשים](../17-stateless-core/README.md)
. הוא מציג את `server/discover`, את `_meta`, ואת תמליל
התעבורה המשותף שבו נעשה שימוש חוזר במעבדה הזו.

| שפה | סביבת ריצה | גרסת SDK נעולה | הוראות |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [פתרון Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [פתרון TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [פתרון# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [פתרון Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [פתרון Java](solution/java/README.md) |

המעבדה פועלת ללא חיבור לרשת. כל עמית הוא תהליך מקומי, ואין צורך במשאבי ענן או ב-
פרטי גישה. מסלול העבודה העיקרי הוא Python, והעמיתים הקפואים של Python
ב- [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) משרתים את כל השפות. פתרונות TypeScript,
C#, Rust ו-Java מפעילים את אותם עמיתים באמצעות ה-SDK שלהם ומתעדים מעקב משלהם. ל-Java SDK 2.2.0 אין חזרה אוטומטית לגרסה ישנה, ולכן פתרון Java
מציג את הורדת הגרסה כבחירה מפורשת. כל שפה מקבלת גם כרטיס
הגירה משלה. Go הוא הערת ייחוס בלבד.
[כרטיס הגירה](#language-deltas). Go הוא הערת ייחוס בלבד.

## מה השתנה בין הגרסאות

יומן השינויים של [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
מסיר את `initialize` לחיצת היד וההפעלות (SEP-2575, SEP-2567). אלה
השורות שבהן אפשר לראות את השינויים בתעבורה:

| | 2025-11-25 (לפני) | 2026-07-28 (אחרי) |
| --- | --- | --- |
| פתיחה | `initialize`, ואז `notifications/initialized` | בדיקה אופציונלית `server/discover` בדיקה |
| מיקום הגרסה | בלחיצת היד, פעם אחת לכל חיבור | ב- `_meta` בכל בקשה |
| זהות השרת | `serverInfo` בתוך ה- `initialize` תוצאה | `io.modelcontextprotocol/serverInfo` בתוצאה `_meta` |
| מצב | הפעלה לכל חיבור (`Mcp-Session-Id` ב-HTTP) | אין; כל בקשה עומדת בפני עצמה ([מחזור חיים](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| תוצאות | אובייקטי תוצאה רגילים | כוללות `resultType`, למשל `"complete"` (SEP-2322); גם תוצאות של רשימות כוללות `ttlMs` וגם `cacheScope` (SEP-2549) |
| אי-התאמה בגרסה | השרת בוחר גרסה בתשובתו | `-32022` `UnsupportedProtocolVersionError` עם `data.supported` ([ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

ב-Python, השינוי בשרת קטן. `MCPServer` מחליף את `FastMCP`, ואותו
תהליך עדיין מקבל לחיצת יד מלקוח ישן. לכן אותו שרת,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), הפיק הן את עקבות התעבורה שלפני השינוי
והן את אלה שאחריו, שמופיעות למטה:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

השינוי בלקוח הוא המקום שבו מסתתרת ירידה לגרסה ישנה. שכבות שנבנו ידנית עדיין מדברות
2025-11-25 ב-SDK 2.3.0. `Client` מבצע בדיקה כברירת מחדל:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

כרטיס ה- [Python](cards/python.md) כולל את המצב המלא לפני ואחרי, יחד עם טבלת
המצבים ועקבות התעבורה שנלכדו.

## קראו את התעבורה: לפני, אחרי וחזרה לגרסה ישנה

זהו תמליל המעבדה עם ההערות. הוא נבנה משלושת עקבות התעבורה המחויבים
ב- [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). כל שורת `→` או `←`
היא הודעת JSON-RPC אחת, בפורמט מקוצר, עם `…` שדות שהוסרו.
`→` הוא מהלקוח לשרת, ו- `←` הוא מהשרת ללקוח.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

קובצי המעקב מכילים גם `event` רשומות כגון `probe` ו- `negotiated`.
אלה הערות של הלקוח, לא הודעות תעבורה. `prove_revision()` מתעלם מהן
ומחליט לאיזו תקופה ההודעות שייכות על סמך ההודעות בלבד.

> [!TIP]
> התמליל הזה מיועד לקריאה. התמליל שנבדק אוטומטית נמצא
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) בשיעור הליבה
> על פעילות חסרת מצב. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> משחזר אותו מול שרת של כל שפה, כפי שמוצג ב-
> [בדקו כל שפה מול תמליל אחד](#check-every-language-against-one-transcript).

## החליטו מתי לחזור לגרסה ישנה

כללי התאימות של [stdio לאחור](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
קובעים שלקוח שתומך בשתי התקופות **מומלץ** לבצע בדיקה באמצעות `server/discover`
לפני כל בקשה אחרת. התוצאה קובעת את התקופה:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

החזרה לגרסה ישנה **אסור** שתהיה תלויה בקוד שגיאה מסוים, כי שרתים מדור קודם משיבים על בקשת
לא מוכרת לפני ה-`initialize` בשגיאות "המוגדרות על ידי המימוש,
לעיתים קרובות (או `-32601` או שאינם משיבים `-32602`) כלל"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### תוצאות stdio

| תוצאת הבדיקה | פסיקת המפרט | ה- `negotiate()` | SDK 2.3.0 במעבדה `mode="auto"` | בדיקה |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | מודרני. בחרו גרסה מתוך `supportedVersions`. | מודרני | מודרני | `test_discover_success_runs_modern` |
| (b) `-32022` עם גרסה משותפת | מודרני. השתמשו בגרסה שמופיעה ברשימה; אל תחזרו לגרסה ישנה. | מנסה שוב פעם אחת עם אותה גרסה | מנסה שוב פעם אחת | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, אין גרסה משותפת | מודרני. אל תחזרו לגרסה ישנה. | `NoMutualVersionError` | מעלה שגיאה אם `supported` מציג רק גרסאות מודרניות; אחרת חוזר לגרסה ישנה | `test_no_mutual_version_never_falls_back` |
| `-32020` או `-32021` | שגיאות מודרניות מוכרות מזהות שרת מודרני | `ModernPeerError` | חוזר לגרסה ישנה | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, שגיאה אחרת או תוצאה שאינה `DiscoverResult` | מדור קודם. חוזרים לגרסה ישנה. | חוזר לגרסה ישנה רק אם הדבר מותר | חוזר לגרסה ישנה | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) אין תשובה בתוך פרק הזמן שהוקצב | מדור קודם. חוזרים לגרסה ישנה. | חוזר לגרסה ישנה רק אם הדבר מותר; אפשר להגדיר את פרק הזמן הקצוב | חוזר לגרסה ישנה אחרי 10 שניות | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| שגיאת הרשאה (`-32010`, קוד שמוגדר על ידי המימוש ומשמש במעבדה הזו) | לפי לשון המפרט, "כל שגיאה אחרת", כלומר מדור קודם | `PermissionDeniedError`; לעולם אינו חוזר לגרסה ישנה | חוזר לגרסה ישנה | `test_permission_error_on_the_probe_never_falls_back` |

העמודה של ה-SDK מבוססת על `negotiate_auto` ב-
`mcp/client/_probe.py` (L52-114). ה-SDK מנסה שוב עם גרסה משותפת `-32022` (L72-77)
ושולח `initialize` עבור כל שגיאת JSON-RPC אחרת (L80-81). פרק הזמן הקצוב של הבדיקה
הוא `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

שורת ההרשאות היא החריגה המכוונת היחידה של המעבדה מלשון
המפרט. דף
[ניהול הגרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
אומר שכל דבר שאינו שגיאה מודרנית מוכרת "מזהה שרת מדור קודם".
המעבדה מתייחסת לשגיאת הרשאה כאל ראיה שאינה מכריעה לכאן או לכאן,
ועוצרת. לקוח תמיד יכול לעשות זאת: לקוח שתומך רק בגרסה מודרנית ייכשל כאן
בכל מקרה, ו- `initialize` שנשלח ללא הרשאה אינו פותר את
בעיית ההרשאה.

### תוצאות Streamable HTTP

ב-HTTP, לקוח שתומך בשתי התקופות **רשאי** לנסות תחילה בקשה מודרנית. ב-
`400 Bad Request`, הוא **מומלץ** לבדוק את גוף התשובה: שגיאה מודרנית מוכרת
פירושה שיש לנסות שוב או לתקן את הבקשה, וגוף ריק או לא מוכר פירושו
לחזור לגרסה ישנה
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| תשובה | המעבדה הזו | בדיקה |
| --- | --- | --- |
| 400 עם גוף ריק | מועמד מדור קודם. חוזרים לגרסה ישנה רק אם הדבר מותר. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 או 403 | `PermissionDeniedError`, גם כשהחזרה לגרסה ישנה מותרת | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx או פקיעת זמן קצוב | `PeerUnavailableError`. השבתה אינה ראיה לתקופה. | מכוסה בקוד המדיניות; אין עמית קפוא |

כלל ה-HTTP עוסק בגופי `400` תשובה. ערך `401` או `403` נובע מ-
[הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ולא מניהול גרסאות, ולכן המעבדה לעולם אינה מפרשת אותו כראיה לתקופה. מדיניות הבדיקה של TypeScript SDK
מגיעה לאותה מסקנה. ה- `mode="auto"` של SDK 2.3.0 אינו עושה זאת: ב-HTTP,
401 ללא תוכן הופך לשגיאת JSON-RPC והלקוח חוזר לגרסה ישנה.
`test_sdk_auto_mode_downgrades_on_a_bare_401` מתעד את ההתנהגות הזו כדי שתוכלו
לראות מדוע המעבדה עוטפת אותה.

> [!IMPORTANT]
> ירידה לגרסה ישנה בגלל אסימון חסר מסתירה את הבעיה האמיתית. הלקוח
> מתחבר באמצעות 2025-11-25, ואז נכשל בהמשך או עובד עם פחות יכולות, ו-
> איש אינו בודק את פרטי הגישה. יש להעלות שגיאות הרשאה לפני שבוחנים
> את התקופה.

## גרמו לירידה שקטה לגרסה ישנה להיכשל

מטריצת התאימות של המפרט קובעת שלקוח שתומך רק בגרסה מודרנית מול שרת
מדור קודם נכשל, ומומלץ שהלקוח **יבצע** בדיקה תחילה כדי שייכשל
באופן דטרמיניסטי ו"יציג למשתמש שגיאה שאפשר לפעול לפיה"
([ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
המעבדה אוכפת זאת בשתי דרכים:

1. **בעת ההתחברות.** `negotiate(allow_legacy=False)` מעלה שגיאה
   `DowngradeRefusedError` כשהבדיקה מצביעה על שרת מדור קודם.
2. **מתוך מעקב התעבורה.** `require_modern(records)` מעלה שגיאה `SilentDowngradeError`
   אלא אם התעבורה מציגה בקשת `server/discover` מוצלחת, וכל בקשה מאוחרת יותר
   העבירה `2026-07-28` ב- `_meta`. השתמשו בכך כאמצעי הגנה ב-CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` מכסה את שני המקרים.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` מראה
מדוע אמצעי ההגנה השני חשוב: `Client(mode="2026-07-28")` אינו שולח בדיקה, ולכן
העמית הישן מטפל בבקשה `tools/call` לפני שה-SDK דוחה את התשובה. המעקב
מראה שהקריאה התבצעה, ו- `require_modern` מסמן זאת.

## לא נתמך אינו זהה לנכשל

כאשר עמית אינו מפרסם יכולת, או אינו מציג כלי ברשימה, המעבדה
מדווחת `unsupported` ואינה שולחת דבר. תוצאת `failed` פירושה שהבקשה
נשלחה ומשהו השתבש: שגיאת JSON-RPC, `isError`, או תוצאה ש
מפרה את `outputSchema`של הכלי. לשני המצבים נדרשים תיקונים שונים. לא נתמך
פירושו שבוחרים נתיב אחר. כישלון פירושו שחוקרים את הבעיה.

מפרט [הכלים](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
אומר ששרתים **חייבים** להחזיר תוצאות מובנות שתואמות ל
וספריות לקוח **מומלץ** לאמת אותן. SDK 2.3.0 מבצע אימות ב
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ומעלה את השגיאה "Invalid structured content returned by tool" (L1154). ה
מעבדה מדווחת על כך בתור `failed`, בשתי התקופות.

| מקרה | תוצאה | בדיקה |
| --- | --- | --- |
| `structuredContent` תואם `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` מפר `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| עמית ותיק ללא יכולת resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## הבדלים בין השפות

כל SDK עדיין שומר במקום כלשהו את 2025-11-25 כברירת המחדל, ולכן שדרוג לבדו עלול
להשאיר אתכם במהדורה הישנה. בטבלה מוצג מה צריך לשנות. בכל כרטיס מופיעים
הפרטים ושורות המקור.

| שפה | לפני (בסגנון 2025-11-25) | אחרי (2026-07-28) | מלכודת נסיגה | מקור | כרטיס |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` עם `mode="auto"` או `mode="2026-07-28"` | דרך HTTP, `mode="auto"` מבצע נסיגה לאחור במקרה של 401 ללא תוכן; הצמדה אינה שולחת בדיקה | [מעבר ל-v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, ו-core בגרסה 2.4.0, וכן `@modelcontextprotocol/node` 2.1.2; `serveStdio()` או `createMcpHandler()` עם `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ברירת המחדל `connect()` עדיין משתמשת בלחיצת היד של 2025 | [תמיכה ב-2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP עם מצב; `ProtocolVersion` נותר במהדורה מוקדמת יותר | `ProtocolVersion = "2026-07-28"` באפשרויות השרת והלקוח; `WithHttpTransport(o => o.Stateless = true)` | לקוח ללא הצמדה חוזר לגרסה קודמת לאחר המתנה של 5 שניות `DiscoverProbeTimeout`, שייתכן שהפעלה קרה תפספס | [הפצת v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` וכן `.client`, כולל השרת הישן חסר המצב | `io.modelcontextprotocol.modern.server.McpServer` וכן `.modern.client.McpClient`; Spring AI `protocol=MODERN` | השרת הישן חסר המצב אינו תומך ב-2026-07-28; Spring AI נשאר במצב הישן ללא ההגדרה | [הפצת v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` עם `ClientLifecycleMode::Discover` או `Auto`; `with_legacy_session_mode(false)` | `serve()` עדיין פועל `initialize` | [הפצת rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ו-Ruby אינם חלק מהמסלולים בקורס הזה. ה
[הערות העזר ל-Go ול-Ruby](cards/reference-go-ruby.md) מכסות את
`StreamableHTTPOptions.Stateless` של Go בגרסה 1.9.0 ואת אפיק המינויים של Ruby בגרסה 1.13.0.

> [!NOTE]
> שורות ההבדלים מבוססות על הערות המהדורה המתויגות ועל קוד המקור של כל SDK. את
> התמליל המשותף שלהלן הרצנו בכל השפות ב-2026-12-04. בכל כרטיס
> מצוין אילו מהקטעים האחרים שלו נבדקו על ידי מחברו.

### בדיקת כל שפה מול תמליל אחד

הליבה חסרת המצב של כל שפה מריצה מחדש את אותם תשעת שלבי
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) עם
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). הריצו כל אחת מהן מתוך
`03-GettingStarted/17-stateless-core/solution/<language>`:

| שפה | תיקייה | בנייה | בדיקת תמליל | הרצה כאן |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | כן: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ואז `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | כן, עם מעקף עבור stdio (ראו בהמשך) |
| C# | `dotnet` | `dotnet restore` ואז `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | כן: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | כן: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | כן: `Ran 1 test`, `OK` |

הפקודות משתמשות בנתיבים של Windows. ב-macOS או Linux, השתמשו בלוכסנים קדמיים.
הרצות CI לדוגמה משתמשות באותו תמליל עבור כל חמש השפות.

התמליל חשף חריגה אחת ב-SDK. ב-TypeScript SDK 2.4.0, `serveStdio`
מפסיק לבדוק את גרסת הפרוטוקול לאחר הבקשה המודרנית הראשונה, ולכן
גרסה שאינה נתמכת הגיעה לשרת במקום להחזיר `-32022`. הפתרון ל-TypeScript מוסיף בדיקה מתויגת לכל בקשה. ה
כרטיס של TypeScript
[מסביר זאת.](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
מטריצת היכולות

מציגה עבור כל יכולת ו [שפה את הבדיקה שמוכיחה אותה, את המקרים שאמורים להיות](capability-matrix.md) לא נתמכים, ואת הסיבה לכך שתא מסומן כ-UNVERIFIED.
התצפית האופציונלית
המתוארכת

מראה [מדוע ההבחנה הזאת חשובה: ב-5 בדצמבר Microsoft Learn סירב לבצע גילוי מודרני, ואילו](remote-observations/README.md) חיבור ישן שנבחר בנפרד ניהל משא ומתן על 2025-06-18.
התיעודים אינם משנים את יעד יולי של הקורס. המעבדה הרגילה נשארת ללא חיבור לרשת.
דרגות וכלים עונים על שאלות שונות
דרגות SDK

## ב

- **רשימת ה-SDK.** Rust ו-Ruby בדרגה 1 ו-Java בדרגה 2. דרגה אינה מבטיחה [תמיכה בהרחבות:](https://modelcontextprotocol.io/docs/sdk),
  בעמוד דרגות ה-SDK
  נאמר שהרחבות כגון Tasks "אינן נדרשות באף דרגה." [שלוש בדיקות, שלוש שאלות](https://modelcontextprotocol.io/community/sdk-tiers)
  שחזור חבילה עונה על השאלה "האם הגרסאות
- **הנעולות נפתרות?" הצלחה ב-.** Inspector 2.18.0
  עונה על השאלה "האם השרת הזה השיב ללקוח הזה?" מעבר ב [תרחיש תאימות של המעלה](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  עונה על השאלה "האם השרת מתנהג כפי שהתרחיש הזה מצפה?"
  [Conformance v0.1.16 פורסם ב-2026-03-27, לפני המהדורה מ-2026-07-28,](https://github.com/modelcontextprotocol/conformance)
  לכן יש לוודא שהתרחיש מכסה את המהדורה שאליה מכוונים. אף אחת
  משלוש הבדיקות לא מספרת באיזו מהדורה השתמש חיבור מסוים. המעקב
  כן.
  הרצת המעבדה
  מתוך

## התקינו את ה-SDK הנעול

ונסו עמית מודרני, ואז עמית ישן: [`solution/python`](solution/python/README.md)פלט צפוי:
הפקודה השנייה מסתיימת בקוד 1, בכוונה. ה

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

פתרון ה-Python

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

מציג את העמיתים האחרים: אחד שותק
[לחלוטין, אחד שולח נתונים משובשים, ואחד מסרב עם שגיאת הרשאה.](solution/python/README.md) אימות
מתוך

## הריצו:

צפו ל- `solution/python`ול-

```powershell
python -W error -m unittest -v test_migration
```

. החבילה אינה זקוקה לרשת, והבדיקות `Ran 25 tests` שממתינות לעמית שותק מסתיימות לאחר פסק זמן של 0.5 שניות במקום להמתין. היא `OK`גם בודקת ש:
עקבות ה-before, ה-after וה-fallback שבמאגר מוכיחים את 2025-11-25,
את 2026-07-28 ואת הנסיגה המכוונת, ולכידה חדשה תואמת להם

- SDK 2.3.0 דוחה
  הערה על
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- פרמטר בעת `x-mcp-header` רישום הכלי `float` מפרט
  הכלים (`test_x_mcp_header_is_validated_at_registration`).
  מתיר את ההערה רק לפרמטרים מסוג מספר שלם, מחרוזת ובוליאני. [ה-](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  README של פתרון ה-Python

מקשר בין כל 25 [הבדיקות לבין מה שהן מוכיחות.](solution/python/README.md#verify) מקוריות המקורות
מפרט 2026-07-28:

## תאימות לאחור של stdio

- תאימות לאחור של Streamable HTTP
  [ניהול גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [מחזור חיים](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [כלים](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ו](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [יומן השינויים](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  , וכן [. הערות המהדורה של](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`v2.3.0
  `src/mcp/server/mcpserver/tools/base.py`מתארות אימות בזמן הרישום
  [מקורות TypeScript, C](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  , Java, Rust, Go ו-Ruby מפורטים בכל `x-mcp-header` כרטיס (#3620).
- העמיתים הקפואים שב#משתמשים רק בספרייה הסטנדרטית כדי ליצור
  [את בתי ההודעה שלהם, כך ששדרוג SDK אינו יכול לשנות את מה שהם שולחים.](#language-deltas).
- חזרה אל `solution/python` מסלול הלמידה של המודול.
  מקורות TypeScript, C, Java, Rust, Go ו-Ruby מפורטים בכל כרטיס.

בתי ההודעה שלהם משתמשים רק בספרייה הסטנדרטית, כך ששדרוג SDK אינו יכול לשנות את מה שהם שולחים. [מסלול הלמידה של המודול](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->