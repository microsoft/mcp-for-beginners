# ראיות אימות של מודול 07

**נבדק:** 2026-12-03. **היקף:** קובץ המקור באנגלית ודוגמת Python המקומית החדשה
רק תחת `07-LessonsfromEarlyAdoption` בלבד. רשומה זו אינה מאשרת
מודולים אחרים, עותקים מתורגמים, שרתים חיצוניים או פריסות ייצור.

## תוצאה

שרת Python החלופי והלקוח פועלים מול
`mcp==2.3.0` החבילה הרשמית. **תשעה מבחני אינטגרציה עברו** לאחר שחזור התלויות הישירות המקובעות לסביבה נקייה. הם בוחנים
תהליכי משנה אמיתיים באמצעות stdio ובקשות גולמיות מודרניות, ולא SDK מדומה.
שלושת התרחישים העסקיים הם להמחשה. תוצאות לקוחות והבטחות תאימות שיוחסו בעבר

לא נתמכו בראיות במאמרים, ולכן הוסרו. תוצאות אמיתיות של לקוחות נותרות
לא מאומתות
ראיות לממצאים ולתחליפים **לא מאומת**.

## הראיות לממצאים ולתחליפים

הקישורים למקורות המקוריים שלהלן מקובעים לקו הבסיס שנבדק,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ולא לענף שמתעדכן ללא הרף.

