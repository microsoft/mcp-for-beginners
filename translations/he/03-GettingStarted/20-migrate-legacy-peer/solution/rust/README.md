# תרגול עמית ישן ב-Rust

> השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

פרויקט Cargo הזה מריץ את תרגיל העמית הישן של השיעור/עם עמית מודרני, באמצעות
ה-SDK הרשמי של Rust, `rmcp` גרסה 3.12.1. הבדיקות מפעילות את העמיתים הקפואים שנכתבו ב-Python מתוך
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), מתחברות בכל אחד ממצבי מחזור החיים של rmcp ומתעדות
כל הודעת JSON-RPC. הן מוכיחות איזו גרסה הופעלה, נכשלות במקרה של
הורדה שקטה לאחור, ומדווחות על תכונה שאינה נתמכת באופן שונה מכישלון.
קראו את [השיעור](../../README.md) ואת
[כרטיס המעבר ל-Rust](../../cards/rust.md) תחילה.

## דרישות קדם

- Rust 1.100.1 (מהדורה 2024, `rust-version = "1.100"`). הקרייט מקבע את
  `rmcp = "=3.12.1"`, והקובץ `Cargo.lock` נכלל במאגר, לכן הקפידו תמיד להעביר את
  `--locked`.
- Python 3.13 ב- `PATH` בתור `python`. העמיתים משתמשים בספרייה הסטנדרטית בלבד,
  כך שאין צורך להתקין דבר. כדי להשתמש במפרש אחר, הגדירו את משתנה `PYTHON`
  הסביבה לנתיב שלו.

בדיקות HTTP משתמשות בתעבורת reqwest של rmcp ללא TLS, כך שהבנייה אינה
זקוקה למהדר C. בערכת הכלים של Windows GNU, פעלו לפי ההנחיות של
[ערכת הכלים של Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
משיעור 17.

## הרצת הבדיקות

מתיקייה זו:

```powershell
cargo test --locked
```

צפו לארבע שורות תוצאה, אחת לכל קובץ בינארי של בדיקה:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` נמשכת כ-13 שניות, משום ש- `Auto` ממתין 10 שניות
לעמית שאינו מגיב לפני שהוא חוזר לגרסה הקודמת. כל הפעלה מתחילה תחת
מגבלת זמן, כך שעמית פגום יכשיל בדיקה במקום לתקוע אותה.

## מה יש בפרויקט

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) מכיל את פונקציות העזר. הן משקפות את
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` עוטף כל תעבורת לקוח של rmcp וכותב כל הודעה אל
    `Trace`, באותו `{"dir", "message"}` מבנה כמו עקבות ה-Python.
  - `connect` קוראת ל- `serve_with_lifecycle` בתוך `tokio::time::timeout`.
  - `refuse_downgrade` נכשלת אלא אם rmcp בחר ב-2026-07-28.
  - `prove_revision` וגם `require_modern` קובעות מתוך העקבה בלבד איזו
    גרסה הופעלה.
  - `try_tool` וגם `try_resources` מחזירות `ok`, `unsupported`, או `failed`.
  - `check_output` בודקת `structuredContent` מול ה-
    `outputSchema`של הכלי. היא מכסה את `type`, `properties`, `required`, וכן את `items`,
    שמספיק לשיעור הזה על כלים. בסביבת ייצור, השתמשו במאמת מלא של JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) מכסה את האופן שבו `Discover` בוחרים גרסה. `Auto`
  מכסה תשובות של Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) מכסה תוצאות של תכונות שאינן נתמכות ושל כישלונות
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) וכן את סכמת הפלט.
  העמיתים הם:

העמיתים הם:

| עמית | התנהגות |
| --- | --- |
| `auth_error_peer.py` עם `WEATHER_TOKEN=let-me-in` | שרת קפדני של 2026-07-28. הוא מסרב ל- `initialize` עם `-32022`. ללא האסימון, `get_forecast` מחזיר `-32010`. |
| `legacy_peer.py --discover-error <reply>` | שרת קפוא של 2025-11-25 עם יכולת ה- `tools` בלבד. `<reply>` קובע כיצד הוא משיב `server/discover`. |
| `broken_peer.py --mode silent` | קורא בקשות ואינו משיב לעולם. |
| `http_peer.py --discover-status <status>` | שרת Streamable HTTP קפוא של 2025-11-25, המשיב ל- `server/discover` עם `<status>`. |

