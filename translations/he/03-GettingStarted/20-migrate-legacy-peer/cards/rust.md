# כרטיס מעבר ל-Rust

> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

השתמשו בכרטיס הזה כדי להעביר עמית MCP ב-Rust מהגרסה 2025-11-25 אל
2026-07-28 באמצעות ה-SDK הרשמי, `rmcp` 3.12.1. הוא מסביר כיצד לקוח
בוחר גרסה, את טיפוסי התגובה המודעים ל-MRTR, ואת המקום שבו מצב השרת
נשמר. אין בו תרגילי הרחבה.

קישורי המקור מפנים אל ה
[`rmcp-v3.12.1` תג](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
הנתיבים יחסיים ל `crates/rmcp/src`.

## בחירת נקודת הכניסה

- **לקוח.** `ServiceExt::serve` עדיין משתמש ב `initialize`
  לחיצת היד (`service/client.rs`, שורה 746). כדי לדבר בגרסת 2026-07-28, קראו ל
  `ClientServiceExt::serve_with_lifecycle` (שורה 768) עם
  `ClientLifecycleMode` (שורות 749–762). ה
  [הערות הגרסה rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  אומרות שלקוחות "מצטרפים למחזור החיים הזה באמצעות `serve_with_lifecycle` וגם
  `ClientLifecycleMode::Discover` או `Auto`".
- **שרת.** החזירו את הגרסאות שבהן אתם תומכים מתוך
  `ServerHandler::supported_protocol_versions`. אם אין ברשימה גרסה
  בלחיצת היד, rmcp דוחה את `initialize` באמצעות `-32022`
  (`service/server.rs`, `negotiate_protocol_version`שורות 478–505). מעל HTTP, השתמשו ב
  ב-HTTP, השתמשו ב `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ששונה שמו מ `with_stateful_mode` ב
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## כיצד Discover ו-Auto בוחרים גרסה

שני המצבים שולחים תחילה את `server/discover` תחילה, באמצעות `discover_startup`
(`service/client.rs`שורות 1070–1190):

- הבקשה `_meta` מציינת כל פריט של `preferred_versions` בתורו.
  הגרסה שב `ClientConfig::with_protocol_version` אינה בשימוש כאן.
- ב `DiscoverResult`, rmcp בוחר בגרסה המועדפת הראשונה שה
  שרת מפרט (`select_protocol_version`, שורה 326). אם אין התאמות, הוא
  מחזיר את `NoCompatibleProtocolVersion` (שורה 1126)ריק
  `preferred_versions` מחזיר את `NoPreferredProtocolVersion` (שורה 1083).
- ב `-32022`, rmcp מנסה שוב עם הגרסה המועדפת הבאה שמופיעה ב
  `data.supported` של השגיאה, או מחזיר את `NoCompatibleProtocolVersion`
  (שורה 1169).
- הצלחה שאינה מסוג `DiscoverResult`, כגון `{}`, מחזירה את
  `ExpectedInitResult` (שורה 1143). אף אחד מהמצבים אינו חוזר לגרסה קודמת.
- כל שגיאת JSON-RPC מתואמת אחרת מסמנת את העמית כעמית מדור קודם (שורה 1187),
  למעט `-32021` ו `-32020`, שהן דחיות מודרניות
  (`is_modern_rejection_code`שורה 973). שגיאות תעבורה מוחזרות, ולא
  נחשבות לשגיאות של עמית מדור קודם.
- מעל Streamable HTTP, תשובת 4xx ל `server/discover` הופכת לשגיאת JSON-RPC מתואמת. rmcp משאיר את השגיאה המקורית של השרת, או יוצר
  עבור גוף ריק או טקסט פשוט. תשובות 401 ו-403 נשארות שגיאות תעבורה `-32600`
  שורות 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  המצבים נבדלים רק במה שקורה בהמשך).

שורות 886–964 (`service/client.rs`,
לעולם אינו שולח את):

- **`Initialize`** . הוא מריץ את `server/discover`לחיצת היד עם `initialize`
  הגרסה. `ClientConfig` מחזיר את השגיאה של עמית מדור קודם:
- **`Discover { preferred_versions }`** "מצב Discover אינו חוזר לגרסה קודמת"
  שורה 902 (. אין בו פסק זמן מובנה,)ולכן הוא ממשיך להמתין לעמית שותק.
  מריץ את
- **`Auto { preferred_versions, legacy_version }`** אחרי תשובת `initialize` מדור קודם. אם הניסיון נכשל, הוא מחזיר את
  עם שתי `LegacyFallbackFailed` השגיאות
  שורות 924–937 (. הוא גם חוזר לגרסה קודמת אם העמית אינו משיב בתוך)10 שניות
  , שורה 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ואז מתעלם מתשובת Discover)מאוחרת
  שורות 939–951 (. החזרה לגרסה קודמת)משתמשת ב `initialize` אם היא
  `legacy_version` , אחרת ב `Some`הגרסה `ClientConfig` שורות 926–928 ו-941–943
  (ה).

הגרסה מוגדרת כברירת מחדל ל `ClientConfig` , שהיא `ProtocolVersion::LATEST`, שורות 156–159 ו-176
2026-07-28 (`model.rs`. לגרסה הזאת אין)לחיצת יד, ולכן חזרה לא מוצמדת
שולחת את `Auto` עם `initialize` . הצמידו אותה באמצעות
`"protocolVersion": "2026-07-28"`, שורה 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. אי אפשר להגדיר את פסק הזמן של 10 שניות דרך)שורה 862
`serve_with_lifecycle` (בחירה שנמדדה).

### הרצנו כל מצב מול העמיתים הקפואים של השיעור, עם

הדוגמה שב `lifecycle`
פתרון הליבה חסר המצב ב-Rust
[חמש השורות הראשונות משתמשות ב](../../17-stateless-core/solution/rust/README.md).
. שורות ה-HTTP `legacy_peer.py --discover-error <reply>`משתמשות ב
. תאריך הוא הגרסה ש `http_peer.py --discover-status <status>`דיווחה; כל דבר אחר הוא שגיאת האתחול.
הניב את אותה תוצאה עם גרסה מוצמדת ובלעדיה `peer_info().protocol_version` תשובת עמית
לא התקבלה תוצאה לאחר 20 שניות `Auto` 2025-11-25 לאחר 10 שניות
`legacy_version`.

| HTTP 400, גוף ריק | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| שרת Rust 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| להצמדה יש חשיבות בתעבורה, לא בטבלה הזאת. בחזרה לגרסה קודמת ללא הצמדה, | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| נשלח | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| עם | `-32022` | 2026-07-28 | 2026-07-28 |

, ובהצמדה נשלח `Auto`
2025-11-25. `initialize` המשמעות עבור הלקוח שלכם: `"protocolVersion": "2026-07-28"`חוזר לגרסה קודמת בכל שגיאה שנראית כשגיאת עמית מדור קודם, כולל `Auto`
וגם

, וכן מול עמית איטי. לאחר האתחול, בדקו את

- `Auto` ותעדו את הורדת הגרסה או סרבו לה. `-32602` אינו חוזר לגרסה קודמת בעקבות HTTP 401 או 403, ולכן חזית אימות אינה יכולה לדחוף אותו
  `-32000`ללחיצת היד של הגרסה הקודמת.
  `peer_info().protocol_version` לעולם אינו חוזר לגרסה קודמת, אבל אינו מסתיים לאחר פסק זמן מול עמית שותק.
- `Auto` עטפו את
  בתוך
- `Discover` לקוח
  אינו יכול להתחבר לשרת שתומך רק בגרסה 2026-07-28. `serve_with_lifecycle` לקוח ה-HTTP הקיים של Rust משתמש ב-Discover `tokio::time::timeout`.
- בשיעור 06 קורא ל `Initialize` עם

## מעל

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
שורות 20–27 `serve_with_lifecycle` . הוא מדפיס את הגרסה שנבחרה מתוך
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
שורות 32 ו-40 `StreamableHttpClientTransport` (. קריאת)שלו
שורות 14–18 `peer_info()` (אינה משפיעה על בחירת)Discover.
`with_protocol_version(V_2026_07_28)` מכיוון שאין לו מנגנון חזרה לגרסה קודמת, הוא נכשל מול כל עמית מדור קודם. מול (, הוא מסתיים עם) עבור תשובת 400 ריקה,
עבור

401, ו
`http_peer.py`עבור 403. בדיקת העשן שלו מוודאת שהבקשות ל `-32600` הן `AuthRequired` , ואז
, עם `InsufficientScope` , לכל בקשה
, וללא `server/discover`, `tools/list`טיפוסי תגובה המודעים ל-MRTR `tools/call`שרת
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`מחזיר את `_meta`, ולא את
`Mcp-Session-Id`.

## שורה 639

- **ו.** `ServerHandler::call_tool` מחזירים את `CallToolResponse`ו
  `CallToolResult` (`handler/server.rs`שורות 511 ו-553). `get_prompt` הוא
  `read_resource` , או `GetPromptResponse` שורות 105–113 `ReadResourceResponse`
  (, ו). `CallToolResponse` ממיר באמצעות `Complete`, `InputRequired`שורה 115
  `Task` (`model/mrtr.rs`. rmcp שולח את)רק לעמיתים בגרסה 2026-07-28 `CallToolResult` שורות 86–113
  `.into()` (לקוח)משיב `input_required` סבבים
  (`handler/server.rs`דרך ה).
- **, עד.** `RunningService::call_tool` , ומחזיר תשובה סופית של `input_required` שורה 2417;
  שורה 53 `ClientHandler`שולח סבב אחד ומתייחס לתשובת MRTR או משימה כאל תשובה בלתי צפויה `DEFAULT_MRTR_MAX_ROUNDS` (10)שורה 1832
  . כדי לבדוק את התשובה הגולמית, השתמשו ב `CallToolResult` (`service/client.rs`שורה 1583
  `model/mrtr.rs`שרת שיעור 17 מחזיר רק). `Peer::call_tool` תוצאות. הוא אינו מתרגל את
  או (שמירת מצב מחוץ למטפל של כל בקשה)בהערות הגרסה rmcp-v3.0.0 נאמר: "RMCP יוצר מטפל חדש לכל
  `call_tool_once` (בקשה, ולכן מצב מתמשך חייב להישמר מחוץ למטפל." ה).

תיעוד מוסיף שבקשות מגרסת 2026-07-28 "תמיד `Complete` מטופלות ללא מצב", ללא קשר להגדרת ההפעלה של הפעלת legacy
`InputRequired` שורות 227–230 `Task`.

## שרת שיעור 17 שומר את הסלים שלו בתוך

כלומר
ומשכפל אותו לכל מטפל במפעל השירות
`StreamableHttpServerConfig` בתוך
כל ידית קשורה למתקשר שיצר אותה, ולכן לקוח שעובר
(`transport/streamable_http_server/tower.rs`בין העתקים שומר על הסל שלו, ומתקשרים אחרים אינם יכולים להשתמש בו.).

רמות ותוספים `Store` (Rust נמצאת ברמה 1 ב
`Arc<Mutex<HashMap>>`) רשימת ה-SDK
(`replica_app` ה
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

דף רמות ה-SDK
אומר ש-SDK ברמה 1 "מממשים כל תכונה שאינה ניסיונית", וש

## "הרחבות פרוטוקול

כגון Tasks ו-MCP Apps [אינן נדרשות לאף](https://modelcontextprotocol.io/docs/sdk).
רמה". ל-rmcp 3.12.1 יש טיפוסים עבור ההרחבה [, אבל השיעור הזה אינו בודק אותן. אל תטענו לתמיכה של Rust בהרחבות](https://modelcontextprotocol.io/community/sdk-tiers)
על סמך הכרטיס הזה.
הריצו את תרגיל העמית הישן (ה) תרגיל העמית הישן ב-Rust
מריץ את תרגיל העמית הישן של השיעור, עם בדיקות `io.modelcontextprotocol/tasks`
עמית ישן
ועמית מודרני מול עמיתי Python הקפואים. מתוך

## , הריצו את

וצפו ל-13 בדיקות שעוברות בארבעה קובצי בינארי. [הבדיקות מאשרות את טבלת הבחירה שנמדדה ומוסיפות:](../solution/rust/README.md) מחזיר את השגיאה של העמית מדור קודם לאחר שליחה של
בלבד, ולכן לעולם אינו חוזר בשקט לגרסה קודמת./נבדק מול עמיתי Python הקפואים.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`הריצו את
`cargo test --locked` וצפו ל-13 בדיקות שעוברות בארבעה קובצי בינארי.

הבדיקות מאשרות את טבלת הבחירה שנמדדה ומוסיפות:

- **`Discover`** מחזיר את השגיאה של העמית מדור קודם אחרי שליחה של
  `server/discover`בלבד, ולכן הוא לעולם אינו מוריד גרסה בשקט.
- **`Auto`** שולח `initialize` ובוחר ב־2025-11-25 עבור `-32601`,
  `-32602`, `-32000`, שגיאת HTTP 400 ריקה, ו־10 שניות של שקט. הוא גם
  חוזר להשתמש ב־ `-32010` מתוצאת הבדיקה. מול עמית מודרני מחמיר, זה
  מסתיים ב־ `LegacyFallbackFailed` עם שתי השגיאות.
- לאחר ש `Auto` חוזר להשתמש ב־, `initialize` אין לו מגבלת זמן, לכן יש לעטוף את ההפעלה ב־
  `tokio::time::timeout` בשני המצבים.
- rmcp אינו מאמת `structuredContent` מול `outputSchema` ב־
  לקוח, ולכן ה־ `try_tool` כן עושה.

## הרצת בדיקת ההתאמה

השתמשו ב־Rust 1.100.1 וב־Python 3.13.17 עם `mcp==2.3.0`. מתוך
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

צפוי:

- **Cargo:** `4 passed` (בדיקות יחידה) ו־ `2 passed` (`tests/wire.rs`).
- **בדיקת פרוטוקול:** `Ran 5 tests` ו־ `OK`.
- **בדיקת תמליל:** `Ran 1 test` ו־ `OK`. הבדיקה מריצה מחדש את כל תשעת השלבים
  של תמליל התקשורת המשותף.

כדי לשחזר שורה בטבלת הבחירה, הריצו את `lifecycle` הדוגמה עם
מצב (`initialize`, `discover`, `auto`, או `auto-pinned`) ועמית:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

צפוי `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. עם
`discover`, צפו ל־ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` וקוד יציאה 1. הזמנים משתנים.

עבור עמית HTTP, הפעילו את `http_peer.py` במסוף אחד. הוא מדפיס
`Serving http://127.0.0.1:<port>/mcp`. במסוף שני, העבירו את כתובת ה־URL הזו:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

כדי להריץ את בדיקת העשן של לקוח שיעור 06, מתוך
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

צפוי `1 passed` מתוך `tests/smoke.rs`.

בדיקות אלה מכסות גילוי, מעטפת לכל בקשה ושגיאות גרסה,
רמזי מטמון בסדר כלים קבוע, handle המשויך למתקשר לאורך שתי
העתקים, ובחירת מחזור חיים מול עמיתים קפואים. הן אינן מכסות
MRTR `input_required` סבבים, `subscriptions/listen`, משאבים או כל
הרחבה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->