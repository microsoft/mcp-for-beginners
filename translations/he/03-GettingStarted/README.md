# תחילת העבודה

השיעור הזה תואם ל־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![בנו את שרת MCP הראשון שלכם](../../../translated_images/he/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

## מסלול הלמידה שלכם

תחילה השלימו את [מושגי הליבה](../01-CoreConcepts/README.md). לאחר מכן עקבו אחר
השיעורים לפי הסדר. **שרת** חושף כלים או נתונים; **לקוח** מתחבר
אליו. מודל שפה גדול (LLM) הוא אופציונלי בשני השיעורים הראשונים.
Stdio פירושו קלט ופלט סטנדרטיים: הזרמים שבהם מארח משתמש כדי להחליף
הודעות עם תהליך שרת מקומי.

1. [בנו את השרת הראשון שלכם](01-first-server/README.md).
2. [צרו לקוח](02-client/README.md).
3. [הוסיפו LLM ללקוח שלכם](03-llm-client/README.md).
4. [השתמשו בשרת ב־Visual Studio Code](04-vscode/README.md).
5. [השתמשו בתעבורת stdio מקומית](05-stdio-server/README.md).
6. [השתמשו ב־Streamable HTTP](06-http-streaming/README.md).
7. [בדקו שרת וניפו בו שגיאות](13-mcp-inspector/README.md).

לאחר מכן למדו על [אבטחת MCP](../02-Security/README.md), ואז על
[אימות פשוט](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), ועל
[אבטחה של Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
חזרו לכאן כדי לעסוק ב [בדיקות](08-testing/README.md) וב
[פריסה](09-deployment/README.md), ואז המשיכו ל
[מימוש מעשי](../04-PracticalImplementation/README.md).

### מסלולים אופציונליים

התנסו ב [Microsoft Foundry Toolkit](07-aitk/README.md) או ב
[מארחי MCP אחרים](12-mcp-hosts/README.md) לאחר שתצליחו להפעיל שרת מקומי.
לאחר מסלול הליבה, נסו [שימוש מתקדם בשרת](10-advanced/README.md),
[בקשות חסרות מצב ומזהים מפורשים](17-stateless-core/README.md),
[קלט משתמש לאורך כמה סבבים](18-multi-round-trip/README.md) (כולל
מצב URL: שאלו שאלה בדפדפן בלי לחשוף פרטי גישה),
[מנויים ואירועי שינוי](19-subscriptions/README.md),
[העבירו עמית מנובמבר והוכיחו איזה פרוטוקול הופעל](20-migrate-legacy-peer/README.md), או
[אפליקציות MCP](15-mcp-apps/README.md). הנושאים האלה חורגים ממסלול המתחילים.

הדגמות ה־Sampling העצמאיות הוסרו. ראו
[לאן הועבר שיעור 3.14](14-sampling/README.md): בקשו ממשתמש להזין מידע ב־3.18, או קראו ל
מודל ישירות ב־5.6.

**אופציונלי – נדרש ענן:** [מהו Foundry Toolbox?](16-foundry-toolbox/README.md)
מפרט את הכלים ב־Microsoft Foundry toolbox. הוא דורש משאבי Azure (בתשלום)
ואינו חלק ממסלול המתחילים החינמי.

פרוטוקול הקשר למודלים (MCP) הוא פרוטוקול פתוח שמתקנן את האופן שבו יישומים מספקים הקשר למודלי LLM. חשבו על MCP כמו על יציאת USB-C ליישומי AI — הוא מספק דרך אחידה לחבר מודלי AI למקורות נתונים ולכלים שונים.

## יעדי הלמידה

בסוף השיעור הזה תוכלו:

- להגדיר סביבות פיתוח ל־MCP ב־C#, Java, Python, TypeScript ו־JavaScript
- לבנות ולפרוס שרתי MCP בסיסיים עם תכונות מותאמות אישית (משאבים, הנחיות וכלים)
- ליצור יישומי מארח שמתחברים לשרתי MCP
- לבדוק מימושי MCP ולנפות בהם שגיאות
- להבין אתגרי התקנה נפוצים ואת הפתרונות להם
- לחבר את מימושי ה־MCP שלכם לשירותי LLM פופולריים

## הגדרת סביבת MCP

לפני שמתחילים לעבוד עם MCP, חשוב להכין את סביבת הפיתוח ולהבין את זרימת העבודה הבסיסית. סעיף זה ינחה אתכם בשלבי ההגדרה הראשוניים כדי להבטיח התחלה חלקה עם MCP.

### דרישות מקדימות

לפני שתתחילו בפיתוח MCP, ודאו שיש לכם:

- **סביבת פיתוח**: לשפה שבחרתם (C#, Java, Python, TypeScript או JavaScript)
- **סביבת פיתוח משולבת/עורך**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm או כל עורך קוד מודרני
- **מנהלי חבילות**: NuGet, Maven/Gradle, pip או npm/yarn
- **מפתחות API**: רק עבור דוגמאות שקוראות לשירות AI חיצוני; השרת המקומי
  והלקוח הראשונים אינם דורשים מפתח. אל תשמרו מפתחות במערכת בקרת הגרסאות.


### ערכות SDK רשמיות

בפרקים הבאים תראו פתרונות שנבנו באמצעות Python, TypeScript,
Java ו־.NET. הנה ערכות ה־SDK הרשמיות.

התמיכה של SDK ב־MCP `2026-07-28` מושקת באופן עצמאי בכל שפה.
לפני הפעלת דוגמה, בדקו את גרסת החבילה שלה ואת הערות הגרסה של ה־SDK
כדי לוודא אילו גרסאות פרוטוקול נתמכות. ראו את
[רשימת ערכות ה־SDK הרשמיות](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - מתוחזק בשיתוף פעולה עם Microsoft
- [ערכת SDK ל־Java](https://github.com/modelcontextprotocol/java-sdk) - מתוחזקת בשיתוף פעולה עם Spring AI
- [ערכת SDK ל־TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - המימוש הרשמי ל־TypeScript
- [ערכת SDK ל־Python](https://github.com/modelcontextprotocol/python-sdk) - המימוש הרשמי ל־Python (`MCPServer`, שנקראה `FastMCP` לפני SDK 2.x)
- [ערכת SDK ל־Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - המימוש הרשמי ל־Kotlin
- [ערכת SDK ל־Swift](https://github.com/modelcontextprotocol/swift-sdk) - מתוחזקת בשיתוף פעולה עם Loopwork AI
- [ערכת SDK ל־Rust](https://github.com/modelcontextprotocol/rust-sdk) - המימוש הרשמי ל־Rust
- [ערכת SDK ל־Go](https://github.com/modelcontextprotocol/go-sdk) - המימוש הרשמי ל־Go

## בדקו את הבנתכם

1. מה ההבדל בין לקוח MCP לשרת MCP?
2. איזו תעבורה מפעילה שרת מקומי כתהליך משנה?
3. מה כדאי ללמוד לפני שחושפים שרת למשתמשים אחרים?

לקוח MCP מתחבר לשרת, שחושף יכולות כגון כלים.
תעבורת stdio משתמשת בתהליך משנה מקומי. למדו את שלב האבטחה לפני
שתעמידו שרת לרשות אחרים.

## עיקרי הדברים

- הגדרת סביבת פיתוח ל־MCP היא פשוטה בעזרת ערכות SDK ייעודיות לשפות השונות
- בניית שרתי MCP כוללת יצירה ורישום של כלים בעלי סכמות ברורות
- לקוחות MCP מתחברים לשרתים ולמודלים כדי לנצל יכולות מורחבות
- בדיקה וניפוי שגיאות חיוניים למימושי MCP אמינים
- אפשרויות הפריסה נעות מפיתוח מקומי ועד פתרונות מבוססי ענן

## תרגול

יש לנו אוסף דוגמאות שמשלים את התרגילים שתראו בכל הפרקים שבסעיף הזה. בנוסף, לכל פרק יש גם תרגילים ומשימות משלו

- [מחשבון Java](./samples/java/calculator/README.md)
- [מחשבון .NET](./samples/csharp/README.md)
- [מחשבון JavaScript](./samples/javascript/README.md)
- [מחשבון TypeScript](./samples/typescript/README.md)
- [מחשבון Python](./samples/python/README.md)

## משאבים נוספים

- [בנו סוכנים באמצעות Model Context Protocol ב־Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## מה הלאה

התחילו בשיעור הראשון: [יצירת שרת MCP הראשון שלכם](01-first-server/README.md)

לאחר Inspector, עקבו אחר שלבי האבטחה והבדיקות ב
[מסלול הלמידה שלכם](#your-learning-path) לפני שתמשיכו למודול 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->