## מה כל בדיקה מוכיחה

| בדיקה | מה היא מוכיחה | כלל המפרט |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` בוחר ב-2026-07-28. התעבורה היא `server/discover`, `tools/list`, `tools/call`, ללא `initialize`. `get_forecast` מחזיר `structuredContent` שתואמת ל- `outputSchema`, ו- `require_modern` מקבל את העקבה. | לקוח התומך בשתי התקופות "**אמור** לבדוק באמצעות `server/discover` לפני שליחת כל בקשה אחרת" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | מול `-32601`, `-32602`, ו- `-32000`, `Discover` מחזיר את השגיאה של העמית לאחר שליחת `server/discover`. `Auto` בלבד `initialize` שולח בקשת `refuse_downgrade` ותופס אותה. תוצאת `{}` עוצרת את שני המצבים עם `ExpectedInitResult`. מול העמית המודרני, `Auto` בוחר גם הוא ב-2026-07-28. | "המעבר לגרסה קודמת **אסור** שיתבסס על קוד שגיאה מסוים אחד" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). לקוח שתומך רק בגרסה מודרנית נכשל מול שרת ישן: "ב-stdio, לקוחות **אמורים** לשלוח תחילה `server/discover` כדי להיכשל באופן דטרמיניסטי; לאחר מכן הלקוח מציג למשתמש שגיאה שמאפשרת לו לפעול" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | ללא `legacy_version`, מנגנון החזרה לגרסה קודמת `initialize` מבקש את 2026-07-28, ה- `ClientConfig` . העמית הישן עדיין משיב עם 2025-11-25. | התנהגות ה-SDK. ראו את [הכרטיס](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | שומר הסף של העקבות דוחה עקבת 2025-11-25, אף שקריאת הכלי הצליחה. קריאת `Discover` שנכשלה משאירה עקבה שלא הוכחה, וגם אותה שומר הסף דוחה. | אותו כלל versioning: הציגו שגיאה שמאפשרת לפעול, ואל תמשיכו לפעול בשקט. |
| `silent_peers_are_bounded` | `Auto` חוזר לגרסה קודמת לאחר 10 שניות של שתיקה. `Discover` לעולם אינו חוזר מעצמו, ולכן מגבלת הזמן של הקורא (3 שניות כאן) עוצרת אותו. לאחר ש- `Auto` חוזר לגרסה קודמת, הוא ממתין ל- `initialize` ללא מגבלת זמן משלו, ולכן עמית שאינו מגיב נעצר רק על ידי מגבלת הזמן של הקורא (13 שניות כאן). | עמית ש"אינו מגיב בתוך פרק זמן סביר" הוא עמית ישן ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | תגובת 401 או 403 ב- `server/discover` עוצרת את שני המצבים, עם אתגר ה- `WWW-Authenticate` מאת `auth_challenge()`. אף אחד מהם אינו שולח `initialize`. | 401 ו-403 נובעות מ- [הרשאה](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ולא מ-versioning, ולכן הן אינן מעידות על תקופה (מדיניות השיעור). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ממיר תגובת 400 ריקה ל- `-32600`. `Discover` מחזיר אותה; `Auto` חוזר לגרסה 2025-11-25. | לקוח התומך בשתי התקופות "**רשאי** לזהות באיזו תקופה תומך השרת באמצעות ניסיון לשלוח תחילה בקשה מודרנית. ב- `400 Bad Request`, הלקוח **אמור** לבדוק את גוף התגובה לפני החזרה לגרסה קודמת" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | לעמית הישן אין את היכולת `resources` ואין לו את הכלי `get_alerts` . שניהם `unsupported`, והתעבורה אינה כוללת `resources/list` ויש בה רק `tools/call`, עבור `get_forecast`. | שני הצדדים **חייבים** "להשתמש רק ביכולות שנוהל עבורן משא ומתן בהצלחה" ([מחזור החיים של 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | ללא האסימון, `get_forecast` מחזיר `-32010`. התוצאה היא `failed`, הלקוח נשאר ב-2026-07-28, ושום דבר אינו שולח `initialize`, בשני המצבים. | רק הבדיקה קובעת את התקופה. קריאה שנכשלה אינה מספקת מידע לקביעה (מדיניות השיעור). |
| `a_guarded_discover_fails_both_modes` | כאשר העמית מסרב ל- `server/discover` עם `-32010`, `Discover` מחזיר `-32010`. `Auto` מתייחס אליו כאל עמית ישן, שולח `initialize`ומחזיר `LegacyFallbackFailed` עם `-32010` ותגובת העמית הקפדני `-32022`. | כל דבר מלבד שגיאה מודרנית מזוהה "מזהה שרת ישן" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). מדיניות השיעור אינה חוזרת לגרסה קודמת בעקבות שגיאת הרשאה; ב-Rust, השתמשו ב- `Discover` לשם כך. |
| `output_that_breaks_the_schema_is_a_failure` | עם `--bad-output`, ה- `call_tool` של rmcp מחזיר את ה- `structuredContent` השגוי כהצלחה. `try_tool` מדווח על `failed`, בשתי התקופות. | "שרתים **חייבים** לספק תוצאות מובְנות שתואמות לסכמה הזאת. לקוחות **אמורים** לאמת תוצאות מובְנות מול הסכמה הזאת" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

שתי בדיקות היחידה ב- `src/lib.rs` בודקות `check_output` וגם ש-
`prove_revision` מסמן בקשה ללא גרסת 2026-07-28 `_meta` .

## מה rmcp עושה ומה אינו עושה

התנהגויות אלה נצפו ב-rmcp 3.12.1. שורות המקור נמצאות ב-
[כרטיס המעבר ל-Rust](../../cards/rust.md).

- `Discover` לעולם אינו חוזר לגרסה קודמת. הוא מחזיר את השגיאה של העמית, ואין לו
  מגבלת זמן משלו.
- `Auto` חוזר לגרסה קודמת בעקבות כל שגיאת JSON-RPC בבדיקה, למעט השגיאות המודרניות
  האלה `-32022`, `-32021`, וכן `-32020`. הבדיקות מדגימות זאת עבור `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), וכן עבור `-32010`. הוא גם חוזר לגרסה קודמת לאחר
  10 שניות של שתיקה. אי אפשר להגדיר את פרק הזמן הזה.
