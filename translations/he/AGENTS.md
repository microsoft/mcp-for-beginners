# AGENTS.md

## סקירת הפרויקט

**MCP for Beginners** היא תוכנית לימודים חינוכית בקוד פתוח ללימוד פרוטוקול Model Context Protocol (MCP) - מסגרת תקנית לאינטראקציות בין מודלים של בינה מלאכותית ליישומי לקוח. מאגר זה מספק חומרי לימוד מקיפים עם דוגמאות קוד מעשיות במגוון שפות תכנות.

### טכנולוגיות מרכזיות

- **שפות תכנות**: C#, Java, JavaScript, TypeScript, Python, Rust
- **מסגרות עבודה וערכות SDK**: 
  - ערכת SDK מודולרית ל-MCP (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - ערכת SDK ל-MCP של Python בגרסה 2.x (`MCPServer`, לשעבר FastMCP) ל-Python
  - LangChain4j (Java)
- **מסדי נתונים**: PostgreSQL עם הרחבת pgvector
- **פלטפורמות ענן**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **כלי בנייה**: npm, Maven, pip, Cargo
- **תיעוד**: Markdown עם תרגום אוטומטי למספר שפות (ליותר מ-48 שפות)

### ארכיטקטורה

- **13 מודולי לימוד (00-12)**: מסלול לימוד רציף מהיסודות ועד לנושאים מתקדמים
- **מעבדות מעשיות**: תרגילים מעשיים עם קוד פתרון מלא במספר שפות
- **פרויקטים לדוגמה**: מימושים פעילים של שרת ולקוח MCP
- **מערכת תרגום**: תהליך עבודה אוטומטי של GitHub Actions לתמיכה במספר שפות
- **נכסי תמונה**: תיקיית תמונות מרכזית עם גרסאות מתורגמות

## גרסאות MCP נוכחיות

נבדק בתאריך **2026-12-04 (UTC)** מול המקורות הרשמיים שלהלן. אלה
יעדי הגירה, ולא טענה שכל דוגמה כבר הועברה אליהם.
דף המפרט ודף ההיסטוריה המלאה של הגרסאות שפורסמו
מציינים שניהם כי **2026-07-28** היא הגרסה היציבה העדכנית ביותר. אין לכוון אל
טיוטה או גרסת מועמדת לשחרור.

| רכיב | גרסת יעד | תמיכת פרוטוקול או מדיניות סביבת הרצה | מקור רשמי |
|---|---|---|---|
| מפרט MCP | `2026-07-28` | הגרסה היציבה הנוכחית | [מפרט](https://modelcontextprotocol.io/specification/2026-07-28), [גרסאות](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [יומן שינויים](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| ערכת SDK ל-Python (`mcp`) | `2.3.0` | יש להשתמש ב- `MCPServer` API הנוכחי ולאמת את פרוטוקול היעד | [גרסה](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/ערכת SDK ל-JavaScript | `2.4.0` | יש להשתמש בחבילות המודולריות של לקוח, שרת וליבה; אין להשתמש במתאם הישן בדוגמאות חדשות | [גרסה](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/מתאם Node ל-JavaScript | `2.1.2` | לגרסאות המתאם יש רצף גרסאות נפרד | [גרסאות החבילות של ערכת ה-SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# ערכת SDK (`ModelContextProtocol`) | `2.4.1` | יש לאמת גילוי מודרני ומשא ומתן לכל בקשה, ולא רק את גרסת החבילה; גרסה 2.4.1 (2026-12-04) מתקנת סריאליזציה של תוכן עם הערות, כותבת ערכי null למאפיינים שהוגדרו על ידי המשתמש ומתקנת base64 כפול בדגימה; הרחבת Tasks היא חבילה נפרדת `ModelContextProtocol.Extensions.Tasks` בגרסה 2.4.1 (תלות בגרסה מדויקת) | [גרסה](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| ערכת SDK ל-Java | `2.2.0` | יש להשתמש ב- `io.modelcontextprotocol.modern`; ה-API הישן אינו יעד ההגירה | [גרסה](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | יש לבחור במפורש את `MODERN` ; ברירת מחדל ישנה אינה מעידה על תאימות | [גרסה](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| ערכת SDK ל-Rust (`rmcp`) | `3.12.1` | יש לאמת את ההתנהגות מול פרוטוקול היעד לאחר העברת ה-API | [גרסה](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| ערכת SDK ל-Go, אם נדרש תחליף ב-Go | `1.9.0` | תומך בגרסת היעד; אין להוסיף שפה נוספת ללא סיבה הקשורה לשיעור מסוים | [גרסה](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | יש להשתמש בגרסה היציבה הזו, ולא בברירת מחדל ישנה יותר של מראת חבילות | [גרסה](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| חבילת בדיקות התאימות של upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | נעוץ ב- [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); כישלונות צפויים מתועדים כבסיס להשוואה ב- [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). נעיצה לגרסת קדם-הפצה: תגית npm `latest` תגית (`0.1.16`) קודמת ל- `2026-07-28` ואין לה ערכת דרישות עבורו. יש לנעוץ מחדש לגרסה יציבה כאשר תהיה כזו המכסה את `2026-07-28` | [מאגר התאימות](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | נבדקה גרסת LTS העדכנית; יש להשתמש באותו יעד בהוראות הדוגמה וב-CI | [אינדקס גרסאות](https://nodejs.org/dist/index.json) |
| ערכת SDK של ‎.NET / סביבת הרצה | `10.0.404` / `10.0.15` | ערוץ LTS פעיל נוכחי; יש לכוון אל `net10.0` | [מטא-נתוני גרסאות](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | משפחת גרסאות ה-Java LTS העדכנית ביותר היא 25 | [משפחות LTS](https://api.adoptium.net/v3/info/available_releases), [גרסה](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | גרסת CPython נתמכת שנבחרה לאימות שחזורי של דוגמאות; אין כאן טענה ש-3.13 היא גרסת המשנה החדשה ביותר | [גרסאות Windows](https://www.python.org/downloads/windows/), [גרסה](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | נבדקה גרסת המהדר היציבה הנוכחית | [מניפסט הערוץ היציב](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

כל שיעור נוכחי וקובץ README של דוגמה חייבים לציין:

> השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

יש להשתמש ב- [יומן השינויים של הגרסה](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
כרשימת בדיקה להגירה. שדרוג ערכת SDK לבדו אינו מספיק: יש לבדוק
`server/discover`, מטא-נתוני בקשה, `resultType`, שגיאות גרסה וכל
התכונות שהדוגמה חושפת. יש לשדרג או להחליף דוגמאות במקום להציג
התנהגות פרוטוקול ישנה כאילו היא עדכנית. יש להציג בבירור חסמים בלתי נמנעים ולסמן בדיקות שלא הורצו כ-
יש לסמן בדיקות שלא הורצו **לא מאומת** ולציין את הסיבה.

קריאה מוצלחת ב-MCP Inspector, שחזור חבילות מוצלח ותרחיש תאימות מוצלח של upstream
עונים על שלוש שאלות שונות: "האם העמית הזה משיב לקריאה הזו?", "האם החבילות האלה נפתרות?" ו-"האם
המימוש הזה עומד בבדיקות של התרחיש הזה?". אין להציג אחד מהם כראיה
לאחר.
לאחר.

**היסטוריית הביקורת:** ביקורות קודמות עם תאריכים וניתוחי פערים נשארים בהיסטוריה
לצורכי מעקב. כאשר ביקורת חדשה יותר או הטבלה הזו סותרת מקור ישן יותר, המקור החדש יותר, המתוארך, גובר עליו. יש לציין זאת במפורש כשמעדכנים
דף שמפנה לביקורת ישנה יותר, במקום למחוק את הרשומה הקודמת.
דף שמפנה לביקורת ישנה יותר, במקום למחוק את הרשומה הקודמת.

## פקודות הגדרה

זהו מאגר שמתמקד בתיעוד. רוב ההגדרות מתבצעות בתוך פרויקטים לדוגמה ומעבדות ספציפיים.

### הגדרת המאגר

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### עבודה עם פרויקטים לדוגמה

הפרויקטים לדוגמה נמצאים ב:
- `03-GettingStarted/samples/` דוגמאות ייחודיות לכל שפה
- `03-GettingStarted/01-first-server/solution/` מימושי שרת ראשונים
- `03-GettingStarted/02-client/solution/` מימושי לקוח
- `11-MCPServerHandsOnLabs/` מעבדות מקיפות לשילוב מסדי נתונים

כל פרויקט לדוגמה כולל הוראות הגדרה משלו:

#### TypeScript/פרויקטים של JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### פרויקטים של Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### פרויקטים של Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## תהליך פיתוח

### מוכנות ל-MCP 7-28

#### רשימת בדיקה למוכנות המאגר

- [x] **בהירות לתורמים חדשים**: הקובץ הזה מגדיר את מטרת המאגר,
  המבנה, כללי התרומה ונתיבי ההגדרה של הדוגמאות.
- [x] **פקודות בנייה/בדיקה/ופקודות lint עם דגלים מדויקים**:
  - בדיקת lint לתיעוד המאגר:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - בדיקת דפוסי קישורים בתיעוד המאגר:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - אימות דוגמאות TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - אימות דוגמאות Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - אימות דוגמאות Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **תהליך עבודה מציאותי אחד שיכול להפוך לכלי MCP**:
  `validate_curriculum_change`
- [x] **הקלטים/והפלטים מוגדרים במפורש** (ראו את המפרט להלן).
- [x] **ההרשאות ומצבי הכשל מתועדים** (ראו את המפרט להלן).
- [x] **יכולת הבדיקה ב-CI מוגדרת במפורש** (פקודות דטרמיניסטיות,
  קודי יציאה ופלטים קריאים למכונה).

#### תהליך עבודה מועמד לכלי MCP: `validate_curriculum_change`

##### מטרה

אימות שינויים בתיעוד תוכנית הלימודים ובדיקת תקינות של קוד מייצג בפרויקטים לדוגמה
לפני מיזוג.

##### קלטים

- `changed_paths: string[]` (חובה) - נתיבים יחסיים ששונו ב-PR.
- `run_docs_lint: boolean` (ברירת מחדל `true`)
- `run_links_audit: boolean` (ברירת מחדל `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (ברירת מחדל: הכול `false`)

##### פלטים

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### הרשאות

- קריאת קובצי סביבת העבודה וכתיבת תוצרים שנוצרו על ידי הכלי (לדוגמה, דוחות
  lint ויומני בדיקות) בלבד; אין לכתוב אל `translations/` או
  `translated_images/`.
- הפעלת פקודות מעטפת מקומיות.
- גישה אופציונלית לרשת רק לשחזור חבילות (`npm ci`,
  `python -m pip install`, `mvn` ולפתרון תלויות).
- אין הרשאה לדחוף, למזג או לשנות את `translations/` או
  `translated_images/`.

##### מצבי כשל

- `E_NO_INPUT_PATHS`: `changed_paths` ריק.
- `E_INVALID_PATH`: נתיב הקלט יוצא מגבולות תיקיית השורש של המאגר.
- `E_LINT_FAILED`: בדיקת lint ל-Markdown מסתיימת בקוד שאינו אפס.
- `E_LINK_AUDIT_FAILED`: פקודת בדיקת הקישורים מסתיימת בקוד שאינו אפס.
- `E_SAMPLE_TEST_FAILED`: בדיקת הדוגמה או/הבנייה מסתיימת בקוד שאינו אפס.
- `E_TIMEOUT`: הפקודה חרגה מזמן הקצוב שהוגדר.

##### חוזה CI מומלץ

כדי להפוך את האימות לאוטומטי, יש להגדיר משימת CI אשר:

- מופעלת בבקשות משיכה שנוגעות ל- `*.md`, לקוד לדוגמה או לקובץ הזה.
- מריצה את הפקודות המדויקות שצוינו לעיל.
- שומרת יומנים כפריטי ארטיפקט.
- מכשילה את המשימה בכל קוד יציאה שאינו אפס.

#### אם אתם מספקים שרת MCP מהמאגר הזה

- [ ] קראו את יומן השינויים הסופי של MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] ודאו שגרסת ערכת ה-SDK שנבחרה תומכת ב-MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] הסירו הנחות לגבי הפעלות ולחיצת יד; התייחסו לכל בקשה כאל עצמאית:
  עצמאית:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] שלחו `Mcp-Method` ו- `Mcp-Name` כותרות לבקשות HTTP גולמיות:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] החזירו Invalid Params (`-32602`) כאשר משאב חסר.
- [ ] העבירו את Roots, Sampling, Logging ואת Dynamic Client Registration שהוצאו משימוש:
  רישום לקוח דינמי:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] השתמשו בהרחבת Tasks במקום ב-API הליבתי הניסיוני הקודם:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] בדקו את ההרשאות לצורך הקשחת OAuth ו-OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### מבנה התיעוד

- **מודולים 00-12**: תוכן תוכנית הלימודים המרכזי בסדר רציף (מודול 12 הוא `12-tooling`)
- **תרגומים/**: גרסאות ייחודיות לשפה (נוצרות אוטומטית; אין לערוך ישירות)
- **translated_images/**: גרסאות תמונה מקומיות (נוצרות אוטומטית)
- **תמונות/**: תמונות ותרשימים מקוריים

### ביצוע שינויים בתיעוד

1. ערכו רק את קובצי ה-Markdown באנגלית בתיקיות המודולים שבשורש (00-12)
2. עדכנו תמונות בתיקיית `images/` אם נדרש
3. פעולת GitHub של co-op-translator תייצר תרגומים באופן אוטומטי
4. התרגומים נוצרים מחדש בעת דחיפה לענף main

### עבודה עם תרגומים

- **תרגום אוטומטי**: תהליך העבודה של GitHub Actions מטפל בכל התרגומים
- **אין לערוך ידנית את קובצי** שבתיקיית `translations/` קבצים
- מטא-נתוני תרגום מוטמעים בכל קובץ מתורגם
- שפות נתמכות: יותר מ-48 שפות, בהן ערבית, סינית, צרפתית, גרמנית, הינדי, יפנית, קוריאנית, פורטוגזית, רוסית, ספרדית ועוד רבות

## הוראות בדיקה

### אימות תיעוד

מכיוון שזהו בעיקר מאגר תיעוד, הבדיקות מתמקדות ב:

1. **בדיקת דפוסי קישורים**: רישום קישורי Markdown לבדיקה

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **אימות דוגמאות קוד**: בדקו שדוגמאות הקוד מתקמפלות/והריצו

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **בדיקת lint ל-Markdown**: בדיקת עקביות העיצוב

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### בדיקת פרויקטים לדוגמה

לכל דוגמה ייחודית לשפה יש גישת בדיקה משלה:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## הנחיות לסגנון קוד

### סגנון התיעוד

- השתמשו בשפה ברורה ונגישה למתחילים
- כללו דוגמאות קוד בשפות שונות, כאשר הדבר רלוונטי
- הקפידו על כללי Markdown מומלצים:
  - השתמשו בכותרות בסגנון ATX (`#` תחביר)
  - השתמשו בבלוקי קוד תחומים עם מזהי שפה
  - כללו טקסט חלופי תיאורי לתמונות
  - שמרו על אורך שורות סביר (אין מגבלה קשיחה, אך הפעילו שיקול דעת)

### סגנון דוגמאות קוד

#### TypeScript/JavaScript
- השתמשו במודולי ES (`import`/`export`)
- הקפידו על מוסכמות מצב strict של TypeScript
- כללו הערות טיפוסים
- הגדירו יעד ES2022

#### Python
- הקפידו על הנחיות הסגנון של PEP 8
- השתמשו ברמזי טיפוסים במידת הצורך
- כללו מחרוזות תיעוד לפונקציות ולמחלקות
- השתמשו בתכונות מודרניות של Python (3.10 ומעלה, הגרסה המינימלית הנתמכת על ידי `mcp` ה-SDK)

#### Java
- הקפידו על מוסכמות Spring Boot
- השתמשו בתכונות של Java 21
- הקפידו על מבנה הפרויקט הסטנדרטי של Maven
- כללו הערות Javadoc

### ארגון הקבצים

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## בנייה ופריסה

### פריסת תיעוד

המאגר משתמש ב-GitHub Pages או בשירות דומה לאירוח תיעוד (אם רלוונטי). שינויים בענף הראשי מפעילים:

1. תהליך העבודה של התרגום (`.github/workflows/co-op-translator.yml`)
2. תרגום אוטומטי של כל קובצי Markdown באנגלית
3. התאמת תמונות לשפות אחרות לפי הצורך

### אין צורך בתהליך בנייה

המאגר הזה מכיל בעיקר תיעוד ב-Markdown. אין צורך בשלב הידור או בנייה עבור תוכן תוכנית הלימודים המרכזית.

### פריסת פרויקטים לדוגמה

ייתכן שלפרויקטים לדוגמה בודדים יהיו הוראות פריסה:
- עיינו ב- `03-GettingStarted/09-deployment/` לקבלת הנחיות לפריסת שרתי MCP
- דוגמאות לפריסה ב-Azure Container Apps נמצאות ב- `11-MCPServerHandsOnLabs/`

## הנחיות לתרומה

### תהליך בקשת משיכה (PR)

1. **שכפול המאגר (Fork and Clone)**: צרו Fork למאגר ושכפלו את ה-Fork שלכם באופן מקומי
2. **יצירת ענף**: השתמשו בשמות ענפים תיאוריים (לדוגמה, `fix/typo-module-3`, `add/python-example`)
3. **ביצוע שינויים**: ערכו קובצי Markdown באנגלית בלבד (לא תרגומים)
4. **בדיקה מקומית**: ודאו שה-Markdown מוצג כראוי
5. **שליחת PR**: השתמשו בכותרות ובתיאורים ברורים ל-PR
6. **CLA**: חתמו על הסכם הרישיון לתורמים של Microsoft כשתתבקשו

### תבנית כותרת ל-PR

השתמשו בכותרות ברורות ותיאוריות:
- `[Module XX] Brief description` לשינויים ייחודיים למודול
- `[Samples] Description` לשינויים בדוגמאות קוד
- `[Docs] Description` לעדכונים כלליים בתיעוד

### במה כדאי לתרום

- תיקוני באגים בתיעוד או בדוגמאות קוד
- דוגמאות קוד חדשות בשפות נוספות
- הבהרות ושיפורים לתוכן קיים
- מחקרי מקרה חדשים או דוגמאות מעשיות
- דיווח על בעיות בתוכן לא ברור או שגוי

### מה לא לעשות

- אל תערכו ישירות קבצים בספריית `translations/` directory
- אל תערכו את ספריית `translated_images/` directory
- אל תוסיפו קבצים בינאריים גדולים ללא דיון מוקדם
- אל תשנו קובצי תהליך העבודה של התרגום ללא תיאום

## הערות נוספות

### תחזוקת המאגר

- **יומן שינויים**: כל השינויים המשמעותיים מתועדים ב- `changelog.md`
- **מדריך הלימוד**: השתמשו ב- `study_guide.md` לסקירה כללית של הניווט בתוכנית הלימודים
- **תבניות לדיווח על בעיות**: השתמשו בתבניות הבעיות של GitHub לדיווח על באגים ולבקשות לתכונות
- **קוד התנהגות**: על כל התורמים לפעול לפי קוד ההתנהגות של Microsoft Open Source

### מסלול הלמידה

עברו על המודולים לפי הסדר (00-12) ללמידה מיטבית:
1. **00-02**: יסודות (מבוא, מושגי יסוד, אבטחה)
2. **03**: תחילת העבודה עם מימוש מעשי
3. **04-05**: מימוש מעשי ונושאים מתקדמים
4. **06-10**: קהילה, שיטות מומלצות ויישומים מהעולם האמיתי
5. **11**: מעבדות מקיפות לשילוב מסדי נתונים (13 מעבדות לפי הסדר)
6. **12**: כלים לפיתוח MCP

### משאבי תמיכה

- **תיעוד**: https://modelcontextprotocol.io/
- **מפרט**: https://modelcontextprotocol.io/specification/2026-07-28/
- **קהילה ודיון**: [Discord של Microsoft Foundry](https://aka.ms/foundry/discord)
- **קורסים קשורים**: עיינו ב-README.md לקבלת מסלולי למידה נוספים של Microsoft

### פתרון בעיות נפוצות

**ש: בדיקת התרגום נכשלת ב-PR שלי**
ת: ודאו שערכתם רק קובצי Markdown באנגלית בספריות המודולים שברמת השורש, ולא גרסאות מתורגמות.

**ש: איך מוסיפים שפה חדשה?**
ת: התמיכה בשפות מנוהלת באמצעות תהליך העבודה co-op-translator. פתחו issue כדי לדון בהוספת שפות חדשות.

**ש: דוגמאות הקוד לא פועלות**
ת: ודאו שפעלתם לפי הוראות ההגדרה שבקובץ README של הדוגמה הספציפית. בדקו שהתקנתם את הגרסאות הנכונות של התלויות.

**ש: התמונות אינן מוצגות**
ת: ודאו שנתיבי התמונות הם יחסיים ושנעשה שימוש בלוכסנים קדמיים. התמונות צריכות להימצא בספריית `images/` או ב- `translated_images/` עבור גרסאות מקומיות.

### שיקולי ביצועים

- ייתכן שתהליך העבודה של התרגום יימשך כמה דקות
- יש לבצע אופטימיזציה לתמונות גדולות לפני ביצוע commit
- שמרו על קובצי Markdown ממוקדים ובגודל סביר
- השתמשו בקישורים יחסיים לשיפור הניידות

### ממשל הפרויקט

הפרויקט פועל בהתאם לשיטות העבודה של Microsoft בתחום הקוד הפתוח:
- רישיון MIT לקוד ולתיעוד
- קוד ההתנהגות של Microsoft Open Source
- נדרשת חתימה על CLA כדי לתרום
- בעיות אבטחה: פעלו לפי ההנחיות שב-SECURITY.md
- תמיכה: עיינו ב-SUPPORT.md לקבלת משאבי עזרה

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->