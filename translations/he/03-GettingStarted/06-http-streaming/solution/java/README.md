# הזרמת התקדמות חישובים של MCP באמצעות HTTP

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הריצו שרת ולקוח Java שמזרימים התקדמות של חישובים באמצעות HTTP.

## דרישות קדם

השתמשו ב-Java 25 LTS (Temurin 25.0.5.1+2),‏ Maven 3.9.16,‏ Spring Boot 4.1.2,
Spring AI 2.1.0 ו-MCP Java SDK 2.2.0.
עיינו ב [שיעור HTTP הניתן להזרמה](../../README.md) תחילה.

## מה תלמדו

- לחשוף פעולות חשבון ככלי MCP אמיתי באמצעות Streamable HTTP.
- לשלוח התראות התקדמות לפני שהחישוב מסתיים.
- לצרוך התקדמות מוזרמת ואת התוצאה הסופית באמצעות ה-SDK הרשמי.
- להחזיר שגיאות כלי מפורשות עבור פעולות לא תקינות.

**הערה על הגרסה הקודמת:** ההדגמה המאולתרת הקודמת של `GET /calculate` הוחלפה ב
הוחלפה על ידי `POST /mcp`. ‏SSE עדיין ממסגרת תגובת POST זורמת; היא
אינה תעבורה נפרדת מהגרסה הקודמת או חיבור GET שניתן לחדש.

## הגדרה

בתיקייה `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

השרת נקשר ל- `127.0.0.1:8080` ומתיר רק כותרות Host ו-Origin של loopback
הוא אינו דורש הפעלה של session או לחיצת יד לאתחול.
בדוגמה המקומית הזאת אין אימות; אל תחשפו אותה לציבור.

בטרמינל אחר, מתוך `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

ב-macOS וב-Linux, השתמשו ב- `/` בנתיבי ה-JAR.

## איך פועלת ההזרמה

`CalculatorController.calculate` היא מתודת `@McpTool` הפרמטר שלה מורה ל-Spring AI להזרים את התגובה.
`McpSyncNotifier` פולטת התראות התקדמות לפני שהכלי מחזיר
`notifier.progress` תוצאת MCP סופית. ה-SDK מטפל במסגור HTTP ובמטא-נתונים של הבקשה.
ה-SDK מטפל במסגור HTTP ובמטא-נתונים של הבקשה.

הלקוח מגלה את השרת וקורא ל-:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

תראו `Calculating: 7.0 mul 5.0`, `Calculation complete`, ולבסוף
תוצאת כלי שמכילה `35.0`. כל תוצאה נושאת `resultType`.

## פעולות ושגיאות

הכלי `calculate` דורש ערך מספרי `a`, ערך מספרי `b`ו- `op` מחרוזת:
`add`, `sub`, `mul`, או `div`. חלוקה באפס ופעולות לא מוכרות גורמות ל-
שגיאות כלי במקום ל- `NaN`.

## בדיקות

`mvn clean verify` בשרת מפעיל יציאה מקומית אקראית ומריץ לקוח של ה-SDK הרשמי. הוא בודק את גילוי השרת, רשימת הכלים, את כל ארבע הפעולות,
את אירועי ההתקדמות לפי הסדר, מקרי שגיאה ורשימות ריקות של משאבים
רשימות ריקות של משאבים/פרומפטים
אין צורך בפרטי התחברות או בשירותים חיצוניים.

כשהשרת פועל, בדקו את הכלי משורת הפקודה:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

הציון המפורש של גרסת הפרוטוקול מונע את ברירת המחדל הישנה יותר של Inspector עבור יעדי ad-hoc
יעדים. תוכן הכלי הסופי הוא `35.0`.

הלקוח משתמש ב- `127.0.0.1:8080` ככתובת קבועה. אם יציאה 8080
תפוסה, עצרו את השירות האחר אם הוא בבעלותכם ואז הפעילו את השרת. עצרו
יישומים באמצעות Ctrl+C בטרמינלים שבהם הם פועלים.

## פתרון בעיות

אם הלקוח לא מצליח להתחבר, בדקו שהשרת פועל בכתובת
`127.0.0.1:8080`. אם פקודות Maven אינן נמצאות, התקינו את Maven 3.9.16 ו-
ודאו שהוא נמצא בנתיב שלכם.

## בדקו את הבנתכם

מתי הלקוח מקבל התראות התקדמות? במהלך הבקשה,
לפני תוצאת הכלי הסופית.

## סיכום

השרת מזרים התראות התקדמות לפני שהוא מחזיר תוצאת כלי.

## מה הלאה

המשיכו אל [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->