# ליבה חסרת מצב ב-Rust

> השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על גילוי, מטא-נתונים לכל קריאה, מזהים מפורשים והרשאה
בין עותקים באמצעות ה-SDK הרשמי של Rust (`rmcp`). קראו את ה-
[השיעור ואת האזהרה לגבי זהות מקומית בלבד](../../README.md) לפני הפעלת מצב HTTP
. למימוש הזה יש אותם כלים, אותה התנהגות בפרוטוקול ואותן בדיקות כמו למימושי Python,
TypeScript ו-C# הפתרונות.

## דרישות מקדימות והגדרה

השתמשו ב-Rust 1.100.1 (מהדורת 2024, `rust-version = "1.100"`). ה-crate מקבע את
`rmcp = "=3.12.1"`; `Cargo.lock` נשמר במאגר, לכן העבירו תמיד את `--locked`. ב-
ספרייה הזאת:

```powershell
cargo build --locked
```

בנו לפני הפעלת הלקוח: הוא מפעיל את הקובץ הבינארי מהספרייה האחות `server` מתוך
אותה `target` תיקייה. Python 3.13.17 עם `mcp==2.3.0` נדרש רק עבור
בדיקות הפרוטוקול המשותפות ב- [אימות](#verify).

## הפעלה

```powershell
cargo run --locked --quiet --bin client
```

פלט צפוי:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

עבור HTTP, השאירו את השרת פועל. הוא מדפיס
`{"url":"http://127.0.0.1:8017/mcp"}`; העבירו את `--port 0` כדי להשתמש ביציאה זמנית.

```powershell
cargo run --locked --quiet --bin server -- --http
```

בחלון מסוף אחר:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

צפו לאותן שורות, פרט לכך ש- `Created on A; continued on B` (הסדר יכול להיות
הפוך). עצרו את השרת באמצעות Ctrl+C.

## אימות

הפעילו את הפקודות האלה מהתיקייה הזאת לאחר `cargo build --locked`. ב-macOS או Linux,
השתמשו ב- `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

צפו ל- `4 passed` (יחידה) ו- `2 passed` (`tests/wire.rs`) מ-Cargo, חמש
בדיקות פרוטוקול שעברו, בדיקת תמליל אחת שעברה, (תשעה שלבים בפרוטוקול), ושני
כלים שמופיעים ברשימה. ה- `tools/call` תוצאה מכילה `basket_id` ו-
`"replica": "stdio"`.

הפנו את מערכי הבדיקות של Python לקובץ הבינארי שנבנה, ולא אל `cargo run`. כל מערך בדיקות
ממתין 15 שניות לכל תשובה, והידור קר `cargo run` נחשב בתוך
זמן ההמתנה הזה.

## מה rmcp עושה ומה אינו עושה כאן

rmcp 3.12.1 מספק, ללא קוד נוסף בדוגמה הזאת:

- `server/discover` ובדיקות לכל בקשה. גרסה שאינה נתמכת `_meta` מחזירה
  ; מטא-נתונים חסרים מחזירים `-32022`, שדות רמז למטמון, ו- `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`אימות כותרות `Mcp-Method`/`Mcp-Name`
  מחזור החיים של הלקוח, מטא-נתונים לכל בקשה, סבבי MRTR ב- (`-32020`).
- , וכותרות HTTP סטנדרטיות.
  `RunningService::call_tool`לולאת חזרה
- ובדיקות; רק `Host` ו- `Origin` מקורות `localhost` ו- `127.0.0.1` מקורות
  המשתמשים ב-HTTP מתקבלים.

הדוגמה הזאת מממשת:

- **סדר הכלים.** `ToolRouter::list_all()` ממיין כלים לפי שם
  (`handler/server/router/tool.rs`), ולכן `list_tools` נכתב ידנית כדי להשאיר את
  `create_basket` לפני `add_document`. הוא מגדיר `ttlMs: 0` ו-
  `cacheScope: "private"`.
- **הבדיקה המכוונת `1900-01-01` הגישוש.** ב-STDIO, הלקוח מחליף את
  `_meta` עבור בקשה אחת ל- `PeerRequestOptions::with_meta`. ב-HTTP, הוא
  שולח POST גולמי: תעבורת ה-SDK מוסיפה `Mcp-Method` רק עבור
  2026-07-28 ואילך (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **זהות, עותקים ושער.** תוכנת התווך של axum אוכפת את
  אסימוני ההדרכה ומקבלת רק מקורות loopback. rmcp מעתיק את בקשת ה-HTTP
  `Parts` לתוך הקשר הבקשה, וכך המטפל קורא את זהות הפונה.
  שני העותקים ושער חלוקת העומס לסירוגין ממומשים ב-axum, לא ב-rmcp.
- **מזהים.** המאגר, המזהים האקראיים בני 24 הבתים, תפוגה לאחר חמש דקות, ומגבלת
  100 הסלים נמצאים ב- `Store`, ומשותפים באמצעות `Arc`.

הדוגמה הזאת אינה חושפת משאבים, ולכן אינה בודקת אם `resources/read`
מחזיר `-32602` כאשר משאב חסר. היא גם אינה מתרגלת תוצאות MRTR,
`input_required` או `subscriptions/listen`, או את הרחבת Tasks. ל-rmcp
יש טיפוסים עבור כולם, אבל השיעור הזה אינו מאמת אותם.

### הערות על ערכת הכלים של Windows GNU

אימתנו באמצעות `x86_64-pc-windows-gnu`, מכיוון שערכת הכלים של MSVC דורשת את
Visual Studio Build Tools. עם ערכת הכלים של GNU:

- התלות `windows-link` דורשת `dlltool`, שדורש אסמבלר
  (`as.exe`) שערכת הכלים של Rust GNU אינה מספקת. ה-
  `dlltool` מופעל `as` מהתיקייה שלו, ולא מתוך `PATH`, לכן העתיקו MinGW-w64
  binutils `as.exe` (ואת קובצי ה-DLL שלצדו) אל
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. ניסיון נוסף
  שבו הוצב `as.exe` רק ב- `PATH` נכשל עם `CreateProcess`.
- MinGW `dlltool` נכשל עבור נתיבים שאורכם עולה על 260 תווים. אם הבנייה
  מדווחת על `Can't open def file`, הגדירו `CARGO_TARGET_DIR`קצר, כגון
  `C:\t`. הקבצים הבינאריים יישמרו שם במקום ב- `target\debug`.

השלבים האלה חלים רק על ערכת הכלים של Windows GNU. לא הרצנו בנייה ב-Linux, macOS או MSVC
עבור הדוגמה הזאת.

## הבדלי ההסבה

אלה השינויים משרת ולקוח rmcp 2.x מתקופת 2025-11-25 למימוש הזה,
מ-2026-07-28. rmcp 3.0.0 הייתה הגרסה הראשונה שתמכה ב-2026-07-28.

- **הפעלת הלקוח.** ב-rmcp 2.x, `client_config.serve(transport)` מפעיל
  `initialize`, ואז `notifications/initialized`. הלקוח הזה קורא ל-
  `serve_with_lifecycle` עם
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  הוא שולח `server/discover` ובוחר את הגרסה המועדפת הראשונה שה-
  שרת מציג ברשימה.
- **לחיצת יד.** משא ומתן על הפעלה מסוג 2025-11-25 מתבצע פעם אחת. ל-2026-07-28 אין
  לחיצת יד. השרת הזה מציג ברשימה רק את 2026-07-28, לכן rmcp דוחה
  `initialize` עם `-32022`.
- **מטא-נתונים של בקשה.** ב-2025-11-25, ההפעלה נושאת את הגרסה ואת
  היכולות. כעת כל בקשה נושאת `_meta` את גרסת הפרוטוקול,
  פרטי הלקוח ויכולות הלקוח. השרת דוחה
  גרסה (`-32022`) שאינה נתמכת או שדות חסרים (`-32602`).
- **HTTP.** שרתי 2025-11-25 משתמשים ב- `Mcp-Session-Id`, בזרם GET וב-
  `with_stateful_mode`. השרת הזה אינו שולח כותרת הפעלה. הוא משתמש ב-
  `with_legacy_session_mode(false)` (ששמו שונה מ- `with_stateful_mode`) ו-
  `with_stateless_protocol_metadata_required(true)`.
- **מצב השרת.** מצב המטפל היה נשמר למשך הפעלה. ב-HTTP, rmcp
  יוצר כעת מטפל חדש לכל בקשה, ולכן מאגר הסלים נמצא מחוץ
  לו.
- **תוצאות כלים.** `call_tool` היו מוחזרות `CallToolResult`. כעת הוא
  מחזיר את התוצאה המותאמת ל-MRTR `CallToolResponse`; `.into()` ממיר
  `CallToolResult`.
- **מדיניות גרסאות.** בעבר הגרסה הייתה משתמעת. כעת
  `supported_protocol_versions()` ו- `get_info().with_protocol_version(...)`
  מציינים את 2026-07-28. הלקוח משתמש ב- `Discover`, ולא ב- `Auto`, לכן עמית מדור קודם
  נחשב לשגיאה, ולא להורדת גרסה שקטה.

למידע על האופן שבו `Discover` ו- `Auto` בוחרים פרוטוקול, ראו את
[כרטיס ההסבה של Rust](../../../20-migrate-legacy-peer/cards/rust.md). כדי
להשוות בעצמכם בין המצבים, הריצו את ה- `lifecycle` דוגמה מול עמית:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

צפו ל- `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. ה-
מצבים הם `initialize`, `discover`, `auto`, ו- `auto-pinned`. עבור עמית HTTP,
העבירו את `http <url>` במקום פקודה.

מקורות:

- [הערות הגרסה של rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ו- [מדריך ההסבה ל-RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [הגרסה rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  וה- [יומן השינויים שלה](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- יומן השינויים של המפרט [יומן השינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [מחזור החיים](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ו- [תעבורת Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->