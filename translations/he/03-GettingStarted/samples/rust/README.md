# דוגמת מחשבון ב-Rust

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הדוגמה האופציונלית הזו מלווה את [השרת הראשון שלך](../../01-first-server/README.md)
ומשתמשת ב-SDK הרשמי של Rust `rmcp` 3.12.1.

השתמשו ב-Rust 1.100.1 (מהדורת 2024).

## מה תלמדו

הפעילו מחשבון מקומי וזהו כיצד הוא מדווח על חלוקה לא חוקית.

## דרישות מוקדמות

עיינו בשיעור על השרת הראשון שלמעלה והשתמשו ב-Rust 1.100.1. גם Inspector
דורש Node.js.

הנה חלק המחשבון מתוך [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## התקנה

מתוך `03-GettingStarted/samples/rust`, הריצו:

```bash
cargo build --locked
```

## הרצה

```bash
cargo run --locked
```

השרת ממתין ללקוח בקלט הסטנדרטי ומשאיר את הפלט הסטנדרטי להודעות פרוטוקול.
Stdio הוא חיבור הקלט והפלט הסטנדרטיים שבו משתמש הלקוח.
הלקוחות כוללים את גרסת הפרוטוקול ואת יכולות הלקוח בכל בקשה,
ולכן אין צורך בלחיצת יד לאתחול. לקוח יכול לקרוא ל- `server/discover`
תחילה כדי ללמוד במה השרת תומך, או לשלוח בקשה רגילה כגון
`tools/list` תחילה; שתי האפשרויות תקינות.

## בדיקה

```bash
cargo test --locked
```

הבדיקות מכסות פעולות חשבון, חלוקה באפס, ולקוח רשמי של ה-SDK אשר
מגלה את השרת, מציג את הכלים בסדר דטרמיניסטי וקורא לכל כלי.
חלוקה באפס היא שגיאת כלי (`isError: true`), ולא תוצאת טקסט מוצלחת.

הכינו את ממשק שורת הפקודה Inspector 2.18.0, שנבנה מקוד המקור, באמצעות
[ההוראות לשרת הראשון](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
כדי לבדוק קריאה לכלי, הריצו במצב פרוטוקול מודרני:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ב-PowerShell, השתמשו ב- `$env:INSPECTOR_CLI` במקום `"$INSPECTOR_CLI"` ו-
החליפו את ה- `\` המסיים בסימן backtick.
תוצאת החיבור אמורה להכיל `5`.

## מה למדתם

חשפו כמה כלים מטיפוסים שונים באמצעות stdio ודווחו במפורש על שגיאות חישוב.

## בדקו את הבנתכם

מה קורה כשהמחלק הוא אפס? הכלי מחזיר תוצאת שגיאה.

## פתרון בעיות

אם בניית השרת נכשלת, בדקו ש-Rust ו-Cargo מותקנים וש
שהרצתם את פקודת הבנייה בתיקייה הזו.

## סיכום

השרת המקומי חושף כלי חשבון ודוחה חלוקה באפס.

## מה הלאה

המשיכו אל [הלקוח הראשון שלכם](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->