- לאחר ש- `Auto` חוזר לגרסה קודמת, לבקשת ה- `initialize` אין מגבלת זמן. עטפו את
  ההפעלה ב- `tokio::time::timeout` בשני המצבים.
- הצלחה שאינה `DiscoverResult`, למשל `{}`, עוצרת את שני המצבים
  עם `ExpectedInitResult`. טבלת ה-stdio של השיעור מגדירה את התשובה הזאת כעמית
  ישן, ולכן `Auto` אינו חוזר לגרסה קודמת במקום שבו השיעור מתיר זאת.
- מעל HTTP, תגובת 401 או 403 נשארת שגיאת תעבורה, ולכן `Auto` אינו
  מוריד גרסה. `auth_challenge()` מחזיר את ערך ה- `WWW-Authenticate` בשני המקרים,
  אבל `is_authorization_required()` מתקיים `true` רק עבור 401.
- rmcp אינו בודק את `structuredContent` מול `outputSchema` אצל ה-
  לקוח. אמתו אותה בעצמכם, כפי ש- `try_tool` עושה.

## לא אומת

- **פלטפורמות אחרות.** הרצנו את הבדיקות רק ב-Windows עם ערכת הכלים של
  `x86_64-pc-windows-gnu` . לא הורצו בניות עבור Linux, macOS או MSVC
  .
- **עיצוב ובדיקות lint.** `rustfmt` ו- `clippy` לא הותקנו בערכת הכלים של
  האימות, ולכן `cargo fmt --check` ו- `cargo clippy` לא
  הורצו.
- **לא נכלל בכיסוי.** הבדיקות אינן בודקות `-32022` ניסיון חוזר,
  `-32020` או `-32021` בבדיקה, סבבי MRTR `input_required` , או את ההרחבה
  Tasks. אף עמית קפוא בשיעור הזה אינו מפיק את התשובות האלה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->