| ממצא | ראיות מקוריות | פתרון וראיות |
| --- | --- | --- |
| 07-01: משתמשים מאמצים לכאורה ותוצאות מספריות ללא מקור | [תוצאת התמיכה](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) טוענת להפחתה של 30% בעלויות ולשיפור של 45% בעקביות; [תוצאת הכספים](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) טוענת לפריסות מהירות יותר ב-40%. הנתונים האלה אינם מלווים במחקר, בייחוס ללקוח, במערך נתונים או בשיטת מדידה. | **לא מאומת**, אינן תוצאות שנמדדו. [README.md](README.md) מזהה כעת את התרחישים המומצאים, משמר את הלקחים התחומיים שלהם ומפרט כיצד ניתן למדוד תוצאות. לא נטענות נתוני ביצועים חלופיים. |
| 07-02: קטע Python אינו דוגמה ניתנת להרצה של ה-SDK הרשמי | [הייבואים והמטפלים המקוריים](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) משתמשים ב- `modelcontextprotocol.create_server`, `ServerConfig`, ובמטפלי יישום שלא הוגדרו. בסביבת ה-SDK הרשמית הנקייה, `find_spec("modelcontextprotocol")` הוחזר `None`; `mcp.server.mcpserver.MCPServer` ייבא בהצלחה. | הוחלפו ב- [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) וב- [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), המבוססים על [דוגמת הרישום הרשמית](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), בתוספת מבחני stdio אמיתיים. |
| 07-03: קטע שירותי הבריאות והצהרת התאימות אינם מבוססים על מימוש שניתן להרצה | [קטע C המקורי# הקטע](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) משתמש ב- `MCPHostClient`, `EncryptionLevel.Medical`, וב- `HIPAACompliantAuthProvider` ללא חבילת/מימוש פרויקט, ואז טוען לתאימות מלאה ל-HIPAA. | הוחלף בכלי עזר שהורץ עבור נתוני ייחוס סינתטיים בתחום הבריאות. התועלת הקלינית והתאימות נותרות **לא מאומתות**; לא נערכה הערכה קלינית או משפטית. לא נטען שהקטע שהוסר עבר הידור. |
| 07-04: קטע הכספים חסר מימוש שניתן להרצה | [קטע Java המקורי](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) מפנה ל- `org.mcp`, `SOCCompliantAccessControl`, ולספקים ייעודיים ליישום, ללא קוד מקור או מניפסט בנייה. | הוחלף בחשבון עשרוני מוגבל באמצעות MCP. המבחנים מכסים תוצאה ידועה, אפס/הסתברויות מלאות והתאוששות, חשיפה מרבית, עיגול לחצי סנט וקלט לא חוקי. הידור Java של הקטע הישן הוא **לא מאומת**; לא היה במודול הזה פרויקט Java שלם. |
| 07-05: דוגמאות Playwright ו-Azure ששוחזרו אינן מימושים בני-הרצה של המפרסמים | [קוד הדפדפן המקורי](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) משתמש ב- `createServer` מתוך `modelcontextprotocol`; [מקטע Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) מציג אירוח מנוהל ו- `mcp.microsoft.com/v1` משאב מותאם אישית ללא מימוש. | הוחלפו בקישורים למקורות המפרסמים ובגבולות ניסוי קונקרטיים. מקור [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) מזהה את החבילה האמיתית שלו. מקור [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) מבחין בין כלי שירות לאירוח מרוחק. אף אחד מהמימושים החיצוניים לא הורץ. |
| 07-06: הוראות ההתקנה כוללות חבילות לא תואמות והנחיות מיושנות למארח | [המדריך המקורי של הספק](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) מפנה את תצורת VS Code אל `settings.json`; בשורות 278, 319 ו-338 מוטמעים שמות חבילות ישנים של MarkItDown, Playwright ו-Dev Box. | [המדריך המתוקן](microsoft-mcp-servers.md) מקשר להנחיות עדכניות למארחים ולראיות מקובעות של המפרסמים. הזהויות המתועדות הנכונות הן Python `markitdown-mcp`, npm `@playwright/mcp`, ואלה הרשומים בספריית `@microsoft/devbox-mcp`. ההתקנה נותרת **לא מאומתת**; פקודות התקנה בלחיצה אחת שאינן מקובעות הוסרו במקום להחליפן בשקט. |
| 07-07: פקודת Foundry הישנה אינה הנחיה עדכנית לשירות | [הגדרת Foundry המקורית](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) מתקינה את המימוש הניסיוני המבוסס על Git. | הודעת [המפרסם](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) מסמנת במפורש שהמידע הזה מיושן ומפנה לתצוגה מקדימה מרוחקת. המדריך משמר כעת את ההבחנה הזאת. זמינות התצוגה המקדימה ותמיכת הפרוטוקול נותרות **לא מאומתות**. |
| 07-08: תיאורים של שרתים חיצוניים מגזימים בתאימות ובתוצאות | [הסקירה המקורית](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) טוענת להשפעה בעולם האמיתי ללא מדידות; [אנקדוטה על הדפדפן](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) טוענת שבדיקה שנוצרה עברה בהרצה הראשונה, ללא תוצר שניתן להרצה. | לכל אינטגרציה חיצונית יש כעת גבול מפורש של **לא מאומת** ביצוע/פרוטוקול. תיאורי מקורות אינם תוצאות גילוי, אישורי אבטחה או ראיות לפריון שנמדד. הייחוס הלא זמין לבלוג SQL והאנקדוטות הלא מבוססות הוסרו. |

אלה ממצאים הנוגעים לתיעוד וליכולת לשחזר דוגמאות. רשומה זו
אינה מפרסמת מידע פרטי על פגיעויות ואינה טוענת שבוצעה הערכת
אבטחה ממצה.

## מקורות ובדיקות גרסאות

ה- [URL למפרט העדכני ביותר](https://modelcontextprotocol.io/specification/latest)
הפנה אל `2026-07-28.md` במהלך הסקירה. יומן השינויים
[לפי גרסאות](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
מגדיר בקשות חסרות מצב, גילוי, מטא-נתונים של תוצאות, שדות מטמון ושינויי קודי שגיאה שבהם השתמשו המבחנים.
ששימשו במבחנים.

תג ה-SDK הרשמי של Python `v2.3.0` נפתר באמצעות API של הפניות Git של GitHub
ל-commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
החבילה המותקנת דיווחה על גרסה `2.3.0`. קישורי מקורות הרישום, ההנחיות,
הגילוי והאימוץ נמצאים ב- [README של הדוגמה](samples/python/README.md).
. נתוני התחום ונוסחת החישוב הם קוד הדרכה מקורי.

תיאורי היכולות החיצוניות נבדקו מול המקורות הבאים של המפרסמים:

| מאגר המפרסם | גרסה שנבדקה | מקור |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ספרייה](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ו- [README של Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README של MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [הודעת הוצאה משימוש](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

התיאורים של Dev Box, SQL ו-Microsoft 365 Agents Toolkit מיוחסים ל-
ספריית Microsoft, ולא לבדיקה של המימושים שלהם.
לא נטען שאחת מעשר האינטגרציות החיצוניות הורצה.

## שחזור הבדיקות המקומיות

מתיקיית השורש של המאגר ב-PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

בהרצה המתועדת, הסביבה הווירטואלית הוצבה באחסון ארטיפקטים של ההפעלה
במקום להיכלל במאגר. הפקודות השתמשו בקובץ ההפעלה המוחלט של Python באותה
סביבה; הגרסה היחסית של הנתיב לעיל היא
תהליך העבודה השקול לתורמים.

| בדיקה | תוצאה שנצפתה |
| --- | --- |
| סביבת ריצה | Windows x64, CPython `3.13.17` |
| שחזור נקי של התלויות | יציאה 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | יציאה 0; `No broken requirements found.` |
| הידור Python | יציאה 0 |
| Pytest | יציאה 0; `9 passed` |
| לקוח מתועד | יציאה 0; השדות שנצפו להלן |
| בדיקת Markdown | יציאה 0; CLI `0.24.2`, מנוע `0.42.2` |

שדות הלקוח שנצפו (קטע, לא הפלט המלא):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ה- [מבחנים האינטגרטיביים](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) מבססים:

- גילוי אמיתי מהשרת כאשר המטמון מושבת, ולאחריו בדיקות יכולות מטיפוס מוגדר,
  כלים, משאבים והנחיות.
- שני נושאי התמיכה וסמני הבדיקה האנושית, נתון הייחוס הקבוע של שירותי הבריאות,
  ו- `"12.00"` תוצאת ההפסד הצפוי.
- חמישה מקרי גבול פיננסיים, כולל אפס/גבולות הפסד מלאים, חשיפה מרבית
  והתנהגות עיגול חצי כלפי מעלה בחצי סנט.
- שגיאות מפורשות עבור/ארגומנטים חסרים לנתוני ייחוס וארבעה-עשר ערכים פיננסיים לא חוקיים, כולל ערכים לא סופיים, שליליים, מחוץ לטווח,
  בעלי דיוק עודף, מטיפוס שגוי, בכתיב מדעי ועם תו ירידת שורה בסוף.
  ערכי קלט פיננסיים.
- JSON-RPC של משאב חסר `-32602`.
- הלקוח המתועד המלא כתהליך נפרד.
- גילוי ורישומים גולמיים באמצעות stdio **ללא אתחול**, תוצאה נדרשת
  ושדות מטמון, מטא-נתוני זהות השרת ושגיאת גרסה שאינה נתמכת. `-32022`.

הבקשות הגולמיות אינן תלויות בסריאליזציה של הלקוח ברמה הגבוהה.
אין זו בדיקת תאימות ממצה לפרוטוקול.

## בדיקה עצמאית באמצעות Inspector CLI

ב-2026-12-03, ה-Inspector CLI הרשמי דיווח על גרסה `2.17.0` ו-
רשם בהצלחה את הכלים של השרת החדש וקרא להם במצב **מודרני** .
אימות של עותק קוד המקור לקריאה בלבד בוצע ב-
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js דיווח על `v26.14.0`. זהו תיעוד עבור אותו **CLI שנבנה מקוד המקור,**,
ולא עבור חבילת npm שפורסמה, ממשק המשתמש בדפדפן או ביקורת של עץ המקור של Inspector.

שתי ההרצות הסתיימו בקוד יציאה אפס. `tools/list` החזיר שלושה כלים:
`lookup_support_article`, `get_training_case`, ו- `estimate_demo_expected_loss`.
קריאה ל- `estimate_demo_expected_loss` החזירה `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ו- `formula_version="demo-el-v1"`.

הפקודות שלהלן משתמשות באותה סביבת Python כמו לעיל. הגדירו את `$node` ל-
קובץ ההפעלה של Node, את `$inspector` ל-
`clients\cli\build\index.js`של בניית קוד המקור, ואת `$artifacts` לתיקיית טיוטה פרטית קיימת
המכילה את `inspector-client.json` עם `{}`. התצורה והמצב נשארים
בתיקיית הטיוטה הזאת, ולא בתצורת Inspector של משתמש אחר.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` משמר קלטים עשרוניים כמחרוזות במקום להסתמך על המרת
מפתח/לערך. כל פקודה מפעילה תהליך שרת stdio משלה.
בהרצה המתועדת נשמרו קובצי JSON מלאים של התוצאות, וכן קובצי
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`ו-
`module07-inspector-loss.stderr.log` המקבילים באחסון ארטיפקטים של ההפעלה. התוצאות שפוענחו
נבדקו כדי לוודא שיש בדיוק שלושה כלים ושתוצאת ההפסד הצפוי הסינתטית
היא `"12.00"`.

הדבר מוסיף ראיות ממספר לקוחות עבור השרת המקומי בלבד. הוא אינו מאמת
אינטגרציות חיצוניות, HTTP, תהליכי עבודה בממשק המשתמש או תאימות מלאה לפרוטוקול.

## מגבלות ואימות מתמשך

**לא מאומת:** תעבורת HTTP וכותרות, הרשאת OAuth מרוחקת,/פריסה בענן,
תהליכי עבודה בדפדפן, אינטגרציות למסדי נתונים של EHR,/קריאות לספקים,
יעילות קלינית, תקפות מודל הסיכון, תאימות, גרסאות של שרתים חיצוניים,
הרצה שאינה ב-Windows וגרסאות זמן ריצה מלבד CPython
`3.13.17`. אף אחד מהדברים האלה לא נדרש או נבדק במבחני נתוני הייחוס המקומיים.

התלויות מקובעות לפי גרסאות ישירות, ולא בקובץ נעילה טרנזיטיבי מלא.
זמינות עתידית של חבילות ושחזורים נקיים עתידיים דורשים ראיות חדשות.
מעבר הבדיקות האלה אינו מוכיח עדכניות או בטיחות בעתיד.

חוזה האימות מורכב מ- `requirements-test.txt`, פקודת pytest
שלמעלה ומפקודת הלקוח המתועדת. הוא נמסר
לאחראי CI המתאם של מאגר השורש; השינוי הזה, שחל על המודול בלבד, אינו עורך תהליכי עבודה בשורש
ואינו טוען שתהליכי העבודה האלה הורצו.

שינויים באנגלית הדורשים תרגום מחדש אוטומטי רגיל:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ו-
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
לא בוצעו שינויים בקבצים שבתוך `translations/` או `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->