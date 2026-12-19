# שירות MCP של מחשבון בסיסי

> [!NOTE]
> שיעור זה מתמקד ב [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> הוא משתמש ב-Spring Boot 4.1.2, ב-Spring AI 2.1.0, ב-MCP Java SDK 2.2.0 וב-Java 25 LTS.
> תעבורת `MODERN` בכתובת `/mcp`.

שירות זה מספק פעולות מחשבון בסיסיות באמצעות פרוטוקול ההקשר של המודלים (MCP) תוך שימוש ב-Spring Boot עם תעבורת HTTP זורמת של WebFlux. הוא תוכנן כדוגמה פשוטה למתחילים הלומדים על מימושי MCP.

## מה תלמדו

בנה שרת HTTP מקומי וגלה את כלי המחשבון שלו או קרא להם.

למידע נוסף, ראו את תיעוד ההפניה של [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## השתמשו בשירות

השירות מספק את הכלים הבאים באמצעות פרוטוקול MCP:

- `add(a, b)`: חיבור שני מספרים
- `subtract(a, b)`: חיסור המספר השני מהראשון
- `multiply(a, b)`: הכפלת שני מספרים
- `divide(a, b)`: חלוקת המספר הראשון בשני (עם בדיקה לאפס)
- `power(base, exponent)`: חישוב חזקה של מספר
- `squareRoot(number)`: חישוב השורש הריבועי (עם בדיקה למספר שלילי)
- `modulus(a, b)`: חישוב השארית בחלוקה
- `absolute(number)`: חישוב הערך המוחלט
- `help()`: הצגת פעולות המחשבון הזמינות

## דרישות מקדימות

- Java 25 LTS (JDK), לדוגמה [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). עטיפת Maven הכלולה מורידה את Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) עבור `npx`, כדי לבדוק את השרת
  באמצעות MCP Inspector.

הרץ את הפקודות שלהלן מתוך התיקייה הזו.

## תלות

הפרויקט מצריך את התלויות המרכזיות הבאות:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

ההעברה נבחרת ב `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

השרת נקשר לכתובת `127.0.0.1`. מאמת הכותרות של ה-SDK שלו מתיר רק ערכי loopback של
Host ו-Origin. הוא אינו דורש session או לחיצת יד לאתחול
: כל בקשה כוללת את הגרסה והיכולות שלה.
הדוגמה המקומית הזו אינה מאמתת את זהות הפונים אליה; אל תחשוף אותה לציבור.

## בנה את הפרויקט

בנה את הפרויקט באמצעות מעטפת Maven:

```bash
./mvnw clean verify
```

ב-Windows השתמשו ב `.\mvnw.cmd clean verify`. הבדיקות פותחות פורט מקומי אקראי,
משתמשות בלקוח ה-SDK הרשמי כדי לגלות ולהפעיל את כל תשעת הכלים, ובודקות
סוגי תוצאות ברמת התעבורה, מדיניות מטמון, אי-התאמה בגרסה ודחיית Origin.

## הפעל את השרת

### השתמש ב-Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

השרת מאזין ב־ `127.0.0.1:8080`. השאר אותו פועל בזמן שאתה בודק אותו,
כי Inspector מתחבר אליו באמצעות HTTP. בדוק אותו באמצעות
`curl http://127.0.0.1:8080/health`; התגובה כוללת `"status":"UP"`.

### השתמשו ב-MCP Inspector

MCP Inspector הוא כלי מועיל לאינטראקציה עם שירותי MCP. כדי להשתמש בו עם שירות המחשבון הזה:

1. **התקן והפעל את MCP Inspector** בחלון מסוף חדש:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **גש לממשק האינטרנט** על ידי לחיצה על כתובת ה-URL שמוצגת באפליקציה (בדרך כלל http://localhost:6274)

3. **הגדר את החיבור**:
   - הגדר את סוג התעבורה ל-"Streamable HTTP"
   - הגדר את כתובת ה-URL לנקודת הקצה של MCP בשרת שלך שפועל כעת:
     `http://127.0.0.1:8080/mcp`
   - לחץ על "Connect"

4. **השתמש בכלים**:
   - לחץ על "List Tools" כדי לראות את פעולות המחשבון הזמינות
   - בחר כלי ולחץ על "Run Tool" כדי לבצע פעולה

תמונה היסטורית זו של Inspector 0.10.2 ממחישה קריאה לכלי. היא מציגה את
תעבורת HTTP+SSE שהוצאה משימוש, ולא את הגדרות החיבור הנוכחיות שלעיל.

![Inspector מוקדם המציג קלטים לחילוק ותוצאה מוצלחת של 0.50.](../../../../../../translated_images/he/tool.40e180a7b0d0fe20.webp)

### השתמשו ב־MCP Inspector במצב CLI

כשהשרת פועל, אפשר גם לבדוק אותו משורת הפקודה:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

ה `add` טקסט התוצאה הוא `5.00 + 3.00 = 8.00`. שדות אחרים בפלט של
Inspector עשויים להשתנות.

יש לציין `--protocol-era modern` במפורש: יעדי Inspector אד־הוק אחרת
חוזרים כברירת מחדל לעידן הפרוטוקול הישן. Inspector מנרמל את פלט ה-CLI שלו; ה
תגובה הגולמית של השרת כוללת גם `resultType: "complete"`, המכוסה על ידי ה
בדיקות ה-wire האוטומטיות.

## פתרון בעיות

אם הלקוח לא מצליח להתחבר, בדוק שהשרת פועל ביציאה 8080.
אם חבילת Inspector המקובעת אינה נמצאת ברישום npm שלך, השתמש ב
[הוראות לבניית קוד המקור](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
כחלופה המבוססת על CLI בלבד.

## בדקו את הבנתכם

למה להשאיר את שרת Java פועל כשמשתמשים ב-Inspector? Inspector מתחבר אל
נקודת הקצה הקיימת של השרת ב-HTTP במקום להפעיל את השרת.

## סיכום

השרת המקומי חושף כלי מחשבון דרך HTTP זורם.

## מה הלאה

המשך אל [הלקוח הראשון שלך](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->