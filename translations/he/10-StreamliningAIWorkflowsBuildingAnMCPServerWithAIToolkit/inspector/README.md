# בדיקת שרתי סדנת העבודה

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector הוא לקוח אופציונלי להצגה ולקריאה של
היכולות של שרת. השתמשו בו עם [מעבדות 2–4](../README.md#learning-path) לאחר
התקנת סביבת Python של המודול. דרושים לכם Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git וגישה למאגר המקור ול-npm.
השאירו את Inspector מחוץ לתלויות זמן הריצה של שרתי Python.
בהליך הזה משתמשים במקור הרשמי במהדורה הקבועה והבלתי ניתנת לשינוי
`20660ba5501e9a2637f46301782fdb4c595cad7e`, המתויגת `2.18.0`.

בניית המקור הזאת מונעת תלות בזמינות של חבילת Inspector התואמת במאגר. אם בדיקת התלויות או ההתקנה נכשלת, פתרו את הבעיה
לפני שתמשיכו, במקום להחליף את Inspector בגרסה ישנה יותר.
בעיה לפני שתמשיכו, במקום להחליף את Inspector בגרסה ישנה יותר.

## בנו את ה-CLI הרשמי

הריצו מתוך הספרייה Module 10 ב-PowerShell. אם נתיב העותק המקומי שלכם ב-Windows
מתקרב למגבלת אורך הנתיב המרבית, השתמשו במקום זאת בנתיב קצר לעותק המקומי:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

צפו ל `2.18.0`. מהדורת המקור נותרת קבועה. עקיפות התלויות המקומיות המפורשות משמרות את הנעילה של הסדנה למקור הרשמי והבלתי ניתן לשינוי של cross-spawn
7.1.1 ואת הנעילה של shell-quote, ומעדכנות את minimatch. עדכון הנעילה המצומצם
רושם את שלמות הארטיפקטים לפני
רושם את שלמות הארטיפקטים לפני `npm ci`; השאירו את
קובץ הנעילה המקומי שנוצר. ההתקנות מדלגות על סקריפטים של מחזור החיים; הבנייה היא שלב מפורש שנבדק. אל תריצו
שלב מפורש שנבדק. אל תריצו `npm audit fix` ואל תרככו את בדיקות השלמות
כדי לגרום להגדרה להצליח. אם הביקורת נכשלת או אינה זמינה, יש לבדוק את הבעיה ולא לטעון שהתוצאה נקייה.
אם אי אפשר להגיע למאגר הרשמי, השתמשו במאגר npm מאושר.
אם אי אפשר להגיע אליו.

## התנסות בכל שלוש המעבדות באמצעות stdio

הגדירו את `$python` בתור [סביבת אימות המודול](../README.md#install-and-test-the-complete-module).
הריצו מתוך Module 10, ולא מתוך ספריית `inspector` התיעוד הזאת:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

העידן המודרני משתמש ב- `server/discover`, ולא ב- `initialize`. צפו שתוצאת הדפדפן
תכלול את `MCP browser lesson`, ושתוצאת מזג האוויר תציין
מזג אוויר סינתטי בסיאטל. Inspector מנרמל תוצאות CLI ועשוי להשמיט את מעטפת ההודעה של פרוטוקול התקשורת, שבה נמצא השדה
`resultType: "complete"`; הבדיקות של ה-SDK האמיתי מאמתות את השדה הגולמי הזה. דוגמת
Git/העורך
מציגה בכוונה כלים בלי לאפשר תופעות לוואי. הבדיקות ה
[המבודדות](../lab4/code/github_mcp_server/README.md#debug-and-test)
מתנסות בשכפול בפועל של קובץ דוגמה זמני ולוכדות את הפעלת העורך.

## התנסות ב-Streamable HTTP

הפעילו שרת אחד בכל פעם באמצעות הפקודה המתועדת שלו. `http` במסוף אחר, חזרו ל-Module 10 והגדירו
את `$inspector` ואת `$modern` שוב, ואז
הריצו:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

חזרו על הפעולה עבור שרתי הדפדפן, מזג האוויר ועורך/Git. עצרו כל מאזין
לפני שתשתמשו שוב ביציאה שלו. בדקו את כותרות הניתוב ואת המטא-נתונים בבדיקות ה-HTTP של
[ה-SDK האמיתי](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); תגובת HTTP 200 כשלעצמה
אינה מוכיחה עמידה בדרישות הפרוטוקול.

## ממשק משתמש אופציונלי לאינטרנט וניפוי שגיאות חזותי

הבנייה של CLI בלבד שלמעלה אינה כוללת את ממשק המשתמש לאינטרנט או את המשגר. כדי לבנות אותם
מאותו מקור שאומת, התקינו את תתי-הפרויקטים שלהם והריצו את סקריפטי הבנייה של הפרויקט במעלה הזרם:
מאותו מקור שאומת, התקינו את תתי-הפרויקטים שלהם והריצו את סקריפטי הבנייה של הפרויקט במעלה הזרם:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

פתחו את כתובת ה-URL המקומית המלאה שהודפסה על ידי Inspector, כולל כל אסימון. שמרו את
האסימון ואת שרת ה-proxy בסוד, התחברו לנקודת הקצה של loopback, הציגו את היכולות והפעילו את כלי הדוגמה. אל תשביתו את
נקודת הקצה, הציגו את היכולות והפעילו את כלי הדוגמה. אל תשביתו את
האימות של Inspector ואל תחשפו את שרת ה-proxy לציבור.

עקיפות האינטרנט אינן תלויות בעקיפות שבשורש, מפני ש-npm מתייחס
לספרייה הזאת כאל פרויקט נפרד. אם ממשק המשתמש האופציונלי אינו זמין, השתמשו
בפקודות ה-CLI שלמעלה. עצרו את המשגר ואת השרת כשתסיימו.

## פתרון בעיות

- אם מהדורת המקור שונה, עצרו ובדקו את התג ואת מקור הרשת.
- אם התקנה או ביקורת נכשלת, בדקו את התלות או את שגיאת המאגר
  שדווחה; אל תעקפו את הבדיקות.
- אם הלקוח אינו מצליח להתחבר באמצעות HTTP, ודאו שהשרת פועל בכתובת ה-URL
  המוצגת ושאין תהליך אחר שמשתמש ביציאה.

חזרו אל [מעבדה 2](../lab2/README.md), [מעבדה 3](../lab3/README.md), או אל
[מעבדה 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->