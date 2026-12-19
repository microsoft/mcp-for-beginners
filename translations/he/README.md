# פרוטוקול הקשר המודל (MCP) למתחילים

![MCP למתחילים](../../translated_images/he/mcp-beginners.2ce2b317996369ff.webp) 

[![תורמי GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![בעיות GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![בקשות משיכה של GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![מוזמנים לתרום](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![רשימת המובילים של MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![עוקבים ב-GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![מזלגות ב-GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![כוכבים ב-GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord של Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

תוכנית לימודים זו בקוד פתוח מציגה את יסודות פרוטוקול הקשר המודל (MCP) באמצעות דוגמאות מעשיות ורב-לשוניות ב-.NET (C#), Java, TypeScript, JavaScript, Rust ו-Python. התוכנית מיועדת למפתחים ומתמקדת בטכניקות מעשיות לבניית תהליכי עבודה מודולריים, ניתנים להרחבה ומאובטחים של בינה מלאכותית, החל מהשרת הראשון המבוסס על בקשות ועד לגילוי, הרשאה, בדיקות, פריסה, ניתוב והרחבה.

## מה תלמדו

- להסביר מהם מארחים, לקוחות ושרתים של MCP ומהן היכולות שלהם.
- להסביר כיצד פועל המודל חסר-המצב של MCP, המבוסס על בקשות: אין צורך להגדיר הפעלה, והשרתים מתארים את עצמם באמצעות `server/discover`, וכל בקשה נושאת מטא-נתונים משלה.
- לבנות ולבדוק שרת MCP ולחבר אליו לקוח.
- להחיל נוהלי אבטחה על יישומי MCP.
- להשתמש ב-MCP בפרויקטים מעשיים ולחקור דפוסים מתקדמים.

## התחלה מהירה

נדרש ידע בסיסי בתכנות, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), וכן [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), הכולל את npm.

1. שכפלו את המאגר ופתחו אותו ב-VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   כדי להוריד ללא תרגומים, השתמשו בהוראות sparse-checkout שב [תמיכה בריבוי שפות](#multi-language-support).
2. התקינו ובנו את הדוגמה [שרת ראשון ב-TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. הריצו `npm run inspector` כמתואר בדוגמה. השתמשו בגרסה המתוקנת 2.18.0 של Inspector, בחרו בפרוטוקול המודרני, התחברו והפעילו את `add` באמצעות `1` וגם `2`; התוצאה אמורה להיות `3`. המדריך של [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) מסביר על הכלי ועל הודעת האבטחה 2.17.0.

   אם חבילת Inspector אינה זמינה במאגר החבילות שלכם, עקבו אחר [ההוראות לבנייה מקוד המקור](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), ואז הריצו את הפקודה הזו מתוך תיקיית הדוגמה, והחליפו את `<inspector-cli-path>` בנתיב ל-CLI שנבנה:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. המשיכו אל [השיעור על השרת הראשון](./03-GettingStarted/01-first-server/README.md) ואל [מסלול הלמידה](#your-learning-journey). כדי להשתמש בשפה אחרת, בחרו דוגמת [מחשבון](#basic-mcp-calculator-samples), כגון [מחשבון Python](./03-GettingStarted/samples/python/README.md).

## גרסת MCP

תוכנית לימודים זו מיועדת ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). גרסאות פרוטוקול MCP מבוססות על תאריכים; ראו את [ניהול גרסאות המפרט](https://modelcontextprotocol.io/specification/versioning) ואת [מה השתנה ב-MCP](./01-CoreConcepts/mcp-2026-07-28.md) לפרטים נוספים.

גרסה `2026-07-28` מסירה את `initialize` לחיצת היד ואת `Mcp-Session-Id` הפעלת הפרוטוקול. אין לפתוח הפעלה לפני קריאה לכלי: כל בקשה כוללת את גרסת הפרוטוקול ואת יכולות הלקוח, ולקוח יכול לקרוא תחילה ל `server/discover` כדי ללמוד במה השרת תומך. יישומים עדיין יכולים לשמור על המצב שלהם; MCP פשוט אינו מחייב את הפרוטוקול להעביר אותו. שיעורים שמשמרים במכוון התנהגות ישנה מסומנים כמיושנים.

## מצב נוכחי

נכון ל-4 בדצמבר 2026, השיעורים והדוגמאות הרשמיות במודולים 00-12 מיועדים ל-MCP `2026-07-28`. ייתכן ששרתים, מארחים וספקים חיצוניים המוזכרים בשיעורים תומכים בגרסאות אחרות.

- **בדיקות אוטומטיות:** תהליך העבודה לאימות הדוגמאות [של אימות הדוגמאות](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ההגדרה](../../.github/workflows/samples-ci.yml)) עבר 60 משימות ב `main` בקומיט `7977ad14`; משימה מותנית אחת דולגה. הבדיקות כוללות Rust, Java, JavaScript ו-TypeScript,‏ .NET ו-Python. חלק מהמשימות הן חבילות בדיקה משותפות המכסות כמה דוגמאות. שינויים מאוחרים יותר מאומתים בבקשות המשיכה שלהם.
- **מה הבדיקות אינן מוכיחות:** הן מריצות בניות ובדיקות במצב לא מקוון. הן אינן מריצות כל קטע קוד שבשיעורים ואינן בודקות ספקי מודלים או ענן פעילים, תהליכי כניסה או כלים גרפיים. בדקו את התנאים המוקדמים של כל שיעור כדי לזהות שלבים שדורשים חשבונות או משאבים משלכם.
- **פרטים והיסטוריה:** יומן השינויים [יומן השינויים](./changelog.md) מפרט את שינויי תוכנית הלימודים לפי תאריך. דוח [התיקון](./REMEDIATION_REPORT.md) מתעד את היקף האימות ואת הפערים שנותרו, ו [דוח הביקורת](./AUDIT_REPORT.md) הוא קו הבסיס ההיסטורי מ-2 בדצמבר.
- **תרגומים:** רק הקבצים באנגלית מתעדכנים ידנית. עותקים מתורגמים נוצרים אוטומטית וייתכן שאינם כוללים את השינויים האחרונים באנגלית.

## מסלול הלמידה שלכם

עברו על השלבים לפי הסדר, או השתמשו בטבלת תוכנית הלימודים כדי לבחור נושא.

1. **הבנה:** התחילו ב [מבוא](./00-Introduction/README.md) וב [מושגי היסוד](./01-CoreConcepts/README.md).
2. **בנייה:** צרו [שרת ראשון](./03-GettingStarted/01-first-server/README.md), [לקוח](./03-GettingStarted/02-client/README.md), ו [לקוח LLM](./03-GettingStarted/03-llm-client/README.md). לאחר מכן חקרו את [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP הניתן להזרמה](./03-GettingStarted/06-http-streaming/README.md), ואת [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). אפשר גם לנסות את [ערכת הכלים Foundry](./03-GettingStarted/07-aitk/README.md) ומארחי MCP [אחרים](./03-GettingStarted/12-mcp-hosts/README.md).
3. **אבטחה:** למדו על [אבטחה](./02-Security/README.md), [אימות פשוט](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), ועל [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **יישום:** חקרו [בדיקות](./03-GettingStarted/08-testing/README.md), [פריסה](./03-GettingStarted/09-deployment/README.md), [מימוש מעשי](./04-PracticalImplementation/README.md), [שיטות מומלצות](./08-BestPractices/README.md), וכן [מקרי בוחן](./09-CaseStudy/README.md).
5. **העמקה:** בחרו מבין הנושאים המתקדמים [הנושאים המתקדמים](./05-AdvancedTopics/README.md), [תרומות הקהילה](./06-CommunityContributions/README.md), [שיעורי אימוץ מוקדם](./07-LessonsfromEarlyAdoption/README.md), [סדנה](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [מעבדות מסדי נתונים](./11-MCPServerHandsOnLabs/README.md), וכן [כלים](./12-tooling/README.md). אפשר גם לחקור [שימוש מתקדם בשרת](./03-GettingStarted/10-advanced/README.md), [הפקת מידע באמצעות MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), וכן [יישומי MCP](./03-GettingStarted/15-mcp-apps/README.md).

## תוכנית לימודים מלאה

הזמנים הם הערכות תכנון משוערות, לא משכי זמן שנמדדו, ואינם כוללים הגדרה, הורדות והקצאת משאבי ענן. האינדקסים נועדו לניווט ואינם שיעורים נוספים עם זמן מוקצב. **מתחילים** מניח שאין ניסיון ב-MCP; **רמת ביניים** מניחה שאתם יודעים לבנות כלי מקומי; **מתקדמים** מניחה שאתם יודעים לאבטח ולבדוק כלי כזה. לכל שיעור מקושר יש דרישות מוקדמות משלו.

| מודול | נושא | תיאור | קישור | רמה | זמן משוער |
|--------|-------|-------------|------|-------|----------------|
| 00 | מבוא ל-MCP | סקירה כללית של פרוטוקול הקשר המודל וחשיבותו בצינורות עיבוד של בינה מלאכותית | [מידע נוסף](./00-Introduction/README.md) | מתחילים | 20–40 דקות |
| 0.1 | מילון מונחים של MCP | הגדרות פשוטות של מארחים, לקוחות, שרתים, גילוי, הרשאה ומושגי יסוד אחרים | [מילון מונחים](./00-Introduction/glossary.md) | מתחילים | עיון |
| 01 | הסבר על מושגי היסוד | בחינה מעמיקה של מושגי היסוד של MCP | [מידע נוסף](./01-CoreConcepts/README.md) | מתחילים | 20–40 דקות |
| 1.1 | מה השתנה ב-MCP (2026-07-28) | פרוטוקול חסר-מצב, מסגרת הרחבות והוצאה משימוש של תכונות במפרט הנוכחי | [מדריך](./01-CoreConcepts/mcp-2026-07-28.md) | מתחילים | 20–40 דקות |
| 02 | אבטחה ב-MCP | איומי אבטחה ושיטות מומלצות; רשימות בדיקה לארגונים הן בגדר אפשרות | [מידע נוסף](./02-Security/README.md) | מתחילים | 20–40 דקות |
| 2.1 | הרשאות CIMD ו-DCR | השוואה בין רישום CIMD המועדף לבין חלופת DCR שהוצאה משימוש, באמצעות שרת MCP מוגן | [דוגמה](./02-Security/samples/cimd-dcr-auth/README.md) | מתקדמים | 60–120 דקות |
| 03 | תחילת העבודה עם MCP | הגדרת הסביבה, שרתים בסיסיים/לקוחות, שילוב | [מידע נוסף](./03-GettingStarted/README.md) | מתחילים | ניווט |
| 3.1 | שרת ראשון | יצירת שרת MCP ראשון | [מדריך](./03-GettingStarted/01-first-server/README.md) | מתחילים | 45–90 דקות |
| 3.2 | לקוח ראשון | פיתוח לקוח MCP בסיסי | [מדריך](./03-GettingStarted/02-client/README.md) | מתחילים | 45–90 דקות |
| 3.3 | לקוח עם LLM | שילוב מודלי שפה גדולים | [מדריך](./03-GettingStarted/03-llm-client/README.md) | מתחילים | 45–90 דקות |
| 3.4 | שילוב עם VS Code | שימוש בשרתי MCP מתוך VS Code | [מדריך](./03-GettingStarted/04-vscode/README.md) | מתחילים | 45–90 דקות |
| 3.5 | שרת stdio | יצירת שרתים באמצעות תעבורת stdio | [מדריך](./03-GettingStarted/05-stdio-server/README.md) | מתחילים | 45–90 דקות |
| 3.6 | הזרמת HTTP | מימוש הזרמת HTTP ב-MCP | [מדריך](./03-GettingStarted/06-http-streaming/README.md) | מתחילים | 45–90 דקות |
| 3.7 | ערכת הכלים Microsoft Foundry | שימוש בערכת הכלים Microsoft Foundry עם MCP | [מדריך](./03-GettingStarted/07-aitk/README.md) | מתחילים | 45–90 דקות |
| 3.8 | בדיקות | בדיקת מימוש שרת MCP שלכם | [מדריך](./03-GettingStarted/08-testing/README.md) | רמת ביניים | 45–90 דקות |
| 3.9 | פריסה | פריסת שרתי MCP בסביבת ייצור | [מדריך](./03-GettingStarted/09-deployment/README.md) | רמת ביניים | 60–120 דקות |
| 3.10 | שימוש מתקדם בשרת | שימוש בשרתים מתקדמים להפעלת תכונות מתקדמות ולשיפור הארכיטקטורה | [מדריך](./03-GettingStarted/10-advanced/README.md) | מתקדמים | 60–120 דקות |
| 3.11 | אימות פשוט | פרק המציג אימות מהיסוד ו-RBAC | [מדריך](./03-GettingStarted/11-simple-auth/README.md) | רמת ביניים | 60–120 דקות |
| 3.12 | מארחי MCP | הגדרת Claude Desktop,‏ Cursor,‏ Cline ומארחי MCP אחרים | [מדריך](./03-GettingStarted/12-mcp-hosts/README.md) | מתחילים | 45–90 דקות |
| 3.13 | MCP Inspector | ניפוי שגיאות ובדיקת שרתי MCP באמצעות הכלי Inspector | [מדריך](./03-GettingStarted/13-mcp-inspector/README.md) | מתחילים | 30–45 דקות |
| 3.14 | שאלת משתמש או מודל (הועבר) | נשמר עבור סימניות ישנות: שאלת משתמש בפרק 3.18, שאלת מודל בפרק 5.6 או 3.3 | [לאן ממשיכים](./03-GettingStarted/14-sampling/README.md) | עיון | 5 דקות |
| 3.15 | יישומי MCP | בניית יישומי MCP | [מדריך](./03-GettingStarted/15-mcp-apps/README.md) | מתקדמים | 60–120 דקות |
| 3.16 | מהי ארגז הכלים של Foundry? | **אופציונלי – נדרש ענן.** הצגת הכלים בארגז כלים של Microsoft Foundry באמצעות MCP Inspector ו-Python; נדרשים משאבי Azure (בתשלום) | [מדריך](./03-GettingStarted/16-foundry-toolbox/README.md) | רמת ביניים | 30–45 דקות |
| 3.17 | בקשות חסרות מצב ומזהים מפורשים | גילוי, מטא־נתונים, סלים המשויכים למתקשר ושתי העתקים מאחורי ניתוב round-robin; Python, TypeScript, C#, וכן מימושים של Java ו-Rust לליבת התקשורת | [מדריך](./03-GettingStarted/17-stateless-core/README.md) | בינוני | 45–60 דקות |
| 3.18 | קלט משתמש בסבבים מרובים | בקשת מידע מהמשתמש, הסכמה מפורשת, מצב המשך מוגן וניסיונות חוזרים בטוחים; מצב URL שואל בדפדפן בלי לחשוף פרטי גישה; Python, TypeScript, C#, וכן לקוח Java התואם למצב URL | [מדריך](./03-GettingStarted/18-multi-round-trip/README.md) | בינוני | 45–60 דקות |
| 3.19 | מינויים ואירועי שינוי | האזנה לשינויים, אישור קבלה, סינון, האזנה מחדש לאחר ניתוק זרם ומניעת כפילויות בניסיונות חוזרים באמצעות מפתח פעולה; Python | [מדריך](./03-GettingStarted/19-subscriptions/README.md) | בינוני | 30–45 דקות |
| 3.20 | העברת עמית מנובמבר | בדיקת עמיתים ישנים וחדשים, מעבר לחלופה רק כשמותר ולעולם לא במקרה של שגיאת הרשאה, והוכחת הגרסה שהופעלה באמצעות מעקב תעבורה; מעבדה ב-Python עם כרטיסי העברה עבור Python, TypeScript, C#, Java ו-Rust | [מדריך](./03-GettingStarted/20-migrate-legacy-peer/README.md) | מתקדם | 60–75 דקות |
| 04 | יישום מעשי | ערכות SDK, איתור באגים, בדיקות ותבניות הנחיה לשימוש חוזר | [מידע נוסף](./04-PracticalImplementation/README.md) | בינוני | 60–120 דקות |
| 4.1 | חלוקה לעמודים | טיפול בקבוצות תוצאות גדולות באמצעות חלוקה לעמודים מבוססת סמן | [מדריך](./04-PracticalImplementation/pagination/README.md) | בינוני | 45–90 דקות |
| 4.2 | שמירה במטמון | שמירת קטלוג במטמון בלי לשתף נתונים של דייר: `ttlMs`, `cacheScope`, מטמונים פרטיים לכל הקשר הרשאה וביטול תוקף בעת שינוי | [מדריך](./04-PracticalImplementation/caching/README.md) | בינוני | 30–45 דקות |
| 05 | נושאים מתקדמים ב-MCP | בינה מלאכותית רב־מודאלית, התאמה להיקפים גדולים ושימוש ארגוני | [מידע נוסף](./05-AdvancedTopics/README.md) | מתקדם | ניווט |
| 5.1 | שילוב עם Azure | שילוב MCP עם Azure | [מדריך](./05-AdvancedTopics/mcp-integration/README.md) | מתקדם | 60–120 דקות |
| 5.2 | רב־מודאליות | עבודה עם כמה מודאליויות | [מדריך](./05-AdvancedTopics/mcp-multi-modality/README.md) | מתקדם | 60–120 דקות |
| 5.3 | הדגמת OAuth2 | מימוש אימות OAuth2 | [מדריך](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | בינוני | 60–120 דקות |
| 5.4 | הקשר מפורש | שימוש בארגומנטים, במזהי URI של משאבים ובמזהים שהשרת מנפיק; Roots מדור קודם הוצא משימוש ב-MCP `2026-07-28` | [מדריך](./05-AdvancedTopics/mcp-root-contexts/README.md) | מתקדם | 60–120 דקות |
| 5.5 | ניתוב | אסטרטגיות ניתוב MCP | [מדריך](./05-AdvancedTopics/mcp-routing/README.md) | מתקדם | 60–120 דקות |
| 5.6 | קריאה ישירה למודל | יצירה ישירה באמצעות ספק מודל, עם מגבלות עלויות והסכמה נפרדת; Sampling מדור קודם הוצא משימוש ב-MCP `2026-07-28` | [מדריך](./05-AdvancedTopics/mcp-sampling/README.md) | מתקדם | 60–120 דקות |
| 5.7 | התאמה להיקפים גדולים | התאמת מימושי MCP להיקפים גדולים | [מדריך](./05-AdvancedTopics/mcp-scaling/README.md) | מתקדם | 60–120 דקות |
| 5.8 | אבטחה | שיקולי אבטחה מתקדמים | [מדריך](./05-AdvancedTopics/mcp-security/README.md) | מתקדם | 60–120 דקות |
| 5.9 | חיפוש באינטרנט | מימוש יכולות חיפוש באינטרנט | [מדריך](./05-AdvancedTopics/web-search-mcp/README.md) | מתקדם | 60–120 דקות |
| 5.10 | הזרמה בזמן אמת | בניית פונקציונליות של הזרמה בזמן אמת | [מדריך](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | מתקדם | 60–120 דקות |
| 5.11 | חיפוש בזמן אמת | מימוש חיפוש בזמן אמת | [מדריך](./05-AdvancedTopics/mcp-realtimesearch/README.md) | מתקדם | 60–120 דקות |
| 5.12 | אימות Entra ID | אימות באמצעות Microsoft Entra ID | [מדריך](./05-AdvancedTopics/mcp-security-entra/README.md) | בינוני | 60–120 דקות |
| 5.13 | שילוב עם Foundry | שילוב עם Microsoft Foundry | [מדריך](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | מתקדם | 60–120 דקות |
| 5.14 | הנדסת הקשר | טכניקות להנדסת הקשר יעילה | [מדריך](./05-AdvancedTopics/mcp-contextengineering/README.md) | מתקדם | 60–120 דקות |
| 5.15 | תעבורה מותאמת אישית ב-MCP | מימושי תעבורה מותאמים אישית | [מדריך](./05-AdvancedTopics/mcp-transport/README.md) | מתקדם | 60–120 דקות |
| 5.16 | תכונות הפרוטוקול | התראות התקדמות, ביטול ותבניות משאבים | [מדריך](./05-AdvancedTopics/mcp-protocol-features/README.md) | מתקדם | 60–120 דקות |
| 5.17 | הסקה יריבותית בין סוכנים מרובים | שני סוכנים טוענים לעמדות מנוגדות באמצעות כלי MCP משותפים, וסוכן שופט מעריך אותם | [מדריך](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | מתקדם | 60–120 דקות |
| 5.18 | סוכן מתארח עם ארגז הכלים של Foundry | **אופציונלי – נדרש ענן.** סוכן מתארח ב-Python או ב-.NET המשתמש בארגז כלים של Foundry, עם בדיקת אישור בצד המתקשר, הצמדת גרסה וחיפוש כלים; נדרש Azure (משאבים בתשלום) | [מדריך](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | מתקדם | 60–90 דקות |
| 5.19 | הרחבות בטא | **בחירה.** השוואת Skills, Server Cards ו-Events לפי שלב במחזור החיים; הפעלת תרחיש בדיקה מקומי של Events במצב polling | [מדריך](./05-AdvancedTopics/mcp-beta-extensions/README.md) | מתקדם | 45–60 דקות |
| 5.20 | הרחבת Tasks | החזרת משימה, לא הבטחה: הצטרפות, בדיקת סטטוס, אספקת קלט, ביטול והמשך לאחר הפעלה מחדש (הרחבת בטא); Python, C# | [מדריך](./05-AdvancedTopics/mcp-tasks/README.md) | מתקדם | 60–75 דקות |
| 5.21 | מדיניות שער | הרשאת הבקשה שהשער מעביר בפועל: בדיקת הניתוב וה `Mcp-Param-*` כותרות מול גוף הבקשה, הרשאה באמצעות האסימון, הרחבת היקפי הרשאה, העברת הקשר מעקב W3C וניסיון חוזר בטוח של כתיבות שאבדו; Python, TypeScript; מדיניות APIM אופציונלית | [מדריך](./05-AdvancedTopics/mcp-gateway-policy/README.md) | מתקדם | 75–90 דקות |
| 5.22 | אימות ארגוני (בחירה) | מי הנפיק את האסימון, ולמי הוא מיועד? השוואת האצלת משתמש, פרטי כניסה של לקוח (M2M) וחילופי ID-JAG של הרשאה בניהול ארגוני לפי מנפיק וקהל יעד, עם מנפיקים מקומיים בלבד; Python, TypeScript | [מדריך](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | מתקדם | 60–90 דקות |
| 06 | תרומות הקהילה | כיצד לתרום למערכת האקולוגית של MCP | [מדריך](./06-CommunityContributions/README.md) | בינוני | 20–40 דקות |
| 6.1 | גילוי אינו אמון | אימות רישום במאגר, הצמדת הגדרות כלים והפרדת גילוי מהרשאה | [מדריך](./06-CommunityContributions/discover-vs-trust/README.md) | בינוני | 45–60 דקות |
| 07 | תובנות מאימוץ מוקדם | סיפורי מימוש מהעולם האמיתי | [מדריך](./07-LessonsfromEarlyAdoption/README.md) | בינוני | 20–40 דקות |
| 7.1 | שרתי MCP של Microsoft | היכרות עם דוגמאות לשרתי MCP של Microsoft | [מדריך](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | בינוני | 20–40 דקות |
| 08 | שיטות עבודה מומלצות ל-MCP | ביצועים, סבילות לתקלות וחוסן | [מדריך](./08-BestPractices/README.md) | בינוני | 20–40 דקות |
| 8.1 | רכיבי צד לאמינות | היכרות עם דפוסי אמינות | [מדריך](./08-BestPractices/reliability-sidecars/README.md) | בינוני | 60–120 דקות |
| 8.2 | תכנון כלים | תכנון כלים שמודל יכול לבחור ולקוח יכול לבטוח בהם: תוצאות מובנות, מגבלות סכימה והגדרות מוצמדות | [מדריך](./08-BestPractices/tool-design/README.md) | בינוני | 60–90 דקות |
| 09 | מקרי בוחן של MCP | דוגמאות ליישום מעשי | [מדריך](./09-CaseStudy/README.md) | בינוני | 20–40 דקות |
| 9.1 | מקרה בוחן של MCP לתיעוד | היכרות עם תרחיש של שרת תיעוד | [מדריך](./09-CaseStudy/docs-mcp/README.md) | בינוני | 45–90 דקות |
| 10 | סדנה מעשית | בניית שרת MCP באמצעות ערכת הכלים של Microsoft Foundry | [סדנה](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | בינוני | ניווט |
| 10.1 | מודלים וסוכנים | היכרות עם מודלים וסוכנים | [מעבדה 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | בינוני | 45–90 דקות |
| 10.2 | סוכן דפדפן | חיבור סוכן דפדפן | [מעבדה 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | בינוני | 45–90 דקות |
| 10.3 | שרת מזג אוויר | בניית שרת מזג אוויר | [מעבדה 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | בינוני | 45–90 דקות |
| 10.4 | תהליך פיתוח | אוטומציה של תהליך עבודה עם Git ועורך קוד | [מעבדה 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | בינוני | 45–90 דקות |
| 11 | שילוב מסד נתונים בשרת MCP | מסלול למידה מעשי מקיף בן 13 מעבדות לשילוב עם PostgreSQL | [מעבדות](./11-MCPServerHandsOnLabs/README.md) | מתקדם | ניווט |
| 11.1 | מבוא | סקירה של MCP בשילוב מסד נתונים ותרחיש שימוש בניתוח קמעונאי | [מעבדה 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.2 | ארכיטקטורת ליבה | הבנת ארכיטקטורת שרת MCP, שכבות מסד הנתונים ודפוסי אבטחה | [מעבדה 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.3 | אבטחה וריבוי דיירים | אבטחה ברמת שורה, אימות וגישה לנתונים מרובי דיירים | [מעבדה 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.4 | הגדרת הסביבה | הגדרת סביבת פיתוח, Docker ומשאבי Azure | [מעבדה 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.5 | תכנון מסד הנתונים | הגדרת PostgreSQL, תכנון סכימת קמעונאות ונתונים לדוגמה | [מעבדה 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.6 | מימוש שרת MCP | בניית שרת עם שילוב מסד נתונים | [מעבדה 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.7 | פיתוח כלים | יצירת כלי שאילתות למסד נתונים ובחינת מבנה הסכימה | [מעבדה 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.8 | חיפוש סמנטי | מימוש הטמעות וקטוריות באמצעות Azure OpenAI ו-pgvector | [מעבדה 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.9 | בדיקות ואיתור באגים | אסטרטגיות בדיקה, כלי איתור באגים וגישות לאימות | [מעבדה 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.10 | שילוב עם VS Code | הגדרת שילוב MCP עם VS Code ושימוש ב-AI Chat | [מעבדה 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.11 | אסטרטגיות פריסה | פריסה באמצעות Docker, Azure Container Apps ושיקולי התאמה להיקפים גדולים | [מעבדה 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.11a | שתי העתקים אמיתיים | **בחירה.** הפעלת אותה קריאה בשני תהליכי העתק עם מאגר משותף, אתחול אחד מהם מחדש, ניסיון חוזר בטוח וקישור בין עקבות; תבנית Azure אופציונלית עם הגבלת תקציב | [מדריך](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | מתקדם | 45–60 דקות |
| 11.12 | ניטור | Application Insights, רישום ביומן וניטור ביצועים | [מעבדה 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 11.13 | שיטות עבודה מומלצות | מיטוב ביצועים, חיזוק האבטחה וטיפים לייצור | [מעבדה 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | מתקדם | 45–90 דקות לכל מעבדה |
| 12 | כלים | חיבור שרתי MCP ליישומים מארחים | [מדריך](./12-tooling/README.md) | בינוני | 20–40 דקות |
| 12.1 | אפליקציית Copilot | שימוש בשרתי MCP באפליקציית Copilot | [מדריך](./12-tooling/01-copilot-app/README.md) | בינוני | 45–90 דקות |

## פרויקטים לדוגמת קוד

בחרו דוגמת מחשבון כדי להתחיל, ואז עיינו במימושים המעשיים.

### דוגמאות בסיסיות למחשבון MCP

| שפה | תיאור | קישור |
|----------|-------------|------|
| C# | דוגמה לשרת MCP | [צפייה בקוד](./03-GettingStarted/samples/csharp/README.md) |
| Java | מחשבון MCP | [צפייה בקוד](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | הדגמת MCP | [הצגת קוד](./03-GettingStarted/samples/javascript/README.md) |
| Python | שרת MCP | [הצגת קוד](./03-GettingStarted/samples/python/README.md) |
| TypeScript | דוגמת MCP | [הצגת קוד](./03-GettingStarted/samples/typescript/README.md) |
| Rust | דוגמת MCP | [הצגת קוד](./03-GettingStarted/samples/rust/README.md) |

### מימושי MCP מתקדמים

| שפה | תיאור | קישור |
|----------|-------------|------|
| C# | דוגמה מתקדמת | [הצגת קוד](./04-PracticalImplementation/samples/csharp/README.md) |
| Java עם Spring | דוגמה ליישום במכולה | [הצגת קוד](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | דוגמה מתקדמת | [הצגת קוד](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | מימוש מורכב | [הצגת קוד](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | דוגמה למכולה | [הצגת קוד](./04-PracticalImplementation/samples/typescript/README.md) |

## רקע חיוני

MCP הוא פרוטוקול: מערכת משותפת של כללים להחלפת מידע. מארח MCP **מארח** הוא יישום שמנהל אינטראקציות עם מודל ויוצר לקוח MCP עבור כל **לקוח** MCP **שרת** שאליו הוא מתחבר. כל לקוח מתקשר עם שרת אחד בלבד. השרתים חושפים יכולות כמו כלים, משאבים והנחיות. המודל עצמו אינו לקוח MCP.

## עזרה ומשאבים

- היעזרו ב [מדריך הלימוד](./study_guide.md) למפת דרכים חזותית ולמסלולי למידה מומלצים, ב [מילון המונחים](./00-Introduction/glossary.md) למונחים לא מוכרים, וב [יומן השינויים](./changelog.md) לעדכונים בתוכנית הלימודים.
- הצטרפו ל [שרת Discord של Microsoft Foundry](https://discord.gg/nTYy5BXMWG) כדי לדון ב-MCP, או בקרו ב [פורום המפתחים של Microsoft Foundry](https://aka.ms/foundry/forum) כדי לשתף משוב על המוצר ולדווח על שגיאות.
- עיינו ב [תיעוד MCP](https://modelcontextprotocol.io/) וב [קהילת MCP](https://modelcontextprotocol.io/community/communication).

### תמיכה בריבוי שפות

#### תרגומים שמתוחזקים באמצעות [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ערבית](../ar/README.md) | [בנגלית](../bn/README.md) | [בולגרית](../bg/README.md) | [בורמזית (מיאנמרית)](../my/README.md) | [סינית (מפושטת)](../zh-CN/README.md) | [סינית (מסורתית, הונג קונג)](../zh-HK/README.md) | [סינית (מסורתית, מקאו)](../zh-MO/README.md) | [סינית (מסורתית, טאיוואן)](../zh-TW/README.md) | [קרואטית](../hr/README.md) | [צ'כית](../cs/README.md) | [דנית](../da/README.md) | [הולנדית](../nl/README.md) | [אסטונית](../et/README.md) | [פינית](../fi/README.md) | [צרפתית](../fr/README.md) | [גרמנית](../de/README.md) | [יוונית](../el/README.md) | [עברית](./README.md) | [הינדי](../hi/README.md) | [הונגרית](../hu/README.md) | [אינדונזית](../id/README.md) | [איטלקית](../it/README.md) | [יפנית](../ja/README.md) | [קנאדה](../kn/README.md) | [קמרית](../km/README.md) | [קוריאנית](../ko/README.md) | [ליטאית](../lt/README.md) | [מלאית](../ms/README.md) | [מלאיאלאם](../ml/README.md) | [מראטהית](../mr/README.md) | [נפאלית](../ne/README.md) | [פידג'ין ניגרי](../pcm/README.md) | [נורווגית](../no/README.md) | [פרסית (פארסי)](../fa/README.md) | [פולנית](../pl/README.md) | [פורטוגזית (ברזיל)](../pt-BR/README.md) | [פורטוגזית (פורטוגל)](../pt-PT/README.md) | [פנג'אבית (גורמוקי)](../pa/README.md) | [רומנית](../ro/README.md) | [רוסית](../ru/README.md) | [סרבית (קירילית)](../sr/README.md) | [סלובקית](../sk/README.md) | [סלובנית](../sl/README.md) | [ספרדית](../es/README.md) | [סווהילית](../sw/README.md) | [שוודית](../sv/README.md) | [טגלוג (פיליפינית)](../tl/README.md) | [טמילית](../ta/README.md) | [טלוגו](../te/README.md) | [תאית](../th/README.md) | [טורקית](../tr/README.md) | [אוקראינית](../uk/README.md) | [אורדו](../ur/README.md) | [וייטנאמית](../vi/README.md)

> **מעדיפים לשכפל באופן מקומי??**
>
> המאגר הזה כולל תרגומים ליותר מ-50 שפות, מה שמגדיל משמעותית את נפח ההורדה. כדי לשכפל בלי התרגומים, השתמשו ב-sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> כך תקבלו את כל מה שדרוש להשלמת הקורס, בהורדה מהירה בהרבה.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 תרומה לקהילת הלומדים

תוכנית הלימודים הזו משתפרת בזכות תרומות של לומדים כמוכם! בין אם אתם מתקנים שגיאת הקלדה, מציעים הסבר ברור יותר או מוסיפים דוגמה חדשה, התרומות שלכם עוזרות למתחילים אחרים להצליח.

תודה ל-Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) על תרומת דוגמאות קוד.

תהליך התרומה נועד להיות מזמין ותומך. ברוב התרומות נדרש הסכם רישיון לתורמים (CLA), אך הכלים האוטומטיים ילוו אתכם בתהליך בצורה חלקה.

## 📜 למידה בקוד פתוח

תוכנית הלימודים כולה זמינה תחת רישיון MIT [LICENSE](../../LICENSE), כלומר תוכלו להשתמש בה, לשנות אותה ולשתף אותה בחופשיות. כך אנו מקדמים את המשימה שלנו להנגיש את הידע על MCP למפתחים בכל מקום.
## 🤝 הנחיות לתרומה

הפרויקט הזה מקבל בברכה תרומות והצעות. ברוב התרומות נדרש להסכים ל
הסכם רישיון לתורמים (CLA) ולהצהיר שיש לכם הזכות להעניק לנו, ושאתם אכן מעניקים לנו,
את הזכויות להשתמש בתרומה שלכם. לפרטים, בקרו ב <https://cla.opensource.microsoft.com>.

בעת שליחת בקשת משיכה, בוט CLA יבדוק באופן אוטומטי אם עליכם לספק
CLA ויעדכן את בקשת המשיכה בהתאם (למשל, בדיקת מצב או תגובה). פשוט פעלו לפי ההוראות
שהבוט יספק. יהיה עליכם לעשות זאת פעם אחת בלבד בכל המאגרים שמשתמשים ב-CLA שלנו.

הפרויקט הזה אימץ את [קוד ההתנהגות של Microsoft לקוד פתוח](https://opensource.microsoft.com/codeofconduct/).
למידע נוסף, עיינו ב [שאלות הנפוצות על קוד ההתנהגות](https://opensource.microsoft.com/codeofconduct/faq/) או
פנו אל [opencode@microsoft.com](mailto:opencode@microsoft.com) אם יש לכם שאלות או הערות נוספות.

---

*מוכנים להתחיל את מסע ה-MCP שלכם? התחילו ב [מודול 00 - מבוא ל-MCP](./00-Introduction/README.md) וצעדו את צעדיכם הראשונים בעולם הפיתוח באמצעות Model Context Protocol!*



## 🎒 קורסים נוספים
הצוות שלנו מפיק קורסים נוספים! מוזמנים לבדוק:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j למתחילים](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js למתחילים](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain למתחילים](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / סוכנים
[![AZD למתחילים](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית בקצה למתחילים](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP למתחילים](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![סוכני AI למתחילים](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת בינה מלאכותית גנרטיבית
[![בינה מלאכותית גנרטיבית למתחילים](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית גנרטיבית (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית גנרטיבית (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית גנרטיבית (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### למידת יסודות
[![למידת מכונה למתחילים](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![מדעי הנתונים למתחילים](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![בינה מלאכותית למתחילים](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![אבטחת סייבר למתחילים](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![פיתוח אתרים למתחילים](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![האינטרנט של הדברים למתחילים](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![פיתוח XR למתחילים](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### סדרת Copilot
[![Copilot לתכנות בזוג עם AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot ל-C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![הרפתקת Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->