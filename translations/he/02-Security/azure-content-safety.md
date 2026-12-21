# אבטחה מתקדמת של MCP באמצעות Azure Content Safety

השיעור הזה מתייחס ל־ [מפרט MCP 2026-07-28][mcp-spec].
יש ליישם את [דרישות ההרשאה העדכניות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ואת [שיטות העבודה המומלצות לאבטחה](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
לפני הוספת בדיקת תוכן. סינון תוכן הוא שכבת הגנה אחת,
ולא הוכחה לכך שפעולה מורשית או שפלט של כלי הוא בטוח.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**רמה:** מושג למתחילים עד בינוניים. **זמן משוער:** 20 דקות,
לא כולל זמן ההתקנה.

**דרישות קדם:** השלם את [שיעור האבטחה](./README.md) תחילה. ניסיון
**פריצה** מנסה לגרום למערכת בינה מלאכותית להתעלם מאמצעי ההגנה שלה.
בדיקת תוכן בודקת טקסט לאיתור סיכונים; היא אינה קובעת אם למבצע הקריאה
יש הרשאה. מושג זה אינו דורש חשבון Azure או פריסה.

## מטרות למידה

לאחר קריאת המושג הזה, תוכלו:

- תאר כיצד בדיקת תוכן יכולה לסייע בזיהוי טקסט מסוכן.
- הסבר מדוע תוצאה תקינה של בדיקה אינה מחליפה הרשאה.

לגבי JWT ו־MRTR, ראו את [המונחים המתקדמים](./README.md#terms-for-the-advanced-references).

> **OWASP MCP סיכון מטופל**: [MCP06 - כיפוף זרימת כוונה](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety מספקת מספר כלים רבי עוצמה שיכולים לשפר את האבטחה של יישומי MCP שלך. לניסיון יישומי מעשי, עיין ב[סדנת פסגת אבטחת MCP (שרפה)](https://azure-samples.github.io/sherpa/) מחנה 3: אבטחת קלט/פלט.

## מגני פקודה

Microsoft AI Prompt Shields מסייעים לזהות ניסיונות להזרקת פרומפט ישירה ועקיפה
באמצעות:

1. **זיהוי מתקדם**: משתמש בלמידת מכונה לזיהוי הוראות זדוניות המוטמעות בתוכן.
2. **הארת הנקודות**: משנה את טקסט הקלט לעזרה למערכות בינה מלאכותית להבחין בין הוראות תקפות לקלטים חיצוניים.
3. **מפרידים וסימון נתונים**: מסמן גבולות בין נתונים מהימנים לנתונים לא מהימנים.
4. **שילוב עם Content Safety**: עובד עם Azure AI Content Safety לזיהוי ניסיונות פריצת גדרות ותוכן מזיק.
5. **עדכונים מתמידים**: מיקרוסופט מעדכנת באופן קבוע את מנגנוני ההגנה נגד איומים חדשים.

## יישום Azure Content Safety עם MCP

יישום יכול לשלב כמה פקדים:
- סריקת קלטים לפני עיבוד
- אימות פלטים לפני החזרה
- שימוש ברשימות חסימה לדפוסים מזיקים מוכרים
- שימוש במודלים של Content Safety של Azure המתעדכנים באופן שוטף

## שמרו על גבולות הבקשות והאמון

אשר כל בקשה בנפרד. אמת את הנדרשים `_meta` שדות
ו-HTTP `MCP-Protocol-Version`, `Mcp-Method`, והרלוונטיים `Mcp-Name`
כותרות לפני השליחה. אין לחיצת יד של MCP או הפעלת סשן פרוטוקול.
השתמשו ב- `server/discover`, בארגומנטים מפורשים של הכלי ובמצב הקשור לזהות הראשית
בידיות כפי שמתוארות ב [רשימת הבדיקה של המודול](./README.md#secure-the-current-request-model).

יש להתייחס למסמכים שאוחזרו ולפלטי כלים כאל נתונים לא מהימנים גם לאחר ש
מסווג מאשר אותם. הגבל הרשאות לכלים, תחם את הגישה למערכת הקבצים,
ודרוש אישור לפעולות רגישות. גלאי עלול להחמיץ הזרקה;
אסור לו לעולם להעניק הרשאות חדשות או להחליף את אימות JWT של/ההיקף.
ניסיונות חוזרים של MRTR דורשים הרשאה מחודשת ובדיקות תוכן.

## בדקו את הבנתכם

מתקשר מורשה מבקש סיכום של מסמך שאוחזר. שירות בדיקת תוכן
אינו מסמן את המסמך, אבל הוא מכיל הוראה
לשלוח קבצים אחרים למקום אחר. האם על העוזר לשלוח אותם?

**תשובה:** לא. כלי זיהוי עלול להחמיץ מתקפה, ותוצאה תקינה אינה
מעניקה הרשאה לשלוח קבצים. התייחסו למסמך כאל מסמך לא מהימן, ובנפרד
אשרו, ובמידת הצורך, בקשו אישור לפעולה המוצעת.

## משאבי Azure Content Safety

למידע נוסף על יישום Azure Content Safety עם שרתי MCP שלך, עיין במשאבים הרשמיים הבאים:

1. [תיעוד Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - תיעוד רשמי של Azure Content Safety.
2. [תיעוד Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - למדו כיצד למנוע מתקפות הזרקת הנחיות.
3. [עיון ב-API של Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - עיון מפורט ב-API לצורך הטמעת Content Safety.
4. [התחלה מהירה: Azure Content Safety עם C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - מדריך מהיר להטמעה באמצעות C#.
5. [ספריות לקוח של Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - ספריות לקוח למגוון שפות תכנות.
6. [זיהוי ניסיונות Jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - הנחיות ייעודיות לזיהוי ניסיונות Jailbreak ולמניעתם.
7. [שיטות עבודה מומלצות לאבטחה ב-Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - הנחיות להגנה רב-שכבתית, כולל סינון תוכן ו-Prompt Shields.

להמשך יישום מעמיק יותר, עיין במדריך היישום שלנו ל[Azure Content Safety Implementation](./azure-content-safety-implementation.md).

## מסקנה

בדיקת תוכן מסייעת לזהות טקסט מסוכן, אך אינה הופכת תוכן לא מהימן
להוראה מורשית.

## מה הלאה

- הקודם: [שיעור אבטחה](./README.md)
- הבא (אופציונלי): [תבנית מימוש של Azure Content Safety](./azure-content-safety-implementation.md)
- חזרה אל: [סקירת מודול האבטחה](./README.md)
- המשך במסלול המרכזי: [אימות פשוט](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->