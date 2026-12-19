# שרת Rust ראשון

השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הדוגמה הזו משתמשת ב-SDK הרשמי של Rust `rmcp` 3.12.1.

הפעילו שרת Rust מקומי שחושף כלי לחיבור.

## מה תלמדו

להפעיל את השרת באמצעות stdio ולבדוק את הכלי שלו.

## דרישות מוקדמות

השתמשו ב-Rust 1.100.1 (מהדורת 2024); ראו את [rustup](https://rustup.rs/). ה-Inspector
הפקודות דורשות גם את [Node.js](https://nodejs.org/).
הריצו את הפקודות הבאות מתוך הספרייה הזו.
עיינו בשיעור [השרת הראשון](../../README.md).

## -1- התקינו את התלויות ובנו את הפרויקט

```bash
cargo build --locked
```

## -2- הריצו את הדוגמה

```bash
cargo run --locked
```

השרת משתמש בתעבורת stdio וממתין ללקוח בקלט stdin. ייתכן ש-Cargo
יציג מידע על הבנייה. לחצו על `Ctrl+C` כדי לעצור אותו.

## -3- בדקו את הדוגמה

הריצו את בדיקות החשבון, לקוח ה-SDK הרשמי ובדיקות הפרוטוקול הגולמיות:

```bash
cargo test --locked
```

הלקוח משתמש ב- `server/discover`, ואז שולח את הגרסה ואת היכולות בכל
בקשה `_meta`. אין צורך בלחיצת יד לאתחול. הבדיקות גם בודקות את
`resultType`, רמזים לשמירה במטמון ברשימה ודחייה של גרסת פרוטוקול שאינה נתמכת.

### הכינו את MCP Inspector 2.18.0

הפקודות שלהלן משתמשות ב-CLI שנבנה מתוך
[קוד המקור הרשמי של Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
אם חבילת npm המתאימה אינה זמינה במאגר שלכם, בנו אותה מקוד המקור.
בספריית כלים נפרדת, הריצו:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

ב-PowerShell, השתמשו ב- [מדריך הבנייה מקוד המקור](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
ואז הגדירו את `$env:INSPECTOR_CLI = $inspector`. השתמשו ב- `$env:INSPECTOR_CLI` במקום
של `"$INSPECTOR_CLI"` שבהמשך, והחליפו כל `\` בסוף שורה בסימן backtick.
חזרו לספריית הדוגמה של Rust לפני הרצת פקודות Inspector.
Inspector מסנן את סביבת השרת. עבור התקנת Rust המוגבלת להפעלה הנוכחית, העבירו
את `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, ואת
`CARGO_TARGET_DIR` במפורש באמצעות אפשרויות `-e KEY=VALUE` חוזרות לפני `--`.

Inspector מפעיל עותק משלו של השרת, לכן אין צורך להשאיר את השרת
משלב 2 פועל.

כדי להציג את רשימת הכלים, הריצו:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

אתם אמורים לראות את הכלי `add` עם הפרמטרים מסוג `a` ו- `b` מספר.

כדי להפעיל את הכלי, הריצו:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

תוכן הכלי שהוחזר אמור לכלול את `3` ולהצביע על כך שלא אירעה שגיאת כלי.

Inspector מציג את תוכן הכלי, ולא את מעטפת התעבורה המלאה. בדיקות הפרוטוקול הגולמיות
מוודאות בנפרד את `resultType: "complete"`. האפשרות
`--protocol-era modern` בוחרת בפרוטוקול המבוסס על גילוי.

## מה למדתם

לחשוף כלי מחשבון מטופס באמצעות stdio ולגלות אותו בעזרת בקשת MCP
עצמאית.

## פתרון בעיות

אם Inspector אינו מצליח להפעיל את השרת, בדקו ש-Rust ו-Cargo מותקנים
וש- `cargo build --locked` פועלת בהצלחה בספרייה הזו.

## בדקו את הבנתכם

האם Inspector צריך שהשרת משלב 2 ימשיך לפעול? לא. פקודות ה-Inspector שמוצגות
מפעילות שרת משלהן.

## סיכום

Inspector מפעיל את השרת וקורא לכלי החיבור שלו באמצעות stdio.

## מה הלאה

המשיכו אל [הלקוח הראשון שלכם](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->